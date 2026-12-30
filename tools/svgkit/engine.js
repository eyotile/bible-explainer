/* svgkit engine: poses every character, camera, caption and overlay as a pure function of time t.
   STORY is injected by compile.py: {dur, shots:[...], chars:{...}, lips:[...], words:[...], caps:[...], ovl:[...]} */
const E = {
  ease(u, e) { u = Math.min(1, Math.max(0, u));
    return e === 'lin' ? u : e === 'in' ? u * u * u : e === 'out' ? 1 - Math.pow(1 - u, 3)
      : e === 'back' ? 1 + 2.7 * Math.pow(u - 1, 3) + 1.7 * Math.pow(u - 1, 2)
      : (u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2); },
  win(t, a, b, r = .18) { if (t < a || t > b) return 0;
    const i = Math.min(1, (t - a) / (r * 1.6)), o = Math.min(1, (b - t) / r);
    const up = i >= 1 ? 1 : 1 + 2.2 * Math.pow(i - 1, 3) + 1.2 * Math.pow(i - 1, 2);   // back-out: ~8% overshoot, then settles
    return Math.min(up, o < 1 ? o * o * (3 - 2 * o) : up); },
  $: (id) => document.getElementById(id),
  set(id, tr) { const e = this.$(id); if (e) e.setAttribute('transform', tr); },
  show(id, on) { const e = this.$(id); if (e) e.setAttribute('display', on ? 'inline' : 'none'); },
  hash(i) { const x = Math.sin(i * 12.9898) * 43758.5453; return x - Math.floor(x); },
};

/* ---------------------------------------------------------------- actions
   each returns nothing and mutates the pose P using weight w (0..1), local time lt, progress u, params a */
const WALK = {   // personality walks (after animeStudio's idea): frequency, leg/arm swing, knee lift, bounce, lean, crouch
  normal: { f: 1, leg: 1, arm: 1, knee: 1, bounce: 1, lean: 3, crouch: 0 },
  happy: { f: 1.15, leg: 1.1, arm: 1.5, knee: 1.2, bounce: 2.2, lean: 2, crouch: 0, happy: true },
  march: { f: 1.05, leg: 1.2, arm: 2.0, knee: 1.6, bounce: .6, lean: 0, crouch: 0 },
  sneak: { f: .6, leg: 1.3, arm: .5, knee: 2.2, bounce: .4, lean: 10, crouch: 14 },
  tired: { f: .65, leg: .6, arm: .3, knee: .5, bounce: .5, lean: 8, crouch: 6 },
  scared: { f: 1.6, leg: .9, arm: .6, knee: 1.0, bounce: 1.2, lean: -6, crouch: 8, shake: true },
};
/*<r2>*/WALK.stroll = { f: 1, leg: 1, arm: .22, knee: 1, bounce: .8, lean: 2, crouch: 0 };   // rig v2 puppets: arms swing front-back in life, so keep the in-plane swing small/*</r2>*/
const ACT = {
  walk(P, w, lt, u, a) { const st = WALK[a.style] || WALK.normal; w *= 1; const f = (a.speed || 1.8) * st.f, s = Math.sin(lt * 6.283 * f), c = Math.cos(lt * 6.283 * f);
    P.hipA += 26 * st.leg * s * w; P.hipB -= 26 * st.leg * s * w; P.kneeA += (Math.max(0, -30 * c) * st.knee + st.crouch) * w; P.kneeB += (Math.max(0, 30 * c) * st.knee + st.crouch) * w;
    P.shA -= 22 * st.arm * s * w; P.shB += 22 * st.arm * s * w; P.dy -= (Math.abs(c) * 8 * st.bounce - st.crouch * .6) * w; P.lean += st.lean * w * (a.dir || 1);
    if (st.shake) P.dx += Math.sin(lt * 60) * 2 * w; if (st.happy && w > .5) P.mouth = 2; },
  run(P, w, lt, u, a) { const f = a.speed || 2.7, s = Math.sin(lt * 6.283 * f), c = Math.cos(lt * 6.283 * f);
    P.hipA += 40 * s * w; P.hipB -= 40 * s * w; P.kneeA += (Math.max(0, -55 * c) + 12) * w; P.kneeB += (Math.max(0, 55 * c) + 12) * w;
    P.shA -= 45 * s * w; P.shB += 45 * s * w; P.elA -= 55 * w; P.elB -= 55 * w; P.dy -= Math.abs(c) * 16 * w; P.lean += 9 * w * (a.dir || 1); },
  talk(P, w, lt) { P.talk = Math.max(P.talk, w); P.head += Math.sin(lt * 5.3) * 2.5 * w; P.brow -= 2 * w; },
  point(P, w, lt, u, a) { const k = a.arm || 'B', sg = k === 'A' ? 1 : -1; P['sh' + k] = P['sh' + k] * (1 - w) + sg * 82 * w; P['el' + k] *= (1 - w); },
  raise(P, w, lt, u, a) { const k = a.arm || 'A', sg = k === 'A' ? 1 : -1; P['sh' + k] = P['sh' + k] * (1 - w) + sg * 165 * w + Math.sin(lt * 4) * 4 * w; P['el' + k] *= (1 - w); },
  wave(P, w, lt, u, a) { const k = a.arm || 'B', sg = k === 'A' ? 1 : -1; P['sh' + k] = P['sh' + k] * (1 - w) + sg * 150 * w; P['el' + k] = P['el' + k] * (1 - w) + sg * (25 + 25 * Math.sin(lt * 12)) * w; P.mouth = Math.max(P.mouth, 3 * w > 1.5 ? 3 : 0); },
  cheer(P, w, lt) { P.shA = P.shA * (1 - w) + 160 * w + Math.sin(lt * 10) * 8 * w; P.shB = P.shB * (1 - w) - 160 * w - Math.sin(lt * 10) * 8 * w;
    P.elA *= (1 - w); P.elB *= (1 - w); P.dy -= Math.abs(Math.sin(lt * 6)) * 28 * w; if (w > .5) P.mouth = 3; },
  hop(P, w, lt, u) { P.dy -= Math.sin(Math.min(1, u) * Math.PI) * 50 * w; },
  hand_chest(P, w, lt, u, a) { const k = a.arm || 'B', sg = k === 'A' ? 1 : -1; P['sh' + k] = P['sh' + k] * (1 - w) + sg * 18 * w; P['el' + k] = P['el' + k] * (1 - w) + sg * 128 * w; },
  pray(P, w) { P.shA = P.shA * (1 - w) + 22 * w; P.elA = P.elA * (1 - w) + 118 * w; P.shB = P.shB * (1 - w) - 22 * w; P.elB = P.elB * (1 - w) - 118 * w; P.head += 8 * w; if (w > .5) P.eyes = 'C'; },
  shout(P, w, lt) { P.mouth = w > .3 ? 3 : P.mouth; P.head += Math.sin(lt * 26) * 2 * w; P.shA = P.shA * (1 - w) + 40 * w; P.shB = P.shB * (1 - w) - 40 * w; P.brow += 4 * w; },
  laugh(P, w, lt) { P.mouth = w > .3 ? 3 : P.mouth; P.head -= (6 + Math.sin(lt * 18) * 4) * w; P.dy -= Math.abs(Math.sin(lt * 9)) * 8 * w; P.eyes = w > .5 ? 'C' : P.eyes; },
  /* fear / yell keep lip sync: they never set P.mouth (shout does, which freezes the mouth open). */
  fear(P, w, lt) { P.brow += 7 * w; P.head += Math.sin(lt * 21) * 1.6 * w; if (w > .3 && P.talk < .3) P.mouth = 4; },
  yell(P, w, lt) { P.head += Math.sin(lt * 26) * 2 * w; P.shA = P.shA * (1 - w) + 40 * w; P.shB = P.shB * (1 - w) - 40 * w; P.brow += 6 * w; },
  sad(P, w) { P.mouth = w > .3 ? 4 : P.mouth; P.head += 6 * w; P.brow += 3 * w; P.tear = w; },
  happy(P, w) { if (w > .3) P.mouth = 2; P.brow -= 3 * w; },
  nod(P, w, lt) { P.head += Math.sin(lt * 9) * 6 * w; },
  shake_head(P, w, lt) { P.headX = Math.sin(lt * 11) * 10 * w; },
  look(P, w, lt, u, a) { P.lookX += (a.x || 0) * w; P.lookY += (a.y || 0) * w; },
  dizzy(P, w, lt) { P.eyes = w > .3 ? 'X' : P.eyes; P.stars = w > .3; P.rot += Math.sin(lt * 9) * 4 * w; },
  whirl(P, w, lt, u, a) { const k = a.arm || 'A', sg = k === 'A' ? 1 : -1; P['sh' + k] = P['sh' + k] * (1 - w) + sg * 172 * w; P['el' + k] *= (1 - w); P.sling = lt * 900 * w; },
  throw(P, w, lt, u, a) { const k = a.arm || 'A', sg = k === 'A' ? 1 : -1; P['sh' + k] = P['sh' + k] * (1 - w) + sg * (172 - 130 * E.ease(u * 2, 'out')) * w; P.stoneGone = true; },
  lean(P, w, lt, u, a) { P.lean += (a.deg || 8) * w; },
  shiver(P, w, lt) { P.dx += Math.sin(lt * 70) * 3 * w; },
  welcome(P, w, lt) { P.shA = P.shA * (1 - w) + 116 * w + Math.sin(lt * 2) * 3 * w; P.shB = P.shB * (1 - w) - 116 * w - Math.sin(lt * 2) * 3 * w;
    P.elA *= (1 - w * .8); P.elB *= (1 - w * .8); if (w > .3) { P.handA = 'open'; P.handB = 'open'; P.mouth = Math.max(P.mouth, 2); } },
  phone(P, w, lt) { P.shB = P.shB * (1 - w) - 30 * w; P.elB = P.elB * (1 - w) - 115 * w; P.lookY += 7 * w; P.head += 4 * w; P.handB = 'rest'; },
  float(P, w, lt, u, a) { const dy = Math.sin(lt * 1.7) * (a.amp || 12) * w, rd = Math.sin(lt * 1.2 + .6) * (a.roll || 2.5) * w;
    P.dy += dy; P.rot += rd;
    if (a.px !== undefined) {   // ride: rotate this element's anchor about the boat's pivot so feet stay on the deck
      const r = rd * Math.PI / 180, vx = P.x - a.px, vy = P.y - (a.py ?? P.y);
      P.dx += vx * Math.cos(r) - vy * Math.sin(r) - vx; P.dy += vx * Math.sin(r) + vy * Math.cos(r) - vy; } },
  flap(P, w, lt) { const f = Math.sin(lt * 17); P.shA = P.shA * (1 - w) + (f * 38 - 8) * w; P.shB = P.shB * (1 - w) + (f * 34 - 4) * w; P.dy += Math.sin(lt * 4) * 8 * w; },
  hammer(P, w, lt, u, a) { const k = a.arm || 'A', sg = k === 'A' ? 1 : -1, h = Math.abs(Math.sin(lt * 7));
    P['sh' + k] = P['sh' + k] * (1 - w) + sg * (60 + 70 * h) * w; P['el' + k] = P['el' + k] * (1 - w) + sg * (40 - 30 * h) * w; P.head += 3 * w; },
};
const SMEAR = { throw: 'A', whirl: 'A', point: 'B', raise: 'A', wave: 'B', cheer: 'A' };
const MOUTH_N = 9;
/* pose-swap hands: which drawing each action uses (arm: the action's arm, or both) */
const HANDK = { point: ['point'], wave: ['open'], raise: ['open'], cheer: ['open', 'AB'], pray: ['open', 'AB'], hand_chest: ['open'],
  throw: ['fist'], whirl: ['fist'], run: ['fist', 'AB'], shout: ['fist', 'AB'] };
const HANDS = ['rest', 'fist', 'point', 'open'];
const DEFARM = { point: 'B', wave: 'B', raise: 'A', hand_chest: 'B', throw: 'A', whirl: 'A' };
/* rubber-hose limb: one curved stroke from the shoulder (hip) through the bent joint to the hand (ankle) */
function hoseD(a1, a2, L1, L2) { const r = Math.PI / 180, ex = -L1 * Math.sin(a1 * r), ey = L1 * Math.cos(a1 * r);
  const hx = ex - L2 * Math.sin((a1 + a2) * r), hy = ey + L2 * Math.cos((a1 + a2) * r);
  return `M0,0 Q${ex.toFixed(1)},${ey.toFixed(1)} ${hx.toFixed(1)},${hy.toFixed(1)}`; }
function setHose(id, d) { const g = E.$(id); if (!g) return; for (const c of g.children) c.setAttribute('d', d); }
/* persistent actions (their end state holds after the window): move, fall, turn */

/* seeded smooth noise (value noise, cosine-eased): one seed per character so a crowd never moves in sync */
function noise(seed, x) { const i = Math.floor(x), f = x - i, u = (1 - Math.cos(f * Math.PI)) / 2;
  const a = E.hash(seed * 131.7 + i), b = E.hash(seed * 131.7 + i + 1); return (a + (b - a) * u) * 2 - 1; }
/* ---------------------------------------------------------------- cinematic motion (opt-in: STORY.cine, motion_preset: cinematic)
   Every path below runs only when its STORY key is present, so stories without the preset pose exactly as before. */
const CINE = STORY.cine || null;
/* 1D gradient (Perlin) noise with a quintic fade: C2-smooth, so the handheld camera never jerks; about -1..1 */
function perlin(seed, x) { const i = Math.floor(x), f = x - i, u = f * f * f * (f * (f * 6 - 15) + 10);
  const g0 = E.hash(seed * 57.31 + i) * 2 - 1, g1 = E.hash(seed * 57.31 + i + 1) * 2 - 1;
  return 2 * (g0 * f + (g1 * (f - 1) - g0 * f) * u); }
/* two octaves (a slow sway and a light wobble), like a person holding a camera. No fast tremor: at 10 fps it reads
   as jitter (tools/motion_check.py), and the sway alone carries the motion */
function fbm(seed, x) { return .9 * perlin(seed, x) + .1 * perlin(seed + 11, x * 2.13); }
/* handheld camera: [dx px, dy px, roll deg, zoom breath] in screen units, seeded per shot (reproducible renders).
   At intensity 1 the drift has a std of H.px (about 4x that at its rare peaks), so `handheld: 0.6` sways ~10 px at ~0.5 Hz.
   Calmer on close-ups (a held dialogue face); per-shot `cam: {handheld: x}` overrides the story intensity. */
function camHand(t, sh) {
  const H = STORY.cam && STORY.cam.hand; if (!H) return null;
  let a = sh.hand ?? H.a; if (!(a > 0)) return null;
  if ((sh.cam.z0 + sh.cam.z1) / 2 >= H.cu_z) a *= H.cu;
  const s = H.seed + sh.idx * 7.77, f = H.f, n = a * 3.9;   // fbm has a std of about 0.256: px/rot/zb are standard deviations
  return [n * H.px * fbm(s, t * f), n * H.px * .8 * fbm(s + 101, t * f * 1.13), n * H.rot * fbm(s + 202, t * f * .9), n * H.zb * fbm(s + 303, t * f * .6)];
}
/* depth of field: blur (layer px) for a layer at depth d; focus can rack between two depths over a window */
function dofSigma(t, sh, d) {
  const D = sh.dof; const u = D.r1 > D.r0 ? E.ease((t - D.r0) / (D.r1 - D.r0), 'io') : (t >= D.r0 ? 1 : 0);
  const fo = D.f0 + (D.f1 - D.f0) * u;
  return Math.round(D.k * Math.abs(d - fo) * 20) / 20;
}
/* speech loudness (0..1) from the narration, 30 per second: drives nods and tilts while a character talks */
function loud(t) { const L = STORY.loud; if (!L) return 0; const x = Math.max(0, Math.min(L.length - 1.001, t * 30)), i = Math.floor(x), f = x - i;
  return ((L[i] || 0) * (1 - f) + (L[i + 1] || 0) * f) / 9; }   // speech stress 0..1, smoothed at compile time
let WIND = 0;   // wind strength of the shot being posed (fx wind), set by render()
/* cinematic blinks: every 3-6 s, 120-150 ms, closing faster than they open (eyelid squash, not a pop) */
function lifeC(C, seed) {
  if (C._lifeC) return C._lifeC;
  const bl = []; let t = .8 + E.hash(seed + .7) * 2.5;
  for (let k = 0; t < STORY.dur + 5; k++) { bl.push([t, .12 + E.hash(seed + k * 4.3) * .03]); if (E.hash(seed + k * 6.1) < .12) bl.push([t + .34, .12]); t += 3 + E.hash(seed + k * 3.7) * 3; }
  return (C._lifeC = bl);
}
function blinkAt(C, t) { for (const [b, d] of lifeC(C, C.seed)) { if (b > t) break; const l = (t - b) / d; if (l < 1) return l < .35 ? l / .35 : l < .6 ? 1 : 1 - (l - .6) / .4; } return 0; }
/* per-character schedules (built once): blinks every 2-6 s with some double blinks, eye darts every 1-3 s */
function life(C, seed) {
  if (C._life) return C._life;
  const blinks = [], darts = []; let t = .6 + E.hash(seed) * 2;
  for (let k = 0; t < STORY.dur + 5; k++) { blinks.push(t); if (E.hash(seed + k * 7.1) < .22) blinks.push(t + .28); t += 2 + E.hash(seed + k * 3.3) * 4; }
  t = .3; for (let k = 0; t < STORY.dur + 5; k++) { darts.push({ t, x: (E.hash(seed + k * 5.7) - .5) * 9, y: (E.hash(seed + k * 9.1) - .5) * 4 }); t += 1 + E.hash(seed + k * 2.9) * 2; }
  return (C._life = { blinks, darts });
}

/* the pose as a pure function of time (no DOM): used at t and at slightly earlier times for follow-through */
function computePose(C, t) {
  const P = { x: C.x, y: C.y, s: C.s, flip: C.flip || 1, rot: 0, lean: 0, dx: 0, dy: 0, head: 0, headX: 0,
    hipA: 0, hipB: 0, kneeA: 4, kneeB: 4, shA: 10, shB: -10, elA: 6, elB: -6, stretchA: 1, stretchB: 1,
    eyes: 'O', mouth: 0, talk: 0, brow: 0, lookX: 0, lookY: 0, tear: 0, stars: false, sling: 0, stoneGone: false };
/*<r2>*/  if (C.pup && C.pup.r2) R2.rest(P, C);/*</r2>*/
  // anticipation: a little crouch and lean back just before any move starts
  for (const m of C.acts) { if (m.k === 'move' && t > m.t0 - .2 && t < m.t0) { const a = 1 - (m.t0 - t) / .2; P.lean -= 6 * a * Math.sign((m.x ?? P.x) - P.x || 1); P.dy += 10 * a; } }
  // persistent: moves, falls, turns
  for (const m of C.acts) {
    if (t < m.t0) continue;
    const u = E.ease((t - m.t0) / Math.max(.01, m.t1 - m.t0), m.e || 'io');
    if (m.k === 'move') { P.x += ((m.x ?? P.x) - P.x) * u; P.y += ((m.y ?? P.y) - P.y) * u; }
    if (m.k === 'fall') P.rot = (m.dir || -1) * 86 * E.ease((t - m.t0) / Math.max(.01, m.t1 - m.t0), 'in');
    if (m.k === 'turn') P.flip = -P.flip;
/*<r2>*/    if (m.k === 'swing') P.flip *= 1 - (1 - (m.to ?? .14)) * u;   // a prop squashes toward its hinge (x=0): door opening, a crack spreading (to>1 grows)/*</r2>*/
  }
  for (const m of C.acts) {
    const f = /*<r2>*/(C.pup && C.pup.r2 && R2.ACT[m.k]) || /*</r2>*/ACT[m.k]; if (!f) continue;
    const w = E.win(t, m.t0, m.t1, m.r ?? .2); if (w <= 0) continue;
    f(P, w, t - m.t0, (t - m.t0) / Math.max(.01, m.t1 - m.t0), m);
  }
  P.handA = 'rest'; P.handB = 'rest';
  for (const m of C.acts) { const h = HANDK[m.k]; if (!h || E.win(t, m.t0, m.t1, m.r ?? .2) < .5) continue;
    for (const k of (h[1] || m.arm || DEFARM[m.k] || 'B')) P['hand' + k] = h[0]; }
  // smear frames: a fast arm stretches for a moment (drawn, no blur filter)
  for (const m of C.acts) if (SMEAR[m.k] && t >= m.t0 && t < m.t0 + .2) { const k = m.arm || SMEAR[m.k]; P['stretch' + k] = 1 + .22 * Math.sin((t - m.t0) / .2 * Math.PI); }
  // idle life: seeded noise, so a held pose is never frozen and no two characters move alike
  const sd = C.seed;
  P.shA += noise(sd + 1, t * .55) * 3; P.shB -= noise(sd + 2, t * .5) * 3;
  P.dx += noise(sd + 3, t * .35) * 3.5;                      // weight shift
  P.lean += noise(sd + 4, t * .3) * 1.4;
  P.head += noise(sd + 5, t * .45) * 2.6;                    // micro tilts
  P.breath = Math.sin(t * 6.283 / (3.2 + E.hash(sd) * .8) + sd) * .014;
  if (CINE) {   // deeper breath (3-4 s, own phase), and the head nods/tilts on stressed syllables while talking
    P.breath *= CINE.breath; P.headY = 0;
    if (CINE.nod && P.talk > .3) { const st = loud(t + .05) * CINE.nod * P.talk;   // leads the audio a little, like the lips
      P.headY += st * 6; P.head += st * 3.5 + noise(sd + 9, t * .35) * 2.2 * CINE.nod * P.talk; P.lookX += noise(sd + 12, t * .5) * 3 * P.talk; }
  }
  const L = life(C, sd);
  if (!CINE || !CINE.blink) for (const b of L.blinks) { if (b > t) break; if (t - b < .12 && P.eyes === 'O') P.eyes = 'C'; }
  let dart = L.darts[0]; for (const d of L.darts) { if (d.t > t) break; dart = d; }
  P.lookX += dart.x; P.lookY += dart.y;
/*<r2>*/  R2.post(P, C, t);/*</r2>*/
  return P;
}

/* follow-through: a child part trails its parent like a damped spring (from the pose a few frames earlier) */
function drag(a, b, c, k = 1.1, d = .45) { const v = Math.max(-30, Math.min(30, -(k * (a - b) - d * (b - c)))); return v; }

function poseChar(C, t, idx, mates) {
  C.seed = C.seed ?? (idx * 7.3 + 1.7);
  if (STORY.twos) t = Math.floor(t * 15 + 1e-6) / 15;       // characters on twos: hand-drawn rhythm
  const P = computePose(C, t), P1 = computePose(C, t - .067), P2 = computePose(C, t - .133);
  // look at whoever is talking in this shot
  // (pure function of t: a mate is "talking" if one of its talk/shout/laugh windows is open now)
  for (const o of mates || []) { if (o === C || P.talk > .3) continue;
    if (!o.acts.some(m => (m.k === 'talk' || m.k === 'shout' || m.k === 'laugh') && E.win(t, m.t0, m.t1) > .3)) continue;
    const dir = Math.sign((o.x - P.x) * P.flip) || 1; P.lookX += 6 * dir; P.head += 2 * dir; }
  // lip sync from the narration visemes while talking (leads the audio by ~1.5 frames)
  // speech wins over a sad frown (4); shouts and laughs (3) keep their own mouth
  if (P.talk > .3 && (P.mouth < 3 || P.mouth === 4)) { const Lp = STORY.lips[Math.min(STORY.lips.length - 1, Math.floor((t + .05) * 30))] || 0; P.mouth = Lp; }
  const p = C.id;
  E.set(p, `translate(${(P.x + P.dx).toFixed(1)},${(P.y + P.dy).toFixed(1)}) scale(${(P.s * P.flip).toFixed(3)},${P.s.toFixed(3)}) rotate(${P.rot.toFixed(2)})`);
  if (CINE) E.set(p + '-up', `translate(0,-120) rotate(${P.lean.toFixed(2)}) scale(${(1 + P.breath * .35).toFixed(4)},${(1 + P.breath).toFixed(4)}) translate(0,120)`);
  else E.set(p + '-up', `translate(0,-120) rotate(${P.lean.toFixed(2)}) scale(1,${(1 + P.breath).toFixed(4)}) translate(0,120)`);
  for (const j of ['hipA', 'hipB', 'kneeA', 'kneeB', 'elA', 'elB']) E.set(p + '-' + j, `rotate(${P[j].toFixed(2)})`);
  for (const k of ['A', 'B']) E.set(p + '-sh' + k, `rotate(${P['sh' + k].toFixed(2)})${P['stretch' + k] !== 1 ? ` scale(${(1 / Math.sqrt(P['stretch' + k])).toFixed(3)},${P['stretch' + k].toFixed(3)})` : ''}`);
  for (const k of ['A', 'B']) E.set(p + '-hand' + k, `rotate(${(drag(P['el' + k] + P['sh' + k], P1['el' + k] + P1['sh' + k], P2['el' + k] + P2['sh' + k], .5, .2)).toFixed(2)})`);
  const body = (Q) => Q.lean + Q.head + Q.rot + (Q.x + Q.dx) * .05 * Q.flip - Q.dy * .04;
  E.set(p + '-hairB', `rotate(${drag(body(P), body(P1), body(P2), .9, .4).toFixed(2)})`);
  E.set(p + '-beard', `rotate(${drag(P.head + P.lean, P1.head + P1.lean, P2.head + P2.lean, .7, .3).toFixed(2)})`);
  E.set(p + '-hem', `rotate(${(drag(body(P), body(P1), body(P2), .6, .25) + (P.hipA - P.hipB) * .06).toFixed(2)})`);
  E.set(p + '-head', `translate(${P.headX.toFixed(1)},${CINE ? P.headY.toFixed(1) : 0}) rotate(${P.head.toFixed(2)})`);
/*<r2>*/  if (C.pup && C.pup.r2) R2.pose(C, p, P, t);/*</r2>*/
  // head turn: the face slides across the head toward where the eyes look (a 3/4 view without new drawings)
  const turn = Math.max(-1, Math.min(1, P.lookX / 14));
  E.set(p + '-face', `translate(${(turn * 16).toFixed(1)},0)`); E.set(p + '-hairF', `translate(${(turn * 6).toFixed(1)},0)`);
  for (const k of ['A', 'B']) {
    const st = P['stretch' + k];
    setHose(p + '-hoseA' + k, hoseD(P['sh' + k], P['el' + k], 56 * st, 54 * st));
    setHose(p + '-hoseL' + k, hoseD(P['hip' + k], P['knee' + k], 62, 50));
    for (const h of HANDS) E.show(`${p}-hand${k}-${h}`, P['hand' + k] === h);
  }
  // cut-out puppets: their arms are artwork in a fixed pose, so arm actions become gentle swings from that pose
  if (C.pup) for (const k of C.pup.arms) { const r = (P['sh' + k] - (k === 'A' ? 10 : -10)) * C.pup.ak;
    E.set(p + '-pa' + k, (CINE ? `translate(0,${(-Math.max(0, P.breath) * 90).toFixed(2)}) ` : '') + `rotate(${Math.max(-C.pup.am, Math.min(C.pup.am, r)).toFixed(2)})`); }
  E.set(p + '-pup', `translate(${(4 + P.lookX).toFixed(1)},${P.lookY.toFixed(1)})`);
  E.set(p + '-brows', `translate(0,${P.brow.toFixed(1)})`);
  E.show(p + '-eyesO', P.eyes === 'O'); E.show(p + '-eyesC', P.eyes === 'C'); E.show(p + '-eyesX', P.eyes === 'X');
  for (let i = 0; i < 9; i++) E.show(p + '-m' + i, P.mouth === i);
  E.show(p + '-stars', P.stars);
  if (P.stars) for (let i = 0; i < 3; i++) { const a = t * 5 + i * 2.09; E.set(`${p}-star${i}`, `translate(${(Math.cos(a) * 80).toFixed(1)},${(-200 + Math.sin(a) * 20).toFixed(1)})`); }
  E.set(p + '-sling', `rotate(${P.sling.toFixed(1)})`);
  const st = E.$(p + '-sstone'); if (st) st.setAttribute('display', P.stoneGone ? 'none' : 'inline');
  E.show(p + '-tears', P.tear > .3);
  if (CINE) cineChar(C, p, t, P, P1, P2);
}

/* cinematic secondary motion for one character (after poseChar has set its parts):
   eyelids squash shut and open (never while sad or already closed), and cut-out puppets' robe hem and beard tip sway
   as a piecewise-linear mesh warp (horizontal strips, each skewed so neighbours meet: no tearing). The sway breathes on
   its own, grows with fx wind, and lags behind the body's moves and leans (follow-through after stops and turns). */
function cineChar(C, p, t, P, P1, P2) {
  const S = C.pup && C.pup.st;
  if (CINE.blink && P.eyes === 'O' && P.tear < .3) {
    const c = blinkAt(C, t);
    if (S) { E.show(p + '-eyesC', c > .04);   // puppet lids: squash down from the top of the eye
      E.set(p + '-eyesC', c > .04 && c < 1 ? `translate(0,${S.lid}) scale(1,${c.toFixed(3)}) translate(0,${-S.lid})` : 'translate(0,0)'); }
    else if (c > .5) { E.show(p + '-eyesO', false); E.show(p + '-eyesC', true); }   // drawn characters: a plain swap
  } else if (S) E.set(p + '-eyesC', 'translate(0,0)');
  if (!S || !CINE.sway) return;
  const fl = P.flip, X = (Q) => Q.x + Q.dx, sd = C.seed;
  const calm = Math.sin(t * 2.33 + sd) * .6 + Math.sin(t * 3.9 + sd * 1.7) * .4;
  const lag = drag(X(P), X(P1), X(P2), .6, .25) * 1.6 + drag(P.lean + P.rot, P1.lean + P1.rot, P2.lean + P2.rot, .7, .3) * 1.2;
  const A = CINE.sway * (7 * calm * (.45 + 1.4 * WIND) + (5 * WIND + lag) * fl);   // art px at the hem; wind blows to screen right
  const D = (y) => { if (y <= S.wy) return 0; if (y <= S.hem) return A * Math.pow((y - S.wy) / (S.hem - S.wy), 1.6); return A * (1 - .85 * (y - S.hem) / Math.max(1, S.feet - S.hem)); };
  const mat = (id, y0, y1, d0, d1) => { const k = (d1 - d0) / Math.max(1, y1 - y0); E.set(id, `matrix(1,0,${k.toFixed(5)},1,${(d0 - k * y0).toFixed(2)},0)`); };
  if (S.ys) for (let i = 0; i + 1 < S.ys.length; i++) mat(`${p}-st${i}`, S.ys[i], S.ys[i + 1], D(S.ys[i]), D(S.ys[i + 1]));
  if (S.hb) { const B = CINE.sway * (drag(P.head + P.lean, P1.head + P1.lean, P2.head + P2.lean, .7, .3) * 1.4 + Math.sin(t * 1.9 + sd) * 1.2) * fl;
    const Dh = (y) => B * Math.pow(Math.max(0, (y - S.hb[0]) / (S.hb[S.hb.length - 1] - S.hb[0])), 1.3);
    for (let i = 0; i + 1 < S.hb.length; i++) mat(`${p}-hs${i}`, S.hb[i], S.hb[i + 1], Dh(S.hb[i]), Dh(S.hb[i + 1])); }
}

/* ---------------------------------------------------------------- camera, overlays, captions */
/* opt-in camera curve (STORY.cam, see research/cinetic_study.md). Default: one cubic in-out over the shot, clamped, so the
   camera parks at both ends and an incoming shot is frozen during its dissolve. 'carry' blends the in-out with a
   constant-speed floor (k) and extends it past the shot at that speed: the camera never stops, and both shots of a
   dissolve are moving (cinetic's "enter already moving"). */
function camU(t, sh) {
  const raw = (t - sh.t0) / (sh.t1 - sh.t0), C = STORY.cam;
  if (!C || C.ease !== 'carry') return E.ease(raw, 'io');
  const k = .35;
  if (raw < 0) return k * raw;
  if (raw > 1) return 1 + k * (raw - 1);
  return (1 - k) * E.ease(raw, 'io') + k * raw;
}
/* slow idle drift (sum of slow sines, periods 5-11 s): a held frame is never dead still. px in world units. */
function camLive(t, sh) {
  const a = STORY.cam && STORY.cam.live; if (!a) return [0, 0];
  const ph = E.hash(sh.idx + 1.3) * 6.283, ph2 = E.hash(sh.idx + 8.3) * 6.283, w = (p, q) => Math.sin(6.283 * t / p + q);
  return [a * (.7 * w(9.3, ph) + .3 * w(5.1, ph2)), a * .6 * (.7 * w(10.7, ph2) + .3 * w(6.3, ph))];
}
function xfade(sh) {   // dissolve length in seconds and its 0..1 curve
  const d = sh.hard ? 0 : (sh.xf ?? (STORY.xf ? STORY.xf.d : .25));
  const ez = STORY.xf && STORY.xf.ease;   // lin (default) | smooth (smootherstep) | io (x21's cubic in-out) | step (smoothstep)
  return [d, (a) => (ez === 'smooth' ? a * a * a * (a * (a * 6 - 15) + 10) : ez === 'io' ? E.ease(a, 'io') : ez === 'step' ? a * a * (3 - 2 * a) : a)];
}
function render(t) {
  const tb = E.$('boil-turb'); if (tb) tb.setAttribute('seed', String(1 + (Math.floor(t * 8) % 4)));
  let bloom = 0;                                       // x26 warm bloom (#xflash) for flash cuts that have a dissolve length
  STORY.shots.forEach((sh, k) => {
    // transitions (sh.tr): hard | dissolve | dip | push | flash | whip. Dissolve length from xfade (0.25 s unless sh.xf / STORY.xf).
    const tr = sh.tr || (sh.hard ? 'hard' : 'dissolve');
    const [xd, fcurve] = xfade(sh);
    const pre = tr === 'whip' ? .32 : xd;
    const nx = STORY.shots[k + 1], post = nx && nx.tr === 'whip' ? .32 : .05;
    const on = t >= sh.t0 - pre && t < sh.t1 + post;
    const g = E.$(sh.id); if (!g) return;
    g.setAttribute('display', on ? 'inline' : 'none'); if (!on) return;
    // dip (sh.dip): the old shot fades to the stage colour over the first half, the new one rises from it over the
    // second half. No frame holds two pictures, so two framings of one character never ghost (LESSONS: x24, x26).
    let op = pre && tr !== 'whip' ? fcurve(Math.min(1, Math.max(0, (t - sh.t0 + pre) / pre))) : 1;
    if (pre && sh.dip) op = fcurve(Math.min(1, Math.max(0, 2 * (t - sh.t0 + pre) / pre - 1)));
    if (nx && nx.dip) { const [pn, fn] = xfade(nx); if (pn && t > nx.t0 - pn) op *= fn(Math.min(1, Math.max(0, 1 - 2 * (t - nx.t0 + pn) / pn))); }
    g.setAttribute('opacity', (pre && tr !== 'whip') || (nx && nx.dip) ? op.toFixed(3) : '1');
    // whip (x21): pushed in from the right while the outgoing shot is pushed off to the left; push (x26): settles from a 7% zoom
    let gx = 0, ps = 1;
    if (tr === 'whip' && t < sh.t0) gx = 1080 * (1 - E.ease((t - sh.t0 + pre) / pre, 'out'));
    if (nx && nx.tr === 'whip' && t > nx.t0 - .32) gx = -1080 * E.ease((t - nx.t0 + .32) / .32, 'in');
    if (tr === 'push' && pre && t < sh.t0) ps = 1 + .07 * (1 - op);
    if (gx || ps !== 1) g.setAttribute('transform', (gx ? `translate(${gx.toFixed(1)},0) ` : '') + (ps !== 1 ? `translate(540,960) scale(${ps.toFixed(4)}) translate(-540,-960)` : ''));
    else g.removeAttribute('transform');
    if (tr === 'flash' && pre) bloom = Math.max(bloom, Math.sin(Math.PI * Math.min(1, Math.max(0, (t - sh.t0 + pre) / (pre * 1.6)))) * .6);
    const u = camU(t, sh), lv = camLive(t, sh);
    let z = STORY.cam && STORY.cam.log && sh.cam.z0 > 0 && sh.cam.z1 > 0 ? sh.cam.z0 * Math.pow(sh.cam.z1 / sh.cam.z0, u) : sh.cam.z0 + (sh.cam.z1 - sh.cam.z0) * u;
    let cx = sh.cam.x0 + (sh.cam.x1 - sh.cam.x0) * u + lv[0], cy = sh.cam.y0 + (sh.cam.y1 - sh.cam.y0) * u + lv[1];
    let kx = 0, ky = 0;
    for (const s of sh.shakes) { const l = t - s.t; if (l > 0 && l < s.d) { const a = s.a * (1 - l / s.d); kx += Math.sin(l * 87) * a; ky += Math.cos(l * 71) * a * .6; } }
    // handheld (opt-in): screen-space noise turned into camera moves, so near layers shift more than far ones (parallax);
    // a small roll about the frame centre and an overscan so the rolled frame never shows an edge
    const hh = camHand(t, sh);
    if (hh) { cx += hh[0] / z; cy += hh[1] / z; z *= 1 + hh[3]; }
    for (const L of sh.layers) {   // parallax: deeper layers move and zoom less
      const zz = 1 + (z - 1) * L.d;
      if (hh) E.set(L.id, `translate(${(540 + kx * L.d).toFixed(1)},${(960 + ky * L.d).toFixed(1)}) rotate(${hh[2].toFixed(3)}) scale(${(zz * STORY.cam.hand.os).toFixed(4)}) translate(${(-(540 * (1 - L.d) + cx * L.d)).toFixed(2)},${(-(960 * (1 - L.d) + cy * L.d)).toFixed(2)})`);
      else E.set(L.id, `translate(${(540 + kx * L.d).toFixed(1)},${(960 + ky * L.d).toFixed(1)}) scale(${zz.toFixed(4)}) translate(${(-(540 * (1 - L.d) + cx * L.d)).toFixed(1)},${(-(960 * (1 - L.d) + cy * L.d)).toFixed(1)})`);
      if (sh.dof) {   // depth of field: blur by distance from the focus depth (the native renderer pre-blurs static layers once)
        const sg = dofSigma(t, sh, L.d), el = E.$(L.id), fe = E.$(L.id + '-dofb');
        if (el && fe) { if (sg > .05) { fe.setAttribute('stdDeviation', String(sg)); el.setAttribute('filter', `url(#${L.id}-dof)`); el.setAttribute('data-dof', String(sg)); }
          else { el.removeAttribute('filter'); el.removeAttribute('data-dof'); } }
      }
    }
    if (sh.mb) {   // whip: directional (horizontal) blur by the slide speed, so the cut hides in a smear (both engines)
      let v = 0;
      if (tr === 'whip' && t < sh.t0 && t >= sh.t0 - pre) { const a = (t - sh.t0 + pre) / pre; v = 1080 * 3 * Math.pow(1 - Math.min(1, a), 2) / pre; }
      if (nx && nx.tr === 'whip' && t > nx.t0 - .32) { const a = Math.min(1, (t - nx.t0 + .32) / .32); v = 1080 * 3 * a * a / .32; }
      const sg = Math.min(60, Math.round(v / 30 * .15 * 2) / 2), el = E.$(sh.id + "-mbb");
      if (sg >= 1 && el) { el.setAttribute('stdDeviation', `${sg} 0`); g.setAttribute('filter', `url(#${sh.id}-mb)`); g.setAttribute('data-mb', String(sg)); }
      else { g.removeAttribute('filter'); g.removeAttribute('data-mb'); }
    }
    if (CINE) { WIND = 0; for (const f of sh.fx) if (f.k === 'wind' && t >= f.t0 && t <= (f.t1 ?? 1e9)) WIND = Math.max(WIND, f.s ?? 1); }
    sh.chars.forEach((c, i) => poseChar(c, t, i + sh.idx * 3, sh.chars));
    for (const f of sh.fx) FX[f.k] && FX[f.k](f, t);
  });
  // flash cuts with no dissolve length (x21): a white bloom peaking on the cut (lightning, "Peace, be still")
  const fl = E.$('tflash');
  if (fl) { let a = 0; for (const sh of STORY.shots) if (sh.tr === 'flash' && !xfade(sh)[0]) { const l = t - sh.t0;
      if (l > -.1 && l < .5) a = Math.max(a, l < 0 ? (l + .1) / .1 : Math.pow(1 - l / .5, 2)); }
    fl.setAttribute('opacity', (a * (STORY.flashA || .85)).toFixed(3)); }
  // motion graphics (x26): warm bloom on flash dissolves; slow drifting light leaks (story `motion: {leaks: 0-1}`)
  const xfl = E.$('xflash'); if (xfl) xfl.style.opacity = bloom.toFixed(3);
  const lk = (STORY.mg || {}).leaks || 0;
  for (let i = 0; i < 2 && lk; i++) {
    const el = E.$('leak' + i); if (!el) continue;
    const a = t * (.11 + i * .05) + i * 2.4;
    const x = 540 + Math.cos(a) * 520 - 450, y = 960 + Math.sin(a * 1.3) * 820 - 450;
    el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${(1 + .25 * Math.sin(a * .7)).toFixed(3)})`;
    el.style.opacity = (lk * (.55 + .45 * Math.sin(a * 1.7))).toFixed(3);
  }
  // overlays (stickers, verse card, labels, end card)
  for (const o of STORY.ovl) {
    const el = E.$(o.id); if (!el) continue;
    const w = E.win(t, o.t0, o.t1, .22);
    el.style.opacity = w.toFixed(3);
    el.style.transform = `translate(-50%,-50%) scale(${(.55 + .45 * E.ease(Math.min(1, (t - o.t0) / .3), 'back')).toFixed(3)}) rotate(${o.rot || 0}deg)`;
    if (o.words) o.words.forEach((ws, i) => { const s = E.$(o.id + '-w' + i); if (s) s.style.opacity = t >= ws ? 1 : .14; });
  }
  // the guide (Pip) lives in its own overlay so it can appear over any shot
  for (const g of STORY.guide || []) if (t >= g.t0 - .3 && t <= g.t1 + .3) poseChar(g, t, 40 + g.n, []);
  // kinetic captions v2: one phrase at a time; words pop in as they are spoken, key words jump out in colour (pure function of t)
  const cap = E.$('caption');
  if (cap) { const ph = STORY.caps.find(c => t >= c.t0 && t < c.t1);
    if (!ph) cap.style.opacity = 0;
    else { const story = cap.classList.contains('story'), age = t - ph.t0;
      cap.style.opacity = story ? Math.min(1, age / .22) : 1; cap.classList.toggle('gold', !!ph.g);
      cap.style.transform = story ? `translateY(${(14 * Math.max(0, 1 - age / .22)).toFixed(1)}px)` : '';
      if (cap.dataset.k !== String(ph.t0)) { cap.dataset.k = String(ph.t0);
        cap.innerHTML = ph.w.map((w, i) => `<span id="cw${i}"${w.c >= 0 ? ` class="em c${w.c}"` : ''}>${w.w}</span>`).join(' '); }
      ph.w.forEach((w, i) => { const s = E.$('cw' + i); if (!s) return;
        const on = t >= w.s, em = w.c >= 0, l = t - w.s;
        s.classList.toggle('tbd', !on); s.classList.toggle('hot', on && t < w.e + .08); s.classList.toggle('said', on && t >= w.e + .08);
        let sc = 1, rot = 0, y = 0;
        if (story) { if (em && on) sc = 1 + .06 * Math.min(1, l / .2); }
        else if (on) {   // kids: pop with a little overshoot; key words land bigger and keep a gentle wiggle
          const k = l < .14 ? .55 + .6 * (l / .14) : l < .28 ? 1.15 - .15 * ((l - .14) / .14) : 1;
          sc = k * (em ? 1.22 : 1); y = l < .14 ? 18 * (1 - l / .14) : 0;
          if (em) rot = (w.c % 2 ? 1 : -1) * (4 + 2 * Math.sin(t * 7 + i));
        } else sc = .9;
        s.style.transform = `translateY(${y.toFixed(1)}px) scale(${sc.toFixed(3)}) rotate(${rot.toFixed(1)}deg)`; }); } }
}

/* ---------------------------------------------------------------- effects */
const FX = {
  twinkle(f, t) { const e = E.$(f.target); if (!e) return; const k = 1 + .08 * Math.sin(t * 5) + .04 * Math.sin(t * 13);
    e.setAttribute('transform', `scale(${k.toFixed(3)}) rotate(${(Math.sin(t * .8) * 6).toFixed(2)})`); },
  waves(f, t) { for (let i = 0; i < 2; i++) { const e = E.$(f.id + 'w' + i); if (!e) continue;   // foreground swell over the hull
    e.setAttribute('transform', `translate(${(Math.sin(t * (.8 + i * .3) + i) * 60 - (t * (40 + i * 30)) % 240).toFixed(1)},${(f.y + Math.sin(t * 1.6 + i * 2) * (f.amp || 14) + i * 40).toFixed(1)})`); } },
  rainbow(f, t) { const e = E.$(f.id); if (!e) return; const u = Math.max(0, Math.min(1, (t - f.t0) / (f.d || 1.6)));
    e.setAttribute('opacity', u > 0 ? .9 : 0);
    for (const a of e.children) a.setAttribute('stroke-dashoffset', (1 - E.ease(u, 'out')).toFixed(3)); },
  door(f, t) { const e = E.$(f.target); if (!e) return; const u = E.ease((t - f.t0) / Math.max(.01, (f.t1 ?? f.t0 + .6) - f.t0), 'in');
    e.setAttribute('transform', `scale(${(.06 + .94 * Math.max(0, Math.min(1, u))).toFixed(3)},1)`); },
  build(f, t) { const n = f.n || 9;   // planks appear one by one with a little pop
    for (let i = 0; i < n; i++) { const e = E.$(`${f.target}-pl${i}`); if (!e) continue; const ti = f.t0 + (f.t1 - f.t0) * i / n, l = t - ti;
      e.setAttribute('opacity', l > 0 ? 1 : 0); e.setAttribute('transform', l > 0 && l < .25 ? `translate(0,${(-30 * (1 - l / .25)).toFixed(1)})` : ''); } },
  motes(f, t) { for (let i = 0; i < (f.n || 14); i++) { const e = E.$(f.id + 'm' + i); if (!e) continue;   // floating glowing specks
    const h = E.hash(i + 3.1), y = ((t * (14 + h * 18) + h * 900) % 1100), on = t >= f.t0 && t <= (f.t1 ?? 1e9);
    e.setAttribute('opacity', on ? (.35 + .5 * Math.abs(Math.sin(t * (1 + h) + i))).toFixed(2) : 0);
    e.setAttribute('transform', `translate(${(f.x - 500 + E.hash(i + 9.7) * 1000 + Math.sin(t * .7 + i) * 30).toFixed(1)},${(f.y + 400 - y).toFixed(1)})`); } },
  rain(f, t) { const e = E.$(f.id); if (!e) return; const on = t >= f.t0 && t <= (f.t1 ?? 1e9);   // two pre-drawn sheets slide down
    e.setAttribute('opacity', on ? .75 : 0); e.setAttribute('transform', `translate(${(-(t * 300) % 120).toFixed(1)},${((t * 1500) % 480).toFixed(1)})`); },
  fire(f, t) { for (let i = 0; i < 3; i++) { const e = E.$(f.id + 'f' + i); if (!e) continue;   // flicker: scale + sway only
    const k = 1 + .14 * Math.sin(t * (11 + i * 3) + i) + .08 * Math.sin(t * 23 + i * 2);
    e.setAttribute('transform', `translate(${f.x},${f.y}) skewX(${(Math.sin(t * 6 + i) * 6).toFixed(1)}) scale(${(1 - i * .22).toFixed(2)},${(k * (1 - i * .2)).toFixed(3)})`); } },
  stone(f, t) { const e = E.$(f.id); if (!e) return; const u = (t - f.t0) / (f.t1 - f.t0);
    if (u < 0 || u > 1) { e.setAttribute('display', 'none'); return; }
    e.setAttribute('display', 'inline'); e.setAttribute('cx', f.x0 + (f.x1 - f.x0) * u); e.setAttribute('cy', f.y0 + (f.y1 - f.y0) * u - Math.sin(u * Math.PI) * f.arc); },
  burst(f, t) { const e = E.$(f.id); if (!e) return; const l = t - f.t0; const on = l >= 0 && l < .4;
    e.setAttribute('display', on ? 'inline' : 'none'); if (on) e.setAttribute('transform', `translate(${f.x},${f.y}) scale(${(.2 + Math.min(1, l / .15) * 1.1).toFixed(3)}) rotate(${l * 60})`); },
  dust(f, t) { for (let i = 0; i < 6; i++) { const e = E.$(f.id + i); if (!e) continue; const l = t - f.t0;
    if (l > 0 && l < 1.2) { e.setAttribute('opacity', ((1 - l / 1.2) * .9).toFixed(3)); e.setAttribute('transform', `translate(${f.x + (i - 2.5) * f.spread},${f.y - (i % 2) * 24}) scale(${(.4 + l * 1.5).toFixed(3)})`); }
    else e.setAttribute('opacity', 0); } },
  rays(f, t) { const e = E.$(f.id); if (!e) return; e.setAttribute('opacity', Math.min(1, Math.max(0, (t - f.t0) / .6)).toFixed(3)); e.setAttribute('transform', `translate(${f.x},${f.y}) rotate(${(t * 7).toFixed(2)})`); },
  /* motion graphics: all pure functions of t */
  wind(f, t) { for (let i = 0; i < f.n; i++) { const e = E.$(f.id + 'w' + i); if (!e) continue;
      const sp = 1.1 + (i * 37 % 9) / 10, ph = (t * sp + i * .173) % 1, y = 120 + (i * 211 % 1500), on = t >= f.t0 && t <= (f.t1 ?? 1e9);
      e.setAttribute('opacity', on ? (Math.sin(ph * Math.PI) * .55).toFixed(3) : 0);
      e.setAttribute('transform', `translate(${(-500 + ph * 2200).toFixed(1)},${y + Math.sin(t * 2 + i) * 10}) rotate(${f.tilt || 8})`); } },
  spray(f, t) { const l = t - f.t0; for (let i = 0; i < 12; i++) { const e = E.$(f.id + 's' + i); if (!e) continue;
      if (l < 0 || l > 1.1) { e.setAttribute('opacity', 0); continue; }
      const a = (-160 + i * 12) * Math.PI / 180, v = 700 + (i * 53 % 300), x = f.x + Math.cos(a) * v * l * (f.spread || 1), y = f.y + Math.sin(a) * v * l + 1300 * l * l;
      e.setAttribute('opacity', (1 - l / 1.1).toFixed(3)); e.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)})`); } },
  ripples(f, t) { for (let i = 0; i < 3; i++) { const e = E.$(f.id + 'r' + i); if (!e) continue; const l = t - f.t0 - i * (f.gap || 1.1);
      if (l < 0 || (f.t1 && t > f.t1 + 3)) { e.setAttribute('opacity', 0); continue; }
      const p = (l % 3.3) / 3.3; e.setAttribute('opacity', ((1 - p) * .8).toFixed(3));
      e.setAttribute('transform', `translate(${f.x},${f.y}) scale(${(.2 + p * 1.8).toFixed(3)},${((.2 + p * 1.8) * .28).toFixed(3)})`); } },
  sweep(f, t) { const e = E.$(f.id); if (!e) return; const l = (t - f.t0) / (f.d || 1.2);
    if (l < 0 || l > 1) { e.setAttribute('opacity', 0); return; }
    e.setAttribute('opacity', (Math.sin(l * Math.PI) * (f.a || .5)).toFixed(3)); e.setAttribute('transform', `translate(${(-900 + l * 2900).toFixed(1)},0) rotate(18 540 960)`); },
  bloom(f, t) { const e = E.$(f.id); if (!e) return; const l = t - f.t0, d = (f.t1 ?? f.t0 + 2) - f.t0;
    if (l < 0 || l > d + .8) { e.setAttribute('opacity', 0); return; }
    const a = Math.min(1, l / .5) * Math.min(1, (d + .8 - l) / .8) * (.75 + .25 * Math.sin(t * 3)) * (f.a ?? 1);   // a= intensity
    e.setAttribute('opacity', a.toFixed(3)); e.setAttribute('transform', `translate(${f.x},${f.y}) scale(${(1 + .08 * Math.sin(t * 2)).toFixed(3)})`); },
  sparkle(f, t) { const e = E.$(f.id); if (!e) return; const l = t - f.t0; const on = l >= 0 && l < .7;
    e.setAttribute('display', on ? 'inline' : 'none'); if (on) e.setAttribute('transform', `translate(${f.x},${f.y}) scale(${Math.sin(l / .7 * Math.PI).toFixed(3)}) rotate(${l * 200})`); },
};
