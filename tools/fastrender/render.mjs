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
  // opt-in motion blur (FR_SAMPLES > 1, cinetic study): an output frame is the average of up to n sub-frame exposures spread
  // over FR_SHUTTER of the frame interval (0.5 = 180-degree shutter), summed in linear light by fastraster ("acc").
  // Adaptive (FR_ADAPT = px, the default 4): the scene is posed at both ends of the shutter first, and only frames where
  // something (camera, a layer, a puppet part, a whip) travels more than FR_ADAPT px get sub-frames, about one per
  // FR_STEP px of travel. Everything else is the plain frame, so held shots cost nothing extra. FR_ADAPT=0 samples all.
  // Overlays (captions, callouts) are drawn at the frame centre on every sub-frame: text stays sharp.
  const NS = seg.endsWith('.png') ? 1 : Math.max(1, Math.round(+(process.env.FR_SAMPLES || 1)));
  const SHUT = Math.min(1, Math.max(0, +(process.env.FR_SHUTTER || 0.5)));
  const ADAPT = +(process.env.FR_ADAPT ?? 4), STEP = +(process.env.FR_STEP || 3);
  const hardCuts = NS > 1 ? scene.story.shots.filter((s) => s.hard).map((s) => s.t0) : [];
  const AFF = !!(scene.story.cine || (scene.story.cam && scene.story.cam.hand));   // cinematic: our affine kernel for rotated/skewed parts
  const subTimes = (f, n) => {
    const tc = f / +fps;
    if (n === 1) return [tc];
    let ts = Array.from({ length: n }, (_, j) => (f + SHUT * ((j + 0.5) / n - 0.5)) / +fps);
    // never expose across a hard cut (a double image): slide the whole shutter to the side the frame centre is on
    for (const c of hardCuts) if (ts[0] < c && ts[n - 1] >= c) { const d = tc >= c ? c - ts[0] : c - 0.001 - ts[n - 1]; ts = ts.map((x) => x + d); }
    return ts.map((x) => Math.max(0, x));
  };
  // screen travel between two posed frames: points under a 3x3 screen grid followed through each cached layer, and the
  // corners of each puppet part; a whip's blur counts as travel too. Self-moving fx sheets (rain, waves) don't trigger
  // sub-frames (they would on every frame of a storm); they are blurred whenever the camera or a character triggers them.
  const G = [];
  for (const gx of [60, 540, 1020]) for (const gy of [100, 960, 1820]) G.push([gx, gy]);
  const apM = (m, x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]];
  const invM = (m) => { const d = m[0] * m[3] - m[1] * m[2]; return [m[3] / d, -m[1] / d, -m[2] / d, m[0] / d, (m[2] * m[5] - m[3] * m[4]) / d, (m[1] * m[4] - m[0] * m[5]) / d]; };
  const travel = (fa, fb) => {
    const idx = (fr) => { const mp = new Map(), cnt = new Map();
      fr.shots.forEach((sh, si) => sh.passes.forEach((p) => { if (!p.m || p.mv) return; const k0 = `${si}|${p.cache || p.img}`, c = cnt.get(k0) || 0; cnt.set(k0, c + 1); mp.set(k0 + '|' + c, p); })); return mp; };
    const B = idx(fb); let mx = 0;
    for (const sh of fb.shots) if (sh.blur) mx = Math.max(mx, sh.blur * 4);
    for (const [k, pa] of idx(fa)) { const pb = B.get(k); if (!pb) continue;
      if (pa.cache) { const ia = invM(pa.m); for (const [x, y] of G) { const [u, v] = apM(ia, x, y), [x2, y2] = apM(pb.m, u, v); mx = Math.max(mx, Math.hypot(x2 - x, y2 - y)); } }
      else for (const [u, v] of [[pa.x, pa.y], [pa.x + pa.w, pa.y], [pa.x, pa.y + pa.h], [pa.x + pa.w, pa.y + pa.h]]) {
        const [x1, y1] = apM(pa.m, u, v), [x2, y2] = apM(pb.m, u, v);
        if (x1 > -50 && x1 < 1130 && y1 > -50 && y1 < 1970) mx = Math.max(mx, Math.hypot(x2 - x1, y2 - y1)); } }
    return mx;
  };
  let nSub = 0, nBlur = 0;
  const grain = process.env.FR_GRAIN && !seg.endsWith('.png') ? process.env.FR_GRAIN : null;
  const enc = seg.endsWith('.png') ? ['-f', 'image2', '-start_number', '0']
    : [...(process.env.FR_VF ? ['-vf', process.env.FR_VF] : []), '-c:v', 'libx264', '-preset', process.env.FR_PRESET || 'veryfast', '-crf', process.env.FR_CRF || '16', '-pix_fmt', 'yuv420p', '-threads', '1'];
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', String(+fps), '-i', '-', ...enc, seg],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  ras.stdout.pipe(ff.stdin);
  let tPlan = 0;
  const todo = list || Array.from({ length: +f1 - +f0 }, (_, i) => +f0 + i);
  for (const f of todo) {
    const a = performance.now();
    let n = NS;
    if (NS > 1 && ADAPT > 0) {
      const ends = subTimes(f, 2).map((x) => x + (x < f / +fps ? -1 : 1) * SHUT * 0.25 / +fps);   // the shutter's open and close
      const tr = travel(frame(Math.round(ends[0] * 1000) / 1000), frame(Math.round(ends[1] * 1000) / 1000));
      n = tr < ADAPT ? 1 : Math.max(2, Math.min(NS, Math.ceil(tr / STEP)));
    }
    if (n > 1) nBlur++;
    const sts = subTimes(f, n);
    nSub += sts.length;
    for (let j = 0; j < sts.length; j++) {
      const fr = frame(Math.round(sts[j] * 1000) / 1000);   // HyperFrames seeks in whole milliseconds (matters for floor(t*15) "twos")
      if (AFF) fr.aff = 1;
      if (n > 1) fr.acc = [j, n];
      if (ovl) fr.shots.push({ op: 1, overlay: true, passes: JSON.parse(ovl[f] || '[]').map(([img, a, b, c, d, e, g, x, y, w, h, op]) => ({ img, m: [a, b, c, d, e, g], x, y, w, h, op })) });
      // paper grain composited here, so the delivery file is encoded once (story.py used to re-encode the master for it)
      if (grain) fr.shots.push({ op: 1, overlay: true, passes: [{ img: grain, m: [1, 0, 0, 1, 0, 0], x: 0, y: 0, w: 1080, h: 1920, op: 1 }] });
      const line = JSON.stringify(fr) + '\n';
      if (!ras.stdin.write(line)) await new Promise((r) => ras.stdin.once('drain', r));
    }
    tPlan += performance.now() - a;
  }
  ras.stdin.end();
  await new Promise((r) => ff.on('close', r));
  if (!list) console.error(`chunk ${f0}-${f1}: scene+plan ${(tPlan / (f1 - f0)).toFixed(1)} ms/frame` +
    (NS > 1 ? ` | motion blur: ${nBlur}/${todo.length} frames sub-sampled, ${(nSub / todo.length).toFixed(2)} exposures/frame` : ''));
  process.exit(0);
}

const [build, out] = args;
const fps = +opt('fps', 30), workers = +opt('workers', os.availableParallelism());
// --grain <png> (composite over every frame), --crf, --preset, --vf <ffmpeg filter>: delivery settings, passed to the chunk workers
// --samples n --shutter s [--adapt px]: opt-in motion blur (up to n sub-frame exposures over s of the frame interval, only on frames that move)
if (opt('grain')) process.env.FR_GRAIN = path.resolve(opt('grain'));
if (opt('samples')) process.env.FR_SAMPLES = opt('samples');
if (opt('shutter')) process.env.FR_SHUTTER = opt('shutter');
if (opt('adapt')) process.env.FR_ADAPT = opt('adapt');   // px of travel before a frame gets sub-frames (0 = every frame)
if (opt('step')) process.env.FR_STEP = opt('step');      // px of travel per extra sub-frame
if (opt('crf')) process.env.FR_CRF = opt('crf');
if (opt('preset')) process.env.FR_PRESET = opt('preset');
if (opt('vf')) process.env.FR_VF = opt('vf');            // grade v2 (story `look:`): an ffmpeg filter applied in the encode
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
