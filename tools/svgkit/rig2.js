/* rig v2 runtime (compile.py appends this, and keeps engine.js's r2 hooks, only when rig v2 is on: motion_preset
   cinematic without `rig2: false`). Puppets cut by tools/svgkit/rig2.py: the head bends into the shoulders (bands turn by
   head x w_i about the neck), arms have a shoulder and an elbow, `reach` solves the arm with 2-bone IK, `held` props ride
   a hand. Angles use the code-drawn rig's convention: 0 = hanging down, + = toward screen-left (arm A's outside). */
const R2 = (() => {
  const wrap = (a) => ((((a + 180) % 360) + 360) % 360) - 180;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const mul = (m, n) => [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3],
    m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]];
  const inv = (m) => { const d = m[0] * m[3] - m[1] * m[2];
    return [m[3] / d, -m[1] / d, -m[2] / d, m[0] / d, (m[2] * m[5] - m[3] * m[4]) / d, (m[1] * m[4] - m[0] * m[5]) / d]; };
  const ap = (m, p) => [m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5]];
  const rotm = (deg) => { const r = deg * Math.PI / 180, c = Math.cos(r), s = Math.sin(r); return [c, s, -s, c, 0, 0]; };
  const rotp = (p, o, deg) => { const r = deg * Math.PI / 180, c = Math.cos(r), s = Math.sin(r), dx = p[0] - o[0], dy = p[1] - o[1];
    return [o[0] + c * dx - s * dy, o[1] + s * dx + c * dy]; };
  let byId = null, depth = 0;
  const find = (id) => { if (!byId) { byId = {}; for (const sh of STORY.shots) for (const c of sh.chars) byId[c.id] = c; } return byId[id]; };
  /* a character's local units (inside <p>-up, before its flip) -> stage coordinates, exactly as poseChar draws it */
  function M(P) {
    let m = [P.s * P.flip, 0, 0, P.s, P.x + P.dx, P.y + P.dy];
    m = mul(m, rotm(P.rot));
    const by = 1 + (P.breath || 0), bx = CINE ? 1 + (P.breath || 0) * .35 : 1;
    return mul(mul(mul(mul(m, [1, 0, 0, 1, 0, -120]), rotm(P.lean)), [bx, 0, 0, by, 0, 0]), [1, 0, 0, 1, 0, 120]);
  }
  /* forward kinematics of a rig v2 arm: [elbow, hand] in local units for the pose's (shK, elK) */
  function fk(a, sh, el) {
    const du = wrap(sh - a.u0), de = wrap(clamp(el, -a.emax, a.emax) - a.f0);
    const e = rotp(a.e, a.s, du);
    const h0 = rotp(a.h, a.s, du);
    return [e, rotp(h0, e, de)];
  }
  /* 2-bone IK (same as tools/rig_check.py ik): absolute engine angles [upper, elbow] that put the hand on T */
  function ik(a, T, pref) {
    const S = a.s, L1 = a.L1, L2 = a.L2, dx = T[0] - S[0], dy = T[1] - S[1];
    const dmin = Math.sqrt(Math.max(1e-6, L1 * L1 + L2 * L2 - 2 * L1 * L2 * Math.cos((180 - a.emax) * Math.PI / 180)));
    const d = Math.min(L1 + L2 - 1e-3, Math.max(dmin, Math.hypot(dx, dy), Math.abs(L1 - L2) + 1e-3));
    const phi = Math.atan2(-dx, dy) * 180 / Math.PI;
    const al = Math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1)) * 180 / Math.PI;
    const be = Math.acos(clamp((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2), -1, 1)) * 180 / Math.PI;
    let best = null;
    for (const sg of [1, -1]) {
      const up = phi + sg * al, el = -sg * (180 - be), r = up * Math.PI / 180;
      const ex = S[0] - L1 * Math.sin(r), ey = S[1] + L1 * Math.cos(r);
      const score = pref === 'up' ? -ey : pref === 'out' ? Math.abs(ex - S[0]) : pref === 'in' ? -Math.abs(ex - S[0]) : ey;
      if (!best || score > best[0]) best = [score, up, el];
    }
    return [best[1], best[2]];
  }
  /* a point of another character (stage coords): hand / handA / handB / head / chest, or `at` in its local units */
  function point(spec, t, me) {
    if (Array.isArray(spec)) return spec;
    const O = find(spec.c); if (!O) return null;
    let Q;
    if (depth >= 2) Q = { x: O.x, y: O.y, s: O.s, flip: O.flip || 1, rot: 0, lean: 0, dx: 0, dy: 0, breath: 0, shA: 10, shB: -10, elA: 6, elB: -6 };
    else { depth++; try { Q = computePose(O, t); } finally { depth--; } }
    const m = M(Q), R = O.pup && O.pup.r2;
    if (spec.at) return ap(m, spec.at);
    const part = spec.part || 'hand';
    if (R) {
      if (part === 'head') return ap(m, R.hc);
      if (part === 'chest') return ap(m, [R.n[0], R.n[1] + 60]);
/*<r3>*/      if (/^shoulder/.test(part)) { let K = part.slice(8) || null, bd = 1e9;   // the top of a shoulder (the one nearer the reacher)
        if (!K) for (const k of Object.keys(R.arms)) { const q = ap(m, R.arms[k].s), dd = Math.abs(q[0] - me.x); if (dd < bd) { bd = dd; K = k; } }
        return K && R.arms[K] ? ap(m, R3.shoulder(R, O.pup.r3, K)) : ap(m, [R.n[0], R.n[1] + 30]); }/*</r3>*/
      let K = part === 'handA' ? 'A' : part === 'handB' ? 'B' : null;
      const ks = Object.keys(R.arms);
      if (!K && ks.length) {   // the hand nearer the one reaching
        let bd = 1e9; for (const k of ks) { const h = ap(m, fk(R.arms[k], Q['sh' + k], Q['el' + k])[1]); const dd = Math.abs(h[0] - me.x); if (dd < bd) { bd = dd; K = k; } } }
      if (K && R.arms[K]) return ap(m, fk(R.arms[K], Q['sh' + K], Q['el' + K])[1]);
      return ap(m, [R.hc[0], R.n[1] + 140]);
    }
    const tall = O.pup ? 470 : 330;   // code-drawn characters and old puppets: their head / a hand in front of the chest
    if (part === 'head') return ap(m, [0, -tall]);
    if (part === 'chest') return ap(m, [0, -tall * .62]);
    return ap(m, [60, -tall * .45]);
  }
  /* actions that point a hand at the body use IK on puppets (the code rig's angles are for its own drawn arms) */
  const want = (P, K, T, w, side) => { (P._ik || (P._ik = [])).push({ K, T, w, side }); };
  const ACT = {
    hand_chest(P, w, lt, u, a) { const K = a.arm || 'B'; want(P, K, 'chest' + K, w); },
    pray(P, w) { want(P, 'A', 'prayA', w); want(P, 'B', 'prayB', w); P.head += 8 * w; if (w > .5) P.eyes = 'C'; },
    phone(P, w) { want(P, 'B', 'face', w, 'down'); P.lookY += 7 * w; P.head += 4 * w; },
  };
  return {
    ACT,
    rest(P, C) { for (const [K, a] of Object.entries(C.pup.r2.arms)) { P['sh' + K] = a.u0; P['el' + K] = a.f0; } },
    post(P, C, t) {
      const R = C.pup && C.pup.r2;
      if (R) {
        const sd = C.seed;   // idle arm noise: a third of the code rig's (the painted rest pose stays put)
        if (R.arms.A) P.shA -= noise(sd + 1, t * .55) * 2; if (R.arms.B) P.shB += noise(sd + 2, t * .5) * 2;
        const goals = (P._ik || []).slice();
        for (const m of C.acts) {
          if (m.k !== 'reach' || !m.to) continue;
          const w = E.win(t, m.t0, m.t1, m.r ?? .35); if (w <= 0) continue;
          goals.push({ K: m.arm || (Object.keys(R.arms).length === 1 ? Object.keys(R.arms)[0] : 'B'), T: m.to, w, side: m.elbow, stage: true });
        }
        for (const gl of goals) {
          const a = R.arms[gl.K]; if (!a) continue;
          let T;
          if (gl.stage) { const pt = point(gl.T, t, P); if (!pt) continue; T = ap(inv(M(P)), pt); }
          else {   // body-relative goals, local units
            const L = a.L1 + a.L2, sg = gl.K === 'A' ? -1 : 1;
            if (gl.T.startsWith('chest')) T = [R.n[0] + sg * .12 * L, a.s[1] + .42 * a.L1];
            else if (gl.T.startsWith('pray')) T = [R.n[0] + sg * .03 * L, a.s[1] + .3 * a.L1];
            else T = [R.hc[0] + sg * .25 * L, R.hc[1] + .25 * L];
          }
          const [up, el] = ik(a, T, gl.side || a.side);
          P['sh' + gl.K] += wrap(up - P['sh' + gl.K]) * gl.w;
          P['el' + gl.K] += wrap(el - P['el' + gl.K]) * gl.w;
        }
        delete P._ik;
      }
      for (const m of C.acts) {   // a prop held in a hand rides the hand (`<who> hold a b what=<prop> arm=B`)
        if (m.k !== 'held') continue;
        const w = E.win(t, m.t0, m.t1, m.r ?? .25); if (w <= 0) continue;
        const pt = point({ c: m.by, part: m.arm ? 'hand' + m.arm : 'hand' }, t, P); if (!pt) continue;
        P.dx += (pt[0] + (m.dx || 0) - (P.x + P.dx)) * w; P.dy += (pt[1] + (m.dy || 0) - (P.y + P.dy)) * w;
      }
    },
    pose(C, p, P/*<r3>*/, t/*</r3>*/) {
      const R = C.pup.r2, th = clamp(P.head, -R.tilt, R.tilt), hx = P.headX, hy = CINE ? P.headY : 0;
      E.set(p + '-head', `translate(${hx.toFixed(1)},${hy.toFixed(1)}) rotate(${th.toFixed(2)})`);
      for (const [i, w] of R.bands) E.set(`${p}-hb${i}`, `translate(${(hx * w).toFixed(2)},${(hy * w).toFixed(2)}) rotate(${(th * w).toFixed(3)})`);
      for (const [K, a] of Object.entries(R.arms)) {
        E.set(`${p}-pa${K}`, `rotate(${wrap(P['sh' + K] - a.u0).toFixed(2)})`);
        E.set(`${p}-pf${K}`, `rotate(${wrap(clamp(P['el' + K], -a.emax, a.emax) - a.f0).toFixed(2)})`);
      }
/*<r3>*/      if (C.pup.r3) R3.draw(C, p, P, t);/*</r3>*/
    },
  };
})();
