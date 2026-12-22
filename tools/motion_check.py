"""Per-reel motion analysis at 10 fps.
For each frame pair: global camera transform (similarity: tx,ty,scale,rot) from LK-tracked features,
residual local motion (character/object motion not explained by camera), frame-diff energy,
histogram correlation (for cut / dissolve detection), sharpness (Laplacian var, for motion blur).
Then segments into shots and classifies the camera move per shot and the transition at each boundary.
Usage: python -I motion.py DIR id [id...]  -> DIR/id.motion.json
"""
import sys, json, subprocess, os
import numpy as np, cv2

FPS = 10
W, H = 270, 480

def frames(path):
    cmd = ["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)

def hist(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h = cv2.calcHist([hsv], [0, 1], None, [32, 32], [0, 180, 0, 256])
    return cv2.normalize(h, h).flatten()

def analyse(path):
    rows = []
    prev = None
    for i, f in enumerate(frames(path)):
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        hs = hist(f)
        sharp = float(cv2.Laplacian(g, cv2.CV_64F).var())
        row = dict(t=round(i / FPS, 2), sharp=round(sharp, 1))
        if prev is not None:
            pg, ph = prev
            row["diff"] = round(float(np.mean(cv2.absdiff(g, pg))), 2)
            row["hcorr"] = round(float(cv2.compareHist(ph, hs, cv2.HISTCMP_CORREL)), 3)
            pts = cv2.goodFeaturesToTrack(pg, 300, 0.01, 6)
            tx = ty = rot = 0.0; sc = 1.0; resid = None; inl = 0
            if pts is not None and len(pts) >= 12:
                nxt, st, _ = cv2.calcOpticalFlowPyrLK(pg, g, pts, None, winSize=(21, 21), maxLevel=3)
                good = st.flatten() == 1
                a, b = pts[good].reshape(-1, 2), nxt[good].reshape(-1, 2)
                if len(a) >= 12:
                    M, mask = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=2.0)
                    if M is not None:
                        sc = float(np.hypot(M[0, 0], M[1, 0])); rot = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
                        tx, ty = float(M[0, 2]), float(M[1, 2])
                        # translation of the frame centre (removes the scale-induced offset)
                        c = np.array([W / 2, H / 2]); cc = M[:, :2] @ c + M[:, 2]
                        tx, ty = float(cc[0] - c[0]), float(cc[1] - c[1])
                        pred = (M[:, :2] @ a.T).T + M[:, 2]
                        err = np.linalg.norm(pred - b, axis=1)
                        inl = float(mask.mean())
                        # local motion: displacement of the outliers (moving things) beyond the camera model
                        resid = float(np.percentile(err, 90))
            row.update(tx=round(tx, 2), ty=round(ty, 2), sc=round(sc, 4), rot=round(rot, 3),
                       resid=None if resid is None else round(resid, 2), inl=round(inl, 2))
        rows.append(row)
        prev = (g, hs)
    return rows

def segment(rows):
    """Boundaries: hard cut = one-frame hcorr < 0.55 and diff high; soft = hcorr dips over 3+ frames."""
    bounds = []
    n = len(rows)
    i = 1
    while i < n:
        r = rows[i]
        if r.get("hcorr", 1) < 0.6 or r.get("diff", 0) > 40:
            # look at the neighbourhood to decide hard vs soft
            j = i
            while j + 1 < n and (rows[j + 1].get("hcorr", 1) < 0.85 or rows[j + 1].get("diff", 0) > 18):
                j += 1
            span = j - i + 1
            bounds.append(dict(t=rows[i]["t"], span_frames=span,
                               min_hcorr=min(rows[k]["hcorr"] for k in range(i, j + 1)),
                               max_diff=max(rows[k]["diff"] for k in range(i, j + 1)),
                               sharp_at=min(rows[k]["sharp"] for k in range(max(0, i - 1), min(n, j + 2))),
                               pre_motion=round(float(np.hypot(rows[i - 1].get("tx", 0), rows[i - 1].get("ty", 0))), 2) if i > 1 else 0,
                               pre_scale=rows[i - 1].get("sc", 1) if i > 1 else 1))
            i = j + 1
        else:
            i += 1
    return bounds

def classify_shot(seg):
    m = [r for r in seg if "tx" in r and r.get("inl", 0) > 0.3]
    if len(m) < 3:
        return dict(move="n/a")
    tx = np.array([r["tx"] for r in m]); ty = np.array([r["ty"] for r in m])
    sc = np.array([r["sc"] for r in m]); rot = np.array([r["rot"] for r in m])
    res = np.array([r["resid"] or 0 for r in m])
    dur = len(m) / FPS
    cum_x, cum_y = tx.sum(), ty.sum()
    zoom = float(np.prod(sc))
    # jitter: high-frequency part of translation (handheld)
    jit = float(np.std(np.diff(tx)) + np.std(np.diff(ty))) if len(m) > 3 else 0
    speed = float(np.median(np.hypot(tx, ty)) * FPS)  # px/s at 270 wide
    moves = []
    if zoom > 1.06: moves.append("push-in")
    if zoom < 0.94: moves.append("pull-out")
    if abs(cum_x) > 25: moves.append("pan/truck " + ("L" if cum_x > 0 else "R"))
    if abs(cum_y) > 25: moves.append("tilt/pedestal " + ("up" if cum_y > 0 else "down"))
    if abs(rot.sum()) > 4: moves.append("roll")
    if not moves: moves.append("static/locked" if speed < 2 else "drift")
    if jit > 1.2: moves.append("handheld-jitter")
    return dict(move=" + ".join(moves), dur=round(dur, 1), zoom=round(zoom, 3), cum_x=round(float(cum_x), 1),
                cum_y=round(float(cum_y), 1), speed_px_s=round(speed, 1), jitter=round(jit, 2),
                local_motion_p50=round(float(np.median(res)), 2), inliers=round(float(np.mean([r["inl"] for r in m])), 2))

def main():
    D = sys.argv[1]
    for vid in sys.argv[2:]:
        rows = analyse(f"{D}/{vid}.mp4")
        bounds = segment(rows)
        cuts = [0.0] + [b["t"] for b in bounds] + [rows[-1]["t"] + 0.1]
        shots = []
        for a, b in zip(cuts, cuts[1:]):
            seg = [r for r in rows if a + 0.15 <= r["t"] < b - 0.05]
            s = classify_shot(seg); s["start"] = a; s["end"] = round(b, 2); shots.append(s)
        energy = [r.get("diff", 0) for r in rows]
        res = [r["resid"] for r in rows if r.get("resid") is not None]
        out = dict(id=vid, n_frames=len(rows), bounds=bounds, shots=shots,
                   diff_median=round(float(np.median(energy)), 2),
                   resid_median=round(float(np.median(res)), 2) if res else None,
                   still_frac=round(float(np.mean([e < 1.0 for e in energy])), 3),
                   rows=rows)
        json.dump(out, open(f"{D}/{vid}.motion.json", "w"))
        print(vid, "shots", len(shots), "diffmed", out["diff_median"], "resid", out["resid_median"], "still", out["still_frac"], flush=True)

main()
