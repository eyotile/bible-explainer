#!/usr/bin/env python3
"""x40-hem "If I May Touch But His Clothes" (Mark 5:25-34; Peter and the second Jesus line from Luke 8:45-46).

Writes svg/hem.yaml from work/lines.json (14 spoken lines, order below). Every time is anchored to the lines, so new audio
only needs `python3 work/make_yaml.py` and a build.
   0 narr  hook: twelve years            7 narr  healed
   1 narr  doctors, money, worse         8 jesus Who touched my clothes? (Mk 5:30)
   2 narr  unclean                       9 peter Master, the multitude... (Lk 8:45)
   3 narr  heard of Jesus, the crowd    10 jesus Somebody hath touched me... (Lk 8:46)
   4 woman If I may touch... (Mk 5:28)  11 narr  looking around; she fell at his feet
   5 narr  She came up behind him.      12 jesus Daughter, thy faith... go in peace (Mk 5:34)
   6 woman (echo, whispered) Mk 5:28    13 narr  Twelve years unclean... Daughter.
usage: python3 work/make_yaml.py [--fake] [--gain DB] [--standin]
  --fake     estimate line times from the script (for layout work before the voices exist)
  --standin  use the x30 woman puppets until woman_hem / woman_hem_reach exist
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
FAKE = "--fake" in sys.argv
STANDIN = "--standin" in sys.argv
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -3

TEXT = [("narr", "Twelve years. Every doctor. Every coin. Gone."),
        ("narr", "She had been bleeding for twelve years. Many doctors, all her money, and she only grew worse."),
        ("narr", "Under the Law, she was unclean. Whoever touched her became unclean too."),
        ("narr", "Then she heard about Jesus. And a great crowd was pressing in around him."),
        ("woman", "If I may touch but his clothes, I shall be whole."),
        ("narr", "She came up behind him."),
        ("woman", "If I may touch but his clothes, I shall be whole."),
        ("narr", "Straight away, the bleeding stopped. She felt it. She was healed."),
        ("jesus", "Who touched my clothes?"),
        ("peter", "Master, the multitude throng thee and press thee, and sayest thou, Who touched me?"),
        ("jesus", "Somebody hath touched me: for I perceive that virtue is gone out of me."),
        ("narr", "He kept looking around. Trembling, she fell at his feet, and told him the whole truth."),
        ("jesus", "Daughter, thy faith hath made thee whole; go in peace."),
        ("narr", "Twelve years unclean. She reached for the edge of his clothes, and he called her: Daughter.")]
# pause AFTER each line (s): the wordless reach sits after line 5, the held touch after line 6, the turn after 7
PAUSE = [0.9, 0.6, 0.7, 0.8, 0.9, 3.2, 2.0, 1.1, 0.9, 0.8, 1.0, 0.9, 1.6, 0.0]

if FAKE:
    rate = {"narr": 13.5, "woman": 10.0, "jesus": 11.0, "peter": 12.5}
    L, t = [], 0.15
    for k, ((who, tx), pz) in enumerate(zip(TEXT, PAUSE)):
        d = len(tx) / rate[who] + (1.2 if k == 0 else 0)
        L.append({"k": k, "who": who, "s": round(t, 2), "e": round(t + d, 2), "text": tx})
        t += d + pz
else:
    L = json.load(open(P / "work/lines.json"))
assert len(L) == 14, f"expected 14 lines, got {len(L)}"
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]
mid = lambda k, f=.5: r(S[k] + (E[k] - S[k]) * f)

t_title = r(S[1] - .5)
t_reach = r(S[5] - .3)            # the low street-level shot: from "She came up behind him" through the touch and the healing
t_touch = r(E[6] + .55)           # her fingers reach the hem
t_turn = r(S[8] - .45)            # whip to Jesus: he stops
t_kneel = mid(11, .5)             # "she fell at his feet"
t_verse = r(E[13] + 1.2)
end = r(t_verse + 4.4)

Y = []
w = Y.append
w('title: "If I May Touch But His Clothes (Mark 5)"')
w("out: build_fake" if FAKE else "out: build")
w("motion_preset: cinematic")
if FAKE:   # silent stand-in narration + a word-timed transcript spread over the estimated lines
    import subprocess
    (P / "work/test").mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(end + 1), str(P / "work/test/fake_vo.wav")], check=True)
    words = []
    for l in L:
        ws = l["text"].split(); d = (l["e"] - l["s"]) / len(ws)
        words += [{"w": x, "s": r(l["s"] + i * d), "e": r(l["s"] + (i + 1) * d), "p": .9, "who": l["who"]} for i, x in enumerate(ws)]
    (P / "work/test/fake_tx.json").write_text(json.dumps({"source": "fake", "duration": end, "words": words}))
    w(f"narration: {{file: ../work/test/fake_vo.wav, transcript: ../work/test/fake_tx.json, from: 0, to: {r(end - .2)}, lipsync: none}}")
else:
    w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(end - .2)}, lipsync: toon}}")
w("caption_style: story")
w("caption_words: 8")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["Twelve", "Gone", "worse", "unclean", "Jesus", "whole", "healed", "touched", "virtue", "Trembling", "Daughter", "peace"]')
w("music:")
w("  file: ../assets/gen/music_a.mp3" if (P / "assets/gen/music_a.mp3").exists() and not FAKE else
  '  synth: ["0 hook_minor 0.8", "%s tears 0.8", "%s dread 0.75", "%s promise 0.8", "%s tender 0.75", "%s rise 0.9", "%s glory 1.0", "%s tense 0.75", "%s tender 0.85", "%s glory 1.0"]'
  % (r(S[1]), r(S[2]), r(S[3]), r(S[4]), t_reach, r(t_touch - .4), t_turn, r(S[12]), r(S[13])))
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 4")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.6, ease: smooth}")
w("camera: {ease: carry, live: 3}")
w("motion: {leaks: 0.3}")
w(f"tail: {r(end - (E[13] + .3))}")
w('meta: {outcome: "A woman sick for twelve years touches the hem of Jesus in the crowd, is healed, and he calls her Daughter", '
  'setting: "A bright, crowded Galilee street by the lake, mid-morning", hook: "Twelve years. Every doctor. Every coin. Gone."}')
w("log:")
w('  scripture: "Mark 5:25-34 KJV (Peter and the second Jesus line from Luke 8:45-46, KJV). Spoken word for word: Mark 5:28 (the woman, twice: '
  'Mark says she kept saying it), Mark 5:30b, Luke 8:45b (Peter), Luke 8:46, Mark 5:34 trimmed at peace. Narrator paraphrases Mark 5:25-27, '
  'Lev 15:19,25 (unclean), Mark 5:29, 5:32-33. Verse card: Mark 5:34 in full."')
w('  format: "user standard (Dec 19): ~1:30, narrator voice-over plus lip-synced characters, bright colourful street, verse card end, cinematic motion preset."')
w("cast:")
w("  jesus: {puppet: jesus}")
w("  peter: {puppet: peter}")
w(f"  woman: {{puppet: {'woman_alabaster' if STANDIN else 'woman_hem'}}}")
w(f"  reach: {{puppet: {'woman_alabaster_kneel' if STANDIN else 'woman_hem_reach'}}}")
w("  back: {prop: x40_crowd, n: 9, w: 1900, s: .5, seed: 3, face_x: 560}")
w("  midl: {prop: x40_crowd, n: 2, w: 420, s: .7, seed: 8, face_x: 600}")
w("  midr: {prop: x40_crowd, n: 2, w: 420, s: .7, seed: 9, face_x: 500}")
w("  front: {prop: x40_crowd, n: 4, w: 1500, s: .8, seed: 7, face_x: 540}")
w("  fg: {prop: x40_crowd_fg, n: 3, w: 1500, s: 1.7, seed: 5}")
w("  fg2: {prop: x40_crowd_fg, n: 2, w: 1200, s: 1.9, seed: 12, blur: 11}")
w("  glow: {prop: x40_glow, r: 360}")
w("  glowsm: {prop: x40_glow, r: 150, cy: 0}")


def co(fx, text, a, b, y, size=None, color="gold", **kw):
    extra = "".join(f", {k}: {v}" for k, v in kw.items())
    sz = f", size: {size}" if size else ""
    w(f'  - {{fx: {fx}, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}{sz}, color: {color}{extra}}}')


def label(text, a, b):
    co("fade", text, a, b, 150, 36)


w("callouts:")
# hook: kinetic stamps on the four beats (sizes keep len*0.85*size*peak <= 980)
co("stamp", "12 YEARS", S[0] + .1, S[0] + 1.35, 250, 76, "cream")
co("stamp", "EVERY DOCTOR", mid(0, .3), mid(0, .55), 360, 52, "cream")
co("stamp", "EVERY COIN", mid(0, .55), mid(0, .8), 460, 60, "gold")
co("slam", "GONE.", mid(0, .82), E[0] + .45, 330, 90, "red")
# title card after the hook
co("grow", "THE HEM", t_title, t_title + 2.8, 470, 112, "gold")
co("rise", "OF HIS GARMENT", t_title + .35, t_title + 2.8, 610, 64, "cream")
co("stamp", "SPENT ALL", mid(1, .58), E[1] - .05, 420, 72, "gold")
co("slam", "WORSE", mid(1, .86), E[1] + .5, 560, 80, "red")
co("stamp", "UNCLEAN", mid(2, .2), E[2] + .3, 420, 84, "red")
label("MARK 5:28 · KJV", S[4], E[4] + .5)
co("words", "If I may touch but his clothes, I shall be whole.", S[4], E[4] + .5, 420, None, '"#ffffff"')
co("grow", "THE HEM", r(t_touch - .3), r(t_touch + 1.6), 420, 100, "gold")
co("slam", "HEALED", mid(7, .82), E[7] + .5, 420, 88, "gold")
label("MARK 5:30 · KJV", S[8], E[8] + .4)
label("LUKE 8:45 · KJV", S[9], E[9] + .3)
label("LUKE 8:46 · KJV", S[10], E[10] + .4)
co("grow", "VIRTUE", mid(10, .7), E[10] + .5, 420, 84, "gold")
label("MARK 5:34 · KJV", S[12], E[12] + .5)
co("words", "Daughter, thy faith hath made thee whole; go in peace.", S[12], E[12] + .5, 420, None, '"#ffffff"')
co("grow", "DAUGHTER", mid(13, .84), E[13] + .6, 380, 110, "gold")
w(f'  - {{fx: fade, text: "Daughter, thy faith hath made thee whole; go in peace, and be whole of thy plague.", label: "MARK 5:34 · KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 640, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


WIDE = "{crowdset}"
FACE_W = "{z: [1.8, 1.95], y: [1240, 1220]}"       # her waist-up close-up (puppet at 540, 2330, 2.2)
FACE = "{z: [2.0, 2.12], y: [1170, 1150]}"          # waist-up close-up of a puppet at (540, 2080, 1.85)
crowd_wide = "back: [560, 1540, 1], midl: [250, 1700, 1], midr: [880, 1700, 1], glow: [560, 1740, 1], jesus: [560, 1740, .9], peter: [800, 1760, .86]"

# ---- 0: hook, her weary face at the edge of the street
shot(id="hook", scene="x40_close", mood="x40_morning", cut="hard", **{"from": 0},
     cam="{z: [1.7, 2.05], y: [1170, 1140]}",
     chars="{woman: [540, 2330, 2.2]}",
     do="[woman sad start end, woman look start end x=6 y=3]",
     fx="[motes start end x=-220 y=1100 n=8 color=#ffffff]",
     sfx=f"[syn_impact {r(S[0] + .1)} -10, syn_hit {mid(0, .3)} -14, syn_hit {mid(0, .55)} -14, syn_taiko {mid(0, .82)} -8, x40_crowd 0 -30]")
# ---- 1: title over the street; she stands alone at its edge
shot(id="street", scene="x40_street", mood="x40_morning", **{"from": r(S[1] - .6)},
     cam="{z: [1.0, 1.18], x: [540, 470], y: [880, 1120]}",
     chars="{back: [640, 1540, 1], midr: [860, 1720, 1], woman: [210, 1820, .9]}",
     do="[woman sad start end, woman look start end x=8 y=2]",
     fx="[motes start end x=540 y=900 n=10 color=#ffffff, rays start end x=860 y=180]",
     sfx=f"[syn_whoosh {r(S[1] - .7)} -14, syn_cymbal {t_title} -16, x40_crowd {r(S[1] - .6)} -24, syn_hit {mid(1, .58)} -14, syn_impact {mid(1, .86)} -12]")
# ---- 2: unclean; the crowd passes by her (camera pans across the passers)
shot(id="unclean", scene="x40_low", mood="x40_morning", cut="push", xf=0.5, **{"from": r(S[2] - .35)},
     cam="{z: [1.5, 1.65], x: [420, 520], y: [1420, 1400]}",
     chars="{woman: [430, 1800, 1.0], fg: [1300, 2640, 1], fg2: [-200, 2700, 1]}",
     do=f"[woman sad start end, woman look start end x=4 y=6, fg move start end x=-900 e=lin, fg2 move start end x=700 e=lin]",
     sfx=f"[syn_toll {mid(2, .2)} -12, syn_heartbeat {mid(2, .5)} -16, x40_crowd {r(S[2] - .35)} -22]")
# ---- 3: Jesus in the press of the crowd
shot(id="crowd", scene="x40_street", mood="x40_morning", **{"from": r(S[3] - .45)},
     cam="{z: [1.0, 1.32], x: [540, 560], y: [1000, 1330]}",
     chars="{" + crowd_wide + ", front: [540, 2100, 1]}",
     do="[jesus look start end x=-4 y=2, peter look start end x=-8 y=1]",
     fx="[dust start x=560 y=1760, motes start end x=540 y=900 n=10 color=#fff6c8]",
     sfx=f"[syn_swish {r(S[3] - .5)} -16, syn_steps {r(S[3])} -18, x40_crowd {r(S[3] - .45)} -16]")
# ---- 4: her whisper; focus racks off her to the street behind, toward him
shot(id="whisper", scene="x40_close", mood="x40_morning", **{"from": r(S[4] - .5)},
     cam="{z: [1.85, 2.15], y: [1230, 1190], handheld: 0.5}",
     chars="{woman: [540, 2330, 2.2]}",
     do=f"[woman talk {r(S[4])} {r(E[4])}, woman look start end x=9 y=1]",
     dof=f"{{rack: [1.0, 0.5], at: [{r(S[4] + .3)}, {r(E[4])}]}}",
     fx="[motes start end x=1300 y=1000 n=8 color=#ffffff]",
     sfx=f"[syn_riser {mid(4, .4)} -18, x40_crowd {r(S[4] - .5)} -26]")
# ---- 5-7: the reach (wordless, slow): street level through the press, the hand to the hem, the light, her face
shot(id="reach", scene="x40_low", mood="x40_morning", cut="whip", **{"from": t_reach},
     cam=f"{{z: [1.55, 2.6], x: [520, 610], y: [1500, 1560]}}",
     chars="{glowsm: [760, 1700, 1], jesus: [860, 1760, 1.05], reach: [420, 1790, 1.0], fg: [520, 2620, 1], fg2: [1500, 2700, 1]}",
     do=(f"[reach look start end x=8 y=-6, reach lean start {t_touch} deg=8, reach talk {r(S[6])} {r(E[6])}, "
         f"fg move start {r(t_touch)} x=-420 e=lin, fg2 move start {r(t_touch)} x=-300 e=lin, jesus look start end x=8 y=0, "
         f"reach happy {r(t_touch + .8)} end]"),
     fx=(f"[sparkle {r(t_touch)} x=740 y=1700, bloom {r(t_touch)} {r(E[7] + .6)} x=740 y=1680 r=320, rays {r(t_touch + .1)} end x=740 y=1600, "
         f"motes {r(t_touch)} end x=740 y=1600 n=14 color=#fff3cf]"),
     sfx=(f"[syn_whoosh {r(t_reach - .2)} -10, syn_heartbeat {r(S[5] + .4)} -12, syn_heartbeat {r(E[5] + 1.4)} -12, x40_rustle {r(E[5] + .5)} -18, "
          f"x24_shimmer {r(t_touch - .1)} -8, syn_bell {r(t_touch + .05)} -10, syn_sparkle {mid(7, .7)} -14]"))
shot(id="healed", scene="x40_close_warm", mood="x40_gold", cut="flash", xf=0.7, **{"from": r(S[7] - .2)},
     cam="{z: [2.0, 2.35], y: [1180, 1150]}",
     chars="{woman: [540, 2330, 2.2]}",
     do="[woman happy start end, woman look start end x=4 y=-4]",
     fx="[rays start end x=760 y=620, motes start end x=-220 y=1100 n=10 color=#fff3cf]")
# ---- 8: he stops (the punch beat: whip)
shot(id="stop", scene="x40_close", mood="x40_morning", cut="whip", **{"from": t_turn},
     cam="{z: [1.9, 2.15], y: [1180, 1150]}",
     chars="{glow: [540, 1460, 1.1], jesus: [540, 2080, 1.85]}",
     do=f"[jesus look start {r(S[8] - .05)} x=-9 y=0, jesus look {r(S[8] - .05)} end x=9 y=1, jesus talk {r(S[8])} {r(E[8])}]",
     sfx=f"[syn_impact {r(t_turn + .05)} -8, x40_crowd {t_turn} -28]")
# ---- 9: Peter
shot(id="peter", scene="x40_close", mood="x40_morning", cut="hard", **{"from": r(S[9] - .35)},
     cam="{z: [1.95, 2.1], y: [1190, 1170], x: [560, 540]}",
     chars="{peter: [540, 2080, 1.85]}",
     do=f"[peter talk {r(S[9])} {r(E[9])}, peter look start end x=-8 y=1, peter nod {mid(9, .7)} {mid(9, .9)}]",
     sfx=f"[x40_crowd {r(S[9] - .35)} -24]")
# ---- 10: Jesus: virtue is gone out of me
shot(id="virtue", scene="x40_street", mood="x40_morning", cut="hard", **{"from": r(S[10] - .35)},
     cam="{z: [1.55, 1.8], x: [540, 545], y: [1240, 1200]}",
     chars="{back: [560, 1540, 1], glow: [540, 1780, 1.1], jesus: [540, 1780, 1.05], midr: [900, 1880, 1.1]}",
     do=f"[jesus talk {r(S[10])} {r(E[10])}, jesus look start end x=-6 y=2, jesus hand_chest {mid(10, .55)} {r(E[10] + .3)}]",
     fx=f"[bloom {mid(10, .6)} {r(E[10] + .4)} x=540 y=1100 r=420, sparkle {mid(10, .72)} x=480 y=1050]",
     sfx=f"[syn_bell_low {mid(10, .65)} -12, x40_crowd {r(S[10] - .35)} -24]")
# ---- 11: she comes out of the crowd, trembling
shot(id="comes", scene="x40_street", mood="x40_morning", cut="dip", xf=0.5, **{"from": r(S[11] - .35)},
     cam="{z: [1.15, 1.32], x: [540, 580], y: [1150, 1280]}",
     chars="{back: [600, 1540, 1], glow: [760, 1760, 1], jesus: [760, 1760, .95], woman: [180, 1790, .92], front: [380, 2150, 1]}",
     do=f"[woman walk {mid(11, .02)} {r(t_kneel - .1)} style=tired, woman move {mid(11, .02)} {r(t_kneel - .1)} x=520 e=inout, woman shiver start end, jesus look start end x=-8 y=2]",
     sfx=f"[x24_steps {mid(11, .05)} -16, syn_heartbeat {mid(11, .3)} -14, x40_crowd {r(S[11] - .35)} -22]")
# ---- 11b-12: at his feet; Daughter (the payoff warms and brightens)
shot(id="feet", scene="x40_street_warm", mood="x40_gold", cut="dip", xf=0.5, **{"from": r(t_kneel)},
     cam=f"{{z: [1.45, 1.75], x: [600, 640], y: [1350, 1280]}}",
     chars="{glow: [760, 1760, 1.2], jesus: [760, 1760, 1.05], reach: [430, 1800, 1.0]}",
     do=f"[reach look start end x=8 y=-8, jesus look start end x=-8 y=6, jesus talk {r(S[12])} {r(E[12])}, jesus welcome {r(E[12] + .1)} end]",
     fx=f"[rays {r(S[12])} end x=760 y=700, motes start end x=600 y=1200 n=12 color=#fff3cf]",
     sfx=f"[syn_swish {r(t_kneel - .1)} -18, thud {r(t_kneel + .15)} -16, syn_sparkle {mid(12, .2)} -16, syn_bell_low {r(E[12] + .2)} -14]")
# ---- 13: her face, lifted, called Daughter
shot(id="daughter", scene="x40_close_warm", mood="x40_gold", cut="dissolve", xf=0.7, **{"from": r(S[13] - .3)},
     cam="{z: [1.9, 2.25], y: [1200, 1150]}",
     chars="{woman: [540, 2330, 2.2]}",
     do="[woman happy start end, woman look start end x=4 y=-6]",
     fx="[rays start end x=760 y=620, motes start end x=-220 y=1100 n=10 color=#fff3cf, motes start end x=1300 y=1000 n=8 color=#ffe08a]",
     sfx=f"[syn_cymbal {mid(13, .7)} -16, syn_bell {mid(13, .86)} -10]")
# ---- verse card over the warm street
shot(id="verse", scene="x40_street_warm", mood="x40_gold", cut="dissolve", xf=0.8, **{"from": t_verse},
     cam="{z: [1.2, 1.0], x: [600, 560], y: [1400, 1000]}",
     chars="{glow: [700, 1760, 1.0], jesus: [700, 1760, .95], woman: [460, 1780, .9]}",
     do="[woman happy start end, woman look start end x=8 y=-2, jesus look start end x=-8 y=2]",
     fx="[rays start end x=860 y=180, motes start end x=540 y=900 n=12 color=#fff6c8]",
     sfx=f"[syn_swish {r(t_verse - .2)} -18, x24_shimmer {r(t_verse + .2)} -14]")

out = P / ("svg/hem_fake.yaml" if FAKE else "svg/hem.yaml")
out.write_text("\n".join(Y) + "\n")
if FAKE:
    (P / "work/fake_lines.json").write_text(json.dumps(L, indent=1))
print(f"wrote {out}: end {end} s, touch {t_touch}, kneel {t_kneel}, verse {t_verse}")
