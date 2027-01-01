"""Explainer motion for teaching videos: text that types on, slams, grows or reveals word by word with the narrator, icon
pop-ins with labels, a draining counter, a map line that draws, and a grey "freeze" look on the picture.

A story file lists them under `callouts:` (times are cues like "@ran", "@ran.e+0.4" or seconds):
  - {fx: slam,  text: "= I WISH YOU WERE DEAD", from: "@wish", to: "@and", y: 560, size: 86, color: red}
  - {fx: type,  text: "the detail most people miss", from: 1.0, to: 7.5, y: 760}
  - {fx: words, text: "...", from: "@when", to: "@him#3.e"}         # each word lights as it is spoken
  - {fx: grow,  text: "RAN", from: "@ran", to: 64, y: 700, size: 220}
  - {fx: fade,  text: "HE TOOK THE SHAME", from: ..., to: ..., color: gold}
  - {fx: icons, items: [[robe, "ROBE = HONOR", "@robe"], [ring, "RING = FAMILY", "@ring"], [shoes, "SHOES = SON", "@shoes"]], to: ...}
  - {fx: counter, from: "@spends", to: "@friends#2", start: 1000, end: 0, y: 520, label: "COINS"}
  - {fx: map, from: "@leaves", to: "@everything", a: "HOME", b: "FAR COUNTRY"}
  - {fx: grey, from: "@wish", to: "@and"}                             # the picture loses its colour
  - {fx: timeline, from: "@for", to: "@written.e", a: "700 BC", b: "0", y: 420, until: "@exactly",
     marks: [["BABYLON", 0.2, "@babylon"], ["PERSIA", 0.4, "@persia"], ...]}   # a dated line draws left to right;
     a glowing dot travels to `b` by `until` (default: to - 0.4); each mark [label, position 0..1, cue] pops on the line
Also registers extra props (pig) and scenes (scroll_dark, calvary_dusk, tomb_dawn) on import.
Gift icons for Matthew 2:11: gold, frankincense, myrrh.
"""
import html, json

COL = {"red": "#ff5a4e", "gold": "#ffcf5a", "white": "#ffffff", "blue": "#7fd3ff", "green": "#8dff8a", "cream": "#fff4dc"}

CSS = """
.xc{position:absolute;left:0;top:0;opacity:0;visibility:hidden;white-space:nowrap;text-align:center;transform-origin:50% 50%;pointer-events:none;
  font:900 80px/1.05 'Montserrat',sans-serif;letter-spacing:.01em;color:#fff;-webkit-text-stroke:9px #1a1020;paint-order:stroke fill;
  text-shadow:0 8px 0 #1a1020,0 14px 26px rgba(0,0,0,.4)}
.xc.wrap{white-space:normal;width:900px}
.xc.words span{display:inline-block;margin:0 .12em;opacity:.28}
.xc.words{font:800 58px/1.22 'Montserrat',sans-serif;-webkit-text-stroke:7px #1a1020}
.xc .lbl{display:block;font:900 34px/1.1 'Montserrat',sans-serif;-webkit-text-stroke:6px #1a1020;margin-top:10px;letter-spacing:.04em}
.xic{position:absolute;left:0;top:0;opacity:0;visibility:hidden;text-align:center;width:300px}
.xic svg{position:static;width:190px;height:190px;filter:drop-shadow(0 10px 0 rgba(26,16,32,.85))}
.xic .lbl{display:block;font:900 34px/1.1 'Montserrat',sans-serif;color:#fff;-webkit-text-stroke:6px #1a1020;paint-order:stroke fill;margin-top:6px}
.xmap{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;visibility:hidden;pointer-events:none}
.xmap svg{position:absolute;inset:0}
"""

INK = "#1a1020"
ICONS = {
    "robe": f'<svg viewBox="-100 -100 200 200"><path d="M-40,-80 L40,-80 L70,-40 L55,-20 L45,-38 L60,85 L-60,85 L-45,-38 L-55,-20 L-70,-40 Z" fill="#f3e6c8" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-40,-80 L0,-40 L40,-80" fill="none" stroke="{INK}" stroke-width="8"/><path d="M-50,10 L50,10" stroke="#b8423a" stroke-width="16"/></svg>',
    "ring": f'<svg viewBox="-100 -100 200 200"><circle cx="0" cy="20" r="58" fill="none" stroke="#e8b830" stroke-width="22"/><circle cx="0" cy="20" r="58" fill="none" stroke="{INK}" stroke-width="5" opacity=".6"/>'
            f'<path d="M-24,-40 L0,-78 L24,-40 Z" fill="#c0392b" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></svg>',
    "shoes": f'<svg viewBox="-100 -100 200 200"><path d="M-85,40 Q-85,0 -50,0 L-20,0 Q0,30 30,30 L60,32 Q85,36 85,58 L85,66 L-85,66 Z" fill="#8a5a2b" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
             f'<path d="M-40,0 L-20,40 M-55,10 L-35,48" stroke="#5e3a1a" stroke-width="7"/></svg>',
    "coin": f'<svg viewBox="-100 -100 200 200"><circle r="70" fill="#f4c430" stroke="{INK}" stroke-width="10"/><circle r="46" fill="none" stroke="#c8962a" stroke-width="8"/></svg>',
    "scroll": f'<svg viewBox="-100 -100 200 200"><rect x="-70" y="-60" width="140" height="120" fill="#f6e7c4" stroke="{INK}" stroke-width="8"/>'
              f'<rect x="-86" y="-74" width="20" height="148" rx="10" fill="#a0632e" stroke="{INK}" stroke-width="7"/><rect x="66" y="-74" width="20" height="148" rx="10" fill="#a0632e" stroke="{INK}" stroke-width="7"/>'
              + "".join(f'<path d="M-50,{y} L50,{y}" stroke="#a08a6a" stroke-width="6"/>' for y in (-30, -6, 18, 42)) + '</svg>',
}

# the wise men's three gifts (Matthew 2:11)
ICONS.update({
    "gold": f'<svg viewBox="-100 -100 200 200"><path d="M-78,-10 L78,-10 L70,72 L-70,72 Z" fill="#a0632e" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-78,-10 Q0,-70 78,-10" fill="#c27a3a" stroke="{INK}" stroke-width="9"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#ffcf3a" stroke="{INK}" stroke-width="6"/>' for x, y in ((-44, -18), (-12, -28), (20, -22), (50, -12), (-28, -46), (8, -52), (36, -40)))
            + f'<rect x="-78" y="18" width="156" height="14" fill="#e8b830" stroke="{INK}" stroke-width="5"/><rect x="-14" y="10" width="28" height="30" rx="4" fill="#ffcf3a" stroke="{INK}" stroke-width="6"/></svg>',
    "frankincense": f'<svg viewBox="-100 -100 200 200"><path d="M-14,-40 Q-40,-70 -10,-92 Q20,-70 0,-56" fill="none" stroke="#e9e4d8" stroke-width="10" stroke-linecap="round" opacity=".95"/>'
                    f'<path d="M-50,-30 Q0,-58 50,-30 L44,40 Q0,66 -44,40 Z" fill="#c9ccd4" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
                    f'<ellipse cx="0" cy="-30" rx="50" ry="14" fill="#e6e8ee" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="-50" r="10" fill="#e6e8ee" stroke="{INK}" stroke-width="6"/>'
                    f'<path d="M-30,66 L30,66 L22,48 L-22,48 Z" fill="#a6aab4" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
                    + "".join(f'<circle cx="{x}" cy="6" r="6" fill="#8a8e98"/>' for x in (-24, 0, 24)) + '</svg>',
    "myrrh": f'<svg viewBox="-100 -100 200 200"><path d="M-30,-52 L30,-52 L26,-34 Q66,-20 62,26 Q58,74 0,76 Q-58,74 -62,26 Q-66,-20 -26,-34 Z" fill="#6e4a2e" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
             f'<path d="M-40,-58 Q0,-86 40,-58 L36,-44 Q0,-60 -36,-44 Z" fill="#efe2c4" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M-34,-46 L34,-46" stroke="#b8423a" stroke-width="7"/><path d="M-46,10 Q0,26 46,10" fill="none" stroke="#8e6a48" stroke-width="7"/>'
             f'<path d="M-16,30 l10,-10 l10,10 l-10,10 Z" fill="#c98a5a" stroke="{INK}" stroke-width="5"/></svg>',
})


def build(S, cue):
    """Returns (html, js_data) for every callout in the story."""
    out, data = [], []
    for k, c in enumerate(S.get("callouts", [])):
        fx, cid = c["fx"], f"xc{k}"
        t0, t1 = cue(c["from"]), cue(c.get("to", c["from"]))
        col = COL.get(c.get("color", "white"), c.get("color", "#fff"))
        x, y, size = c.get("x", 540), c.get("y", 620), c.get("size", 80)
        d = {"id": cid, "fx": fx, "t0": t0, "t1": t1}
        stp = f'<span class="stp">{html.escape(str(c["step"]))}</span>' if c.get("step") else ""   # reel: "1/6" progress tag
        ital = ";font-style:italic" if c.get("italic") else ""    # `italic: true`: a one-word stage direction (*stressed*)
        if stp:
            d["reel"] = 1
        if fx == "type" and (c.get("key") or c.get("sub") or c.get("cursor", S.get("type_cursor"))):
            # reel typewriter: a real caret (blinks on after the line is typed), one keyword in an accent colour, an
            # optional smaller sub line typed under it (research/fb_reel_visual_tips.md)
            lbl = f'<span class="lbl" style="color:{COL.get(c.get("label_color", "cream"))}">{html.escape(c["label"])}</span>' if c.get("label") else ""
            sub = f'<span class="xsub" id="{cid}s"></span>' if c.get("sub") else ""
            out.append(f'<div id="{cid}" class="xc{" wrap" if c.get("wrap") else ""}" style="left:{x}px;top:{y}px;font-size:{size}px;color:{col}{ital}">'
                       f'{stp}<span id="{cid}t"></span><span class="xcar" id="{cid}c"></span>{sub}{lbl}</div>')
            k = c["text"].lower().find(str(c.get("key", "")).lower()) if c.get("key") else -1
            d.update({"fx": "typek", "n": len(c["text"]), "text": c["text"], "cur": bool(c.get("cursor", S.get("type_cursor", True))),
                      "key": [k, k + len(c["key"])] if k >= 0 else None, "kc": COL.get(c.get("key_color", "gold"), c.get("key_color", "#ffcf5a")),
                      "sub": c.get("sub"), "cps": float(c.get("cps", .045))})
        elif fx in ("slam", "type", "grow", "fade", "stamp", "rise"):
            txt = html.escape(c["text"])
            lbl = f'<span class="lbl" style="color:{COL.get(c.get("label_color", "cream"))}">{html.escape(c["label"])}</span>' if c.get("label") else ""
            body = stp + (f'<span id="{cid}t">{txt}</span>' if fx == "type" else txt) + lbl
            out.append(f'<div id="{cid}" class="xc{" wrap" if c.get("wrap") else ""}" style="left:{x}px;top:{y}px;font-size:{size}px;color:{col}{ital}">{body}</div>')
            d.update({"n": len(c["text"]), "text": c["text"] if fx == "type" else None})
        elif fx == "strike":
            # reel strike-through: the wrong idea appears, a red line draws through it (0.25 s at `at`), then the
            # corrected text rises in under it at `then_at` (e.g. "SLAVE" struck -> "SEEN BY GOD")
            out.append(f'<div id="{cid}" class="xc" style="left:{x}px;top:{y}px;font-size:{size}px;color:{col}">{stp}'
                       f'<span class="xst">{html.escape(c["text"])}<span class="xsl" id="{cid}l"></span></span></div>')
            at = cue(c["at"]) if c.get("at") else round(t0 + .6, 3)
            d.update({"at": at, "then_at": cue(c["then_at"]) if c.get("then_at") else round(at + .45, 3)})
            if c.get("then"):
                tcol = COL.get(c.get("then_color", "gold"), c.get("then_color", "#ffcf5a"))
                out.append(f'<div id="{cid}b" class="xc" style="left:{c.get("then_x", x)}px;top:{c.get("then_y", y + round(size * 1.15))}px;'
                           f'font-size:{c.get("then_size", size)}px;color:{tcol}">{html.escape(c["then"])}</div>')
                d["b"] = 1
        elif fx == "step":
            # reel progress tag ("1/6") on its own: a small pill that pops on
            tag = str(c.get("text") or f'{c.get("n", 1)}/{c.get("of", 1)}')
            out.append(f'<div id="{cid}" class="xc xstep" style="left:{x}px;top:{y}px;font-size:{c.get("size", 40)}px;color:{col}">{html.escape(tag)}</div>')
        elif fx == "words":
            ws = c["text"].split()
            # each word lights when the narrator says it: match the transcript words inside the window
            spoken = [w for w in cue.W if t0 - .05 <= w["s"] <= t1 + .05]
            times = [round(spoken[min(i, len(spoken) - 1)]["s"], 3) if spoken else t0 + i * .3 for i in range(len(ws))]
            out.append(f'<div id="{cid}" class="xc wrap words" style="left:{x}px;top:{y}px;color:{col}">'
                       + " ".join(f'<span id="{cid}w{i}">{html.escape(w)}</span>' for i, w in enumerate(ws)) + "</div>")
            d["times"] = times
        elif fx == "icons":
            its = c["items"]
            xs = c.get("xs") or [540 + (i - (len(its) - 1) / 2) * 320 for i in range(len(its))]
            d["items"] = []
            for i, (ic, label, at) in enumerate(its):
                iid = f"{cid}i{i}"
                out.append(f'<div id="{iid}" class="xic" style="left:{xs[i]}px;top:{y}px">{ICONS[ic]}<span class="lbl">{html.escape(label)}</span></div>')
                d["items"].append({"id": iid, "t": cue(at)})
        elif fx == "counter":
            out.append(f'<div id="{cid}" class="xc" style="left:{x}px;top:{y}px;font-size:{size}px;color:{COL["gold"]}">'
                       f'<span style="display:inline-block;width:110px;height:110px;vertical-align:-18px">{ICONS["coin"].replace("<svg ", "<svg width=110 height=110 ")}</span> '
                       f'<span id="{cid}n">{c.get("start", 1000)}</span><span class="lbl">{html.escape(c.get("label", ""))}</span></div>')
            d.update({"a": c.get("start", 1000), "b": c.get("end", 0)})
        elif fx == "map":
            ax, ay, bx, by = c.get("ax", 230), c.get("ay", 560), c.get("bx", 850), c.get("by", 420)
            path = f"M{ax},{ay} C{ax + 160},{ay - 220} {bx - 200},{by + 200} {bx},{by}"
            out.append(f'<div id="{cid}" class="xmap"><svg viewBox="0 0 1080 1920">'
                       f'<path id="{cid}p" d="{path}" fill="none" stroke="#fff4dc" stroke-width="12" stroke-dasharray="1 0" stroke-linecap="round" '
                       f'style="filter:drop-shadow(0 4px 0 {INK})"/>'
                       f'<circle cx="{ax}" cy="{ay}" r="20" fill="#43c46b" stroke="{INK}" stroke-width="7"/>'
                       f'<circle id="{cid}b" cx="{bx}" cy="{by}" r="20" fill="#ff5a4e" stroke="{INK}" stroke-width="7" opacity="0"/>'
                       f'<text x="{ax}" y="{ay + 70}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="38" fill="#fff" stroke="{INK}" stroke-width="7" paint-order="stroke">{html.escape(c.get("a", ""))}</text>'
                       f'<text id="{cid}bt" x="{bx}" y="{by - 44}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="38" fill="#fff" stroke="{INK}" stroke-width="7" paint-order="stroke" opacity="0">{html.escape(c.get("b", ""))}</text>'
                       f'</svg></div>')
        elif fx == "timeline":
            x0, x1, ty = c.get("x0", 130), c.get("x1", 950), c.get("y", 420)
            lab = lambda x, yy, t, sz, i="", op=1, col="#fff": (
                f'<text{i} x="{x}" y="{yy}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{sz}" fill="{col}" '
                f'stroke="{INK}" stroke-width="8" paint-order="stroke" opacity="{op}">{html.escape(t)}</text>')
            marks = []
            d["marks"] = []
            for i, (label, at, when) in enumerate(c.get("marks", [])):
                mx = x0 + (x1 - x0) * float(at)
                up = i % 2 == 0
                marks.append(f'<g id="{cid}m{i}" opacity="0" style="transform-origin:{mx:.0f}px {ty}px">'
                             f'<path d="M{mx:.0f},{ty - 24} L{mx:.0f},{ty + 24}" stroke="#fff4dc" stroke-width="8" stroke-linecap="round" style="filter:drop-shadow(0 3px 0 {INK})"/>'
                             + lab(f"{mx:.0f}", ty - 46 if up else ty + 76, label, c.get("mark_size", 34), col=COL.get(c.get("mark_color", "cream"))) + '</g>')
                d["marks"].append({"id": f"{cid}m{i}", "t": cue(when)})
            out.append(f'<div id="{cid}" class="xmap"><svg viewBox="0 0 1080 1920">'
                       f'<path d="M{x0},{ty} L{x1},{ty}" stroke="{INK}" stroke-width="22" stroke-linecap="round" opacity=".55"/>'
                       f'<path d="M{x0},{ty} L{x1},{ty}" stroke="#fff4dc" stroke-width="8" stroke-linecap="round" opacity=".35"/>'
                       f'<path id="{cid}p" d="M{x0},{ty} L{x1},{ty}" stroke="#ffcf5a" stroke-width="12" stroke-dasharray="0 2000" stroke-linecap="round" style="filter:drop-shadow(0 4px 0 {INK})"/>'
                       + "".join(marks)
                       + f'<circle cx="{x0}" cy="{ty}" r="18" fill="#fff4dc" stroke="{INK}" stroke-width="7"/>'
                       f'<circle id="{cid}e" cx="{x1}" cy="{ty}" r="18" fill="#ffcf5a" stroke="{INK}" stroke-width="7" opacity=".45"/>'
                       f'<circle id="{cid}g" cx="{x0}" cy="{ty}" r="46" fill="#ffcf5a" opacity=".35"/>'
                       f'<circle id="{cid}d" cx="{x0}" cy="{ty}" r="22" fill="#ffcf5a" stroke="{INK}" stroke-width="7"/>'
                       + lab(x0, ty + 78, c.get("a", ""), c.get("size", 46))
                       + lab(x1, ty + 78, c.get("b", ""), c.get("size", 46), i=f' id="{cid}bt"', op=0, col="#ffcf5a")
                       + (lab(540, ty - 110, c["title"], c.get("title_size", 40), col=COL.get(c.get("title_color", "gold"))) if c.get("title") else "")
                       + '</svg></div>')
            d.update({"until": cue(c["until"]) if c.get("until") else round(t1 - .4, 3), "L": x1 - x0, "x0": x0})
        elif fx == "grey":
            pass
        data.append(d)
    return "".join(out), data


REEL_FX = ("typek", "strike", "step")
REEL_CSS = """
.xc .stp{display:block;font:900 .48em/1 'Montserrat',sans-serif;letter-spacing:.1em;color:#fff;-webkit-text-stroke:5px #1a1020;margin-bottom:.22em;text-shadow:0 4px 0 #1a1020}
.xc .xcar{display:inline-block;width:.09em;height:.9em;margin-left:.07em;vertical-align:-.08em;background:#fff;border-radius:.03em;box-shadow:0 0 0 .05em #1a1020,0 .1em 0 #1a1020}
.xc .xsub{display:block;font:800 .6em/1.25 'Montserrat',sans-serif;color:#f4efff;-webkit-text-stroke:5px #1a1020;margin-top:.3em;white-space:normal;min-height:1.25em}
.xc .xst{position:relative;display:inline-block}
.xc .xsl{position:absolute;left:-5%;top:50%;width:110%;height:.12em;margin-top:-.08em;background:#ef4b3c;border-radius:.06em;transform-origin:0 50%;
  transform:scaleX(0);box-shadow:0 .05em 0 #1a1020,0 0 0 .03em #1a1020}
.xstep{font:900 40px/1 'Montserrat',sans-serif;letter-spacing:.1em;-webkit-text-stroke:6px #1a1020;padding:.18em .5em;border:5px solid #1a1020;border-radius:999px;
  background:rgba(26,16,32,.45);text-shadow:none}
"""
REEL_JS = r"""
/* reel callouts (pure function of t): typed headline with caret + keyword + sub line, strike-through, step tag */
function renderX2(t) {
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const cl = (u) => Math.min(1, Math.max(0, u)), ease = (u) => 1 - Math.pow(1 - cl(u), 3);
  for (const c of XC) {
    if (c.fx !== 'typek' && c.fx !== 'strike' && c.fx !== 'step') continue;
    const e = document.getElementById(c.id); if (!e) continue;
    const l = t - c.t0, live = t >= c.t0 - .01 && t <= c.t1 + .3, out = cl((c.t1 + .3 - t) / .3);
    const b = c.b ? document.getElementById(c.id + 'b') : null;
    if (!live) { if (b) { b.style.opacity = 0; b.style.visibility = 'hidden'; } continue; }
    if (c.fx === 'typek') {
      const cps = c.cps || .045, n = Math.min(c.n, Math.floor(Math.max(0, l) / cps)), s = document.getElementById(c.id + 't');
      if (s && s.dataset.k !== String(n)) { s.dataset.k = String(n); const tx = c.text.slice(0, n), k = c.key;
        s.innerHTML = k && n > k[0] ? esc(tx.slice(0, k[0])) + `<span style="color:${c.kc}">${esc(tx.slice(k[0], Math.min(n, k[1])))}</span>` + esc(tx.slice(k[1])) : esc(tx); }
      const cr = document.getElementById(c.id + 'c');
      if (cr) cr.style.opacity = n < c.n ? 1 : (c.cur && Math.floor((l - c.n * cps) * 2.2) % 2 === 0 ? 1 : 0);
      const sb = c.sub ? document.getElementById(c.id + 's') : null;
      if (sb) { const m = Math.max(0, Math.min(c.sub.length, Math.floor((l - c.n * cps - .25) / .03)));
        if (sb.dataset.k !== String(m)) { sb.dataset.k = String(m); sb.textContent = c.sub.slice(0, m); } }
      const op = out * cl(l / .1); e.style.opacity = op; e.style.visibility = op > .01 ? 'visible' : 'hidden';
    } else if (c.fx === 'strike') {
      const op = out * cl(l / .2); e.style.opacity = op; e.style.visibility = op > .01 ? 'visible' : 'hidden';
      const ln = document.getElementById(c.id + 'l'); if (ln) ln.style.transform = `scaleX(${ease((t - c.at) / .25).toFixed(3)})`;
      if (b) { const lb = t - c.then_at, x = Math.max(0, lb) * 1.6783 / .09, p = 1 - (1 + x) * Math.exp(-x), o = lb < 0 ? 0 : out * cl(lb / .1);
        b.style.opacity = o; b.style.visibility = o > .01 ? 'visible' : 'hidden';
        b.style.transform = `translate(-50%, calc(-50% + ${(48 * (1 - p)).toFixed(1)}px)) scale(${(.94 + .06 * p).toFixed(3)})`; }
    } else {
      const k = l < .12 ? .5 + .7 * (l / .12) : l < .22 ? 1.2 - .2 * ((l - .12) / .1) : 1, op = out * cl(l / .06);
      e.style.opacity = op; e.style.visibility = op > .01 ? 'visible' : 'hidden'; e.style.transform = `translate(-50%,-50%) scale(${k.toFixed(3)})`;
    }
  }
}
"""

JS = r"""
/* explainer motion (pure function of t) */
function renderX(t) {
  const ease = u => 1 - Math.pow(1 - Math.min(1, Math.max(0, u)), 3);
  let grey = 0;
  for (const c of XC) {
    const e = document.getElementById(c.id), l = t - c.t0, live = t >= c.t0 - .01 && t <= c.t1 + .3;
    const out = Math.min(1, Math.max(0, (c.t1 + .3 - t) / .3));
    if (c.fx === 'grey') { if (t >= c.t0 && t <= c.t1 + .4) grey = Math.max(grey, Math.min(1, l / .25) * Math.min(1, (c.t1 + .4 - t) / .4)); continue; }
    if (c.fx === 'icons') { for (const it of c.items) { const ie = document.getElementById(it.id); if (!ie) continue; const li = t - it.t;
        const on = li >= 0 && t <= c.t1 + .3, k = li < .16 ? .4 + .8 * (li / .16) : li < .3 ? 1.2 - .2 * ((li - .16) / .14) : 1;
        ie.style.opacity = on ? out : 0; ie.style.visibility = on && out > .01 ? 'visible' : 'hidden'; ie.style.transform = `translate(-50%,-50%) scale(${on ? k : .4}) rotate(${on ? Math.sin(t * 2 + li) * 2 : 0}deg)`; } continue; }
    if (!e) continue;
    if (!live) { e.style.opacity = 0; e.style.visibility = 'hidden'; continue; }
    e.style.visibility = 'visible';
    let sc = 1, rot = 0, op = out, dx = 0, dy = 0;
    if (c.fx === 'slam') { sc = l < .14 ? 2.4 - 1.5 * (l / .14) : l < .26 ? .9 + .1 * ((l - .14) / .12) : 1; rot = -3;
      if (l > .12 && l < .4) { dx = Math.sin(l * 90) * 10 * (1 - (l - .12) / .28); dy = Math.cos(l * 70) * 6 * (1 - (l - .12) / .28); } op *= Math.min(1, l / .05); }
    else if (c.fx === 'stamp') { sc = l < .12 ? 1.8 - .9 * (l / .12) : l < .22 ? .9 + .1 * ((l - .12) / .1) : 1; rot = -6; op *= Math.min(1, l / .05); }
    else if (c.fx === 'grow') { sc = .6 + .6 * ease(l / Math.max(.4, c.t1 - c.t0)); op *= Math.min(1, l / .2) * .92; }
    else if (c.fx === 'fade') { op *= Math.min(1, l / .35); dy = 24 * (1 - ease(l / .35)); }
    else if (c.fx === 'rise') {   // cinetic-style text arrival: cuts on in 3 frames, front-loaded critically damped rise (no
      // overshoot, half-way in 0.09 s, long soft tail); leaves on motion (accelerating lift) instead of a bare fade
      const x = Math.max(0, l) * 1.6783 / .09, p = 1 - (1 + x) * Math.exp(-x), q = 1 - out;
      op *= Math.min(1, l / .1); dy = 64 * (1 - p) - 46 * q * q * q; sc = .94 + .06 * p; }
    else if (c.fx === 'type') { op *= Math.min(1, l / .1); const n = Math.min(c.n, Math.floor(l / .045));
      const s = document.getElementById(c.id + 't'); if (s) s.textContent = c.text.slice(0, n) + (n < c.n && Math.floor(t * 4) % 2 ? '|' : ''); }
    else if (c.fx === 'words') { op *= Math.min(1, l / .3); c.times.forEach((tw, i) => { const s = document.getElementById(c.id + 'w' + i); if (!s) return;
        const lw = t - tw; s.style.opacity = lw < 0 ? .28 : 1; s.style.color = lw >= 0 && lw < .45 ? '#ffcf5a' : '';
        s.style.transform = lw >= 0 && lw < .18 ? `translateY(${(-10 * (1 - lw / .18)).toFixed(1)}px)` : ''; }); }
    else if (c.fx === 'counter') { op *= Math.min(1, l / .2); const u = ease(l / Math.max(.3, c.t1 - c.t0 - .2));
      const s = document.getElementById(c.id + 'n'); if (s) s.textContent = Math.round(c.a + (c.b - c.a) * u).toLocaleString('en-US');
      if (u >= 1) { dx = Math.sin(t * 60) * 4 * Math.max(0, 1 - (l - (c.t1 - c.t0 - .2)) / .4); e.style.color = '#ff5a4e'; } }
    else if (c.fx === 'map') { op *= Math.min(1, l / .2); const p = document.getElementById(c.id + 'p'); const u = ease(l / Math.max(.5, (c.t1 - c.t0) * .7));
      if (p) { const L = p.getTotalLength(); p.setAttribute('stroke-dasharray', `${(L * u).toFixed(1)} ${L}`); }
      const b = document.getElementById(c.id + 'b'), bt = document.getElementById(c.id + 'bt'); if (b) b.setAttribute('opacity', u > .97 ? 1 : 0); if (bt) bt.setAttribute('opacity', u > .97 ? 1 : 0);
      e.style.opacity = op; e.style.visibility = op > .01 ? 'visible' : 'hidden'; continue; }
    else if (c.fx === 'timeline') { op *= Math.min(1, l / .25); const u = ease(l / Math.max(.5, c.until - c.t0));
      const p = document.getElementById(c.id + 'p'); if (p) p.setAttribute('stroke-dasharray', `${(c.L * u).toFixed(1)} 2000`);
      const x = (c.x0 + c.L * u).toFixed(1), pulse = 1 + .18 * Math.sin(t * 6);
      for (const k of ['d', 'g']) { const o = document.getElementById(c.id + k); if (o) { o.setAttribute('cx', x); if (k === 'g') o.setAttribute('r', (46 * pulse).toFixed(1)); } }
      const done = u > .985, ee = document.getElementById(c.id + 'e'), bt = document.getElementById(c.id + 'bt');
      if (ee) ee.setAttribute('opacity', done ? 1 : .45); if (bt) bt.setAttribute('opacity', done ? Math.min(1, (t - c.until) / .25 + 1) : 0);
      for (const m of c.marks) { const g = document.getElementById(m.id); if (!g) continue; const lm = t - m.t;
        const k = lm < 0 ? .4 : lm < .14 ? 1.6 - .6 * (lm / .14) : 1; g.setAttribute('opacity', lm < 0 ? 0 : 1); g.style.transform = `scale(${k.toFixed(3)})`; }
      e.style.opacity = op; e.style.visibility = op > .01 ? 'visible' : 'hidden'; continue; }
    e.style.opacity = op; e.style.visibility = op > .01 ? 'visible' : 'hidden';
    e.style.transform = `translate(calc(-50% + ${dx.toFixed(1)}px), calc(-50% + ${dy.toFixed(1)}px)) scale(${sc.toFixed(3)}) rotate(${rot}deg)`;
  }
  const st = document.querySelector('#root > svg');
  if (st) st.style.filter = grey > 0 ? `grayscale(${grey.toFixed(2)}) brightness(${(1 - .25 * grey).toFixed(2)})` : '';
}
"""


# ---- extra props and scenes for the teaching videos ----
def pig(p, o=None):
    ink = INK
    return (f'<g id="{p}"><ellipse cx="0" cy="6" rx="90" ry="14" fill="#000" opacity=".18"/><g id="{p}-up">'
            f'<ellipse cx="0" cy="-60" rx="88" ry="58" fill="#f2a8b0" stroke="{ink}" stroke-width="8"/>'
            + "".join(f'<rect x="{x}" y="-20" width="20" height="28" rx="6" fill="#e48e98" stroke="{ink}" stroke-width="6"/>' for x in (-60, -30, 20, 48))
            + f'<g id="{p}-head"><circle cx="78" cy="-78" r="44" fill="#f2a8b0" stroke="{ink}" stroke-width="8"/>'
            f'<ellipse cx="112" cy="-70" rx="20" ry="16" fill="#e48e98" stroke="{ink}" stroke-width="6"/><circle cx="106" cy="-70" r="4" fill="{ink}"/><circle cx="118" cy="-70" r="4" fill="{ink}"/>'
            f'<circle cx="82" cy="-92" r="6" fill="{ink}"/><path d="M50,-112 L40,-140 L70,-118 Z" fill="#e48e98" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
            f'<path d="M-88,-70 Q-110,-90 -96,-104" fill="none" stroke="{ink}" stroke-width="6"/></g></g>')


def scroll_dark(p):
    """A dark warm study: candle glow and an old scroll (for hooks and big teaching moments)."""
    far = (f'<defs><radialGradient id="{p}-g" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#5a3a22"/><stop offset="1" stop-color="#140c10"/></radialGradient></defs>'
           f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-g)"/>'
           f'<circle cx="540" cy="900" r="420" fill="#ffcf7a" opacity=".12"/><circle cx="540" cy="900" r="240" fill="#ffcf7a" opacity=".12"/>')
    near = (f'<g transform="translate(540,1180)"><rect x="-360" y="-200" width="720" height="420" fill="#f2deb4" stroke="{INK}" stroke-width="10"/>'
            + "".join(f'<path d="M-290,{y} L290,{y}" stroke="#b89a70" stroke-width="10" stroke-linecap="round"/>' for y in range(-140, 200, 52))
            + f'<rect x="-400" y="-230" width="50" height="480" rx="25" fill="#8a5a2b" stroke="{INK}" stroke-width="9"/>'
            f'<rect x="350" y="-230" width="50" height="480" rx="25" fill="#8a5a2b" stroke="{INK}" stroke-width="9"/></g>'
            '<rect x="-600" y="1600" width="2280" height="1000" fill="#2a1a14"/>')
    return [("far", .3, far), ("near", 1.0, near)]


def calvary_dusk(p):
    """Golgotha at dusk: three crosses on a hill against a deep red sky (quiet, never graphic)."""
    far = (f'<defs><linearGradient id="{p}-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1530"/><stop offset=".6" stop-color="#8a2e2a"/>'
           f'<stop offset="1" stop-color="#e0844a"/></linearGradient></defs><rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-g)"/>'
           f'<circle cx="540" cy="1050" r="230" fill="#ffb070" opacity=".35"/><circle cx="540" cy="1050" r="120" fill="#ffd9a0" opacity=".35"/>')
    cross = lambda x, y, k: (f'<g transform="translate({x},{y}) scale({k})"><rect x="-16" y="-420" width="32" height="440" fill="#2a160e"/>'
                             f'<rect x="-120" y="-330" width="240" height="30" fill="#2a160e"/></g>')
    near = ('<path d="M-600,1500 Q100,1460 300,1180 Q540,1020 780,1180 Q980,1460 1700,1500 L1700,2600 L-600,2600 Z" fill="#1e1012"/>'
            + cross(540, 1100, 1.0) + cross(300, 1240, .7) + cross(780, 1240, .7))
    return [("far", .35, far), ("near", 1.0, near)]


def tomb_dawn(p):
    """The garden tomb at sunrise: the stone rolled away, light pouring out of the empty doorway."""
    far = (f'<defs><linearGradient id="{p}-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb76a"/><stop offset="1" stop-color="#fff0c8"/></linearGradient>'
           f'<radialGradient id="{p}-l"><stop offset="0" stop-color="#fffbe6"/><stop offset="1" stop-color="#fffbe6" stop-opacity="0"/></radialGradient></defs>'
           f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-g)"/><circle cx="880" cy="760" r="260" fill="url(#{p}-l)"/>')
    near = (f'<path d="M-600,1460 Q200,1420 700,1470 Q1100,1500 1700,1450 L1700,2600 L-600,2600 Z" fill="#8fbf62"/>'
            f'<path d="M80,1470 Q60,820 540,780 Q1020,820 1000,1470 Z" fill="#b9a585" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M380,1470 L380,1150 Q540,1020 700,1150 L700,1470 Z" fill="#3a2a20" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M400,1470 L400,1160 Q540,1050 680,1160 L680,1470 Z" fill="url(#{p}-l)" opacity=".9"/>'
            f'<circle cx="900" cy="1330" r="170" fill="#9a8a70" stroke="{INK}" stroke-width="10"/><circle cx="900" cy="1330" r="110" fill="none" stroke="#86765e" stroke-width="8"/>'
            + "".join(f'<path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="#5e9a3a" stroke-width="6" stroke-linecap="round"/>'
                      for x, y in ((60, 1620), (300, 1700), (760, 1640), (1000, 1760))))
    return [("far", .35, far), ("near", 1.0, near)]


ICONS.setdefault("sun", f'<svg viewBox="-100 -100 200 200">' + "".join(f'<rect x="-8" y="-92" width="16" height="30" rx="8" fill="#f4c430" stroke="{INK}" stroke-width="6" transform="rotate({a})"/>' for a in range(0, 360, 45))
                 + f'<circle r="50" fill="#ffd84d" stroke="{INK}" stroke-width="9"/></svg>')


def babylon_night(p):
    """Babylon at night: flat-roofed houses and a ziggurat on a starry sky, one upstairs window glowing (Daniel's)."""
    import scenes as S
    far = (S._defs(p) + S._sky(p, "#0f1438", "#2c2f66") + S._stars(80, -200, 900)
           + '<circle cx="860" cy="260" r="70" fill="#fff3c4" opacity=".9"/>'
           + '<path d="M-100,1250 L-100,1150 L60,1150 L60,1060 L200,1060 L200,970 L320,970 L320,1060 L460,1060 L460,1150 L620,1150 L620,1250 Z" fill="#232650"/>')
    blk = lambda x, y, w, h, c: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#0e0f26" stroke-width="6"/>'
    mid = (blk(-200, 1080, 300, 420, "#3a3868") + blk(640, 1120, 260, 380, "#3a3868") + blk(880, 1040, 320, 460, "#34325e")
           + "".join(f'<rect x="{x}" y="{y}" width="34" height="44" fill="#1a1a38"/>' for x, y in ((-120, 1180), (0, 1280), (700, 1220), (960, 1150), (1060, 1260))))
    near = ('<path d="M-600,1450 L1700,1450 L1700,2600 L-600,2600 Z" fill="#26244a"/>'
            + blk(150, 820, 560, 680, "#4a4478")
            + '<rect x="330" y="930" width="200" height="230" rx="100" fill="#ffcf6a" stroke="#0e0f26" stroke-width="9"/>'
            + '<path d="M330,1050 L290,1160 L330,1160 Z M530,1050 L570,1160 L530,1160 Z" fill="#6a5a8a" stroke="#0e0f26" stroke-width="5"/>'
            + f'<circle cx="430" cy="1050" r="300" fill="url(#{p}-bok)"/>'
            + '<path d="M330,1160 L180,1500 L680,1500 L530,1160 Z" fill="#ffcf6a" opacity=".12"/>')
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def upper_room(p, night=False):
    """Daniel's upper chamber: clay walls, a big arched window thrown open toward a distant Jerusalem on the horizon (night: dark sky, moon)."""
    import scenes as S
    far = (S._defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#c98a5a"/>'
           + "".join(f'<path d="M-600,{y} Q540,{y - 20} 1700,{y}" fill="none" stroke="#b8784a" stroke-width="10" opacity=".6"/>' for y in range(200, 1400, 180))
           + f'<clipPath id="{p}-w"><rect x="560" y="300" width="440" height="700" rx="220"/></clipPath>'
           + f'<g clip-path="url(#{p}-w)"><rect x="560" y="300" width="440" height="700" fill="{"#141a3e" if night else "#9fd2f2"}"/><rect x="560" y="700" width="440" height="300" fill="{"#2c2f66" if night else "#ffe2a8"}"/>'
           + (S._stars(10, 340, 640, 5).replace('cx="', 'cx="9').replace('cx="9-', 'cx="8') if night else "") + f'<circle cx="{860 if night else 780}" cy="{450 if night else 690}" r="{44 if night else 70}" fill="#fff6cc"/>'
           + '<path d="M560,880 Q680,840 780,870 Q900,830 1000,870 L1000,1000 L560,1000 Z" fill="{"#3a3550" if night else "#d9b276"}"/>'
           + '<path d="M690,870 l0,-34 l20,0 l0,-20 l20,0 l0,20 l30,0 l0,-46 l24,0 l0,46 l30,0 l0,-24 l22,0 l0,58 Z" fill="{"#5a4a6a" if night else "#a8845a"}" opacity=".85"/></g>'
           + '<rect x="560" y="300" width="440" height="700" rx="220" fill="none" stroke="#4a2c1a" stroke-width="14"/>'
           + '<path d="M560,520 L440,470 L440,1050 L560,1000 Z M1000,520 L1120,470 L1120,1050 L1000,1000 Z" fill="#8a5a2b" stroke="#4a2c1a" stroke-width="9" stroke-linejoin="round"/>'
           + '<rect x="530" y="990" width="500" height="44" rx="10" fill="#a0632e" stroke="#4a2c1a" stroke-width="8"/>'
           + '<path d="M600,1034 L560,1440 L1000,1440 L960,1034 Z" fill="#fff3c4" opacity=".14"/>'
           + '<g transform="translate(200,900)"><rect x="-90" y="-10" width="180" height="20" rx="6" fill="#8a5a2b" stroke="#4a2c1a" stroke-width="6"/>'
           + '<path d="M-34,-10 Q0,22 34,-10 Z" fill="#c0703a" stroke="#4a2c1a" stroke-width="5"/><path d="M22,-14 Q30,-46 18,-56 Q10,-36 16,-14 Z" fill="#ffcf5a"/></g>'
           + f'<circle cx="215" cy="850" r="220" fill="url(#{p}-bok)"/><circle cx="780" cy="690" r="320" fill="url(#{p}-sun)" opacity="{.15 if night else .55}"/>')
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#a8744a"/>'
            '<ellipse cx="560" cy="1700" rx="500" ry="100" fill="#7a3b5a" stroke="#4a2c1a" stroke-width="7" opacity=".85"/>')
    return [("far", .4, far), ("near", 1.0, near)]


def _den_inside(p, sealed):
    """Inside the lions' den: a rock pit, a round opening high above (bright, or covered by the sealed stone)."""
    import scenes as S
    rock = "".join(f'<path d="M{x},{y} q{w / 2},-{w / 3:.0f} {w},0" fill="none" stroke="#2a2030" stroke-width="7" opacity=".55"/>'
                   for x, y, w in ((-300, 500, 260), (40, 760, 200), (820, 640, 240), (1050, 980, 220), (-200, 1120, 300), (300, 1260, 200), (760, 1300, 260)))
    hole = ('<ellipse cx="540" cy="190" rx="250" ry="90" fill="#3a3040" stroke="#1a1020" stroke-width="12"/>'
            '<circle cx="540" cy="170" r="200" fill="#5a5060" stroke="#1a1020" stroke-width="12"/><circle cx="540" cy="170" r="140" fill="none" stroke="#4a4050" stroke-width="10"/>'
            if sealed else
            f'<ellipse cx="540" cy="190" rx="250" ry="90" fill="#cfe6ff" stroke="#1a1020" stroke-width="12"/><ellipse cx="540" cy="190" rx="250" ry="90" fill="url(#{p}-sun)"/>'
            '<path d="M310,200 L140,1450 L940,1450 L770,200 Z" fill="#fff6cc" opacity=".16"/><path d="M400,200 L320,1450 L760,1450 L680,200 Z" fill="#fff6cc" opacity=".14"/>')
    far = (S._defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#4a3a4a"/>'
           + '<path d="M-600,-600 L-600,2600 L120,2600 Q60,1400 180,600 Q220,300 330,180 L-600,-600 Z" fill="#3a2c3a"/>'
           + '<path d="M1700,-600 L1700,2600 L960,2600 Q1020,1400 900,600 Q860,300 750,180 L1700,-600 Z" fill="#3a2c3a"/>' + rock + hole)
    near = ('<path d="M-600,1440 Q200,1410 700,1450 Q1100,1480 1700,1430 L1700,2600 L-600,2600 Z" fill="#5a4a50"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .45:.0f}" fill="#6a5a60" stroke="#2a2030" stroke-width="5"/>' for x, y, r in ((60, 1560, 40), (980, 1600, 50), (420, 1820, 30))))
    return [("far", .4, far), ("near", 1.0, near)]


def _den_mouth(p, sealed):
    """Outside: the mouth of the den, a dark pit opening in the rocky ground, the big round stone beside it (or rolled over it)."""
    import scenes as S
    far = (S._defs(p) + S._sky(p, "#5a6aa8", "#f3b07a") + S._hills("#6a5a7a", 1150, 70)
           + '<path d="M760,1150 L760,980 L860,980 L860,900 L960,900 L960,980 L1060,980 L1060,1150 Z" fill="#5a4a6a"/>')
    stone = ('<circle cx="540" cy="1290" r="190" fill="#8a7a6a" stroke="#2a1a14" stroke-width="10"/><circle cx="540" cy="1290" r="120" fill="none" stroke="#7a6a5a" stroke-width="8"/>'
             '<circle cx="540" cy="1290" r="34" fill="#c0392b" stroke="#2a1a14" stroke-width="6"/><path d="M520,1290 L560,1290 M540,1270 L540,1310" stroke="#f4c430" stroke-width="5"/>'
             if sealed else
             '<path d="M320,1480 Q300,1180 540,1150 Q780,1180 760,1480 Z" fill="#1a1018" stroke="#2a1a14" stroke-width="10"/>'
             '<circle cx="930" cy="1330" r="160" fill="#8a7a6a" stroke="#2a1a14" stroke-width="10"/><circle cx="930" cy="1330" r="100" fill="none" stroke="#7a6a5a" stroke-width="8"/>')
    near = ('<path d="M-600,1450 Q200,1410 700,1460 Q1100,1490 1700,1440 L1700,2600 L-600,2600 Z" fill="#a8906a"/>'
            '<path d="M240,1500 Q260,1100 540,1080 Q820,1100 840,1500 Z" fill="#7a6a5a" stroke="#2a1a14" stroke-width="10"/>' + stone)
    return [("far", .35, far), ("near", 1.0, near)]


def moab_road(p, night=False):
    """The road out of Moab (Ruth 1): golden dunes like `desert`, but the far ridges are flat-topped tablelands
    (Moab is a plateau), so nothing reads as a pyramid. night=True: deep blue with stars."""
    import scenes as S
    sky = ("#1e2550", "#5a4a8a") if night else ("#f6b26b", "#ffe7b0")
    rock, ink = ("#a8786a", S.INK) if not night else ("#4a3f5e", S.INK)
    far = (S._defs(p) + S._sky(p, *sky) + (S._stars(60) if night else f'<circle cx="300" cy="700" r="260" fill="url(#{p}-sun)"/><circle cx="300" cy="700" r="80" fill="#fff3d6"/>')
           + S._hills("#c98a5a" if not night else "#5a4a6a", 1200, 140)
           + "".join(f'<path d="M{x - w},1200 L{x - w + 60},{1200 - h} L{x + w - 60},{1200 - h} L{x + w},1200 Z" fill="{rock}" stroke="{ink}" stroke-width="6"/>'
                     for x, w, h in ((760, 260, 150), (1120, 220, 110), (-60, 200, 90))))
    mid = S._hills("#e8b06a" if not night else "#6a5a7a", 1350, 70, 1)
    near = ('<path d="M-600,1450 Q200,1400 700,1470 Q1100,1520 1700,1450 L1700,2600 L-600,2600 Z" fill="' + ("#f2c98a" if not night else "#7a6a8a") + '"/>'
            + "".join(f'<path d="M{x},{y} q30,-16 60,0" fill="none" stroke="{"#e0a868" if not night else "#8a7a9a"}" stroke-width="6" stroke-linecap="round"/>' for x, y in ((80, 1650), (500, 1760), (880, 1640), (300, 1900))))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def register():
    import props, scenes
    # per-project scene/prop files (scenes_<project>.py with their own register()) load automatically, so
    # parallel sessions never edit this file and never conflict on merge
    import importlib, pathlib as _pl
    for f in sorted(_pl.Path(__file__).resolve().parent.glob("scenes_*.py")):
        m = importlib.import_module(f.stem)
        if hasattr(m, "register"):
            m.register()
    scenes.SCENES.setdefault("babylon_night", babylon_night)
    scenes.SCENES.setdefault("upper_room", upper_room)
    scenes.SCENES.setdefault("upper_room_night", lambda p: upper_room(p, True))
    scenes.SCENES.setdefault("den_inside", lambda p: _den_inside(p, False))
    scenes.SCENES.setdefault("den_sealed", lambda p: _den_inside(p, True))
    scenes.SCENES.setdefault("den_mouth", lambda p: _den_mouth(p, False))
    scenes.SCENES.setdefault("den_mouth_sealed", lambda p: _den_mouth(p, True))
    props.PROPS.setdefault("pig", lambda p, o=None: pig(p, o))
    scenes.SCENES.setdefault("scroll_dark", scroll_dark)
    scenes.SCENES.setdefault("calvary_dusk", calvary_dusk)
    scenes.SCENES.setdefault("tomb_dawn", tomb_dawn)
    scenes.SCENES.setdefault("moab_road", moab_road)
    scenes.SCENES.setdefault("moab_night", lambda p: moab_road(p, True))
