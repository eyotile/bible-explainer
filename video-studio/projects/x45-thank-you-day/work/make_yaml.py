#!/usr/bin/env python3
"""x45 "Thank You Day" (CT3 flow): writes svg/thanks.yaml from work/lines.json + work/vo_tx.json (6 Kai lines).

  hook  bedroom, morning: Kai asleep (kai_bed), slow push-in, birds. No voice.
  0 kai  Morning, Lord. Thank You.        kai_wake sits up in the same bed (wipe), window beam
  1 kai  Thank You for this.              kitchen, tap running, counter hides his hands
  2 kai  ...Still. Thank You.             desk (kai_sit + laptop), typed italic *stressed*
  3 kai  Thank You for breath.            park, mid-curl (kai_dumbbell), Jesus standing by (wipe in)
  4 kai  Thank You for being here.        dinner: kai_sit (head bowed = grace) and Jesus across, table hides seats; warm glow
  5 kai  Thank You. For all of it.        bedroom at dusk, lamp lit, Kai sitting up, Jesus sitting on the far side of the bed
  card   the opening frame again (kai_bed, morning; wipe) + GOLD verse card 1 Thessalonians 5:18 -> loops to the start
No arm acts (user rule Jan 1): rig2: false; gestures only from drawn poses. Jesus = jesus_still / jesus_sit_bed.
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
T = json.load(open(P / "work/vo_tx.json"))
W, DUR = T["words"], T["duration"]
assert len(L) == 6, len(L)
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -15.0
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]

c_wake = 1.1
c_kit = r(E[0] + .42)
c_desk = r(E[1] + .45)
c_park = r(E[2] + .42)
c_dine = r(E[3] + .45)
c_dusk = r(E[4] + .45)
c_card = r(E[5] + .6)
end = r(DUR)

Y = []
w = Y.append
w('title: "Thank You Day"')
w("motion_preset: cinematic")
w("rig2: false")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[5] + .3)}}}")
w("caption_style: story")
w("caption_words: 8")
w("grain: false")
w("twos: false")
w('emph: ["Still", "breath", "here", "all"]')
w("music:")
w("  file: ../assets/music_bed.wav")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.45, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 1.0, handheld_cu: 0.7}")
w("secondary: {breath: 1.0, sway: 1.0, nod: 0.35}")
w("motion: {leaks: 0.25}")
w(f"tail: {r(end - E[5] - .3)}")
w('meta: {outcome: "A young man thanks God all through one ordinary day (waking, washing at the sink, a stressful moment at the laptop, a workout, '
  'dinner, bedtime); Jesus is quietly present in the ordinary places; the day ends where it began, asleep in bed, under 1 Thessalonians 5:18", '
  'setting: "A sunny bedroom, a bright kitchen, a small study, a park under blue sky, a warm dining room at evening, the bedroom at dusk", '
  'hook: "Kai asleep in bed wakes up smiling"}')
w("log:")
w('  scripture: "Verse card 1 Thessalonians 5:18 (KJV, full verse, checked with tools/verse.py). No Bible character speaks; Kai is an original modern '
  'character speaking plain English."')
w('  format: "One-voice gratitude reel, ~22 s, loops (flow of a viral whole-day-of-thank-yous reel; lines, characters and art are ours). '
  'Cinematic preset, reel look, rig2 false (no moving arms): sleeping, waking, sitting and the dumbbell curl are drawn poses."')

cast = {
    "bed": "{puppet: kai_bed}", "wake": "{puppet: kai_wake}", "kai": "{puppet: kai}", "ksit": "{puppet: kai_sit}",
    "curl": "{puppet: kai_dumbbell}", "jesus": "{puppet: jesus_still}", "jsit": "{puppet: jesus_sit_bed}",
    "stand": "{prop: x45_nightstand}", "lamp": "{prop: x45_nightstand, lit: 1}",
    "counter": "{prop: x45_counter, w: 1000, h: 380, tap: 170, dir: -1}", "water": "{prop: x45_water, len: 150}",
    "desk": "{prop: x45_desk, w: 820, h: 290, laptop: -200}",
    "table": "{prop: x45_table, w: 900, h: 300, plates: [-215, 215]}",
    "shade": "{prop: x45_shade, w: 460, h: 96, color: '#5e3a40'}",
}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")

w("callouts:")
w(f'  - {{fx: type, text: "stressed", key: "stressed", key_color: "#ffb0a0", italic: true, cursor: false, from: {r(c_desk + .3)}, to: {r(c_park - .6)}, '
  f'y: 330, size: 92, color: white}}')
w(f'  - {{fx: fade, text: "In every thing give thanks: for this is the will of God in Christ Jesus concerning you.", '
  f'label: "1 THESSALONIANS 5:18 \u00b7 KJV", label_color: cream, wrap: true, from: {r(c_card + .45)}, to: {r(end - .1)}, y: 560, size: 66, color: gold}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


BED = "bed: [540, 1830, 1.2]"
WAKE = "wake: [540, 1830, 1.2]"
MORN_FX = "beam start end x=330 y=330 len=2000 w0=200 w1=700 angle=-14 op=.45 motes=12 color=#fff3c8, motes start end x=-220 y=1000 n=8 color=#fff6d8"
HOOK_CAM = "{z: [1.42, 1.58], x: [505, 480], y: [1470, 1480]}"

# ---- hook: asleep, slow push-in, birds (no voice until 1.3 s)
shot(id="hook", scene="x45_bed_morn", mood="x45_morn", cut="hard",
     cam=HOOK_CAM,
     chars=f"{{stand: [1040, 1765, 1], {BED}}}",
     fx=f"[{MORN_FX}]",
     sfx="[x24_birds 0 -20]")
# ---- 0 wakes, sits up in the same bed: wipe (same set)
shot(id="wake", cut="wipe", xf=0.35, scene="x45_bed_morn", mood="x45_morn", **{"from": c_wake},
     cam="{z: [1.5, 1.62], x: [470, 460], y: [1420, 1400], handheld: 0.6}",
     chars=f"{{stand: [1040, 1765, 1], {WAKE}}}",
     do=f"[wake talk {r(S[0])} {r(E[0])}, wake happy {r(E[0] - .2)} end, wake look start end x=3 y=-1]",
     fx=f"[{MORN_FX}]",
     sfx=f"[syn_swish {r(c_wake - .1)} -22, x24_birds {c_wake} -24]")
# ---- 1 kitchen, tap running, the counter hides his hands
shot(id="kitchen", cut="whip", xf=0.3, scene="x45_kitchen", mood="x45_day", **{"from": c_kit},
     cam="{z: [1.5, 1.64], x: [560, 555], y: [1180, 1170]}",
     chars="{kai: [500, 1700, 1.25], counter: [540, 1715, 1], water: [612, 1340, 1]}",
     do=f"[kai talk {r(S[1])} {r(E[1])}, kai look start end x=2 y=4, kai happy {r(E[1] - .1)} end, water shiver start end]",
     fx="[glow start end x=660 y=680 r=160 color=#fff6d8 layer=far, motes start end x=1300 y=900 n=8 color=#fff6d8]",
     sfx=f"[syn_whoosh {r(c_kit - .1)} -20, x45_tap {r(c_kit + .05)} -18]")
# ---- 2 desk: stressed, and STILL thank You (laptop, typed italic label)
shot(id="desk", cut="whip", xf=0.3, scene="x45_study", mood="x45_soft", **{"from": c_desk},
     cam="{z: [1.8, 1.98], x: [500, 520], y: [1330, 1320], handheld: 0.6}",
     chars="{ksit: [560, 1760, 1.3], desk: [560, 1795, 1]}",
     do=f"[ksit talk {r(S[2])} {r(E[2])}, ksit look start end x=-3 y=3]",
     fx="[glow start end x=360 y=1290 r=150 color=#cfeaff]",
     sfx=f"[syn_whoosh {r(c_desk - .1)} -20, x45_keys {r(c_desk + .1)} -20, x52_tick {r(c_desk + .2)} -26]")
# ---- 3 park: mid-curl, Jesus standing by (wipe in)
TREES = "{kind: tree, n: 6, seed: 7, band: [1330, 1400], scale: [.7, 1.0], layer: mid}"
FLOWERS = "{kind: flower, n: 22, seed: 11, band: [1700, 2000], scale: [.7, 1.3], layer: near}"
shot(id="park", cut="wipe", xf=0.4, scene="x52_park", mood="x45_day", **{"from": c_park},
     cam="{z: [1.2, 1.32], x: [560, 585], y: [1330, 1320]}",
     chars="{curl: [400, 1800, 1.2], jesus: [830, 1790, 1.12]}",
     do=f"[curl talk {r(S[3])} {r(E[3])}, curl look start end x=3, jesus look start end x=-6 y=1]",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx="[rays start end x=860 y=320, motes start end x=-220 y=1000 n=10 color=#fff6d0, motes start end x=1300 y=1000 n=10 color=#fff6d0]",
     sfx=f"[syn_swish {r(c_park - .1)} -20, syn_wind {c_park} -24, x24_birds {c_park} -26]")
# ---- 4 dinner: seated across from Jesus; warm glow
shot(id="dinner", cut="whip", xf=0.3, scene="x45_dine", mood="x45_warm", lights="true", **{"from": c_dine},
     cam="{z: [1.55, 1.68], x: [545, 545], y: [1290, 1280]}",
     chars="{ksit: [330, 1700, 1.25], jsit: [760, 1700, 1.1], table: [545, 1760, 1]}",
     do=f"[ksit talk {r(S[4])} {r(E[4])}, ksit happy {r(S[4])} end, ksit look start end x=4 y=2, jsit look start end x=-6 y=2]",
     fx="[glow start end x=545 y=1250 r=380 color=#ffe2b0]",
     sfx=f"[syn_whoosh {r(c_dine - .1)} -20, x45_clink {r(c_dine + .15)} -20]")
# ---- 5 dusk: in bed, Jesus sitting on the far side of the bed
shot(id="dusk", cut="wipe", xf=0.4, wipe_dir=-1, scene="x45_bed_dusk", mood="x45_dusk", lights="true", **{"from": c_dusk},
     cam="{z: [1.36, 1.5], x: [610, 600], y: [1420, 1400]}",
     chars=f"{{lamp: [1040, 1765, 1], jsit: [770, 1828, 1.2], shade: [760, 1832, 1], {WAKE}}}",
     do=f"[wake talk {r(S[5])} {r(E[5])}, wake look start end x=5 y=1, jsit look start end x=-6 y=2]",
     fx="[glow start end x=1078 y=1415 r=170 color=#ffd98a, motes start end x=1300 y=1000 n=8 color=#ffe6c8]",
     sfx=f"[syn_swish {r(c_dusk - .1)} -22, syn_bell_low {r(S[5] - .1)} -24]")
# ---- card: back to the opening frame (loops), gold verse card over it
shot(id="card", cut="wipe", xf=0.5, scene="x45_bed_morn", mood="x45_morn", **{"from": c_card},
     cam="{z: [1.3, 1.42], x: [515, 505], y: [1460, 1470]}",
     chars=f"{{stand: [1040, 1765, 1], {BED}}}",
     fx=f"[{MORN_FX}, glow start end x=540 y=700 r=300 color=#fff2c8 layer=far]",
     sfx=f"[syn_swish {r(c_card - .1)} -20, syn_sparkle {r(c_card + .45)} -16, x24_birds {r(c_card + .3)} -24]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/thanks.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/thanks.yaml: end {end}; cuts wake {c_wake} kit {c_kit} desk {c_desk} park {c_park} dine {c_dine} dusk {c_dusk} card {c_card}")
