// fastrender PoC driver: render [start, end) seconds of an svgkit build without a browser.
//   node render.mjs <build dir> <out.mp4> [--start s] [--end s] [--workers n] [--fps 30]
// Like fframes: the frame range is cut into contiguous chunks, each worker renders and encodes its own chunk
// (Node poses the scene -> fastraster composites -> RGBA pipe -> ffmpeg), then chunks are joined without re-encoding.
// SVG layer only: HTML overlays (captions, stickers, callouts, verse/end cards) are not drawn yet.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const RASTER = process.env.FASTRASTER || path.join(HERE, 'rs/target/release/fastraster');
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };

if (args[0] === '--chunk') {   // worker mode
  const [, build, f0, f1, fps, seg, cacheDir] = args;
  const { loadScene } = await import('./scene.mjs');
  const { makePlanner } = await import('./compose.mjs');
  const scene = loadScene(path.join(build, 'compositions/story.html'));
  const frame = makePlanner(scene, cacheDir);
  const ras = spawn(RASTER, ['1080', '1920', build], { stdio: ['pipe', 'pipe', 'inherit'] });
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', fps, '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-threads', '1', seg], { stdio: ['pipe', 'inherit', 'inherit'] });
  ras.stdout.pipe(ff.stdin);
  let tPlan = 0;
  for (let f = +f0; f < +f1; f++) {
    const a = performance.now();
    const line = JSON.stringify(frame(f / +fps)) + '\n';
    tPlan += performance.now() - a;
    if (!ras.stdin.write(line)) await new Promise((r) => ras.stdin.once('drain', r));
  }
  ras.stdin.end();
  await new Promise((r) => ff.on('close', r));
  console.error(`chunk ${f0}-${f1}: scene+plan ${(tPlan / (f1 - f0)).toFixed(1)} ms/frame`);
  process.exit(0);
}

const [build, out] = args;
const fps = +opt('fps', 30), workers = +opt('workers', os.availableParallelism());
const dur = JSON.parse(fs.readFileSync(path.join(build, 'compositions/story.html'), 'utf8').match(/const STORY = (\{.*?\});\n/s)[1]).dur;
const start = +opt('start', 0), end = +opt('end', dur);
const F0 = Math.round(start * fps), F1 = Math.round(end * fps);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'fastrender-'));
const cacheDir = path.join(build, '.fastrender-cache');
const t0 = performance.now();
const n = Math.min(workers, F1 - F0), per = Math.ceil((F1 - F0) / n);
const segs = [];
await Promise.all(Array.from({ length: n }, (_, i) => {
  const a = F0 + i * per, b = Math.min(F1, a + per), seg = path.join(tmp, `seg${String(i).padStart(3, '0')}.mp4`);
  segs.push(seg);
  return new Promise((res) => spawn(process.execPath, [fileURLToPath(import.meta.url), '--chunk', build, String(a), String(b), String(fps), seg, cacheDir],
    { stdio: 'inherit' }).on('close', res));
}));
const t1 = performance.now();
fs.writeFileSync(path.join(tmp, 'list.txt'), segs.map((s) => `file '${s}'`).join('\n'));
const mix = path.join(build, 'assets/mix.wav');
spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'),
  ...(fs.existsSync(mix) ? ['-ss', String(start), '-t', String(end - start), '-i', mix, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k'] : []),
  '-c:v', 'copy', '-movflags', '+faststart', out], { stdio: 'inherit' });
const t2 = performance.now();
console.error(`fastrender: ${F1 - F0} frames with ${n} workers: render+encode ${((t1 - t0) / 1000).toFixed(1)} s, join+audio ${((t2 - t1) / 1000).toFixed(1)} s, total ${((t2 - t0) / 1000).toFixed(1)} s = ${((F1 - F0) / ((t2 - t0) / 1000)).toFixed(1)} fps`);
fs.rmSync(tmp, { recursive: true, force: true });
