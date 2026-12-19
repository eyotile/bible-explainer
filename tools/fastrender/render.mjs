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
  const [, build, f0, f1, fps, seg, cacheDir, ovlFile] = args;
  const ovl = ovlFile && ovlFile !== '-' ? fs.readFileSync(ovlFile, 'utf8').split('\n') : null;
  const { loadScene } = await import('./scene.mjs');
  const { makePlanner } = await import('./compose.mjs');
  const scene = loadScene(path.join(build, 'compositions/story.html'));
  const frame = makePlanner(scene, cacheDir);
  const ras = spawn(RASTER, ['1080', '1920', build], { stdio: ['pipe', 'pipe', 'inherit'] });
  // f0 may be "list:300,451,..." (single frames, e.g. for the parity check); a seg ending in .png writes PNG frames
  const list = f0.startsWith('list:') ? f0.slice(5).split(',').map(Number) : null;
  // opt-in motion blur (FR_SAMPLES > 1, cinetic study): each output frame is the average of n sub-frame exposures spread over
  // FR_SHUTTER of the frame interval (0.5 = 180-degree shutter), averaged in linear light. Held pixels are unchanged; only
  // what moves smears, by exactly its own travel. Discrete swaps (mouths) are latched by the engine's own frame quantising.
  const NS = seg.endsWith('.png') ? 1 : Math.max(1, Math.round(+(process.env.FR_SAMPLES || 1)));
  const SHUT = Math.min(1, Math.max(0, +(process.env.FR_SHUTTER || 0.5)));
  const hardCuts = NS > 1 ? scene.story.shots.filter((s) => s.hard).map((s) => s.t0) : [];
  const subTimes = (f) => {
    const tc = f / +fps;
    if (NS === 1) return [tc];
    let ts = Array.from({ length: NS }, (_, j) => (f + SHUT * ((j + 0.5) / NS - 0.5)) / +fps);
    // never expose across a hard cut (a double image): slide the whole shutter to the side the frame centre is on
    for (const c of hardCuts) if (ts[0] < c && ts[NS - 1] >= c) { const d = tc >= c ? c - ts[0] : c - 0.001 - ts[NS - 1]; ts = ts.map((x) => x + d); }
    return ts.map((x) => Math.max(0, x));
  };
  const blur = NS > 1 ? ['-vf', `format=gbrp16le,lutrgb=r='pow(val/65535,2.2)*65535':g='pow(val/65535,2.2)*65535':b='pow(val/65535,2.2)*65535',`
    + `tmix=frames=${NS},select='eq(mod(n\\,${NS})\\,${NS - 1})',setpts=N/(${fps}*TB),`
    + `lutrgb=r='pow(val/65535,1/2.2)*65535':g='pow(val/65535,1/2.2)*65535':b='pow(val/65535,1/2.2)*65535',format=yuv420p`, '-r', String(fps)] : [];
  const enc = seg.endsWith('.png') ? ['-f', 'image2', '-start_number', '0']
    : [...blur, '-c:v', 'libx264', '-preset', process.env.FR_PRESET || 'veryfast', '-crf', process.env.FR_CRF || '16', '-pix_fmt', 'yuv420p', '-threads', '1'];
  const grain = process.env.FR_GRAIN && !seg.endsWith('.png') ? process.env.FR_GRAIN : null;
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', String(+fps * NS), '-i', '-', ...enc, seg],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  ras.stdout.pipe(ff.stdin);
  let tPlan = 0;
  const todo = list || Array.from({ length: +f1 - +f0 }, (_, i) => +f0 + i);
  for (const f of todo) for (const st of subTimes(f)) {
    const a = performance.now();
    const fr = frame(Math.round(st * 1000) / 1000);   // HyperFrames seeks in whole milliseconds (matters for floor(t*15) "twos")
    // overlays (captions, callouts) are drawn at the frame centre on every sub-frame: text stays sharp
    if (ovl) fr.shots.push({ op: 1, overlay: true, passes: JSON.parse(ovl[f] || '[]').map(([img, a, b, c, d, e, g, x, y, w, h, op]) => ({ img, m: [a, b, c, d, e, g], x, y, w, h, op })) });
    // paper grain composited here, so the delivery file is encoded once (story.py used to re-encode the master for it)
    if (grain) fr.shots.push({ op: 1, overlay: true, passes: [{ img: grain, m: [1, 0, 0, 1, 0, 0], x: 0, y: 0, w: 1080, h: 1920, op: 1 }] });
    const line = JSON.stringify(fr) + '\n';
    tPlan += performance.now() - a;
    if (!ras.stdin.write(line)) await new Promise((r) => ras.stdin.once('drain', r));
  }
  ras.stdin.end();
  await new Promise((r) => ff.on('close', r));
  if (!list) console.error(`chunk ${f0}-${f1}: scene+plan ${(tPlan / (f1 - f0)).toFixed(1)} ms/frame`);
  process.exit(0);
}

const [build, out] = args;
const fps = +opt('fps', 30), workers = +opt('workers', os.availableParallelism());
// --grain <png> (composite over every frame), --crf, --preset: delivery settings, passed to the chunk workers
// --samples n --shutter s: opt-in motion blur (n sub-frame exposures over s of the frame interval; n x the raster cost)
if (opt('grain')) process.env.FR_GRAIN = path.resolve(opt('grain'));
if (opt('samples')) process.env.FR_SAMPLES = opt('samples');
if (opt('shutter')) process.env.FR_SHUTTER = opt('shutter');
if (opt('crf')) process.env.FR_CRF = opt('crf');
if (opt('preset')) process.env.FR_PRESET = opt('preset');
const dur = JSON.parse(fs.readFileSync(path.join(build, 'compositions/story.html'), 'utf8').match(/const STORY = (\{.*?\});\n/s)[1]).dur;
const start = +opt('start', 0), end = +opt('end', dur);
const F0 = Math.round(start * fps), F1 = Math.round(end * fps);
const tStart = performance.now();
let ovlFile = '-';
if (!args.includes('--no-overlays')) {
  const { buildOverlays } = await import('./overlays.mjs');
  const a = performance.now();
  ovlFile = await buildOverlays(build, { fps });
  console.error(`fastrender: overlay pass ${((performance.now() - a) / 1000).toFixed(1)} s`);
}
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'fastrender-'));
const cacheDir = path.join(build, '.fastrender-cache');
const t0 = performance.now();
const n = Math.min(workers, F1 - F0), per = Math.ceil((F1 - F0) / n);
const segs = [];
await Promise.all(Array.from({ length: n }, (_, i) => {
  const a = F0 + i * per, b = Math.min(F1, a + per), seg = path.join(tmp, `seg${String(i).padStart(3, '0')}.mp4`);
  segs.push(seg);
  return new Promise((res) => spawn(process.execPath, [fileURLToPath(import.meta.url), '--chunk', build, String(a), String(b), String(fps), seg, cacheDir, ovlFile],
    { stdio: 'inherit' }).on('close', res));
}));
const t1 = performance.now();
fs.writeFileSync(path.join(tmp, 'list.txt'), segs.map((s) => `file '${s}'`).join('\n'));
const mix = path.join(build, 'assets/mix.wav');
spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'),
  ...(fs.existsSync(mix) ? ['-ss', String(start), '-t', String(end - start), '-i', mix, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k'] : []),
  '-c:v', 'copy', '-movflags', '+faststart', '-map_metadata', '-1', out], { stdio: 'inherit' });
const t2 = performance.now();
console.error(`fastrender: ${F1 - F0} frames with ${n} workers: render+encode ${((t1 - t0) / 1000).toFixed(1)} s, join+audio ${((t2 - t1) / 1000).toFixed(1)} s, total ${((t2 - tStart) / 1000).toFixed(1)} s = ${((F1 - F0) / ((t2 - tStart) / 1000)).toFixed(1)} fps`);
fs.rmSync(tmp, { recursive: true, force: true });
