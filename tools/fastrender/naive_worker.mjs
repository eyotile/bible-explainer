// BASELINE ONLY (what NOT to do): rasterize every whole frame SVG with resvg-js, no caching. Measured 170-430 ms/frame
// on x12, i.e. no faster than Chrome. Kept to reproduce that number. usage: node naive_worker.mjs <build> <f0> <f1> <fps> <seg.mp4>
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { Resvg } from '@resvg/resvg-js';
import { loadScene } from './scene.mjs';

const [build, f0s, f1s, fpss, seg, timing] = process.argv.slice(2);
const f0 = +f0s, f1 = +f1s, fps = +fpss, W = 1080, H = 1920;
const scene = loadScene(path.join(build, 'compositions/story.html'));
const imgCache = new Map();                                   // encoded bytes read once (decode still per frame)
const img = (href) => { if (!imgCache.has(href)) imgCache.set(href, fs.readFileSync(path.join(build, href))); return imgCache.get(href); };

const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(fps), '-i', '-',
  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-threads', '2', seg], { stdio: ['pipe', 'inherit', 'inherit'] });

const T = { scene: 0, parse: 0, raster: 0, write: 0 };
const now = () => Number(process.hrtime.bigint()) / 1e6;
for (let f = f0; f < f1; f++) {
  let a = now();
  const svg = scene.svgAt(f / fps);
  let b = now(); T.scene += b - a;
  const r = new Resvg(svg, { background: '#000', fitTo: { mode: 'width', value: W }, shapeRendering: 2, imageRendering: 0 });
  for (const h of r.imagesToResolve()) r.resolveImage(h, img(h));
  a = now(); T.parse += a - b;
  const px = r.render().pixels;
  b = now(); T.raster += b - a;
  if (!ff.stdin.write(px)) await new Promise((res) => ff.stdin.once('drain', res));
  T.write += now() - b;
}
ff.stdin.end();
await new Promise((res) => ff.on('close', res));
const n = f1 - f0;
const per = Object.fromEntries(Object.entries(T).map(([k, v]) => [k, +(v / n).toFixed(1)]));
if (timing) fs.writeFileSync(timing, JSON.stringify({ frames: n, ms_per_frame: per }));
console.error(`worker ${f0}-${f1}: ms/frame`, JSON.stringify(per));
