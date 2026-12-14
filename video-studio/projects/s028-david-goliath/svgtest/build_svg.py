#!/usr/bin/env python3
"""SVG puppet test: original David + Goliath drawn as rigged vector characters, animated per frame.

Every joint is its own <g>; a tiny engine (render(t)) writes each joint's transform from keyframe
tracks, walk cycles and lip-sync data, driven by one paused GSAP tween, so any frame is a pure
function of time. Writes index.html, compositions/verse.html, compositions/battle.html, assets/mix.wav.
"""
import json, math, pathlib, subprocess

H = pathlib.Path(__file__).resolve().parent
P = H.parent
T = json.load(open(H / "timing.json"))
DA = round(T["A1"] - T["A0"] + 0.25, 2)          # verse scene length
DB = round(T["B1"] - T["B0"] + 1.2, 2)           # battle scene length (+ tail)
END = round(DA + DB, 2)

INK = "#3b2614"
O = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
SKIN, HAIR, TUNIC, LEATH = "#eab38a", "#a8512a", "#f4e4c1", "#8a5a2b"
GSKIN, BEARD, BRONZE, BRONZE2, RED = "#c98a5e", "#2e2018", "#c9963d", "#e9c06a", "#a8322a"


def wb(w, s=5):
    return f'stroke="{INK}" stroke-width="{s}" stroke-linejoin="round" stroke-linecap="round"'


# ------------------------------------------------------------------ David (feet at 0,0; ~-560 tall)
def david(p):
    def leg(n, x, toe):
        return (f'<g transform="translate({x},-205)"><g id="{p}-hip{n}">'
                f'<rect x="-15" y="-6" width="30" height="108" rx="15" fill="{SKIN}" {O}/>'
                f'<g transform="translate(0,100)"><g id="{p}-knee{n}">'
                f'<rect x="-13" y="-6" width="26" height="98" rx="13" fill="{SKIN}" {O}/>'
                f'<path d="M-13,44 L13,52 M-13,66 L13,74" stroke="{LEATH}" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M-16,84 Q-18,100 -2,100 L{24 * toe},100 Q{34 * toe},92 {22 * toe},84 Z" fill="{LEATH}" {O}/>'
                f'</g></g></g></g>')

    def arm(n, x, extra=""):
        return (f'<g transform="translate({x},-388)"><g id="{p}-sh{n}">'
                f'<rect x="-12" y="-4" width="24" height="92" rx="12" fill="{SKIN}" {O}/>'
                f'<path d="M-19,-8 Q0,-18 19,-8 L17,40 Q0,46 -17,40 Z" fill="{TUNIC}" {O}/>'
                f'<g transform="translate(0,84)"><g id="{p}-el{n}">'
                f'<rect x="-11" y="-4" width="22" height="80" rx="11" fill="{SKIN}" {O}/>'
                f'<circle cx="0" cy="80" r="15" fill="{SKIN}" {O}/>{extra}'
                f'</g></g></g></g>')

    sling = (f'<g transform="translate(0,84)"><g id="{p}-sling">'
             f'<path d="M-3,0 Q-14,60 -8,118 M3,0 Q14,60 8,118" fill="none" stroke="{LEATH}" stroke-width="6" stroke-linecap="round"/>'
             f'<ellipse cx="0" cy="126" rx="19" ry="12" fill="{LEATH}" {O}/>'
             f'<circle id="{p}-sstone" cx="0" cy="118" r="10" fill="#9a9ca0" {wb(4)}/></g></g>')
    # curly hair: back cluster, face, fringe
    back = "".join(f'<circle cx="{54 * math.cos(a):.1f}" cy="{-70 + 54 * math.sin(a):.1f}" r="27" fill="{HAIR}" {O}/>'
                   for a in [math.radians(d) for d in range(150, 400, 22)])
    fringe = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{HAIR}" {O}/>'
                     for x, y, r in [(-38, -104, 17), (-14, -114, 18), (12, -115, 18), (36, -106, 17), (50, -88, 14), (-50, -88, 14)])
    head = (f'<g transform="translate(0,-400)"><g id="{p}-head">'
            f'<rect x="-12" y="-24" width="24" height="30" fill="{SKIN}" {O}/>{back}'
            f'<circle cx="-49" cy="-58" r="11" fill="{SKIN}" {O}/><circle cx="49" cy="-58" r="11" fill="{SKIN}" {O}/>'
            f'<ellipse cx="0" cy="-62" rx="48" ry="56" fill="{SKIN}" {O}/>{fringe}'
            f'<circle cx="-30" cy="-40" r="10" fill="#e8806a" opacity=".35"/><circle cx="30" cy="-40" r="10" fill="#e8806a" opacity=".35"/>'
            f'<g id="{p}-eyesO"><ellipse cx="-18" cy="-66" rx="10" ry="12" fill="#fff" {wb(3)}/><ellipse cx="18" cy="-66" rx="10" ry="12" fill="#fff" {wb(3)}/>'
            f'<g id="{p}-pup"><circle cx="-18" cy="-64" r="6" fill="#2a1a10"/><circle cx="18" cy="-64" r="6" fill="#2a1a10"/>'
            f'<circle cx="-16" cy="-67" r="2" fill="#fff"/><circle cx="20" cy="-67" r="2" fill="#fff"/></g></g>'
            f'<g id="{p}-eyesC" display="none"><path d="M-27,-64 Q-18,-58 -9,-64 M9,-64 Q18,-58 27,-64" fill="none" {wb(4)}/></g>'
            f'<g id="{p}-brows"><path d="M-28,-86 Q-18,-92 -8,-87 M8,-87 Q18,-92 28,-86" fill="none" {wb(5)}/></g>'
            f'<path d="M-2,-52 Q4,-44 -3,-40" fill="none" {wb(3)}/>'
            f'<path id="{p}-m0" d="M-14,-28 Q0,-18 14,-28" fill="none" {wb(4)}/>'
            f'<path id="{p}-m1" display="none" d="M-11,-30 Q0,-34 11,-30 Q8,-20 0,-19 Q-8,-20 -11,-30 Z" fill="#6b2a20" {wb(3)}/>'
            f'<path id="{p}-m2" display="none" d="M-13,-32 Q0,-36 13,-32 Q11,-12 0,-11 Q-11,-12 -13,-32 Z" fill="#6b2a20" {wb(3)}/>'
            f'</g></g>')
    torso = (f'<path d="M-60,-398 Q0,-410 60,-398 L66,-300 L74,-128 Q0,-118 -74,-128 L-66,-300 Z" fill="{TUNIC}" {O}/>'
             f'<path d="M-16,-400 L0,-370 L16,-400" fill="none" {wb(4)}/>'
             f'<path d="M-56,-396 L-44,-404 L66,-240 L54,-228 Z" fill="{LEATH}" {wb(4)}/>'
             f'<rect x="-68" y="-312" width="136" height="18" rx="6" fill="{LEATH}" {O}/>'
             f'<rect x="40" y="-262" width="48" height="44" rx="10" fill="#7a4a22" {O}/><path d="M40,-250 L88,-250" {wb(4)}/>')
    return (f'<g id="{p}-body">{leg("B", 24, 1)}{leg("A", -24, 1)}{arm("B", 58)}{torso}{head}{arm("A", -58, sling)}</g>')


# ------------------------------------------------------------------ Goliath (feet at 0,0; ~-760 tall)
def goliath(p):
    def leg(n, x):
        return (f'<g transform="translate({x},-300)"><g id="{p}-hip{n}">'
                f'<rect x="-24" y="-8" width="48" height="158" rx="22" fill="{GSKIN}" {O}/>'
                f'<g transform="translate(0,150)"><g id="{p}-knee{n}">'
                f'<rect x="-22" y="-8" width="44" height="148" rx="20" fill="{GSKIN}" {O}/>'
                f'<path d="M-26,0 Q0,-12 26,0 L24,118 Q0,128 -24,118 Z" fill="{BRONZE}" {O}/>'
                f'<path d="M-30,132 Q-34,156 -8,156 L-46,156 Q-58,146 -40,134 Z" fill="{LEATH}" {O}/>'
                f'<path d="M-26,128 L26,128 L28,156 L-50,156 Q-60,142 -26,128 Z" fill="{LEATH}" {O}/>'
                f'</g></g></g></g>')

    def arm(n, x, extra=""):
        return (f'<g transform="translate({x},-520)"><g id="{p}-sh{n}">'
                f'<rect x="-22" y="-6" width="44" height="130" rx="22" fill="{GSKIN}" {O}/>'
                f'<ellipse cx="0" cy="4" rx="34" ry="26" fill="{BRONZE}" {O}/>'
                f'<g transform="translate(0,124)"><g id="{p}-el{n}">'
                f'<rect x="-19" y="-6" width="38" height="118" rx="19" fill="{GSKIN}" {O}/>'
                f'<rect x="-23" y="30" width="46" height="56" rx="10" fill="{BRONZE}" {O}/>'
                f'<circle cx="0" cy="118" r="26" fill="{GSKIN}" {O}/>{extra}'
                f'</g></g></g></g>')

    spear = (f'<g id="{p}-spear"><rect x="-7" y="-260" width="14" height="560" rx="6" fill="#7a5230" {O}/>'
             f'<path d="M0,-350 L20,-262 L-20,-262 Z" fill="{BRONZE2}" {O}/></g>')
    shield = (f'<g><circle cx="-10" cy="110" r="96" fill="{BRONZE}" {O}/><circle cx="-10" cy="110" r="70" fill="none" stroke="{BRONZE2}" stroke-width="10"/>'
              f'<circle cx="-10" cy="110" r="22" fill="{BRONZE2}" {O}/></g>')
    scales = "".join(f'<path d="M{x - 18},{y} Q{x},{y + 22} {x + 18},{y}" fill="none" stroke="#8f6522" stroke-width="4"/>'
                     for y in range(-500, -300, 26) for x in range(-90 + ((y // 26) % 2) * 18, 100, 36))
    torso = (f'<path d="M-118,-560 Q-40,-640 40,-640 Q118,-640 140,-540 L120,-200 L-110,-200 Z" fill="{RED}" {O}/>'   # cape
             f'<path d="M-96,-540 Q0,-560 96,-540 L86,-300 Q0,-288 -86,-300 Z" fill="{BRONZE}" {O}/>{scales}'
             f'<path d="M-96,-540 Q0,-560 96,-540 L86,-300 Q0,-288 -86,-300 Z" fill="none" {O}/>'
             f'<rect x="-92" y="-318" width="184" height="26" rx="8" fill="#6e4a1e" {O}/>'
             + "".join(f'<rect x="{x}" y="-294" width="34" height="78" rx="6" fill="#8c2a22" {O}/>' for x in range(-88, 90, 36)))
    head = (f'<g transform="translate(0,-560)"><g id="{p}-head">'
            f'<rect x="-26" y="-34" width="52" height="40" fill="{GSKIN}" {O}/>'
            f'<ellipse cx="0" cy="-96" rx="62" ry="70" fill="{GSKIN}" {O}/>'
            f'<path d="M-62,-80 Q-70,10 0,22 Q70,10 62,-80 Q40,-40 0,-44 Q-40,-40 -62,-80 Z" fill="{BEARD}" {O}/>'
            f'<g id="{p}-eyesO"><ellipse cx="-22" cy="-104" rx="9" ry="8" fill="#fff" {wb(3)}/><ellipse cx="22" cy="-104" rx="9" ry="8" fill="#fff" {wb(3)}/>'
            f'<circle cx="-20" cy="-103" r="5" fill="#1a120c"/><circle cx="20" cy="-103" r="5" fill="#1a120c"/></g>'
            f'<g id="{p}-eyesX" display="none"><path d="M-30,-112 L-14,-96 M-14,-112 L-30,-96 M14,-112 L30,-96 M30,-112 L14,-96" {wb(5)}/></g>'
            f'<path id="{p}-brows" d="M-40,-126 L-8,-114 M8,-114 L40,-126" {wb(9)}/>'
            f'<path d="M-6,-92 Q6,-78 -4,-70" fill="none" {wb(4)}/>'
            f'<path id="{p}-m0" d="M-20,-50 Q0,-58 20,-50" fill="none" stroke="#f0d6c0" stroke-width="5" stroke-linecap="round"/>'
            f'<path id="{p}-m2" display="none" d="M-24,-60 Q0,-66 24,-60 Q20,-26 0,-24 Q-20,-26 -24,-60 Z" fill="#5e1c14" {wb(4)}/>'
            f'<path d="M-70,-110 Q-72,-190 0,-196 Q72,-190 70,-110 L56,-112 Q50,-164 0,-168 Q-50,-164 -56,-112 Z" fill="{BRONZE}" {O}/>'
            f'<path d="M-64,-112 L-70,-60 L-52,-62 L-50,-110 Z M64,-112 L70,-60 L52,-62 L50,-110 Z" fill="{BRONZE}" {O}/>'
            f'<path d="M-46,-188 Q0,-280 60,-196 Q40,-230 0,-232 Q-30,-228 -46,-188 Z" fill="{RED}" {O}/>'
            f'<g id="{p}-stars" display="none">'
            + "".join(f'<path id="{p}-star{i}" d="M0,-16 L5,-5 16,0 5,5 0,16 -5,5 -16,0 -5,-5 Z" fill="#ffe27a" {wb(3)}/>' for i in range(3))
            + '</g></g></g>')
    return (f'<g id="{p}-body">{leg("B", 44)}{leg("A", -44)}{arm("B", 104, shield)}{torso}{head}{arm("A", -104, spear)}</g>')


# ------------------------------------------------------------------ shared engine
ENGINE = r"""
const ease=(u,e)=>e==='lin'?u:e==='in'?u*u*u:e==='out'?1-Math.pow(1-u,3):(u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2);
const K=(keys,t)=>{ if(t<=keys[0][0])return keys[0][1];
  for(let i=1;i<keys.length;i++){ if(t<=keys[i][0]){const[t0,v0]=keys[i-1],[t1,v1,e]=keys[i];
    return v0+(v1-v0)*ease((t-t0)/(t1-t0),e||'io');}} return keys[keys.length-1][1]; };
const $=(id)=>document.getElementById(id);
const rot=(id,a)=>$(id).setAttribute('transform',`rotate(${a.toFixed(2)})`);
const tr=(id,x,y,s=1,a=0)=>$(id).setAttribute('transform',`translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${a.toFixed(2)}) scale(${s})`);
const show=(id,on)=>$(id).setAttribute('display',on?'inline':'none');
const blinkAt=(t,times)=>times.some(b=>t>=b&&t<b+.14);
"""


def comp(cid, dur, svg, render_js, overlay_html="", css=""):
    return f"""<template>
  <style>#root{{position:absolute;inset:0;overflow:hidden;background:#f6d79a}} svg{{position:absolute;inset:0}}{css}</style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
    <svg id="{cid}-svg" viewBox="0 0 1080 1920" width="1080" height="1920">{svg}</svg>
    {overlay_html}
  </div>
  <script>
    {ENGINE}
    function render(t){{ {render_js} }}
    const S={{t:0}};
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo(S,{{t:0}},{{t:{dur},duration:{dur},ease:"none",onUpdate:()=>render(S.t)}},0);
    render(0);
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


def sky(p, rays=False):
    r = ""
    if rays:
        r = (f'<g id="{p}-rays" opacity="0">' + "".join(
            f'<path d="M0,0 L{1600 * math.cos(math.radians(a)):.0f},{1600 * math.sin(math.radians(a)):.0f} '
            f'L{1600 * math.cos(math.radians(a + 7)):.0f},{1600 * math.sin(math.radians(a + 7)):.0f} Z" fill="#fff4cf" opacity=".55"/>'
            for a in range(0, 360, 20)) + '</g>')
    return (f'<defs><linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c983"/>'
            f'<stop offset=".55" stop-color="#fbe7bd"/><stop offset="1" stop-color="#f7dca2"/></linearGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#{p}-sky)"/>'
            f'<g transform="translate(540,640)">{r}</g>'
            f'<circle cx="790" cy="430" r="90" fill="#fff3c8" opacity=".9"/>'
            + "".join(f'<g opacity=".9"><ellipse cx="{x}" cy="{y}" rx="{w}" ry="30" fill="#fffaf0"/>'
                      f'<ellipse cx="{x + w * .35}" cy="{y - 18}" rx="{w * .5}" ry="32" fill="#fffaf0"/></g>'
                      for x, y, w in [(220, 300, 110), (860, 230, 90)]))


def hills(p):
    return (f'<g id="{p}-far"><path d="M-200,1080 Q120,880 380,990 Q620,860 900,960 Q1120,900 1300,1000 L1300,1300 L-200,1300 Z" fill="#dcb47c"/>'
            + "".join(f'<path d="M{x},{1010 - (x % 5) * 4} l16,-28 l16,28 Z" fill="#f2e2c0" {wb(3)}/>' for x in range(640, 900, 44))
            + f'</g><g id="{p}-mid"><path d="M-200,1240 Q200,1080 520,1180 Q820,1080 1300,1200 L1300,1500 L-200,1500 Z" fill="#cf9f5e"/>'
            f'<path d="M-100,1330 Q300,1290 520,1350 Q760,1410 1200,1330" fill="none" stroke="#8cc5d6" stroke-width="34" stroke-linecap="round"/></g>'
            f'<g id="{p}-near"><path d="M-200,1380 Q300,1330 600,1370 Q900,1400 1300,1360 L1300,2100 L-200,2100 Z" fill="#e5c287"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="#b9a185" {wb(4)}/>'
                      for x, y, r in [(110, 1700, 34), (960, 1640, 26), (760, 1840, 40), (300, 1880, 22)])
            + "".join(f'<path d="M{x},{y} l-10,-30 M{x},{y} l0,-36 M{x},{y} l10,-30" stroke="#9a8a3a" stroke-width="5" stroke-linecap="round"/>'
                      for x, y in [(60, 1560), (420, 1620), (880, 1560), (1010, 1800), (560, 1760)]) + '</g>')


# ------------------------------------------------------------------ scene A: the verse
wa = T["wordsA"]
def wt(words, w, after=0.0):
    for x in words:
        if x["s"] >= after and x["w"].lower().strip(".,?!:;\"'") == w:
            return x["s"]
    raise SystemExit(f"{w} not found")

t_thou, t_sword = wt(wa, "thou"), wt(wa, "sword")
t_but, t_name, t_lord, t_hosts = wt(wa, "but"), wt(wa, "name"), wt(wa, "lord"), wt(wa, "hosts")
mouth = T["mouth"]
svgA = (sky("va", rays=True) + hills("va")
        + '<ellipse cx="560" cy="1930" rx="560" ry="210" fill="#a98b6a" stroke="#3b2614" stroke-width="6"/>'
        + f'<g id="va-dav" transform="translate(540,2180) scale(2.55)">{david("va")}</g>')
renderA = f"""
  const M={json.dumps(mouth)};
  const f=Math.min(M.length-1,Math.max(0,Math.floor(t*30)));
  const speak=t>{t_thou - 0.1}&&t<{t_hosts + 0.6};
  const lv=speak?M[f]:0;
  show('va-m0',lv===0); show('va-m1',lv===1); show('va-m2',lv===2);
  const bl=blinkAt(t,[1.1,4.4,7.6,10.3,12.9]); show('va-eyesO',!bl); show('va-eyesC',bl);
  // breathing + head life
  const br=Math.sin(t*2.4)*1.5;
  $('va-dav').setAttribute('transform',`translate(540,${{2180-br*2}}) scale(2.55)`);
  rot('va-head', Math.sin(t*1.3)*3 + K([[0,0],[{t_lord - 0.3},0],[{t_lord + 0.2},-8],[{t_hosts + 0.8},-6],[{DA},-2]],t));
  $('va-pup').setAttribute('transform',`translate(${{K([[0,2],[{t_lord - 0.3},2],[{t_lord},0]],t)}},${{K([[0,0],[{t_lord - 0.3},0],[{t_lord},-5]],t)}})`);
  $('va-brows').setAttribute('transform',`translate(0,${{speak?-2+Math.sin(t*6)*1.2:0}})`);
  // gestures: point at the giant on "Thou", hand to chest on "but I come", sling up on "the LORD"
  rot('va-shB', K([[0,10],[{t_thou - 0.3},10],[{t_thou + 0.15},-75],[{t_but - 0.5},-70],[{t_but},-20],[{t_but + 0.25},-150,'out'],[{t_lord - 0.6},-150],[{t_lord},20],[{DA},18]],t));
  rot('va-elB', K([[0,-8],[{t_thou - 0.3},-8],[{t_thou + 0.15},-10],[{t_but - 0.5},-12],[{t_but + 0.25},112],[{t_lord - 0.6},115],[{t_lord},-10],[{DA},-8]],t));
  rot('va-shA', K([[0,-12],[{t_name - 0.4},-12],[{t_lord},150,'out'],[{t_hosts + 1},158],[{DA},150]],t) + (t>{t_lord}?Math.sin(t*5)*4:0));
  rot('va-elA', K([[0,10],[{t_name - 0.4},10],[{t_lord},20],[{DA},18]],t));
  rot('va-sling', K([[0,0],[{t_lord},0],[{t_lord + 0.4},160],[{DA},170]],t)+ (t>{t_lord + 0.4}?Math.sin(t*9)*12:0));
  rot('va-hipA',0); rot('va-hipB',0); rot('va-kneeA',0); rot('va-kneeB',0);
  $('va-rays').setAttribute('opacity', K([[0,0],[{t_name - 0.5},0],[{t_lord},0.95],[{DA},0.95]],t));
  $('va-rays').setAttribute('transform', `rotate(${{t*6}})`);
"""
KJV = ("Thou comest to me with a sword, and with a spear, and with a shield: but I come to thee "
       "in the name of the LORD of hosts.").split()
RED_WORDS = {"sword,", "spear,", "shield:", "LORD"}
cardA = ('<div id="va-card"><div class="ref">1 SAMUEL 17:45 · KJV</div><p>'
         + "".join(f'<span id="va-w{n}" class="w{" r" if tok in RED_WORDS else ""}">{"“" if n == 0 else ""}{tok}{"”" if n == 27 else ""}</span>'
                   for n, tok in enumerate(KJV)) + '</p></div>')
cssA = ("#va-card{position:absolute;left:80px;right:180px;top:1180px;background:#fff6e5;border:8px solid #3b2614;border-radius:34px;"
        "padding:52px 50px 40px;box-shadow:0 14px 0 rgba(59,38,20,.9)}"
        "#va-card .ref{position:absolute;top:-34px;left:44px;background:#d8432f;color:#fff6e5;border:6px solid #3b2614;border-radius:16px;"
        "padding:6px 20px;font:900 32px 'Nunito',sans-serif}"
        "#va-card p{font-family:'EB Garamond',serif;font-size:50px;line-height:1.2;color:#3b2614;margin:0}"
        "#va-card .w{display:inline-block;margin-right:.22em;opacity:.12}#va-card .r{color:#d8432f;font-weight:700}")
wordsA_t = [x["s"] for x in wa if x["s"] >= t_thou - 0.05][:28]
renderA += "".join(f"$('va-w{n}').style.opacity = t>={s:.2f}?1:.12;" for n, s in enumerate(wordsA_t))
renderA += f"$('va-card').style.transform=`translateY(${{K([[0,900],[{t_thou - 0.6},900],[{t_thou - 0.1},0,'out']],t)}}px)`;"

# ------------------------------------------------------------------ scene B: the battle
wbs = T["wordsB"]
t_one, t_whirr, t_thud, t_the, t_face = wt(wbs, "one"), wt(wbs, "were"), wt(wbs, "thud"), wt(wbs, "the"), wt(wbs, "face")
RUN_END = t_one - 0.25
REL = t_thud - 0.55
svgB = (sky("vb") + hills("vb")
        + '<g id="vb-cam">'
        + f'<g id="vb-gol" transform="translate(860,1600) scale(0.9)">{goliath("vb")}</g>'
        + f'<g id="vb-dav" transform="translate(80,1720) scale(0.95)">{david("vb")}</g>'
        + '<circle id="vb-stone" cx="0" cy="0" r="11" fill="#9a9ca0" stroke="#3b2614" stroke-width="4" display="none"/>'
        + '<g id="vb-burst" display="none"><path d="M0,-90 L16,-34 66,-60 40,-14 90,0 40,14 66,60 16,34 0,90 -16,34 -66,60 -40,14 -90,0 -40,-14 -66,-60 -16,-34Z" fill="#fff6e5" stroke="#3b2614" stroke-width="6"/></g>'
        + "".join(f'<ellipse id="vb-dust{i}" cx="0" cy="0" rx="90" ry="40" fill="#f0d6a0" opacity="0"/>' for i in range(6))
        + '</g>')
renderB = f"""
  const run=t<{RUN_END};
  // David: run cycle, skid, wind-up, whirl, release, cheer
  const ph=t*2*Math.PI*2.6, s=Math.sin(ph), c=Math.cos(ph);
  const dx=K([[0,60],[{RUN_END},350,'lin'],[{RUN_END + 0.35},380,'out'],[{DB},380]],t);
  const bob=run?Math.abs(c)*-14:0;
  const lean=run?8:K([[{RUN_END},8],[{RUN_END + 0.3},-6],[{RUN_END + 0.6},0],[{DB},0]],t);
  $('vb-dav').setAttribute('transform',`translate(${{dx}},${{1720+bob}}) scale(0.95) rotate(${{lean}})`);
  rot('vb-hipA', run? 38*s : K([[{RUN_END},10],[{RUN_END + 0.4},-14],[{DB},-14]],t));
  rot('vb-hipB', run?-38*s : K([[{RUN_END},-10],[{RUN_END + 0.4},16],[{DB},16]],t));
  rot('vb-kneeA', run? Math.max(0,-50*c)+10 : 4);
  rot('vb-kneeB', run? Math.max(0, 50*c)+10 : 4);
  const cheer=t>{t_face + 0.2};
  rot('vb-shB', run? 40*s : cheer? K([[{t_face + 0.2},-20],[{t_face + 0.5},-160,'out'],[{DB},-150]],t)+Math.sin(t*9)*6 : -20);
  rot('vb-elB', run?-60:cheer?-10:-40);
  // sling arm: swing while running, then up and whirling, release toward the giant
  const whirl=t>={t_one - 0.1}&&t<{REL};
  rot('vb-shA', run?-40*s : K([[{RUN_END},-30],[{t_one},175,'out'],[{REL},175],[{REL + 0.12},110,'out'],[{REL + 0.6},40],[{DB},20]],t) + (cheer? K([[{t_face + 0.2},0],[{t_face + 0.5},120]],t):0));
  rot('vb-elA', run?-50 : K([[{RUN_END},-40],[{t_one},-10],[{DB},-10]],t));
  rot('vb-sling', whirl? (t-{t_one - 0.1})*900 : K([[0,0],[{REL},0],[{REL + 0.2},40],[{DB},10]],t));
  show('vb-sstone', t<{REL});
  rot('vb-head', run? 4+s*2 : K([[{RUN_END},4],[{RUN_END + 0.3},-4],[{DB},-4]],t));
  $('vb-pup').setAttribute('transform','translate(5,-2)');
  const blD=blinkAt(t,[2.9,8.0]); show('vb-eyesO',!blD); show('vb-eyesC',blD);
  show('vb-m0',!(t>{t_face + 0.2})); show('vb-m1',false); show('vb-m2',t>{t_face + 0.2});
  // the stone: arc from the sling to the giant's forehead
  const sf=(t-{REL})/({t_thud}-{REL});
  if(sf>=0&&sf<=1){{ show('vb-stone',true);
    const x0=dx+20, y0=1720-560*0.95, x1=860-10, y1=1600-(560+96)*0.9;
    $('vb-stone').setAttribute('cx',x0+(x1-x0)*sf); $('vb-stone').setAttribute('cy',y0+(y1-y0)*sf-Math.sin(sf*Math.PI)*120);
  }} else show('vb-stone',false);
  const hit=t>={t_thud};
  show('vb-burst', t>={t_thud}&&t<{t_thud + 0.35});
  $('vb-burst').setAttribute('transform',`translate(850,${{1600-(560+96)*0.9}}) scale(${{K([[{t_thud},.2],[{t_thud + 0.15},1.2,'out'],[{t_thud + 0.35},1.4]],t)}})`);
  // Goliath: breathing, roars, hit, dizzy wobble, falls flat on his face toward David
  const roar=(t>0.9&&t<1.6)||(t>3.4&&t<4.2);
  show('vb-m0',true); show('vb-m2',false);
  document.querySelectorAll('#vb-gol #vb-m0').forEach(e=>e.setAttribute('display',roar?'none':'inline'));
  document.querySelectorAll('#vb-gol #vb-m2').forEach(e=>e.setAttribute('display',roar?'inline':'none'));
  document.querySelectorAll('#vb-gol #vb-eyesO').forEach(e=>e.setAttribute('display',hit?'none':'inline'));
  document.querySelectorAll('#vb-gol #vb-eyesX').forEach(e=>e.setAttribute('display',hit?'inline':'none'));
  const fall=K([[0,0],[{t_the + 0.1},0],[{t_face - 0.3},-86,'in'],[{DB},-86]],t);
  const wob=hit&&t<{t_the + 0.1}?Math.sin(t*10)*4:0;
  $('vb-gol').setAttribute('transform',`translate(860,${{1600+Math.sin(t*2)*2}}) scale(0.9) rotate(${{fall+wob}})`);
  rot('vb-golhead', 0);
"""
# Goliath uses its own ids inside vb-gol; rename them so they never clash with David's
gol_svg = goliath("vg")
svgB = svgB.replace(f'{goliath("vb")}', gol_svg)
renderB = renderB.replace("document.querySelectorAll('#vb-gol #vb-m0')", "document.querySelectorAll('#vg-m0')") \
                 .replace("document.querySelectorAll('#vb-gol #vb-m2')", "document.querySelectorAll('#vg-m2')") \
                 .replace("document.querySelectorAll('#vb-gol #vb-eyesO')", "document.querySelectorAll('#vg-eyesO')") \
                 .replace("document.querySelectorAll('#vb-gol #vb-eyesX')", "document.querySelectorAll('#vg-eyesX')") \
                 .replace("show('vb-m0',true); show('vb-m2',false);", "") \
                 .replace("rot('vb-golhead', 0);", "")
renderB += f"""
  const roarK=(t>0.9&&t<1.6)||(t>3.4&&t<4.2);
  rot('vg-head', K([[0,0],[{t_thud},0],[{t_thud + 0.12},14,'out'],[{t_thud + 0.6},4]],t) + (roarK?Math.sin(t*30)*2:0));
  rot('vg-shA', K([[0,-14],[0.8,-14],[1.0,-40,'out'],[1.6,-14],[3.3,-14],[3.5,-40,'out'],[4.2,-14],[{t_thud},-14],[{t_thud + 0.2},30],[{DB},60]],t));
  rot('vg-elA', -20); rot('vg-shB', K([[0,12],[{t_thud},12],[{t_thud + 0.3},-30],[{DB},-60]],t)); rot('vg-elB', -30);
  rot('vg-hipA', K([[0,0],[{t_the + 0.1},0],[{t_face - 0.3},20]],t)); rot('vg-hipB', 0); rot('vg-kneeA',0); rot('vg-kneeB',0);
  show('vg-stars', hit && t<{t_face + 0.5});
  for(let i=0;i<3;i++){{ const a=t*5+i*2.09; $('vg-star'+i).setAttribute('transform',`translate(${{Math.cos(a)*70}},${{-230+Math.sin(a)*18}})`); }}
  // landing: dust + camera shake
  const land=t-{t_face - 0.3};
  for(let i=0;i<6;i++){{ const e=$('vb-dust'+i);
    if(land>0&&land<1.2){{ e.setAttribute('opacity',(1-land/1.2)*.95); e.setAttribute('transform',`translate(${{860-120-i*110}},${{1585-(i%2)*30}}) scale(${{.4+land*1.4}})`); }}
    else e.setAttribute('opacity',0); }}
  const shake=land>0&&land<0.35?Math.sin(land*90)*16*(1-land/0.35):0;
  $('vb-cam').setAttribute('transform',`translate(${{540+shake}},${{1700+shake*0.6}}) scale(1.3) translate(-540,-1700)`);
  // gentle parallax on the run
  $('vb-far').setAttribute('transform',`translate(${{-dx*0.05}},0)`); $('vb-mid').setAttribute('transform',`translate(${{-dx*0.12}},0)`);
"""
stB = ("<div id='vb-whirr' class='stk' style='left:180px;top:1020px'><span>WHIRRR</span></div>"
       "<div id='vb-thud' class='stk red' style='left:560px;top:620px'><span>THUD!</span></div>")
cssB = (".stk{position:absolute;opacity:0}.stk span{display:inline-block;padding:.1em .5em;border:7px solid #3b2614;border-radius:24px;"
        "font:900 84px 'Nunito',sans-serif;background:#fff6e5;color:#3b2614;box-shadow:0 10px 0 rgba(59,38,20,.9)}"
        ".stk.red span{background:#d8432f;color:#fff6e5;font-size:110px}")
renderB += (f"const pw=K([[0,0],[{t_whirr - 0.05},0],[{t_whirr + 0.2},1,'out'],[{t_thud - 0.1},1],[{t_thud},0]],t);"
            f"$('vb-whirr').style.opacity=pw; $('vb-whirr').style.transform=`scale(${{.5+pw*.5}}) rotate(-8deg)`;"
            f"const pt=K([[0,0],[{t_thud - 0.02},0],[{t_thud + 0.15},1,'out'],[{t_the - 0.1},1],[{t_the + 0.1},0]],t);"
            f"$('vb-thud').style.opacity=pt; $('vb-thud').style.transform=`scale(${{.4+pt*.6}}) rotate(6deg)`;")

(H / "compositions").mkdir(exist_ok=True)
(H / "compositions/verse.html").write_text(comp("verse", DA, svgA, renderA, cardA, cssA))
(H / "compositions/battle.html").write_text(comp("battle", DB, svgB, renderB, stB, cssB))

# ------------------------------------------------------------------ audio: the two narration lines + bed + hits
A = H / "assets"
A.mkdir(exist_ok=True)
sfx = P / "assets/sfx"
music = next((P / "assets/music").glob("*our-story-begins*"))
cues = [("whoosh2.wav", DA + REL - 0.05, -3), ("thud.wav", DA + t_thud, 0), ("thud.wav", DA + t_face - 0.35, -3),
        ("pop.wav", DA + t_whirr, -8), ("whoosh.wav", DA - 0.2, -8)]
inp = ["-i", str(P / "assets/vo.wav"), "-i", str(P / "assets/vo.wav"), "-i", str(music)]
fc = [f"[0]atrim={T['A0']}:{T['A1']},asetpts=PTS-STARTPTS,aresample=48000[a]",
      f"[1]atrim={T['B0']}:{T['B1']},asetpts=PTS-STARTPTS,aresample=48000,adelay={int(DA * 1000)}|{int(DA * 1000)}[b]",
      f"[2]aresample=48000,atrim=20:{20 + END},asetpts=PTS-STARTPTS,afade=t=in:d=1,afade=t=out:st={END - 2}:d=2,volume=0.15[m]"]
for i, (f, at, g) in enumerate(cues):
    inp += ["-i", str(sfx / f)]
    fc.append(f"[{i + 3}]aresample=48000,volume={g}dB,adelay={int(at * 1000)}|{int(at * 1000)}[x{i}]")
fc.append("[a][b][m]" + "".join(f"[x{i}]" for i in range(len(cues)))
          + f"amix=inputs={len(cues) + 3}:normalize=0:duration=longest,atrim=0:{END},loudnorm=I=-14:TP=-1.5[out]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "48000", "-ac", "2",
                str(A / "mix.wav")], check=True)

(H / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;background:#f6d79a}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
  <div id="verse" data-composition-id="verse" data-composition-src="compositions/verse.html" data-start="0" data-duration="{DA}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
  <div id="battle" data-composition-id="battle" data-composition-src="compositions/battle.html" data-start="{DA}" data-duration="{DB}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{END}" data-track-index="2" data-volume="1"></audio>
</div><script>window.__timelines["main"] = gsap.timeline({{ paused: true }});</script></body></html>
""")
for f in ("hyperframes.json", "package.json", "meta.json"):
    src = P / "film" / f
    if src.exists() and not (H / f).exists():
        (H / f).write_text(src.read_text().replace('"film"', '"svgtest"'))
print(f"built svg test: verse {DA}s + battle {DB}s = {END}s")
