// Frame planner for the fastraster compositor (fframes-style static layer cache, our own code).
// For each shot it finds which children of each parallax layer never change during the shot (sampled every 1/15 s),
// writes those runs once as a static SVG (rasterized once in Rust), and per frame emits:
//   cached raster + its projection matrix   for static runs
//   a small live SVG                        for runs that move (puppets, fx, blend-mode grades)
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { serialize } from './scene.mjs';

const ser = (n) => { const o = []; serialize(n, o); return o.join(''); };
// serialize an element without its own transform/opacity (its content in its own coordinates)
const strip = (n) => { const o = []; serialize(n, o, true); return o.join(''); };
const NS = 'xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"';

// 2x3 affine [a,b,c,d,e,f] (x' = a x + c y + e, y' = b x + d y + f)
const mul = (m, n) => [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3],
  m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]];
const I = [1, 0, 0, 1, 0, 0];
export function parseTransform(s) {
  let m = I;
  for (const [, fn, args] of (s || '').matchAll(/(\w+)\s*\(([^)]*)\)/g)) {
    const a = args.split(/[\s,]+/).filter(Boolean).map(Number);
    if (fn === 'translate') m = mul(m, [1, 0, 0, 1, a[0], a[1] || 0]);
    else if (fn === 'scale') m = mul(m, [a[0], 0, 0, a[1] ?? a[0], 0, 0]);
    else if (fn === 'rotate') { const r = a[0] * Math.PI / 180, c = Math.cos(r), s2 = Math.sin(r);
      if (a.length > 1) m = mul(mul(mul(m, [1, 0, 0, 1, a[1], a[2]]), [c, s2, -s2, c, 0, 0]), [1, 0, 0, 1, -a[1], -a[2]]);
      else m = mul(m, [c, s2, -s2, c, 0, 0]); }
    else if (fn === 'matrix') m = mul(m, a);
    else if (fn === 'skewX') m = mul(m, [1, 0, Math.tan(a[0] * Math.PI / 180), 1, 0, 0]);
    else if (fn === 'skewY') m = mul(m, [1, Math.tan(a[0] * Math.PI / 180), 0, 1, 0, 0]);
  }
  return m;
}
const inv = (m) => { const det = m[0] * m[3] - m[1] * m[2];
  return [m[3] / det, -m[1] / det, -m[2] / det, m[0] / det, (m[2] * m[5] - m[3] * m[4]) / det, (m[1] * m[4] - m[0] * m[5]) / det]; };
const ap = (m, x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]];

export function makePlanner(scene, cacheDir, W = 1080, H = 1920) {
  fs.mkdirSync(cacheDir, { recursive: true });
  const plans = new Map();
  const kids = (el) => [...el.children];
  const isDefs = (el) => (el.localName || el.tagName).toLowerCase() === 'defs';

  function planShot(sh) {
    // sample the whole shot (plus its dissolve-in) and keep, per child, every distinct serialization
    const ts = [];
    const pre = sh.tr === 'whip' ? .32 : sh.hard ? 0 : (sh.xf ?? (scene.story.xf ? scene.story.xf.d : .25));   // the engine's dissolve length (xfade; whip push-in .32 s)
    for (let t = Math.max(0, sh.t0 - pre); t < Math.min(scene.dur, sh.t1 + .05); t += 1 / 15) ts.push(t);
    const g = scene.byId(sh.id);
    const layerIds = new Set(sh.layers.map((l) => l.id));
    const groups = [g, ...kids(g).filter((c) => layerIds.has(c.getAttribute('id')))];
    const seen = new Map();   // element -> Set of serializations
    const seen2 = new Map();  // element -> Set of serializations without its own transform/opacity
    const mt = new Map();     // element -> its full matrices over the samples
    const mats = new Map();   // layer element -> list of matrices
    const dofs = new Map();   // layer element -> set of depth-of-field blur values (engine.js `data-dof`; none = sharp)
    for (const t of ts) {
      scene.pose(t);
      for (const gr of groups) {
        if (gr !== g) { if (!mats.has(gr)) mats.set(gr, []); mats.get(gr).push(parseTransform(gr.getAttribute('transform')));
          if (!dofs.has(gr)) dofs.set(gr, new Set()); dofs.get(gr).add(gr.getAttribute('filter') ? gr.getAttribute('data-dof') : ''); }
        for (const c of kids(gr)) { if (gr === g && layerIds.has(c.getAttribute('id'))) continue;
          if (!seen.has(c)) { seen.set(c, new Set()); seen2.set(c, new Set()); mt.set(c, []); }
          seen.get(c).add(ser(c));
          seen2.get(c).add(strip(c));
          mt.get(c).push(mul(gr === g ? I : parseTransform(gr.getAttribute('transform')), parseTransform(c.getAttribute('transform')))); }
      }
    }
    // moves only as a whole (rain sheet, wave, mote): rasterize once, re-project each frame (fframes' subtree cache)
    const isMoving = (c) => { const v = seen2.get(c); return v && v.size === 1 && !isStatic(c) && !/mix-blend-mode|<image/.test([...v][0]) && [...v][0].length > 0; };
    const isStatic = (c) => { const v = seen.get(c); return v && v.size === 1 && !/mix-blend-mode/.test([...v][0]); };
    const region = (ms) => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9, sc = 1;
      for (const m of ms) { const iv = inv(m); sc = Math.max(sc, Math.hypot(m[0], m[1]));
        for (const [x, y] of [[-40, -40], [W + 40, -40], [-40, H + 40], [W + 40, H + 40]]) { const [u, v] = ap(iv, x, y);
          x0 = Math.min(x0, u); y0 = Math.min(y0, v); x1 = Math.max(x1, u); y1 = Math.max(y1, v); } }
      return [[Math.floor(x0), Math.floor(y0), Math.ceil(x1 - x0) + 1, Math.ceil(y1 - y0) + 1], Math.min(2, Math.max(1, sc))]; };
    const plan = [];
    for (const gr of kids(g)) {
      const isLayer = layerIds.has(gr.getAttribute('id'));
      if (isDefs(gr)) continue;
      const children = isLayer ? kids(gr) : [gr];
      // the visible area of this layer over the whole shot, in layer coordinates, and the sharpest zoom it is seen at
      let bb = [0, 0, W, H], scale = 1;
      if (isLayer) {
        let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
        for (const m of mats.get(gr)) { const iv = inv(m); scale = Math.max(scale, Math.hypot(m[0], m[1]));
          for (const [x, y] of [[-40, -40], [W + 40, -40], [-40, H + 40], [W + 40, H + 40]]) { const [u, v] = ap(iv, x, y);
            x0 = Math.min(x0, u); y0 = Math.min(y0, v); x1 = Math.max(x1, u); y1 = Math.max(y1, v); } }
        bb = [Math.floor(x0), Math.floor(y0), Math.ceil(x1 - x0) + 1, Math.ceil(y1 - y0) + 1];
        scale = Math.min(2, Math.max(1, scale));
      }
      const layerDefs = isLayer ? children.filter(isDefs) : [];
      // depth of field: a layer blurred by one constant amount over the shot is pre-blurred once in its static rasters;
      // a racking focus (the blur changes) draws the whole layer live, blurred each frame
      const dv = isLayer ? dofs.get(gr) : null;
      const dofConst = dv && dv.size === 1 && [...dv][0] ? gr.getAttribute('filter') : null;
      const dofLive = dv && dv.size > 1;
      if (dofConst && +[...dv][0] >= 1.5) scale = 1;   // a blurred layer needs no extra resolution (and blurs 4x faster)
      let run = null;
      for (const c of children) {
        if (isDefs(c)) continue;
        if (dofLive) { if (!run || run.static) plan.push(run = { static: false, layer: gr, els: [c], bb, scale, layerDefs }); else run.els.push(c); continue; }
        if (isMoving(c)) {
          const [rbb, rsc] = region(mt.get(c));
          plan.push({ static: true, moving: c, layer: isLayer ? gr : null, els: [c], bb: rbb, scale: rsc, layerDefs, flt: dofConst });
          run = null; continue;
        }
        const st = isStatic(c);
        if (!run || run.static !== st) plan.push(run = { static: st, layer: isLayer ? gr : null, els: [c], bb, scale, layerDefs, flt: st ? dofConst : null });
        else run.els.push(c);
      }
    }
    // write each static run once
    for (const r of plan.filter((p) => p.static)) {
      let body = r.moving ? strip(r.moving) : r.els.map(ser).join('');
      if (r.flt) body = `<g filter="${r.flt}">${body}</g>`;
      const defs = ser(scene.svg.querySelector('defs')) + [...g.querySelectorAll('defs')].map(ser).join('') + r.layerDefs.map(ser).join('');
      const [bx, by, bw, bh] = r.bb;
      const svg = `<svg ${NS} viewBox="${bx} ${by} ${bw} ${bh}" width="${bw}" height="${bh}">${defs}${body}</svg>`;
      r.key = crypto.createHash('sha1').update(svg + r.scale).digest('hex').slice(0, 16);
      r.file = path.join(cacheDir, r.key + '.svg');
      if (!fs.existsSync(r.file)) fs.writeFileSync(r.file, svg);
    }
    return plan;
  }


  const SPECIAL = ['filter', 'mask', 'clip-path', 'style'];
  const live = (passes, markup) => { const prev = passes[passes.length - 1];
    if (prev && prev.svgBody !== undefined) prev.svgBody += markup; else passes.push({ svgBody: markup }); };
  const mstr = (m) => `matrix(${m.map((v) => +v.toFixed(5)).join(',')})`;
  function emit(el, M, op, passes, layerDefs, flt) {
    if (el.nodeType !== 1 || el.getAttribute('display') === 'none') return;
    const tag = (el.localName || el.tagName).toLowerCase();
    const o = Number(el.getAttribute('opacity') ?? 1);
    if (!(o > 0)) return;
    if (tag === 'defs') { live(passes, ser(el)); return; }
    const Mel = mul(M, parseTransform(el.getAttribute('transform')));
    if (flt) {   // inside a depth-of-field blurred layer: drawn live under the layer's own filter
      live(passes, `<g transform="${mstr(M)}"${op < 1 ? ` opacity="${op}"` : ''}>${layerDefs.map(ser).join('')}<g filter="${flt}">${ser(el)}</g></g>`);
      return;
    }
    if (tag === 'image' && !SPECIAL.some((a) => el.hasAttribute(a))) {
      const [x, y, w, h] = ['x', 'y', 'width', 'height'].map((k) => Number(el.getAttribute(k) || 0));
      passes.push({ img: el.getAttribute('href') || el.getAttribute('xlink:href'), m: Mel, x, y, w, h, op: op * o });
      return;
    }
    const plainGroup = tag === 'g' && !SPECIAL.some((a) => el.hasAttribute(a)) && (o === 1 || el.children.length <= 1);
    if (plainGroup && el.querySelector('image')) { for (const c of el.children) emit(c, Mel, op * o, passes, layerDefs); return; }
    // anything else is drawn live, placed with the transform of its parents
    const a = op < 1 ? ` opacity="${op}"` : '';
    live(passes, `<g transform="${mstr(M)}"${a}>${layerDefs.map(ser).join('')}${ser(el)}</g>`);
  }

  return function frame(t) {
    scene.pose(t);
    const rootDefs = ser(scene.svg.querySelector('defs'));
    const shots = [];
    for (const sh of scene.story.shots) {
      const g = scene.byId(sh.id);
      if (!g || g.getAttribute('display') === 'none') continue;
      if (!plans.has(sh.id)) { plans.set(sh.id, planShot(sh)); scene.pose(t); }
      const plan = plans.get(sh.id);
      const shotDefs = [...g.querySelectorAll('defs')].map(ser).join('');
      const passes = [];
      const G = parseTransform(g.getAttribute('transform'));   // whole-shot move (whip slide, push zoom); identity otherwise
      for (const r of plan) {
        const L = mul(G, r.layer ? parseTransform(r.layer.getAttribute('transform')) : I);
        if (r.static) {
          const [bx, by] = r.bb;
          let M = L, op = 1;
          if (r.moving) { if (r.moving.getAttribute('display') === 'none') continue;
            M = mul(L, parseTransform(r.moving.getAttribute('transform'))); op = Number(r.moving.getAttribute('opacity') ?? 1); if (!(op > 0)) continue; }
          const pass = { cache: r.key, file: r.file, scale: r.scale, op, m: mul(mul(M, [1, 0, 0, 1, bx, by]), [1 / r.scale, 0, 0, 1 / r.scale, 0, 0]) };
          if (r.moving) pass.mv = 1;   // an fx sheet sliding on its own (rain, waves, motes): adaptive motion blur ignores it
          passes.push(pass);
        } else {
          // live content: walk it so puppet parts (<image>) become cached-raster passes; vectors stay live SVG
          const flt = r.layer && r.layer.getAttribute('filter');
          for (const el of r.els) emit(el, L, 1, passes, r.layerDefs, flt);
        }
      }
      for (const p of passes) if (p.svgBody !== undefined) {
        p.svg = `<svg ${NS} viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">${rootDefs}${shotDefs}${p.svgBody}</svg>`; delete p.svgBody; }
      const mb = g.getAttribute('filter') ? Number(g.getAttribute('data-mb') || 0) : 0;   // whip blur (engine.js, cinematic)
      const so = mb ? { op: Number(g.getAttribute('opacity') ?? 1), passes, blur: mb } : { op: Number(g.getAttribute('opacity') ?? 1), passes };
      const clip = g.getAttribute('data-clip');   // light-seam wipe (engine.js reelPost): the incoming shot shows only [x0, x1)
      if (clip) so.clipx = clip.split(' ').map(Number);
      shots.push(so);
    }
    // x21 flash cut: the white #tflash rect sits on top of every shot, outside them
    const tf = scene.byId('tflash'), tfo = tf ? Number(tf.getAttribute('opacity') ?? 0) : 0;
    if (tfo > 0) shots.push({ op: 1, passes: [{ svg: `<svg ${NS} viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">${ser(tf)}</svg>` }] });
    // light-seam wipe: the glowing seam line sits on top of every shot (drawn live, only while a wipe runs)
    const sm = scene.byId('tseam'), smo = sm ? Number(sm.getAttribute('opacity') ?? 0) : 0;
    if (smo > 0) shots.push({ op: 1, passes: [{ svg: `<svg ${NS} viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">${ser(sm)}</svg>` }] });
    // the explainer's 'grey' beat sets a CSS filter on the whole scene
    const f = (scene.svg.getAttribute('style') || '').match(/grayscale\(([\d.]+)\)\s*brightness\(([\d.]+)\)/);
    return f ? { shots, grey: [+f[1], +f[2]] } : { shots };
  };
}
