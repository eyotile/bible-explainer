// Pose vector-armed puppets without a story (tools/rig_check.py --vector): runs arms3.js on one puppet instance's
// markup for a list of arm poses and rasterizes each with fastraster (the native renderer's resvg compositor).
//   node arms3_pose.mjs <job.json> <out_%03d.png>
// job: {dir: <dir holding assets/pp/>, W, H, markup, pup, view: [x, y, w, h] (character units), poses: [{shA, elA,
//       shB, elB, hand: {A, B}}]}
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { parseHTML } from 'linkedom';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const RASTER = process.env.FASTRASTER || path.join(HERE, 'rs/target/release/fastraster');
const [jobFile, out] = process.argv.slice(2);
const job = JSON.parse(fs.readFileSync(jobFile, 'utf8'));
const { document } = parseHTML(`<!doctype html><html><body><svg xmlns="http://www.w3.org/2000/svg"><g id="root">${job.markup}</g></svg></body></html>`);
const E = {
  $: (id) => document.getElementById(id),
  win(t, a, b, r = .18) { if (t < a || t > b) return 0; return 1; },
};
const ctx = vm.createContext({ E, STORY: { shots: [] }, Math, console });
vm.runInContext(fs.readFileSync(path.join(HERE, '../svgkit/arms3.js'), 'utf8') + '\n;globalThis.R3 = R3;', ctx);
const R3 = ctx.R3;
const C = { id: 'c', pup: job.pup, acts: [] };
const g = document.getElementById("root");
const ser = (n, o) => {
  if (n.nodeType === 3) { o.push(n.textContent); return; }
  if (n.nodeType !== 1) return;
  if (n.getAttribute('display') === 'none') return;
  const tag = n.localName;
  o.push('<', tag); for (const a of n.attributes) o.push(' ', a.name, '="', a.value.replace(/"/g, '&quot;'), '"');
  if (!n.childNodes.length) { o.push('/>'); return; }
  o.push('>'); for (const c of n.childNodes) ser(c, o); o.push('</', tag, '>');
};
const ras = spawn(RASTER, [String(job.W), String(job.H), job.dir], { stdio: ['pipe', 'pipe', 'inherit'] });
const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${job.W}x${job.H}`, '-r', '1', '-i', '-',
  '-f', 'image2', '-start_number', '0', out], { stdio: ['pipe', 'inherit', 'inherit'] });
ras.stdout.pipe(ff.stdin);
const [vx, vy, vw, vh] = job.view;
for (const P of job.poses) {
  C.acts = ['A', 'B'].filter((K) => P.hand && P.hand[K]).map((K) => ({ k: 'pose', t0: -1, t1: 1, arm: K, hand: P.hand[K] }));
  R3.draw(C, 'c', P, 0);
  const o = []; for (const c of g.childNodes) ser(c, o);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="${vx} ${vy} ${vw} ${vh}" width="${job.W}" height="${job.H}">`
    + `<rect x="${vx}" y="${vy}" width="${vw}" height="${vh}" fill="${job.bg || '#ff00ff'}"/>${o.join('')}</svg>`;
  ras.stdin.write(JSON.stringify({ shots: [{ op: 1, passes: [{ svg }] }] }) + '\n');
}
ras.stdin.end();
await new Promise((r) => ff.on('close', r));
