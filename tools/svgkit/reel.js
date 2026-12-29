/* reel look (video-studio/research/fb_reel_visual_tips.md): persistent glowing lights, light-shaft beams and the
   light-seam wipe. compile.py appends this after engine.js only when a story uses one of them, so older stories keep
   byte-identical pages. Every effect changes only opacity/transform of an element whose content never changes, so the
   native renderer rasterizes each one once per shot and only re-projects it (no live blend modes or filters). */
const _cl = (u) => Math.min(1, Math.max(0, u));
/* fx glow: halo + hot core (+ reflection streak). Fades in over 0.3 s (out over 0.3 s after t1); flicker=1 adds a
   slow two-sine wobble (0.85-1.0) for oil lamps, candles and fire. */
FX.glow = function (f, t) {
  const e = E.$(f.id); if (!e) return;
  let a = _cl((t - f.t0) / .3) * _cl(((f.t1 ?? 1e9) + .3 - t) / .3) * (f.a ?? 1);
  if (f.flicker) { const p = f.ph || 0; a *= .925 + .045 * Math.sin(t * 7.3 + p) + .03 * Math.sin(t * 12.7 + 2.1 * p); }
  e.setAttribute('opacity', a.toFixed(3));
};
/* fx beam: a soft light shaft from (x, y) leaning `angle` degrees (foot to the right when > 0). Fades in over 0.6 s,
   sways about +-sway degrees (default 2) and breathes 0.8-1.0 at about 0.2 Hz; motes drift up inside the cone. */
FX.beam = function (f, t) {
  const e = E.$(f.id); if (!e) return;
  const p = f.ph || 0, a = _cl((t - f.t0) / .6) * _cl(((f.t1 ?? 1e9) + .6 - t) / .6) * (f.a ?? 1) * (.9 + .1 * Math.sin(t * 1.26 + p));
  const ang = (f.angle || 0) + (f.sway ?? 2) * Math.sin(t * .55 + p), r = -ang * Math.PI / 180, c = Math.cos(r), s = Math.sin(r);
  e.setAttribute('opacity', a.toFixed(3));
  e.setAttribute('transform', `translate(${f.x},${f.y}) rotate(${(-ang).toFixed(2)})`);
  for (let i = 0; i < (f.motes || 0); i++) {
    const m = E.$(f.id + 'm' + i); if (!m) continue;
    const h = E.hash(i + 7.7 + p), h2 = E.hash(i + 2.3 + p);
    const u = 1 - ((t * (.025 + h * .035) + h) % 1);            // position along the shaft (0 = source), rising slowly
    const w = f.w0 + (f.w1 - f.w0) * u, lx = (h2 * 2 - 1) * .38 * w + 10 * Math.sin(t * .7 + i), ly = u * f.len;
    const x = f.x + c * lx - s * ly, y = f.y + s * lx + c * ly;
    m.setAttribute('opacity', (a * Math.sin(Math.PI * u) * (.35 + .55 * Math.abs(Math.sin(t * (1 + h) + i)))).toFixed(3));
    m.setAttribute('transform', `translate(${x.toFixed(1)},${y.toFixed(1)})`);
  }
};
/* cut: wipe. While the incoming shot's transition runs (xf seconds before its start), it is drawn whole and opaque but
   clipped to the part the seam has passed; the outgoing shot stays fully drawn underneath. No frame holds two
   blended pictures (no ghosting). The seam (#tseam) is a thin white line with a soft glow riding the edge. */
function reelPost(t) {
  let seam = -1, sa = 0;
  for (const sh of STORY.shots) {
    if (sh.tr !== 'wipe') continue;
    const g = E.$(sh.id), r = E.$(sh.id + '-wcr'); if (!g || !r) continue;
    const d = sh.xf ?? .5, u = d > 0 ? (t - sh.t0 + d) / d : 1;
    if (u >= 0 && u < 1) {
      const q = E.ease(u, 'io'), X = sh.wdir < 0 ? 1080 * (1 - q) : 1080 * q;
      const x0 = sh.wdir < 0 ? X : 0, x1 = sh.wdir < 0 ? 1080 : X;
      g.setAttribute('opacity', '1');
      r.setAttribute('x', x0.toFixed(1)); r.setAttribute('width', Math.max(0, x1 - x0).toFixed(1));
      g.setAttribute('clip-path', `url(#${sh.id}-wc)`);
      g.setAttribute('data-clip', `${x0.toFixed(1)} ${x1.toFixed(1)}`);
      seam = X; sa = Math.min(1, u * 8, (1 - u) * 8);
    } else { g.removeAttribute('clip-path'); g.removeAttribute('data-clip'); }
  }
  const s = E.$('tseam');
  if (s) { s.setAttribute('opacity', seam >= 0 ? sa.toFixed(3) : '0'); if (seam >= 0) s.setAttribute('transform', `translate(${seam.toFixed(1)},0)`); }
}
