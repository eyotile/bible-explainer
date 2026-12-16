#!/usr/bin/env python3
"""Thumbnail + social description for a finished post (Instagram Reels and YouTube Shorts). Run it as the last step.

  python3 tools/social.py <project> --t 46.1 --focus 570,720 --zoom 1.5 --title "The only one who sank" [--tag "Matthew 14"] [--kids]
                          [--yt-title "..."] [--video path/to/_post.mp4] [--frame path/to/image.png]

Writes, next to the post:
  svg/build/<name>_thumb.jpg   9:16, 1080x1920. Use it as the YouTube Shorts thumbnail and the Instagram Reel cover.
                               Title and tag sit inside the 3:4 middle (y 240-1680), which is what the Instagram
                               grid shows, and away from the edges, which some YouTube views crop to a square.
  work/social.md               YouTube title, one short description for both platforms, Instagram hashtags (8) and
                               YouTube hashtags (3), built from work/caption.txt. Read and adjust it by hand.
--focus is the main face in the video frame; the tool crops in (--zoom) so the face sits in the upper half and the
burned-in caption and the title area stay clear. Rules: pick a frame with a clear face and no on-screen text near the middle; the title is 2-5 words and never
gives away a quiz answer; kids' quizzes add --kids (a "Kids Bible Quiz" tag).
"""
import argparse, html, json, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROJ = ROOT / "video-studio/projects"

PAGE = """<html><head><link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito+Sans:wght@800&display=block" rel="stylesheet">
<style>body{{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:#111 url('{bg}') center/cover}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(180deg,rgba(10,12,35,0) 0%,rgba(10,12,35,.8) 34%,rgba(10,12,35,.94) 100%)}}
.box{{position:absolute;left:70px;right:70px;top:1180px;text-align:center}}
.tag{{display:inline-block;background:#ffcf4a;color:#3a1d06;font:800 46px 'Nunito Sans',sans-serif;padding:8px 30px;border-radius:999px;margin-bottom:22px}}
h1{{margin:0;color:#fff;font:800 {fs}px/0.95 'Baloo 2',sans-serif;text-transform:uppercase;-webkit-text-stroke:9px #1b1440;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.45)}}
</style></head><body><div class="shade"></div><div class="box">{tag}<h1>{title}</h1></div></body></html>"""

SHOT = """const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:process.argv[3],type:'jpeg',quality:90});await b.close();})();"""


def post_video(p):
    vids = sorted(p.glob("svg/build*/*_post.mp4"), key=lambda f: (f.parent.name, f.name))
    vids = [v for v in vids if "draft" not in v.name]
    if not vids:
        sys.exit(f"no *_post.mp4 in {p}/svg/build*")
    return vids[-1]


def thumbnail(p, video, t, title, tag, frame=None, focus=None, zoom=1.0):
    out = video.with_name(video.name.replace("_post.mp4", "_thumb.jpg"))
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        bg = d / "bg.png"
        if frame:
            bg.write_bytes(pathlib.Path(frame).read_bytes())
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(video), "-frames:v", "1", "-vf", "scale=1080:1920", str(bg)], check=True)
        if not frame:   # wipe the burned-in caption band (y 1300-1500) so only our title reads
            from PIL import Image, ImageFilter
            im = Image.open(bg).convert("RGB"); band = im.crop((0, 1290, 1080, 1510)).filter(ImageFilter.GaussianBlur(28))
            im.paste(band, (0, 1290)); im.save(bg)
        if focus and zoom > 1:   # crop in so the face (video px) lands at (540, 720), above the title
            from PIL import Image
            im = Image.open(bg).convert("RGB"); w, h = 1080 / zoom, 1920 / zoom
            x0 = min(max(focus[0] - 540 / zoom, 0), 1080 - w); y0 = min(max(focus[1] - 720 / zoom, 0), 1920 - h)
            im.crop((round(x0), round(y0), round(x0 + w), round(y0 + h))).resize((1080, 1920), Image.LANCZOS).save(bg)
        n = len(title)
        fs = 150 if n <= 12 else 128 if n <= 20 else 110 if n <= 28 else 94
        (d / "t.html").write_text(PAGE.format(bg=bg, fs=fs, title=html.escape(title),
                                              tag=f'<div class="tag">{html.escape(tag)}</div>' if tag else ""))
        (d / "shot.js").write_text(SHOT)
        subprocess.run(["node", str(d / "shot.js"), str(d / "t.html"), str(out)], check=True, cwd=str(ROOT / "tools/svgkit"))
    return out


def social(p, yt_title):
    cap = (p / "work/caption.txt").read_text().strip()
    tags = re.findall(r"#\w+", cap)
    tags = [("#ChristianReels" if t.lower() in ("#christiantiktok", "#christiantok") else t) for t in tags]
    seen = []
    [seen.append(t) for t in tags if t not in seen]
    body = re.sub(r"\s*#\w+", "", cap).strip()
    paras = [x.strip() for x in body.split("\n\n") if x.strip()]
    hook, cta = paras[0], paras[-1]
    verse = next((x for x in paras[1:-1] if x.startswith('"') or "KJV" in x or re.search(r"\(\w+ \d", x)), "")
    short = "\n".join(x for x in (hook, verse, cta) if x)
    md = (f"# Social: {p.name}\n\n**YouTube title:** {yt_title}\n\n"
          f"**Description (Instagram caption and YouTube description):**\n\n{short}\n\n"
          f"**Instagram hashtags (8):** {' '.join(seen[:8])}\n\n**YouTube hashtags (3, add under the description):** {' '.join(seen[:3])}\n\n"
          f"**Thumbnail:** svg/build/*_thumb.jpg (9:16). YouTube: Upload file as the thumbnail. Instagram: Edit cover → Add from camera roll.\n")
    (p / "work/social.md").write_text(md)
    return p / "work/social.md"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("project"); a.add_argument("--t", type=float, default=None); a.add_argument("--title", required=True)
    a.add_argument("--tag", default=""); a.add_argument("--kids", action="store_true"); a.add_argument("--yt-title", default="")
    a.add_argument("--video"); a.add_argument("--frame")
    a.add_argument("--focus", default="", help="x,y of the main face in the video frame (1080x1920 px)")
    a.add_argument("--zoom", type=float, default=1.6, help="crop-in factor around --focus (1 = whole frame)")
    x = a.parse_args()
    p = PROJ / x.project
    v = pathlib.Path(x.video) if x.video else post_video(p)
    tag = "Kids Bible Quiz" if x.kids and not x.tag else x.tag
    fc = tuple(float(v) for v in x.focus.split(",")) if x.focus else None
    th = thumbnail(p, v, x.t if x.t is not None else 3.0, x.title, tag, x.frame, fc, x.zoom if fc else 1.0)
    yt = x.yt_title or (x.title.title() + " #Shorts")
    md = social(p, yt)
    print("thumbnail:", th); print("social:", md)


if __name__ == "__main__":
    main()
