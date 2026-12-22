// Native overlays for fastrender: captions, stickers, callouts, verse/end/comment cards.
//
// HTML overlays are drawn by Chrome itself, but only once per distinct *look*: each "unit" (an overlay element or
// any element the engine moves with an inline CSS transform, e.g. a caption word) is screenshotted without its own
// transform/opacity, with the same fonts HyperFrames embeds (fonts.mjs). Every frame then only needs the unit's
// screen matrix and opacity (read from Chrome's own computed styles while engine.js poses the page), and fastraster
// draws the cached sprite. Fonts, text-stroke, shadows, emoji and wrapping are therefore Chrome's own pixels.
//
//   node overlays.mjs <build dir> [--pages 4]       writes <build>/.fastrender-cache/ovl-<hash>/frames.jsonl + sprites
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { hfFontCss } from './fonts.mjs';

const VERSION = 'ovl-5';
const W = 1080, H = 1920, PAD = 1000;   // the page has room around the frame so units laid out off-screen can be captured

function browserPath() {
  if (process.env.HYPERFRAMES_BROWSER_PATH && fs.existsSync(process.env.HYPERFRAMES_BROWSER_PATH)) return process.env.HYPERFRAMES_BROWSER_PATH;
  for (const root of ['/opt/pw-browsers', path.join(os.homedir(), '.cache/ms-playwright')]) {
    if (!fs.existsSync(root)) continue;
    const d = fs.readdirSync(root).filter((x) => x.startsWith('chromium_headless_shell-')).sort().pop();
    if (d) { const p = path.join(root, d, 'chrome-headless-shell-linux64/chrome-headless-shell'); if (fs.existsSync(p)) return p; }
  }
  return undefined;   // playwright's default
}

// runs inside the page
const PAGE_JS = String.raw`
window.gsap = { timeline: () => { const s = { fromTo: () => s, to: () => s, set: () => s, add: () => s }; return s; } };
window.__timelines = {};
window.__fr = (() => {
  const R = () => document.getElementById('root');
  const PROPS = ['color', 'font', 'letterSpacing', 'textTransform', 'webkitTextStroke', 'textShadow', 'background', 'border', 'borderRadius',
    'boxShadow', 'padding', 'width', 'whiteSpace', 'textAlign', 'lineHeight', 'paintOrder', 'filter'];
  let units = [];
  const isUnit = (el) => el instanceof HTMLElement && (el.parentElement === R() || (el.style.transform && el.style.transform !== ''));
  function frame(t) {
    renderAll(t);
    const root = R();
    units = [];
    const walk = (el, parent) => {
      for (const c of el.children) {
        if (c.parentElement === root && c.tagName.toLowerCase() === 'svg') continue;
        if (c.tagName === 'SCRIPT' || c.tagName === 'STYLE') continue;
        if (isUnit(c)) { const u = { el: c, parent, kids: [] }; units.push(u); if (parent) parent.kids.push(u); walk(c, u); }
        else walk(c, parent);
      }
    };
    walk(root, null);
    // computed transforms (with the engine's transforms on) ...
    for (const u of units) {
      const cs = getComputedStyle(u.el);
      u.vis = cs.visibility !== 'hidden' && cs.display !== 'none';
      u.op = Number(cs.opacity);
      u.X = cs.transform === 'none' ? new DOMMatrix() : new DOMMatrix(cs.transform);
      const o = cs.transformOrigin.split(' ').map(parseFloat);
      u.o = [o[0] || 0, o[1] || 0];
      // opacity of plain (non-unit) ancestors between this unit and its parent unit
      let k = 1; for (let e = u.el.parentElement; e && e !== (u.parent ? u.parent.el : root) && e !== root; e = e.parentElement) k *= Number(getComputedStyle(e).opacity);
      u.op *= k;
    }
    // ... then layout positions with every transform off (transforms never change layout)
    document.body.classList.add('fr-flat');
    for (const u of units) { const b = u.el.getBoundingClientRect(); u.L = [b.left - ${PAD}, b.top - ${PAD}]; u.size = [b.width, b.height]; }
    document.body.classList.remove('fr-flat');
    const out = [];
    for (const u of units) {
      const P = u.parent;
      const base = P ? P.M : new DOMMatrix();
      const d = P ? [u.L[0] - P.L[0], u.L[1] - P.L[1]] : u.L;
      u.M = base.translate(d[0], d[1]).translate(u.o[0], u.o[1]).multiply(u.X).translate(-u.o[0], -u.o[1]);
      u.eop = (P ? P.eop : 1) * u.op;
      u.show = u.vis && (!P || P.show) && u.eop > 0.002 && u.size[0] > 0;
      if (!u.show) continue;
      // what the sprite looks like: own subtree without ids/moving children, plus the computed look of the unit
      u.el.querySelectorAll(':scope *').forEach((e) => e.removeAttribute('data-fr-sub'));
      for (const k of u.kids) k.el.setAttribute('data-fr-sub', '');
      const cl = u.el.cloneNode(true);
      cl.removeAttribute('id'); cl.removeAttribute('class'); cl.style.removeProperty('transform'); cl.style.removeProperty('opacity');
      cl.style.removeProperty('visibility'); cl.style.removeProperty('left'); cl.style.removeProperty('top');
      cl.querySelectorAll('[id]').forEach((e) => e.removeAttribute('id'));
      cl.querySelectorAll('[data-fr-sub]').forEach((e) => e.replaceWith('[' + e.textContent + ']'));
      for (const k of u.kids) k.el.removeAttribute('data-fr-sub');
      const cs = getComputedStyle(u.el);
      const phase = u.L.map((v) => Math.round((v - Math.floor(v)) * 4) / 4);
      const key = cl.outerHTML + '|' + PROPS.map((p) => cs[p]).join('|') + '|' + u.size.map((v) => v.toFixed(2)).join(',') + '|' + phase.join(',');
      out.push({ i: units.indexOf(u), key, m: [u.M.a, u.M.b, u.M.c, u.M.d, u.M.e, u.M.f], op: u.eop, L: u.L });
    }
    return out;
  }
  let cap = null;
  function capOn(i) {
    const u = units[i];
    cap = u;
    for (let p = u; p; p = p.parent) p.el.classList.add('fr-chain');
    u.el.classList.add('fr-on');
    for (const k of u.kids) k.el.classList.add('fr-sub');
    document.body.classList.add('fr-cap');
    // the area the unit paints into: its box plus every visible descendant (absolutely placed labels), plus shadows
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (const e of [u.el, ...u.el.querySelectorAll('*')]) {
      if (e.closest('.fr-sub')) continue;
      const b = e.getBoundingClientRect(); if (!b.width && !b.height) continue;
      x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom);
    }
    const m = 64;
    x0 = Math.max(0, Math.floor(x0 - m)); y0 = Math.max(0, Math.floor(y0 - m));
    x1 = Math.min(${W + 2 * PAD}, Math.ceil(x1 + m)); y1 = Math.min(${H + 2 * PAD}, Math.ceil(y1 + m));
    const b = u.el.getBoundingClientRect();
    if (x1 - x0 < 1 || y1 - y0 < 1) return null;   // nothing on screen
    return { x: x0, y: y0, width: x1 - x0, height: y1 - y0, lx: b.left, ly: b.top };
  }
  function capOff() {
    document.body.classList.remove('fr-cap');
    document.querySelectorAll('.fr-chain,.fr-on,.fr-sub').forEach((e) => e.classList.remove('fr-chain', 'fr-on', 'fr-sub'));
    cap = null;
  }
  return { frame, capOn, capOff };
})();
`;

const PAGE_CSS = `
html,body{background:transparent!important}
#root{background:transparent!important}
#root > svg{display:none!important}
#root{left:${PAD}px!important;top:${PAD}px!important;right:auto!important;bottom:auto!important;width:${W}px!important;height:${H}px!important;overflow:visible!important}
.fr-flat #root, .fr-flat #root *{transform:none!important}
.fr-cap #root, .fr-cap #root *{visibility:hidden!important}
.fr-cap #root .fr-on, .fr-cap #root .fr-on *{visibility:visible!important}
.fr-cap #root .fr-on .fr-sub, .fr-cap #root .fr-on .fr-sub *{visibility:hidden!important}
.fr-cap #root .fr-chain{transform:none!important;opacity:1!important}
`;

export async function buildOverlays(build, { pages = Math.min(4, os.availableParallelism()), fps = 30, log = console.error } = {}) {
  build = path.resolve(build);   // sprite paths are joined onto the build dir by fastraster; a relative build silently dropped every overlay
  const story = fs.readFileSync(path.join(build, 'compositions/story.html'), 'utf8');
  const fontCss = hfFontCss(build);
  const inner = story.slice(story.indexOf('<template>') + 10, story.lastIndexOf('</template>'));
  const dur = JSON.parse(story.match(/const STORY = (\{.*?\});\n/s)[1]).dur;
  const fontKey = crypto.createHash('sha1').update(fontCss).digest('hex').slice(0, 12);
  const hash = crypto.createHash('sha1').update(VERSION + inner + fontKey + fps).digest('hex').slice(0, 16);
  const cacheRoot = path.join(build, '.fastrender-cache');
  const dir = path.join(cacheRoot, 'ovl-' + hash);
  const spriteDir = path.join(cacheRoot, 'sprites-' + fontKey);
  const framesFile = path.join(dir, 'frames.jsonl');
  if (fs.existsSync(framesFile)) return framesFile;
  fs.mkdirSync(dir, { recursive: true }); fs.mkdirSync(spriteDir, { recursive: true });
  const html = `<!doctype html><html><head><meta charset="utf-8"><base href="${new URL('file://' + path.resolve(build) + '/').href}">
<style>${fontCss}</style><style>*{margin:0;padding:0;box-sizing:border-box} html,body{width:${W + 2 * PAD}px;height:${H + 2 * PAD}px;overflow:hidden}</style>
<script>${PAGE_JS}</script></head><body>${inner}<style>${PAGE_CSS}</style></body></html>`;
  // outside the build: HyperFrames treats any root-level HTML with a composition id as a second composition
  const page0 = path.join(os.tmpdir(), `fastrender-ovl-${hash}.html`);
  fs.writeFileSync(page0, html);
  const { chromium } = await import('playwright-core');
  const browser = await chromium.launch({ executablePath: browserPath(), args: ['--font-render-hinting=none', '--disable-gpu'] });
  const N = Math.round(dur * fps);
  const sprites = new Map();   // key hash -> promise of {file, ox, oy, w, h}
  const frames = new Array(N);
  let captures = 0;
  const t0 = performance.now();
  const per = Math.ceil(N / pages);
  await Promise.all(Array.from({ length: pages }, async (_, p) => {
    const ctx = await browser.newContext({ viewport: { width: W + 2 * PAD, height: H + 2 * PAD }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    await page.goto('file://' + page0);
    await page.evaluate(async () => { await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); await document.fonts.ready; });
    for (let f = p * per; f < Math.min(N, (p + 1) * per); f++) {
      const us = await page.evaluate(async (t) => { const r = window.__fr.frame(t); await document.fonts.ready; return r; }, Math.round(f / fps * 1000) / 1000);
      const row = [];
      for (const u of us) {
        const k = crypto.createHash('sha1').update(VERSION + u.key).digest('hex').slice(0, 20);
        if (!sprites.has(k)) {
          const file = path.join(spriteDir, k + '.png'), meta = file + '.json';
          sprites.set(k, (async () => {
            if (fs.existsSync(meta)) return JSON.parse(fs.readFileSync(meta, 'utf8'));
            const r = await page.evaluate((i) => window.__fr.capOn(i), u.i);
            if (!r) { await page.evaluate(() => window.__fr.capOff()); fs.writeFileSync(meta, 'null'); return null; }
            const buf = await page.screenshot({ clip: { x: r.x, y: r.y, width: r.width, height: r.height }, omitBackground: true, type: 'png' });
            await page.evaluate(() => window.__fr.capOff());
            fs.writeFileSync(file, buf);
            const s = { file, ox: r.x - r.lx, oy: r.y - r.ly, w: r.width, h: r.height };
            fs.writeFileSync(meta, JSON.stringify(s));
            captures++;
            return s;
          })());
        }
        const s = await sprites.get(k);
        if (!s) continue;
        row.push([s.file, ...u.m.map((v) => +v.toFixed(4)), +s.ox.toFixed(3), +s.oy.toFixed(3), s.w, s.h, +u.op.toFixed(4)]);
      }
      frames[f] = row;
    }
    await ctx.close();
  }));
  await browser.close();
  fs.rmSync(page0, { force: true });
  fs.writeFileSync(framesFile + '.tmp', frames.map((r) => JSON.stringify(r || [])).join('\n') + '\n');
  fs.renameSync(framesFile + '.tmp', framesFile);
  log(`overlays: ${N} frames, ${sprites.size} sprites (${captures} new) in ${((performance.now() - t0) / 1000).toFixed(1)} s`);
  return framesFile;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const a = process.argv.slice(2);
  const i = a.indexOf('--pages');
  console.log(await buildOverlays(a[0], i >= 0 ? { pages: +a[i + 1] } : {}));
}
