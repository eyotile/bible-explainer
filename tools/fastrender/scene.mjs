// fastrender PoC: run an svgkit composition's engine (engine.js + renderX) in Node against a light DOM,
// and serialize the SVG layer of any time t as a standalone SVG string (hidden subtrees pruned).
// No browser. HTML overlays (captions, stickers, verse cards, xc callouts) are NOT included here.
import fs from 'node:fs';
import vm from 'node:vm';
import { parseHTML } from 'linkedom';

// the HTML parser lower-cases SVG element names; restore the SVG spelling
const CASE = Object.fromEntries(['linearGradient', 'radialGradient', 'clipPath', 'textPath', 'foreignObject', 'feGaussianBlur',
  'feTurbulence', 'feDisplacementMap', 'feColorMatrix', 'feOffset', 'feBlend', 'feComposite', 'feFlood', 'feMerge', 'feMergeNode',
  'feMorphology', 'feDropShadow', 'feComponentTransfer', 'feFuncA', 'feFuncR', 'feFuncG', 'feFuncB', 'feImage', 'feTile',
  'feSpecularLighting', 'feDiffuseLighting', 'fePointLight', 'feDistantLight', 'feSpotLight', 'feConvolveMatrix'].map((n) => [n.toLowerCase(), n]));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const escA = (s) => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');

export function serialize(node, out, bare = false) {
  if (node.nodeType === 3) { out.push(esc(node.textContent)); return; }
  if (node.nodeType !== 1) return;
  if (node.getAttribute('display') === 'none') return;        // fframes-style: never ship what is not drawn
  const op = node.getAttribute('opacity');
  if (!bare && op !== null && op !== '' && Number(op) === 0 && (node.localName || node.tagName).toLowerCase() !== 'stop') return;
  const raw = (node.localName || node.tagName).toLowerCase(), tag = CASE[raw] || raw;
  out.push('<', tag);
  // bare: the element's content in its own coordinates (own transform/opacity left out, for re-projection)
  for (const a of node.attributes) if (!bare || (a.name !== 'transform' && a.name !== 'opacity')) out.push(' ', a.name, '="', escA(a.value), '"');
  if (!node.childNodes.length) { out.push('/>'); return; }
  out.push('>');
  for (const c of node.childNodes) serialize(c, out);
  out.push('</', tag, '>');
}

export function loadScene(storyHtml) {
  const src = fs.readFileSync(storyHtml, 'utf8');
  const inner = src.slice(src.indexOf('<template>') + 10, src.lastIndexOf('</template>'));
  const scriptAt = inner.lastIndexOf('<script>');
  const markup = inner.slice(0, scriptAt);
  const script = inner.slice(scriptAt + 8, inner.lastIndexOf('</script>'));
  const { document } = parseHTML(`<!doctype html><html><body>${markup}</body></html>`);
  // linkedom's getElementById walks the whole tree (all shots); the engine calls it ~100x a frame. Index ids once.
  const byId = new Map();
  for (const el of document.querySelectorAll('[id]')) if (!byId.has(el.id)) byId.set(el.id, el);
  const slowGet = document.getElementById.bind(document);
  // ids are stable except the caption's per-word spans (cw0..), which are rebuilt with innerHTML: look those up live
  const capEl = byId.get('caption');
  document.getElementById = (id) => (id.startsWith('cw') ? (capEl ? capEl.querySelector('#' + id) : slowGet(id)) : (byId.has(id) ? byId.get(id) : (byId.set(id, slowGet(id)), byId.get(id))));
  const window = { __timelines: {} };
  const tlStub = { fromTo() { return tlStub; }, to() { return tlStub; }, set() { return tlStub; }, add() { return tlStub; } };
  const ctx = vm.createContext({ document, window, gsap: { timeline: () => tlStub }, console, Math, JSON });
  vm.runInContext(script + '\n;globalThis.__render = renderAll; globalThis.__STORY = STORY;', ctx);
  const svg = document.querySelector('#root > svg');
  return {
    dur: ctx.__STORY.dur,
    story: ctx.__STORY,
    svg,
    byId: (id) => document.getElementById(id),
    pose(t) { try { ctx.__render(t); } catch (e) { /* see svgAt */ } },
    svgAt(t) {
      try { ctx.__render(t); } catch (e) { /* HTML-overlay code paths may use APIs linkedom lacks; SVG is already posed */ }
      const out = [];
      serialize(svg, out);
      let s = out.join('');
      if (!/xmlns=/.test(s.slice(0, 200))) s = s.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"');
      return s;
    },
  };
}
