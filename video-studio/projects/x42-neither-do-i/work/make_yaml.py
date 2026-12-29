#!/usr/bin/env python3
"""x42 "Neither Do I" (John 8:2-11): writes svg/neither.yaml from work/lines.json + work/vo_tx.json (14 lines).
Every time is taken from the spoken words, so new audio only needs `python3 work/make_yaml.py` and a build.

  0 s1    Master, this woman was taken in adultery (8:4)   7 jesus He that is without sin among you (8:7)
  1 s2    Now Moses in the law commanded us (8:5)          8 narr  Then he bends down, and goes back to writing
    title NEITHER DO I                                       (wordless 2: stones drop, they leave one by one)
  2 narr  Early morning at the temple ...                   9 narr  The oldest one first ...
  3 narr  Notice who's missing ... (Lev 20:10 BOTH)        10 jesus Woman, where are those thine accusers? (8:10)
  4 narr  Because she isn't the real target ... (strikes)  11 woman No man, Lord. (8:11)
  5 narr  So what does Jesus do? He bends down ...         12 jesus Neither do I condemn thee: go, and sin no more. (8:11)
    (wordless 1: finger in the dust, glances, wind)        13 narr  They came to trap him ... walked out free.
  6 narr  They keep pushing. So he stands up ...              card: Psalm 103:12
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
W = json.load(open(P / "work/vo_tx.json"))["words"]
assert len(L) == 14, len(L)
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -6
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]


def wt(word, n=1, k=None, end=False):
    """time of the n-th spoken `word` (optionally inside line k)"""
    c = 0
    for w in W:
        if w["w"].strip(",.?!:;\u2026").lower() == word.lower() and (k is None or L[k]["s"] - .01 <= w["s"] <= L[k]["e"] + .01):
            c += 1
            if c == n:
                return w["e"] if end else w["s"]
    raise KeyError(word)


t_verse = r(E[13] + .45)
end = r(t_verse + 4.5)
Y = []
w = Y.append
w('title: "Neither do I (John 8:2-11)"')
w("motion_preset: cinematic")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[13] + .3)}}}")
w("caption_style: story")
w("caption_words: 8")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["adultery", "stoned", "missing", "target", "law", "finished", "dirt", "sentence", "sin", "oldest", "condemned", "Lord", "condemn", "free"]')
w("music:")
w("  file: ../assets/music_bed.wav")       # Suno V6 take B, pre-dipped -8 dB under John 8:7 (work/make_bed.py)
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 4")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.6, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 1.2, handheld_cu: 1.0}")
w("secondary: {breath: 1.6, sway: 1.5, nod: 1.3}")
w("motion: {leaks: 0.3}")
w(f"tail: {r(end - E[13] - .3)}")
w('meta: {outcome: "The accusers bring a woman to trap Jesus; he writes in the dust, says one sentence, they leave one by one, and he sends her away uncondemned: go, and sin no more", '
  'setting: "The temple court in Jerusalem on a bright morning: colonnades, flagstones, a crowd, then the empty court and the sunlit gate", '
  'hook: "Master, this woman was taken in adultery, in the very act."}')
w("log:")
w('  scripture: "John 8:2-11 (KJV). Scribes speak 8:4 and 8:5 word for word; Jesus speaks 8:7, 8:10 and 8:11b; the woman speaks 8:11a. '
  'Narrator paraphrases 8:2-3, 8:6, 8:8-9; Leviticus 20:10 is cited (both are named), not quoted. Verse card Psalm 103:12. The stones are staging; the text only says they went out."')
w('  format: "User standard (Dec 19): narrator plus lip-synced KJV characters, bright court, two wordless beats, verse card end. Cinematic motion preset with the Dec 29 reel look (wipes, strike/type callouts, beam + glow on the turn and the payoff)."')

# ---------------------------------------------------------------- cast
cast = {
    "jsit": "{puppet: jesus_sit}", "jwrite": "{puppet: jesus_write}", "jesus": "{puppet: jesus}",
    "woman": "{puppet: woman_accused}", "wstand": "{puppet: woman_accused_stand}",
    "simon": "{puppet: simon}", "isaiah": "{puppet: isaiah}", "nathan": "{puppet: nathan}",
    "daniel": "{puppet: daniel}", "judah": "{puppet: judah}", "benjamin": "{puppet: benjamin}",
    "crowd": "{prop: x40_crowd, n: 6, w: 1500, s: .5, seed: 4, face_x: 420}",
    "crowdfg": "{prop: x40_crowd_fg, n: 3, w: 1500, s: 1.5, seed: 6, blur: 10}",
    "ghost": "{prop: x42_ghost, s: 1.0}", "dust": "{prop: x42_dust, w: 300}",
    "st1": "{prop: x42_stone, r: 13, seed: 1}", "st2": "{prop: x42_stone, r: 13, seed: 2}", "st3": "{prop: x42_stone, r: 13, seed: 3}",
    "st4": "{prop: x42_stone, r: 13, seed: 4}", "bigst": "{prop: x42_stone, r: 24, seed: 5}",
    "glow": "{prop: x40_glow, r: 460, cy: -520}", "glowsm": "{prop: x40_glow, r: 300, cy: -380}",
}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


w("callouts:")
label("JOHN 8:4", S[0], E[0] + .3)
label("JOHN 8:5", S[1], E[1] + .2)
w(f'  - {{fx: rise, text: "NEITHER DO I", from: {r(E[1] + .3)}, to: {r(S[2] - .1)}, y: 520, size: 92, color: gold}}')
w(f'  - {{fx: type, text: "LEVITICUS 20:10 · BOTH", key: "BOTH", key_color: gold, sub: "The law named two. They brought one.", '
  f'from: {r(wt("named") - .2)}, to: {r(E[3] + .35)}, y: 340, size: 50, color: white}}')
w(f'  - {{fx: strike, text: "LET HER GO", at: {r(wt("breaks"))}, then: "BREAKS THE LAW", then_at: {r(wt("breaks") + .35)}, '
  f'from: {r(wt("let") - .1)}, to: {r(E[4] + .3)}, y: 290, size: 56, color: cream, then_size: 48}}')
w(f'  - {{fx: strike, text: "STONE HER", at: {r(wt("finished"))}, then: "NO FRIEND OF SINNERS", then_at: {r(wt("finished") + .35)}, '
  f'from: {r(wt("stone") - .1)}, to: {r(E[4] + .3)}, y: 520, size: 56, color: cream, then_size: 46}}')
label("JOHN 8:6", S[5], E[5] + .4)
label("JOHN 8:7", S[7], E[7] + .3)
t_w2 = r(E[8] + .5)                   # wordless 2 starts
w(f'  - {{fx: stamp, text: "ONE BY ONE", from: {r(t_w2 + 1.6)}, to: {r(S[9] - .6)}, y: 420, size: 62, color: cream}}')
label("JOHN 8:9", t_w2 + 1.6, S[9] - .6)
label("JOHN 8:10", S[10], E[10] + .3)
label("JOHN 8:11", S[11], E[12] + .3)
w(f'  - {{fx: rise, text: "WALKED OUT FREE", from: {r(wt("walked") - .05)}, to: {r(E[13] + .05)}, y: 430, size: 70, color: gold}}')
w(f'  - {{fx: fade, text: "As far as the east is from the west, so far hath he removed our transgressions from us.", label: "PSALM 103:12 · KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 640, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


SUN = "rays start end x=820 y=260"
MOTES = "motes start end x=-220 y=1000 n=10 color=#fff6d0, motes start end x=1300 y=1000 n=10 color=#fff6d0"

# ---- 0: HOOK (the one hard cut). Wide court; Jesus seated teaching, the woman on the ground in the middle; push to scribe 1.
wide_cast = ("{crowd: [420, 2000, 1], jsit: [210, 1650, .8], nathan: [650, 1560, .64, -1], judah: [880, 1555, .64, -1], "
             "daniel: [1010, 1560, .62, -1], st1: [939, 1406, 1], woman: [515, 1730, .8], simon: [800, 1700, .86, -1], "
             "isaiah: [960, 1680, .84, -1]}")
shot(id="hook", scene="x42_court", mood="x42_morning", cut="hard",
     cam="{z: [1.0, 1.65], x: [540, 780], y: [1250, 1330]}",
     chars=wide_cast,
     do=f"[simon talk {r(S[0])} {r(E[0])}, simon yell {r(S[0])} {r(E[0])}, woman look start end x=-6 y=6, jsit look start end x=8, "
        f"isaiah look start end x=-6, nathan look start end x=-6]",
     fx=f"[{SUN}, dust 0.05 x=560 y=1740]",
     sfx="[syn_impact 0.05 -10, x40_crowd 0.0 -20, x32_murmur 0.3 -22]")
# ---- 1: scribe 2: start on a fist round a stone, tilt up to the scroll-holder as he speaks (one camera move)
shot(id="scribe2", cut="wipe", xf=0.45, scene="x42_court_cu", mood="x42_morning", **{"from": r(S[1] - .5)},
     cam="{z: [2.5, 1.85], x: [700, 580], y: [1720, 1280]}",
     chars="{judah: [830, 2100, 1.7, -1], isaiah: [540, 2080, 1.75, -1], bigst: [691, 1722, 1]}",
     do=f"[isaiah talk {r(S[1])} {r(E[1])}, judah look start end x=-6, bigst move {r(S[1] + .4)} {r(S[1] + .7)} y=1716 e=out]",
     fx=f"[{MOTES}]",
     sfx=f"[syn_swish {r(S[1] - .6)} -16, x38_grip {r(S[1] + .3)} -14]")
# ---- title + 2: the wide court again, slow pull-out across the faces (title card NEITHER DO I, stone clack)
shot(id="wide", cut="wipe", xf=0.45, wipe_dir=-1, scene="x42_court", mood="x42_morning", **{"from": r(E[1] + .2)},
     cam="{z: [1.45, 1.0], x: [420, 540], y: [1420, 1250]}",
     chars=wide_cast,
     do="[woman look start end x=-6 y=6, jsit look start end x=8, simon look start end x=-6, isaiah look start end x=-6]",
     fx=f"[{SUN}, {MOTES}]",
     sfx=f"[x42_clack {r(E[1] + .45)} -6, syn_taiko {r(E[1] + .45)} -14, x32_murmur {r(S[2])} -24]")
# ---- 3: who is missing: the woman alone, a dashed empty outline beside her (Leviticus 20:10 names both)
shot(id="missing", cut="wipe", xf=0.45, scene="x42_court_cu", mood="x42_morning", **{"from": r(S[3] - .35)},
     cam="{z: [1.25, 1.45], x: [560, 600], y: [1480, 1520]}",
     chars="{ghost: [800, 1960, 1], woman: [420, 1990, 1.25]}",
     do="[woman look start end x=-6 y=8]",
     fx=f"[motes start end x=1300 y=1200 n=10 color=#fff6d0]",
     sfx=f"[syn_swish {r(S[3] - .45)} -16, x24_shimmer {r(wt('missing'))} -12, syn_hit {r(wt('named') - .1)} -14]")
# ---- 4: the trap: Jesus seated, close; two strike-through callouts (LET HER GO / STONE HER)
shot(id="trap", cut="wipe", xf=0.45, wipe_dir=-1, scene="x42_court_cu", mood="x42_morning", **{"from": r(S[4] - .4)},
     cam="{z: [1.5, 1.75], x: [540, 540], y: [1430, 1390]}",
     chars="{glowsm: [540, 1700, 1], jsit: [540, 2140, 1.9]}",
     do="[jsit look start end x=-4 y=2]",
     fx=f"[motes start end x=-220 y=1200 n=8 color=#fff6d0]",
     sfx=f"[syn_swish {r(S[4] - .5)} -16, syn_heartbeat {r(S[4] + 1.0)} -16, syn_hit {r(wt('breaks'))} -12, syn_impact {r(wt('finished'))} -10]")
# ---- 5a: he bends down (kneeling pose), the accusers stand over him
kneel_cast = "{dust: [430, 1802, 1], jwrite: [380, 1800, 1.15], simon: [770, 1760, .95, -1], isaiah: [940, 1740, .9, -1]}"
shot(id="bends", cut="wipe", xf=0.45, scene="x42_court", mood="x42_morning", **{"from": r(S[5] - .35)},
     cam="{z: [1.2, 1.4], x: [560, 520], y: [1420, 1500]}",
     chars=kneel_cast,
     do="[simon look start end x=-6 y=6, isaiah look start end x=-6 y=6]",
     fx=f"[{SUN}]",
     sfx=f"[syn_swish {r(S[5] - .45)} -16, x40_rustle {r(wt('bends'))} -14]")
# ---- 5b + WORDLESS 1: macro on the finger in the dust; then (6) the men glance, a stone shifts, wind lifts the dust
t_macro = r(wt("dirt") - .5)
shot(id="dust", cut="wipe", xf=0.4, scene="x42_court", mood="x42_morning", **{"from": t_macro},
     cam="{z: [2.6, 2.95], x: [440, 470], y: [1740, 1755], handheld: 0.4}",
     chars="{dust: [430, 1802, 1], jwrite: [380, 1800, 1.15]}",
     do=f"[jwrite move start {r(E[5] + 2.2)} x=398 e=inout]",
     fx=f"[dust {r(t_macro + .4)} x=440 y=1800, dust {r(E[5] + 1.0)} x=470 y=1800]",
     sfx=f"[x40_rustle {r(t_macro + .3)} -16, syn_wind {r(E[5] + .2)} -14]")
t_gl = r(E[5] + 2.4)
shot(id="glance", cut="wipe", xf=0.45, wipe_dir=-1, scene="x42_court_cu", mood="x42_morning", **{"from": t_gl},
     cam="{z: [1.35, 1.45], x: [500, 640], y: [1500, 1480]}",
     chars="{nathan: [560, 1800, 1.0, -1], simon: [360, 1900, 1.2], isaiah: [740, 1900, 1.2, -1], judah: [930, 2010, 1.25, -1], st2: [828, 1722, 1]}",
     do=f"[simon look {r(t_gl + .4)} end x=8, isaiah look {r(t_gl + .9)} end x=-8, nathan look {r(t_gl + .2)} end x=-4 y=6, "
        f"st2 move {r(t_gl + 1.6)} {r(t_gl + 1.9)} y=1712 e=out, st2 move {r(t_gl + 2.6)} {r(t_gl + 2.9)} y=1722 e=inout]",
     fx=f"[wind {r(t_gl + .6)} end s=1.3, dust {r(t_gl + .8)} x=600 y=2000]",
     sfx=f"[syn_wind {r(t_gl + .2)} -14, x38_grip {r(t_gl + 1.6)} -14]")
# ---- 6: they keep pushing (they lean in), he stands
shot(id="push", cut="wipe", xf=0.45, scene="x42_court", mood="x42_morning", **{"from": r(S[6] - .45)},
     cam="{z: [1.05, 1.25], x: [520, 470], y: [1300, 1380]}",
     chars="{dust: [350, 1762, 1], jwrite: [300, 1760, 1.0], nathan: [920, 1640, .8, -1], woman: [520, 1780, .72], "
           "simon: [700, 1740, .92, -1], isaiah: [860, 1730, .9, -1]}",
     do=f"[simon lean {r(S[6])} {r(wt('stands'))} deg=-7, isaiah lean {r(S[6] + .2)} {r(wt('stands'))} deg=-7, nathan lean {r(S[6] + .4)} {r(wt('stands'))} deg=-6, "
        f"woman look start end x=-6 y=6]",
     fx=f"[{SUN}]",
     sfx=f"[syn_swish {r(S[6] - .55)} -16, x32_murmur {r(S[6])} -18, syn_riser {r(wt('stands') - .6)} -14]")
# ---- 7: THE TURN. Low angle as Jesus stands; beam + glow; music dips (pre-dipped bed)
shot(id="turn", cut="flash", xf=0, scene="x42_court_cu", mood="x42_glory", **{"from": r(wt("stands") + .55)},
     cam="{z: [1.55, 1.75], x: [540, 540], y: [1560, 1470]}",
     chars="{glow: [540, 1750, 1], jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[7])} {r(E[7])}, jesus look start end y=4]",
     fx=f"[beam start end x=540 y=-200 len=2300 w0=240 w1=900 angle=0 op=.55 motes=14 color=#fff3c8, glow start end x=540 y=1180 r=380 color=#fff6d8, {MOTES}]",
     sfx=f"[syn_drone {r(S[7] - .9)} -12, syn_cymbal {r(S[7] - .8)} -16]")
# ---- 8 + WORDLESS 2: he writes again; then the wide court: stones drop and they leave, oldest first
shot(id="again", cut="wipe", xf=0.45, scene="x42_court", mood="x42_morning", **{"from": r(S[8] - .35)},
     cam="{z: [1.45, 1.6], x: [520, 480], y: [1540, 1580]}",
     chars=kneel_cast,
     do="[simon look start end x=-6 y=6, isaiah look start end x=-6 y=6]",
     fx="[dust start x=440 y=1800]",
     sfx=f"[syn_swish {r(S[8] - .45)} -16, x40_rustle {r(S[8] + .4)} -16]")
leave = {"nathan": (700, 1690, .82, (633, 1495), 0.0), "simon": (830, 1705, .82, (748, 1527), 1.3),
         "judah": (770, 1600, .7, (713, 1439), 2.5), "isaiah": (950, 1685, .8, None, 3.3),
         "daniel": (890, 1590, .68, None, 3.9), "benjamin": (1010, 1600, .66, None, 4.4)}
st_for = {"nathan": "st1", "simon": "st3", "judah": "st4"}
order = ["daniel", "benjamin", "judah", "nathan", "simon", "isaiah"]       # back row first
ch, do, sfx = ["dust: [300, 1702, 1]", "jwrite: [255, 1700, .88]", "woman: [520, 1730, .8]"], [], []
for n in order:
    x, y, s, hand, dt = leave[n]
    ch.append(f"{n}: [{x}, {y}, {s}, -1]")
for n in order:
    x, y, s, hand, dt = leave[n]
    t0 = t_w2 + .4 + dt
    if hand:
        st = st_for[n]
        ch.append(f"{st}: [{hand[0]}, {hand[1]}, 1]")
        do.append(f"{st} move {r(t0)} {r(t0 + .35)} y={y + 6} e=in")
        sfx.append(f"thud {r(t0 + .33)} -6")
        t0 += .5
    do += [f"{n} turn {r(t0)} {r(t0 + .01)}", f"{n} walk {r(t0 + .15)} {r(t0 + 2.9)} style=tired",
           f"{n} move {r(t0 + .15)} {r(t0 + 2.9)} x=1460 e=lin"]
    sfx.append(f"x24_steps {r(t0 + .2)} -20")
shot(id="leave", cut="wipe", xf=0.45, wipe_dir=-1, scene="x42_court", mood="x42_morning", **{"from": t_w2},
     cam="{z: [1.1, 1.0], x: [610, 560], y: [1360, 1250]}",
     chars="{" + ", ".join(ch) + "}",
     do="[" + ", ".join(do + ["woman look start end x=-6 y=6"]) + "]",
     fx=f"[{SUN}]",
     sfx="[" + ", ".join(sfx + [f"syn_heartbeat {r(t_w2 + .2)} -18"]) + "]")
# ---- 9: the empty court, light warming; the two of them and the dropped stones
stones_floor = "st1: [640, 1712, 1], st3: [790, 1722, 1], st4: [720, 1690, 1]"
shot(id="empty", cut="wipe", xf=0.45, scene="x42_court_warm", mood="x42_warm", **{"from": r(S[9] - .4)},
     cam="{z: [1.25, 1.02], x: [460, 540], y: [1420, 1260]}",
     chars="{dust: [300, 1702, 1], jwrite: [255, 1700, .88], woman: [520, 1730, .8], " + stones_floor + "}",
     do="[woman look start end x=-6 y=6]",
     fx=f"[rays start end x=760 y=520, {MOTES}]",
     sfx=f"[syn_swish {r(S[9] - .5)} -16, x24_birds {r(S[9])} -20]")
# ---- 10: Jesus stands; eye-level two-shot
shot(id="where", cut="wipe", xf=0.45, wipe_dir=-1, scene="x42_court_warm", mood="x42_warm", **{"from": r(S[10] - .5)},
     cam="{z: [1.3, 1.42], x: [520, 540], y: [1480, 1500]}",
     chars="{jesus: [320, 1920, 1.3], woman: [730, 1940, 1.05], st1: [930, 1960, 1.4]}",
     do=f"[jesus talk {r(S[10])} {r(E[10])}, jesus look start end x=6 y=4, woman look start end x=-6 y=4]",
     fx=f"[rays start end x=760 y=520, motes start end x=1300 y=1100 n=10 color=#fff6d0]",
     sfx=f"[syn_swish {r(S[10] - .55)} -16]")
# ---- 11: her face, eyes lifting
shot(id="nomanlord", cut="dip", xf=0.5, scene="x42_court_cu_warm", mood="x42_warm", **{"from": r(S[11] - .75)},
     cam="{z: [1.9, 2.15], x: [590, 600], y: [1720, 1690], handheld: 0.5}",
     chars="{woman: [540, 2250, 2.0]}",
     do=f"[woman look start {r(S[11] - .1)} x=-4 y=8, woman look {r(S[11] - .1)} end x=-6 y=-6, woman talk {r(S[11])} {r(E[11])}]",
     fx="[motes start end x=1300 y=1300 n=8 color=#fff6d0]",
     sfx=f"[x24_hush {r(S[11] - .6)} -18]")
# ---- 12: PAYOFF. Neither do I condemn thee: gold light, sparkles; he holds out his hand
shot(id="neither", cut="flash", xf=0, scene="x42_court_warm", mood="x42_glory", **{"from": r(S[12] - .45)},
     cam="{z: [1.35, 1.55], x: [540, 560], y: [1520, 1560]}",
     chars="{glow: [420, 1880, 1], jesus: [370, 1960, 1.35], woman: [740, 1980, 1.02]}",
     do=f"[jesus talk {r(S[12])} {r(E[12])}, jesus look start end x=6 y=4, woman look start end x=-6 y=-4, jesus point {r(E[12] + .1)} end arm=A]",
     fx=f"[beam start end x=420 y=-200 len=2300 w0=200 w1=820 angle=-4 op=.55 motes=14 color=#fff3c8, glow start end x=420 y=1300 r=360 color=#fff3c0, "
        f"sparkle {r(wt('condemn', k=12) + .1)} x=760 y=1580, sparkle {r(wt('go', k=12))} x=620 y=1360, sparkle {r(E[12] + .2)} x=860 y=1700, {MOTES}]",
     sfx=f"[syn_bell {r(S[12] - .3)} -10, syn_sparkle {r(wt('condemn', k=12))} -14, syn_bell_low {r(E[12] + .2)} -12]")
# ---- 13: she stands and walks out through the sunlit gate, past the dropped stones
shot(id="free", cut="wipe", xf=0.5, scene="x42_gate", mood="x42_warm", **{"from": r(S[13] - .5)},
     cam="{z: [1.12, 1.2], x: [520, 600], y: [1400, 1430]}",
     chars="{jesus: [270, 1800, 1.0], st1: [640, 1832, 1], st3: [880, 1820, 1], st4: [1040, 1840, 1], wstand: [420, 1810, 1.0]}",
     do=f"[jesus look start end x=6, wstand look start {r(S[13] + 1.2)} x=-6, wstand walk {r(S[13] + 1.4)} {r(E[13] - .2)} style=normal, "
        f"wstand move {r(S[13] + 1.4)} {r(E[13] - .2)} x=1380 e=lin]",
     fx=f"[beam start end x=930 y=300 len=1500 w0=160 w1=620 angle=8 op=.5 motes=12 color=#fff3c8, glow start end x=930 y=1000 r=300 color=#fff4c8 layer=mid, {MOTES}]",
     sfx=f"[syn_swish {r(S[13] - .6)} -16, x24_steps {r(S[13] + 1.5)} -18, x24_birds {r(S[13])} -20, syn_riser {r(wt('walked') - 1.0)} -14]")
# ---- card
shot(id="verse", cut="wipe", xf=0.5, scene="x42_card", mood="x42_glory", **{"from": t_verse},
     cam="{z: [1.05, 1.15], x: [540, 560], y: [1100, 1060]}",
     fx="[rays start end x=540 y=1180, motes start end x=-220 y=900 n=14 color=#fff3d0, motes start end x=1300 y=900 n=14 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_verse + .2)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/neither.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/neither.yaml: end {end} s, verse {t_verse}")
