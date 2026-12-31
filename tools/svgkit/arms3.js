/* vector arms runtime (compile.py appends this after rig2.js only when a cast member has `arms: vector`).
   The painted arms of a rig v2 puppet are erased from its body raster once (tools/svgkit/arms3.py) and drawn here every
   frame as code: a sleeve (a fitted tube that bends at the elbow, or a robe's bell sleeve hanging with gravity), a cuff
   and a hand from a small library of hand drawings, in colours sampled from the painting and with the art's outline.
   The arm keeps rig v2's bones (shoulder, elbow, hand, the same angles and IK), so every action and `reach`/`hold`
   works at ANY angle. Outlines: all shapes of a part are drawn first as one ink silhouette grown by the line width, then
   filled on top, so overlapping shapes merge into one outlined form (no seam at the shoulder or the elbow).
   Coordinates: the character's local units (feet at 0,0), as rig2.js; angles: 0 = hanging down, + = toward screen-left. */
const R3 = (() => {
  const D2R = Math.PI / 180;
  const dir = (a) => [-Math.sin(a * D2R), Math.cos(a * D2R)];
  const add = (p, q, k = 1) => [p[0] + q[0] * k, p[1] + q[1] * k];
  const sub = (p, q) => [p[0] - q[0], p[1] - q[1]];
  const nrm = (p) => { const l = Math.hypot(p[0], p[1]) || 1; return [p[0] / l, p[1] / l]; };
  const lerp = (p, q, u) => [p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u];
  const perp = (d) => [-d[1], d[0]];
  const wrap = (a) => ((((a + 180) % 360) + 360) % 360) - 180;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const f2 = (v) => (Math.round(v * 100) / 100).toString();
  const pt = (p) => f2(p[0]) + ',' + f2(p[1]);
  /* closed polygon, always wound the same way (nonzero fill: overlapping shapes add up, never cut holes) */
  function poly(ps) {
    let A = 0; for (let i = 0; i < ps.length; i++) { const p = ps[i], q = ps[(i + 1) % ps.length]; A += p[0] * q[1] - q[0] * p[1]; }
    if (A < 0) ps = ps.slice().reverse();
    return 'M' + ps.map(pt).join('L') + 'Z';
  }
  const circ = (c, r) => `M${f2(c[0] - r)},${f2(c[1])}a${f2(r)},${f2(r)} 0 1,1 ${f2(2 * r)},0a${f2(r)},${f2(r)} 0 1,1 ${f2(-2 * r)},0Z`;
  /* tapered capsule a->b (radii ra, rb): a quad plus optional end discs */
  function caps(a, b, ra, rb, endA, endB) {
    const n = perp(nrm(sub(b, a)));
    return poly([add(a, n, ra), add(b, n, rb), add(b, n, -rb), add(a, n, -ra)]) + (endA ? circ(a, ra) : '') + (endB ? circ(b, rb) : '');
  }
  const qpts = (a, c, b, n) => { const o = []; for (let i = 1; i <= n; i++) { const u = i / n, v = 1 - u;
    o.push([v * v * a[0] + 2 * v * u * c[0] + u * u * b[0], v * v * a[1] + 2 * v * u * c[1] + u * u * b[1]]); } return o; };
  const qd = (a, c, b) => `M${pt(a)}Q${pt(c)} ${pt(b)}`;

  /* ---------------------------------------------------------------- hands
     One drawing per shape in hand units: wrist at (0,0), fingertips toward +y (hand length 1), palm about .46 wide,
     +x = the thumb side for arm B (arm A mirrors x). palm: polygon (from inside the cuff); fingers: centre lines with a
     base width w (drawn tapered, back to front); front: fingers curl in front of the palm (fist, grip); thumb: in front
     of the palm; lines: knuckles and creases (thin ink); bend: wrist bend in degrees toward +x; c: where the bones' hand point (the
     palm centre, what `reach` puts on its target) sits on the drawing, in hand lengths from the wrist; drape: the
     fingers never point higher than this many degrees from straight down (a hand laid on a shoulder or a chest). */
  const F = (w, ...p) => { const o = []; for (let i = 0; i < p.length; i += 2) o.push([p[i], p[i + 1]]); return { p: o, w }; };
  const WR = [[-.19, -.16], [.19, -.16]];
  const HANDS = {
    rest: { c: .42, bend: 0, palm: [...WR, [.21, .04], [.25, .24], [.23, .47], [.06, .55], [-.19, .51], [-.23, .3], [-.21, .04]],
      fingers: [F(.105, -.15, .46, -.17, .64, -.17, .8), F(.115, -.05, .49, -.06, .72, -.08, .91), F(.115, .06, .48, .06, .72, .03, .93), F(.11, .16, .44, .17, .66, .13, .86)],
      thumb: F(.125, -.19, .12, -.3, .3, -.29, .5), lines: [[[.02, .24], [-.1, .33]], [[-.16, .16], [-.12, .3]]] },
    open: { c: .4, bend: -8, palm: [...WR, [.21, .04], [.25, .22], [.23, .48], [-.02, .52], [-.21, .47], [-.24, .22], [-.21, .04]],
      fingers: [F(.1, -.18, .44, -.27, .62, -.34, .77), F(.11, -.08, .48, -.12, .72, -.14, .92), F(.11, .04, .49, .05, .74, .06, .96), F(.105, .15, .46, .2, .68, .24, .88)],
      thumb: F(.125, .2, .12, .35, .26, .45, .38), lines: [[[.14, .16], [.03, .31], [-.05, .43]]] },
    palm: { c: .38, bend: -22, palm: [...WR, [.22, .04], [.27, .2], [.25, .45], [.02, .5], [-.2, .46], [-.23, .2], [-.21, .04]],
      fingers: [F(.105, -.16, .42, -.19, .63, -.14, .82), F(.11, -.06, .46, -.07, .7, -.01, .9), F(.11, .05, .47, .07, .71, .13, .9), F(.1, .15, .44, .2, .64, .26, .8)],
      thumb: F(.125, .22, .1, .38, .2, .5, .25), lines: [[[-.12, .31], [.04, .37], [.18, .31]], [[-.03, .14], [.12, .25]]] },
    point: { c: .32, bend: 0, front: true, palm: [...WR, [.21, .04], [.25, .2], [.23, .45], [.0, .5], [-.2, .46], [-.25, .22], [-.21, .04]],
      fingers: [F(.12, -.17, .4, -.1, .52, -.01, .47), F(.12, -.08, .44, .0, .56, .07, .5), F(.12, .03, .45, .1, .56, .14, .5), F(.115, .16, .38, .17, .62, .19, .98)],
      thumb: F(.125, .18, .12, .24, .3, .1, .4), lines: [[[-.13, .53], [.06, .57]], [[.15, .16], [.1, .26]]] },
    fist: { c: .48, bend: 0, front: true, palm: [...WR, [.21, .04], [.26, .2], [.25, .44], [.1, .54], [-.12, .54], [-.25, .44], [-.25, .2], [-.21, .04]],
      fingers: [F(.12, -.19, .44, -.2, .56, -.12, .6), F(.12, -.08, .48, -.09, .62, -.01, .64), F(.12, .03, .49, .03, .62, .1, .63), F(.11, .13, .46, .15, .58, .2, .57)],
      thumb: F(.13, .22, .14, .21, .35, .03, .43), lines: [[[-.17, .47], [-.15, .5]], [[-.06, .51], [-.04, .54]], [[.05, .51], [.07, .54]], [[.15, .17], [.1, .27]]] },
    grip: { c: .52, bend: 6, front: true, palm: [...WR, [.21, .04], [.27, .2], [.26, .44], [.1, .52], [-.12, .53], [-.25, .44], [-.25, .2], [-.21, .04]],
      fingers: [F(.115, -.19, .42, -.27, .57, -.22, .7), F(.12, -.08, .46, -.14, .63, -.07, .74), F(.12, .03, .47, .0, .64, .07, .74), F(.11, .14, .44, .14, .6, .19, .68)],
      thumb: F(.13, .22, .1, .27, .33, .12, .5), lines: [[[-.17, .45], [-.15, .49]], [[-.06, .49], [-.04, .53]], [[.05, .5], [.07, .53]], [[.16, .14], [.11, .25]]] },
    flat: { c: .45, bend: -4, drape: 62, palm: [...WR, [.21, .04], [.24, .22], [.22, .5], [-.21, .5], [-.24, .22], [-.21, .04]],
      fingers: [F(.105, -.16, .46, -.17, .7, -.15, .88), F(.11, -.05, .48, -.06, .74, -.04, .95), F(.11, .06, .48, .06, .74, .07, .96), F(.1, .16, .45, .17, .68, .18, .86)],
      thumb: F(.12, .2, .1, .3, .28, .32, .46), lines: [[[.11, .53], [.11, .6]], [[.0, .54], [.0, .62]], [[-.11, .53], [-.11, .6]]] },
  };
  HANDS.pray = Object.assign({}, HANDS.flat, { drape: 0 });
  HANDS.lay = Object.assign({}, HANDS.flat, { drape: 20, c: .3 });   // laid over a shoulder: fingers forward (down the front)

  /* which drawing a hand uses now: an explicit `hand=` on an active act of this arm, else from the action */
  const ONE = { point: 'point', wave: 'open', raise: 'open', hand_chest: 'flat', throw: 'fist', whirl: 'fist', hammer: 'fist', phone: 'grip' };
  const BOTH = { welcome: 'palm', cheer: 'open', pray: 'pray', run: 'fist', shout: 'fist', yell: 'fist' };
  const DEF = { point: 'B', wave: 'B', raise: 'A', hand_chest: 'B', throw: 'A', whirl: 'A', hammer: 'A', phone: 'B' };
  let heldBy = null;
  function shapeOf(C, K, t, R) {
    let best = (C.pup.r3 && C.pup.r3.arms[K] && C.pup.r3.arms[K].rest) || 'rest', bw = .5, exp = null, ew = .5;
    const ks = Object.keys(R.arms);
    for (const m of C.acts) {
      const w = E.win(t, m.t0, m.t1, m.r ?? .2); if (w < .5) continue;
      const arm = m.arm ? String(m.arm) : null;
      let mine, s = null;
      if (m.k === 'reach') { mine = (arm || (ks.length === 1 ? ks[0] : 'B')) === K;
        s = !m.to || Array.isArray(m.to) ? 'open' : m.to.at ? 'grip' : /hand/.test(m.to.part || 'hand') ? 'grip' : /^shoulder/.test(m.to.part) ? 'lay' : 'flat'; }
      else if (ONE[m.k]) { mine = (arm || DEF[m.k] || 'B').includes(K); s = ONE[m.k]; }
      else if (BOTH[m.k]) { mine = !arm || arm.includes(K); s = BOTH[m.k]; }
      else mine = arm ? arm.includes(K) : false;
      if (!mine) continue;
      if (m.hand && HANDS[m.hand] && w >= ew) { exp = m.hand; ew = w; }
      if (s && w >= bw) { best = s; bw = w; }
    }
    if (!heldBy) { heldBy = {}; for (const sh of STORY.shots) for (const c of sh.chars) for (const m of c.acts) if (m.k === 'held') (heldBy[m.by] || (heldBy[m.by] = [])).push(m); }
    for (const m of heldBy[C.id] || []) if ((m.arm || 'B') === K && E.win(t, m.t0, m.t1, m.r ?? .25) >= .5) best = 'grip';
    return exp || best;
  }

  /* ---------------------------------------------------------------- sleeves */
  function bones(a, v, sh, el) {
    const ua = sh, fa = sh + clamp(wrap(el), -a.emax, a.emax);
    const S = a.s, El = add(S, dir(ua), a.L1);
    return { S, El, ua, fa, d1: dir(ua), d2: dir(fa), O: add(El, dir(fa), v.end * a.L2), L2: a.L2 };
  }
  /* the shoulder cap: a fixed pie over the top of the shoulder joint (it does not turn with the arm), filled with the
     sleeve colour and outlined only along its top arc. The arm's own round top passes under it, so the shoulder line
     stays where the painting has it and a raised arm shows a seam curve, never a gap or a ball joint. */
  function cap(S, r, sx, pin, El, rE) {
    const d = sub(El, S), L1 = Math.hypot(d[0], d[1]) || 1, ps = [], runs = [];
    let run = [];
    for (let i = 0; i <= 24; i++) {
      const ph = (90 - (90 + pin) * i / 24) * D2R, q = [S[0] + sx * r * Math.sin(ph), S[1] - r * Math.cos(ph)];
      ps.push(q);
      // the part of the arc that lies over the upper arm is the arm's own top: no line there (a raised arm flows into the
      // shoulder line instead of showing a seam arc)
      const t = ((q[0] - S[0]) * d[0] + (q[1] - S[1]) * d[1]) / (L1 * L1), tc = clamp(t, 0, 1);
      const ax = [S[0] + d[0] * tc, S[1] + d[1] * tc], inside = t > .02 && Math.hypot(q[0] - ax[0], q[1] - ax[1]) < (r + (rE - r) * tc) * .985;
      if (inside) { if (run.length > 1) runs.push(run); run = []; } else run.push(q);
    }
    if (run.length > 1) runs.push(run);
    return { fill: poly([S, ...ps]), arc: runs.map((rn) => 'M' + rn.map(pt).join('L')).join('') };
  }
  /* fitted sleeve (hoodie): one tube shoulder -> elbow -> cuff, a ribbed cuff band, a shadow side and soft folds */
  function fitted(g, v, sg) {
    const { S, El, O, d1, d2 } = g, [rS, rE, rW] = v.r, [cl, rc] = v.cuff;
    const Cs = add(O, d2, -cl), n1 = perp(d1), n2 = perp(d2), nE = nrm(add(n1, n2));
    const ins = -sg;                                     // the arm's inner side (toward the body at rest)
    const sil = circ(S, rS) + caps(S, El, rS, rE, false, true) + caps(El, add(Cs, d2, -rW * .25), rE, rW, false, true);
    const off = (p, n, r, u) => add(p, n, ins * r * u);
    const shade = 'M' + [off(add(S, d1, rS * 1.1), n1, rS, .62), off(El, nE, rE, .64), off(add(Cs, d2, -rW * .1), n2, rW, .64)].map(pt).join('L');
    // folds: long soft creases running from the inner edge up and across, like the painting's sleeve
    const fold = [];
    const crease = (A, B, n, r, u0, a0, u1, a1, cv) => { const p0 = add(lerp(A, B, u0), n, ins * r * a0), p1 = add(lerp(A, B, u1), n, ins * r * a1);
      fold.push(qd(p0, add(lerp(p0, p1, .5), n, ins * r * cv), p1)); };
    crease(El, Cs, n2, rW, .34, .9, .12, -.15, .22); crease(El, Cs, n2, rW, .72, .88, .5, .05, .2); crease(El, Cs, n2, rW, .92, -.85, .78, -.3, -.15);
    crease(S, El, n1, rS, .9, .86, .7, .3, .15);
    const bd = wrap(g.fa - g.ua);
    if (Math.abs(bd) > 12) {                             // elbow crease on the inside of the bend, longer as it bends
      const s = Math.sign(bd), p0 = add(El, nE, s * rE * .92), L = Math.min(1, (Math.abs(bd) - 12) / 60);
      fold.push(qd(p0, add(add(p0, nE, -s * rE * .45 * L), d1, rE * .15), add(p0, nE, -s * rE * .9 * L)));
    }
    // cuff: a band with softly rounded corners, a little narrower than the sleeve, its seam line under the sleeve's puff
    const Ca = add(Cs, d2, -rc * .1), cuff = poly([add(Ca, n2, rc), add(O, n2, rc * .96), add(O, n2, -rc * .96), add(Ca, n2, -rc)]);
    const cline = 'M' + pt(add(add(O, d2, -rc * .18), n2, rc * .7)) + 'L' + pt(add(add(O, d2, -rc * .18), n2, -rc * .7));
    return { sil, shade, folds: fold.join(''), cuff, cline, cap: cap(S, rS, -sg, v.pin ?? 40, El, rE), root: add(O, d2, -rc * .3), open: add(O, d2, -rc * .45) };
  }
  /* bell sleeve (robe): a wide cloth shape at every angle. The top side rests on the arm (painted widths r); the
     armpit side always keeps cloth volume (rl, quads along both bones); each lip of the opening drops with gravity by
     how much it faces down (the armpit-side lip hangs into the hem), then the drape runs back up to the armpit on the
     torso. A forearm raised well above level lets the sleeve fall back to the elbow: the opening there widens (bunched
     cloth) and hangs longer, and the bare forearm shows; an arm hanging down flares into a bell. The opening shows the
     darker lining. Fixed per-arm sides, so it is continuous at every angle (no flips). */
  function bell(g, v, sg) {
    const { S, El, d1, d2 } = g, [rS, rE, rW] = v.r;
    const up = clamp((-d2[1] - .45) * 2.2, 0, 1);
    const O = lerp(g.O, add(El, d2, rE * .9), up * .9);
    const n2 = perp(d2), n1 = perp(d1);
    const inn = [-sg * n2[0], -sg * n2[1]];                       // the forearm's side that faces the armpit at rest
    const down = clamp(d2[1], 0, 1) ** 2, rWo = rW * (1 + .4 * up + .9 * down);   // bunched / flared opening
    const Li = add(O, inn, rWo), Lo = add(O, inn, -rW * (1 + .2 * up + .6 * down));
    const drop = (ny) => v.hang * clamp(.3 + ny + .55 * up, 0, 1); // a lip facing down hangs the full length
    const hi = drop(inn[1]), Hm = add(add(Li, [0, 1], hi), d2, -v.flare * hi * (1 - up));
    const Lo2 = add(Lo, [0, 1], Math.min(drop(-inn[1]) * .8, v.hang * Math.abs(d2[0]) * .75 * (1 - up)));   // never deeper than the curtain: no lone flap
    const A0 = v.edge[0], s1 = -sg, Eb = add(El, n1, -s1 * rE);
    let c = lerp(Hm, A0, .5); c = [c[0], Math.max(c[1] + v.sag * hi, Eb[1] + rE * .6)];
    const lipC = add(lerp(Lo2, Hm, .5), d2, v.lip * rW * (1 - up));
    const open = qpts(Lo2, lipC, Hm, 8);
    const drape = poly([S, El, Lo, Lo2, ...open, ...qpts(Hm, c, A0, 10), ...v.edge.slice(1)]);
    const rl = v.rl || [rS, rE * 1.9, rW * 1.7], in1 = [-sg * n1[0], -sg * n1[1]];
    // cloth volume on the armpit side of both bones (joined by a fan at the elbow), and a curtain hanging straight down
    // from the forearm's lower edge (as long as the forearm is level), so no pose shows a thin tube or a lone sliver
    const nd = n2[1] >= 0 ? n2 : [-n2[0], -n2[1]], cd = v.hang * Math.abs(d2[0]) * .75 * (1 - up);
    const Eb2 = add(El, nd, rW), Ob = add(O, nd, rW);
    const vol = poly([S, El, add(El, in1, rl[1]), add(S, in1, rl[0])]) + poly([El, O, add(O, inn, rl[2]), add(El, inn, rl[1])])
      + poly([El, add(El, in1, rl[1]), add(El, inn, rl[1])])
      + (cd > 1 ? poly([Eb2, Ob, add(Ob, [0, 1], cd), add(Eb2, [0, 1], cd * .6)]) : '');
    const sil = circ(S, rS) + caps(S, El, rS, rE, false, true) + caps(El, O, rE, rW, false, false) + vol + drape;
    const back = add(lerp(Lo2, Hm, .55), d2, -(1.1 - v.lip) * rW);
    const lining = 'M' + pt(Lo2) + open.map((p) => 'L' + pt(p)).join('') + qpts(Hm, back, add(Lo2, d2, -rW * .25), 8).map((p) => 'L' + pt(p)).join('') + 'Z';
    const fold = [], fk = clamp(hi / v.hang * 1.4 - .4, 0, 1);    // long folds only where the cloth really hangs
    if (fk > .05) for (const [u, k] of [[.3, .5], [.65, .25]]) { const a = add(lerp(El, O, u), [0, 1], rE * .7), b = lerp(Hm, A0, k);
      const e = lerp(a, b, .82 * fk); fold.push(qd(a, add(lerp(a, e, .5), d2, rW * .35 * fk), e)); }
    const shade = fk > .05 ? 'M' + pt(add(lerp(Hm, A0, .12), [0, -1], rW * .7)) + 'Q' + pt(add(c, [0, -1], rW * 1.2)) + ' ' + pt(add(lerp(Hm, A0, .62), [0, -1], rW * .8)) : '';
    const rim = qd(add(Lo, d2, -rW * .15), add(lerp(Lo, O, .5), d2, rW * .1), add(O, inn, rW * .2));
    return { sil, lining, shade, folds: fold.join(''), rim, cap: cap(S, rS, -sg, v.pin ?? 40, El, rE), root: add(O, d2, -rW * .3), open: add(O, d2, -rW * .6) };
  }
  /* a hand drawing placed at wrist O, forearm angle ang (deg), hand length hl, palm width hw; sx = 1 (arm B) / -1 (A).
     Fingers and thumb become tapered outlines (tips ~70% of the base, round), so they read slimmer than round strokes;
     cel shading: a band on the side turned away from the light (screen top-left), on the palm and on every digit, as
     wide as the side faces away (it fades out when the hand points at the light: no popping). */
  const LIGHT = nrm([-.55, -.83]);
  function clipHalf(ps, o, n, d0) {   // the part of polygon ps where (q - o).n >= d0 (Sutherland-Hodgman, one plane)
    const f = (q) => (q[0] - o[0]) * n[0] + (q[1] - o[1]) * n[1] - d0, out = [];
    for (let i = 0; i < ps.length; i++) { const a = ps[i], b = ps[(i + 1) % ps.length], fa = f(a), fb = f(b);
      if (fa >= 0) out.push(a);
      if ((fa >= 0) !== (fb >= 0)) out.push(lerp(a, b, fa / (fa - fb))); }
    return out;
  }
  function handGeo(h, O, ang, hl, hw, sx) {
    const xs = hw / .46, a = (ang - h.bend * sx) * D2R, c = Math.cos(a), s = Math.sin(a);
    const X = (q) => { const x = q[0] * xs * sx, y = q[1] * hl; return [O[0] + c * x - s * y, O[1] + s * x + c * y]; };
    const hx = [c * sx, s * sx];                                   // the drawing's +x (thumb side) in local units
    const lit = hx[0] * LIGHT[0] + hx[1] * LIGHT[1], side = lit > 0 ? -1 : 1, k = clamp(Math.abs(lit) * 1.3, 0, 1);
    const scale = (xs + hl) / 2;
    function digit(f) {          // a finger as a chain of tapered capsules (robust when it curls) + its shadow strip
      const P = f.p.map(X), n = P.length, w0 = f.w * .84 * scale / 2, w1 = w0 * .68;
      const len = [0]; for (let i = 1; i < n; i++) len.push(len[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
      const W = len.map((l) => w0 + (w1 - w0) * (len[n - 1] ? l / len[n - 1] : 0));
      let d = '', sh = '';
      for (let i = 0; i + 1 < n; i++) {
        d += caps(P[i], P[i + 1], W[i], W[i + 1], true, true);
        if (k > .08) { let m = perp(nrm(sub(P[i + 1], P[i]))); if (m[0] * hx[0] + m[1] * hx[1] < 0) m = [-m[0], -m[1]];
          const o = side * .9, q = side * (.9 - .95 * k);
          sh += poly([add(P[i], m, o * W[i]), add(P[i + 1], m, o * W[i + 1]), add(P[i + 1], m, q * W[i + 1]), add(P[i], m, q * W[i])]); }
      }
      return { d, sh };
    }
    const palmP = h.palm.map(X);
    const ph = clipHalf(palmP, O, [hx[0] * side, hx[1] * side], hw * (.5 - .36 * k));
    return { palm: poly(palmP), palmShade: k > .08 && ph.length > 2 ? poly(ph) : '', fingers: h.fingers.map(digit), thumb: digit(h.thumb),
      lines: h.lines.map((ps) => 'M' + ps.map((q) => pt(X(q))).join('L')).join('') };
  }
  /* every path of one vector arm for the pose (sh, el) and hand drawing h: used by draw() and tools/rig_check.py */
  function armPaths(a, v, sh, el, K, h) {
    const sg = K === 'A' ? 1 : -1, sx = -sg;
    const g = bones(a, v, sh, el);
    const S = v.style === 'bell' ? bell(g, v, sg) : fitted(g, v, sg);
    const hl = v.hand[0];
    // the wrist: where the drawing's palm centre lands on the bones' hand point, but never more than a little past the
    // sleeve end (a raised bell sleeve falls back: then the forearm shows between the opening and the hand)
    const tO = (S.root[0] - g.El[0]) * g.d2[0] + (S.root[1] - g.El[1]) * g.d2[1];
    const tH = a.L2 - h.c * hl, O = add(g.El, g.d2, v.style === 'bell' ? Math.max(tH, tO - .3 * hl) : Math.min(tH, tO + .12 * hl));
    let ha = wrap(g.fa);
    if (h.drape && Math.abs(ha) > h.drape) ha = Math.sign(ha) * h.drape;
    S.hand = handGeo(h, O, ha, hl, v.hand[1], sx);
    S.stub = 'M' + pt(S.open) + 'L' + pt(O);           // forearm skin from inside the sleeve to the wrist
    S.fr = v.hand[1] * .3;
    return S;
  }

  const setD = (e, d) => { if (e) e.setAttribute('d', d); };
  const setW = (e, d, w) => { if (e) { e.setAttribute('d', d); e.setAttribute('stroke-width', f2(w)); } };
  const ARM = ['wi', 'w', 'i', 'f', 'l', 's', 'd', 'k', 'K', 'hx', 'hb', 'hp', 'hs', 'hF', 'ht', 'hd', 'r', 'ci', 'cf', 'cd'];
  const els = new Map();
  const get = (p, K) => { const k = p + K; if (!els.has(k)) { const o = {}; for (const s of ARM) o[s] = E.$(`${p}-v${K}${s}`); els.set(k, o); } return els.get(k); };

  return {
    HANDS, shapeOf, armPaths,
    /* shoulder top of a vector-armed or rig v2 puppet (local units), for `reach to=<who>.shoulder` */
    shoulder(R, V, K) { const a = R.arms[K], r = V && V.arms[K] ? V.arms[K].r[0] : .2 * a.L1, q = lerp(R.n, a.s, .6); return [q[0], q[1] - r * .25]; },
    draw(C, p, P, t) {
      const R = C.pup.r2, V = C.pup.r3, iw = V.iw;
      for (const [K, a] of Object.entries(R.arms)) {
        const v = V.arms[K]; if (!v) continue;
        const h = HANDS[shapeOf(C, K, t, R)] || HANDS.rest;
        const S = armPaths(a, v, P['sh' + K], P['el' + K], K, h), H = S.hand;
        const e = get(p, K);
        setD(e.i, S.sil); setD(e.f, S.sil); setD(e.s, S.shade); setD(e.d, S.folds);
        setD(e.k, S.cap.fill); setD(e.K, S.cap.arc);
        if (S.lining) { setD(e.l, S.lining); setD(e.r, S.rim); }
        if (S.cuff) { setD(e.ci, S.cuff); setD(e.cf, S.cuff); setD(e.cd, S.cline); }
        setW(e.wi, S.stub, 2 * S.fr + 2 * iw); setW(e.w, S.stub, 2 * S.fr);   // under the sleeve: it comes out of the opening
        setD(e.hx, H.palm + H.fingers.map((f) => f.d).join('') + H.thumb.d);   // one ink silhouette, grown by the line
        for (const [grp, on] of [[e.hb, !h.front], [e.hF, !!h.front]]) {   // digits back to front: thin outline, skin, shade
          if (!grp) continue; const ch = grp.children;
          for (let i = 0; i < 4; i++) { const f = H.fingers[i]; setD(ch[3 * i], on ? f.d : ''); setD(ch[3 * i + 1], on ? f.d : ''); setD(ch[3 * i + 2], on ? f.sh : ''); }
        }
        setD(e.hp, H.palm); setD(e.hs, H.palmShade);
        if (e.ht) { const ch = e.ht.children; setD(ch[0], H.thumb.d); setD(ch[1], H.thumb.d); setD(ch[2], H.thumb.sh); }
        setD(e.hd, H.lines);
      }
    },
  };
})();
