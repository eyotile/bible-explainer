#!/usr/bin/env python3
"""x36 "What Wilt Thou?" (Mark 10:46-52). Writes svg/bartimaeus.yaml from work/lines.json (18 lines).
Every shot time is anchored to the spoken lines, so new audio only needs a rerun and a build.
   0 bart  cry 1 (10:47, hook)          9 narr  throws off his cloak
   1 narr  Jericho, blind beggar        10 narr  cloak = warmth/bed; comes to Jesus
   2 narr  heard Jesus passing          11 jesus 10:51a What wilt thou
   3 narr  crowd: be quiet              12 narr  Jesus knows, but he asks
   4 narr  cries louder                 13 bart  10:51b Lord, that I might receive my sight
   5 bart  cry 2 (10:48)                14 jesus 10:52a Go thy way; thy faith hath made thee whole
   6 bart  cry 3 (10:48)                15 narr  immediately he can see, follows
   7 narr  Jesus stops                  16 narr  crowd said quiet, Jesus said come
   8 town  10:49 Be of good comfort     17 narr  don't stop calling
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
assert len(L) == 18, f"expected 18 lines, got {len(L)}"
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -8.5
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]

# shot starts
T = {}
T["hook"] = 0
T["wide"] = r(S[1] - .1)
T["hush"] = r(S[3] - .35)
T["stops"] = r(E[6] + .5)
T["call"] = r(S[8] - .4)
T["throw"] = r(S[9] + .55)          # whip on "throws"
T["rise"] = r(E[9] + 1.55)           # after the cloak lands
T["ask"] = r(S[11] - .45)
T["two"] = r(E[11] + .45)
T["pov"] = r(S[14] - .45)
T["see"] = r(S[15] - .25)
T["follow"] = r(S[15] + 2.3)
T["verse"] = r(E[17] + .55)
end = r(T["verse"] + 4.6)
order = list(T)
nxt = {k: (T[order[i + 1]] if i + 1 < len(order) else end) for i, k in enumerate(order)}
land = r(T["throw"] + 1.35)          # the cloak hits the road

Y = []
w = Y.append
w("motion_preset: cinematic")
w('title: "What Wilt Thou? (Bartimaeus, Mark 10)"')
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(end - 2)}, lipsync: toon}}")   # span the verse card so the score keeps playing under it
w("caption_style: story")
w("caption_words: 8")
w('emph: ["mercy", "Bartimaeus", "cloak", "quiet", "louder", "stops", "comfort", "calleth", "warmth", "wilt", "sight", "whole", "Immediately", "see", "come", "calling"]')
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w("music:")
w("  file: ../assets/gen/music_a.mp3")
w("  volume: 0.55")
w("  cap: 0.55")
w("  duck_ratio: 4")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.6}")
w("motion: {leaks: 0.3}")
w("tail: 2")
w('meta: {outcome: "Blind Bartimaeus will not be hushed; Jesus stops, asks what he wants, and heals him; he follows Jesus", '
  'setting: "The sunny dusty road outside Jericho, palm trees, green hills, a crowd", '
  'hook: "Jesus, thou son of David, have mercy on me!"}')
w("log:")
w('  scripture: "Mark 10:46-52 KJV. Spoken word for word: 10:47b (Bartimaeus, three times; 10:48 repeats it), 10:49b (a townsman), '
  '10:51a (Jesus), 10:51b (Bartimaeus), 10:52a (Jesus, trimmed at whole). Narrator paraphrases 10:46, 10:48a, 10:49a, 10:50, 10:52b. Verse card 10:52."')
w('  format: "batch 5 cinematic: narrator VO + lip-synced characters, DOF rack-focus POV payoff, ElevenLabs v4 voices (Gemini TTS outage Dec 22)."')
w("cast:")
for k, v in [("jesus", "puppet: jesus"), ("bart", "puppet: bartimaeus"), ("stand", "puppet: bartimaeus_stand"),
             ("seeing", "puppet: bartimaeus_seeing"), ("town", "puppet: daniel"),
             ("crowd", "prop: x36_crowd"), ("crowd2", "prop: x36_crowd, n: 5, seed: 7, spread: 230"),
             ("cloak", "prop: x36_cloak"), ("heap", "prop: x36_cloak, heap: 1"), ("bowl", "prop: x36_bowl"),
             ("glow", "prop: x36_glow")]:
    w(f"  {k}: {{{v}}}")

C = []
def co(**kw):
    C.append(kw)
co(fx="grow", text="WHAT WILT THOU?", frm=r(E[0] + .25), to=r(T["wide"] - .4), y=560, size=62, color="gold")
co(fx="fade", text="MARK 10:47", frm=.25, to=r(E[0] + .1), y=150, size=36, color="gold")
co(fx="fade", text="JERICHO · MARK 10:46", frm=r(S[1] + .3), to=r(T["hush"] - .4), y=150, size=36, color="gold")
co(fx="stamp", text="BE QUIET!", frm="@quiet", to=r(E[3] + .6), y=560, size=70, color="red")
co(fx="slam", text="LOUDER", frm="@louder", to=r(E[4] + .4), y=560, size=80, color="gold")
co(fx="fade", text="MARK 10:48", frm=r(S[5]), to=r(E[6]), y=150, size=36, color="gold")
co(fx="slam", text="HE STOPS", frm="@stops", to=r(S[7] + 2.4), y=560, size=60, color="cream")
co(fx="fade", text="MARK 10:49 · KJV", frm=r(S[8]), to=r(E[8] + .2), y=150, size=36, color="gold")
co(fx="grow", text="THE CLOAK", frm=r(T["throw"] + .1), to=r(T["rise"] - .45), y=1160, size=80, color="gold")
co(fx="fade", text="MARK 10:51 · KJV", frm=r(S[11] - .1), to=r(E[11] + .05), y=150, size=36, color="gold")
co(fx="words", text="What wilt thou that I should do unto thee?", frm=r(S[11]), to=r(E[11] + .05), y=470, color="#ffffff")
co(fx="grow", text="HE ASKS", frm="@asks", to=r(S[13] + .1), y=560, size=84, color="cream")
co(fx="fade", text="MARK 10:52 · KJV", frm=r(S[14]), to=r(T["see"] - .4), y=150, size=36, color="gold")
co(fx="grey", frm=r(T["pov"] - .45), to="@whole")
co(fx="grow", text="HE CAN SEE", frm=r(S[15] + .3), to=r(T["follow"] - .4), y=520, size=78, color="gold")
co(fx="stamp", text="BE QUIET.", frm="@quiet#2", to=r(E[16] + .6), y=470, size=70, color="red")
co(fx="stamp", text="COME.", frm="@come", to=r(E[16] + .6), y=650, size=96, color="gold")
co(fx="grow", text="DON'T STOP CALLING", frm="@calling", to=r(T["verse"] - .4), y=560, size=52, color="cream")
co(fx="fade", text="Go thy way; thy faith hath made thee whole. And immediately he received his sight, and followed Jesus in the way.",
   label="MARK 10:52 · KJV", label_color="gold", wrap=True, frm=r(T["verse"] + .2), to=r(end - .15), y=640, size=58, color="cream")
peak = {"slam": 2.4, "stamp": 1.8, "grow": 1.2}
w("callouts:")
for c in C:
    if c["fx"] in peak:
        assert len(c["text"]) * .85 * c["size"] * peak[c["fx"]] <= 980, f"title too wide: {c['text']}"
    parts = []
    for k, v in c.items():
        k = "from" if k == "frm" else k
        if isinstance(v, str) and k not in ("fx", "color", "label_color") or k == "color" and v.startswith("#"):
            v = json.dumps(v, ensure_ascii=False)
        elif isinstance(v, bool):
            v = "true" if v else "false"
        parts.append(f"{k}: {v}")
    w("  - {" + ", ".join(parts) + "}")

SH = []
def shot(id, **kw):
    SH.append((id, kw))

amb = lambda t: [f"amb_calm {t} -6", f"x24_desert {r(t + .2)} -10"]

# 1. hook: his cry, face close, the crowd behind him
shot("hook", cut="hard", scene="x36_road_cu", mood="x36_noon",
     cam="{z: [1.5, 1.7], y: [1240, 1210], x: [540, 560]}",
     chars=f"{{crowd: [800, 1560, .8], bart: [470, 1950, 1.9]}}",
     do=[f"bart yell 0 {E[0]}", f"bart talk {S[0]} {E[0]}", f"bart look start end x=6 y=-6", f"crowd float start end amp=3"],
     fx=[f"motes start end x=540 y=900 n=10 color=#fff6c8", f"shake 0.1 a=10 d=0.3"],
     sfx=["syn_hit 0 -10", "syn_taiko 0 -12"] + amb(0) + [f"syn_swish {r(T['wide'] - .4)} -16"])
# 2. the road to Jericho: a blind beggar by the rocks, Jesus and the crowd coming
shot("wide", cut="dip", xf=.45, scene="x36_road", mood="x36_noon",
     cam="{z: [1.25, 1.12], x: [430, 600], y: [1340, 1320]}",
     chars="{crowd: [930, 1560, .6], bart: [300, 1700, .62], bowl: [420, 1735, .62], jesus: [1220, 1580, .48, -1]}",
     do=[f"jesus walk {r(S[2] - .6)} end", f"jesus move {r(S[2] - .6)} end x=860 e=lin",
         f"bart look start {r(S[2])} x=0 y=-8", f"bart look {r(S[2])} end x=8 y=-2", "crowd float start end amp=3"],
     fx=["motes start end x=540 y=900 n=10 color=#fffbe0"],
     sfx=[f"x24_birds {r(T['wide'] + .4)} -14", f"x24_steps {r(S[2] - .4)} -18", f"x24_desert {r(T['wide'] + 6)} -10"])
# 3+4. hushed by the crowd, he cries louder: one shot pushing in on him
shot("hush", cut="dip", xf=.45, scene="x36_road_cu", mood="x36_noon",
     cam="{z: [1.2, 1.9], x: [600, 520], y: [1350, 1270]}",
     chars="{crowd: [840, 1600, .95], crowd2: [960, 1720, 1.0], bart: [430, 2030, 1.85]}",
     do=[f"bart look start {r(S[4])} x=7 y=-3", f"bart shake_head {r(S[3] + 2.0)} {r(S[3] + 3.2)}",
         f"bart yell {r(S[5])} {r(E[5])}", f"bart talk {S[5]} {E[5]}", f"bart yell {r(S[6])} {r(E[6])}", f"bart talk {S[6]} {E[6]}", f"bart look {r(S[4])} end x=4 y=-9",
         "crowd float start end amp=4", "crowd2 float start end amp=5", "crowd lean @quiet-0.3 @louder deg=-5", "crowd2 lean @quiet-0.3 @louder deg=-6", "crowd2 shake_head @quiet @quiet+1.2", "crowd shake_head @quiet+0.2 @quiet+1.3"],
     fx=[f"shake {r(S[5])} a=12 d=0.3", f"shake {r(S[6])} a=16 d=0.35", "motes start end x=300 y=900 n=8 color=#fff6c8"],
     sfx=[f"x24_hush @quiet -10", f"syn_impact @louder -10", f"syn_taiko {r(S[5])} -12", f"syn_hit {r(S[6])} -10",
          f"syn_riser {r(E[6] - 1.6)} -18"] + amb(T["hush"]))
# 5. Jesus stops in the road
shot("stops", cut="flash", xf=0, scene="x36_road", mood="x36_noon",
     cam="{z: [1.5, 1.68], x: [600, 560], y: [1300, 1280]}",
     chars="{crowd: [880, 1580, .62], jesus: [700, 1720, .95, -1]}",
     do=[f"jesus walk start {r(S[7] + .4)}", f"jesus move start {r(S[7] + .4)} x=600 e=out",
         f"jesus look {r(S[7] + .4)} end x=-8 y=1", f"jesus nod {r(S[7] + 2.6)} {r(S[7] + 3.4)}", "crowd float start end amp=3"],
     fx=["rays start end x=820 y=600", "motes start end x=540 y=900 n=10 color=#fffbe0"],
     sfx=[f"syn_toll @stops -14", f"x24_steps {r(T['stops'])} -18"])
# 6. "Be of good comfort, rise; he calleth thee."
shot("call", cut="flash", xf=0, scene="x36_road_cu", mood="x36_noon",
     cam="{z: [1.4, 1.55], x: [560, 580], y: [1330, 1310]}",
     chars="{bart: [380, 2050, 1.6], town: [760, 2080, 1.45, -1]}",
     do=[f"town talk {S[8]} {E[8]}", f"town lean start end deg=-6", f"town look start end x=-7 y=4",
         f"bart look start end x=7 y=-5", f"bart nod {r(E[8] - .2)} {r(E[8] + .6)}"],
     fx=["motes start end x=540 y=900 n=8 color=#fff6c8"],
     sfx=[f"syn_whoosh {r(T['throw'] - .3)} -12"] + amb(T["call"]))
# 7. he throws off his cloak: whip to the road, the cloak flies and lands
shot("throw", cut="whip", scene="x36_ground", mood="x36_noon",
     cam="{z: [1.0, 1.12], x: [540, 600], y: [1060, 1100]}",
     chars="{cloak: [-260, 900, 1.2]}",
     do=[f"cloak move {r(T['throw'])} {r(T['throw'] + .65)} x=380 y=620 e=out",
         f"cloak move {r(T['throw'] + .65)} {land} x=650 y=1520 e=in",
         f"cloak float {r(T['throw'])} {land} amp=6 roll=14"],
     fx=[f"dust {land} x=650 y=1540 spread=160", f"shake {land} a=12 d=0.3", f"wind {r(T['throw'])} {land}"],
     sfx=[f"whoosh2 {r(T['throw'] + .05)} -8", f"thud {land} -6", f"syn_impact {land} -14"])
# 8. he leaves the cloak on the road and comes to Jesus
shot("rise", cut="flash", xf=0, scene="x36_road_cu", mood="x36_noon",
     cam="{z: [1.3, 1.5], x: [480, 620], y: [1330, 1300]}",
     chars="{heap: [700, 1900, 1.25], stand: [330, 1880, 1.15]}",
     do=[f"stand look start {r(S[10])} x=7 y=6", f"stand look {r(S[10])} end x=6 y=-4", f"stand lean start {r(S[10] + 3.5)} deg=4",
         f"stand walk {r(S[10] + 3.8)} {r(E[10] + .2)}", f"stand move {r(S[10] + 3.8)} {r(E[10] + .2)} x=900 e=lin"],
     fx=["motes start end x=540 y=900 n=10 color=#fff6c8", f"dust {r(T['rise'] + .1)} x=700 y=1900 spread=90"],
     sfx=[f"x24_steps {r(S[10] + 3.8)} -16"] + amb(T["rise"]))
# 9. "What wilt thou that I should do unto thee?"
shot("ask", cut="flash", xf=0, scene="x36_road_cu", mood="x36_noon",
     cam="{z: [1.55, 1.68], x: [540, 540], y: [1210, 1190]}",
     chars="{glow: [560, 1300, 1.05], jesus: [540, 2060, 1.6]}",
     do=[f"jesus talk {S[11]} {E[11]}", "jesus look start end x=-6 y=3"],
     fx=["rays start end x=820 y=650", "motes start end x=700 y=900 n=10 color=#fff3cf"],
     sfx=[f"syn_bell_low {r(S[11] - .2)} -18"])
# 10+11. face to face: he asks, and the blind man answers
shot("two", cut="dip", xf=.45, scene="x36_road", mood="x36_noon",
     cam="{z: [1.4, 1.72], x: [560, 520], y: [1290, 1250]}",
     chars="{crowd: [900, 1560, .55], stand: [420, 1760, .98], jesus: [690, 1740, .98, -1]}",
     do=[f"stand talk {S[13]} {E[13]}", "stand look start end x=6 y=-4", "jesus look start end x=-7 y=2",
         f"jesus nod {r(S[12] + .3)} {r(S[12] + 1.1)}", "crowd float start end amp=3"],
     fx=["motes start end x=540 y=900 n=10 color=#fffbe0"],
     sfx=amb(T["two"]) + [f"syn_riser {r(T['pov'] - 1.0)} -16"])
# 12. his eyes open: blurred, grey, then the rack focus snaps the world sharp and bright
shot("pov", cut="dip", xf=.45, scene="x36_road_cu", mood="x36_glory",
     cam="{z: [1.5, 1.64], x: [540, 540], y: [1220, 1200]}",
     dof='{strength: 1.25, rack: [3.2, 1.0], at: ["@whole", "@whole+1.3"]}',
     chars="{glow: [560, 1300, 1.15], jesus: [540, 2060, 1.6]}",
     do=[f"jesus talk {S[14]} {E[14]}", "jesus look start end x=0 y=3", f"jesus happy {r(E[14] + .4)} end"],
     fx=["rays @whole end x=820 y=650", "bloom @whole+0.4 end x=540 y=900 r=520", "sparkle @whole+0.6 x=300 y=760",
         "sparkle @whole+1.1 x=820 y=900", "motes @whole end x=540 y=900 n=16 color=#fff3cf"],
     sfx=[f"x24_shimmer @whole -6", f"syn_bell @whole+0.5 -10", f"syn_sparkle @whole+1.2 -12"])
# 13. he can see
shot("see", cut="flash", xf=0, scene="x36_road_cu", mood="x36_glory",
     cam="{z: [1.8, 1.95], x: [540, 540], y: [1240, 1220]}",
     chars="{seeing: [540, 2160, 1.75]}",
     do=[f"seeing look start {r(S[15] + .9)} x=-7 y=-5", f"seeing look {r(S[15] + .9)} end x=7 y=-3", f"seeing happy {r(S[15] + .9)} end"],
     fx=["rays start end x=820 y=650", "motes start end x=540 y=900 n=14 color=#fff3cf", "sparkle start+0.4 x=760 y=700"],
     sfx=[f"syn_sparkle {r(T['see'] + .3)} -12"])
# 14+15. he follows Jesus down the road; the cloak stays behind
shot("follow", cut="dip", xf=.45, scene="x36_road", mood="x36_glory",
     cam="{z: [1.12, 1.35], x: [500, 580], y: [1320, 1400]}",
     chars="{crowd: [960, 1570, .55], jesus: [380, 1640, .66, -1], seeing: [520, 1650, .68, -1], heap: [420, 1860, 1.0]}",
     do=[f"jesus walk start {r(S[17] + 2.0)}", f"jesus move start {r(S[17] + 2.0)} x=740 e=lin",
         f"seeing walk start {r(S[17] + 2.0)}", f"seeing move start {r(S[17] + 2.0)} x=870 e=lin",
         "seeing happy start end", "crowd float start end amp=3"],
     fx=["motes start end x=540 y=900 n=12 color=#fffbe0", "rays start end x=820 y=600"],
     sfx=[f"x24_steps {r(T['follow'] + .2)} -18", f"x24_steps {r(T['follow'] + 4.2)} -18", f"syn_hit @come -14",
          f"x24_birds {r(T['follow'] + 1)} -14"] + amb(T["follow"]))
# 16. verse card
shot("verse", cut="dip", xf=.45, scene="x36_road_card", mood="x36_glory",
     cam="{z: [1.05, 1.0], y: [1100, 1080]}",
     fx=["motes start end x=540 y=900 n=12 color=#fff6c8", "rays start end x=820 y=600"],
     sfx=[f"syn_bell_low {r(T['verse'] + .2)} -14", f"x24_birds {r(T['verse'] + .5)} -16"])

# callouts must end 0.3 s before their shot's cut
def tnum(v):
    return v if isinstance(v, (int, float)) else None
for c in C:
    t1 = tnum(c["to"])
    if t1 is None:
        continue
    t0 = tnum(c["frm"]) or 0
    k = max((k for k in order if T[k] <= t1 - .3), key=lambda k: T[k])
    assert t1 + .3 <= nxt[k] or k == "verse", f"callout {c.get('text', c['fx'])} ends {t1} past cut {nxt[k]} ({k})"

w("shots:")
for id, kw in SH:
    w(f"  - id: {id}")
    for k in ("cut", "xf", "scene", "mood"):
        if k in kw:
            w(f"    {k}: {kw[k]}")
    w(f"    from: {T[id]}")
    for k in ("cam", "dof", "chars"):
        if k in kw:
            w(f"    {k}: {kw[k]}")
    for k in ("do", "fx", "sfx"):
        if kw.get(k):
            w(f"    {k}: [{', '.join(kw[k])}]")
(P / "svg").mkdir(exist_ok=True)
(P / "svg/bartimaeus.yaml").write_text("\n".join(Y) + "\n")
print("shots:", {k: T[k] for k in order}, "end", end)
