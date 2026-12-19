// Parity check: N sample frames rendered by HyperFrames (snapshot, PNG) and by fastrender (PNG), full-frame SSIM.
//   node parity.mjs <build dir> [--n 8] [--min 0.98] [--at t1,t2,...]
// Exits 1 when any frame is under --min. Writes <build>/parity_report.json and parity_worst.jpg (HF | native | diff x6).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { hfCommand } from './fonts.mjs';
import { buildOverlays } from './overlays.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const build = path.resolve(args[0]);
const n = +opt('n', 8), min = +opt('min', 0.98), fps = 30;
const dur = JSON.parse(fs.readFileSync(path.join(build, 'compositions/story.html'), 'utf8').match(/const STORY = (\{.*?\});\n/s)[1]).dur;
const frames = opt('at') ? opt('at').split(',').map((t) => Math.round(+t * fps))
  : Array.from({ length: n }, (_, i) => Math.round((i + 0.5) * dur / n * fps));
const ts = frames.map((f) => String(Math.round(f / fps * 1000) / 1000));   // the time HyperFrames renders frame f at (whole ms)
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'parity-'));

// HyperFrames reference frames
const [cmd, ...pre] = hfCommand();
const t0 = performance.now();
const hf = spawnSync(cmd, [...pre, 'snapshot', '--at', ts.join(','), '--json'], { cwd: build, encoding: 'utf8' });
const snapRoot = path.join(build, '.hyperframes/artifacts/snapshots');
const snap = fs.readdirSync(snapRoot).map((d) => path.join(snapRoot, d)).sort((a, b) => fs.statSync(b).mtimeMs - fs.statSync(a).mtimeMs)[0];
const hfFiles = fs.readdirSync(snap).filter((f) => /^frame-\d+/.test(f)).sort().map((f) => path.join(snap, f));
if (hfFiles.length < frames.length) { console.error('parity: HyperFrames snapshot failed\n' + (hf.stdout + hf.stderr).slice(-800)); process.exit(2); }
const t1 = performance.now();

// native frames
const ovl = await buildOverlays(build, { fps, log: () => {} });
await new Promise((res, rej) => spawn(process.execPath, [path.join(HERE, 'render.mjs'), '--chunk', build, 'list:' + frames.join(','), '1', String(fps),
  path.join(tmp, 'n%03d.png'), path.join(build, '.fastrender-cache'), ovl], { stdio: ['ignore', 'ignore', 'pipe'] })
  .on('close', (c) => (c === 0 ? res() : rej(new Error('native render failed')))));
const t2 = performance.now();

const rows = frames.map((f, i) => {
  const nat = path.join(tmp, `n${String(i).padStart(3, '0')}.png`);
  const r = spawnSync('ffmpeg', ['-v', 'info', '-i', hfFiles[i], '-i', nat, '-lavfi', '[0:v]format=yuv420p[a];[1:v]format=yuv420p[b];[a][b]ssim', '-f', 'null', '-'], { encoding: 'utf8' });
  return { t: +ts[i], ssim: +(r.stderr.match(/All:([\d.]+)/) || [0, 0])[1], hf: hfFiles[i], native: nat };
});
const worst = rows.reduce((a, b) => (b.ssim < a.ssim ? b : a));
spawnSync('ffmpeg', ['-v', 'error', '-y', '-i', worst.hf, '-i', worst.native, '-filter_complex',
  '[0:v]format=rgb24,split[a][a2];[1:v]format=rgb24,split[b][b2];[a2][b2]blend=all_mode=difference,lutrgb=r=val*6:g=val*6:b=val*6[d];[a][b][d]hstack=3,scale=1620:960',
  path.join(build, 'parity_worst.jpg')]);
const mean = rows.reduce((s, r) => s + r.ssim, 0) / rows.length;
const pass = rows.every((r) => r.ssim >= min);
for (const r of rows) console.log(`  t=${r.t.toFixed(2)}s  SSIM ${r.ssim.toFixed(4)}${r.ssim < min ? '  <-- below ' + min : ''}`);
console.log(`parity: ${pass ? 'PASS' : 'FAIL'} | ${rows.length} frames, mean SSIM ${mean.toFixed(4)}, min ${worst.ssim.toFixed(4)} at ${worst.t}s (threshold ${min})` +
  ` | hf ${((t1 - t0) / 1000).toFixed(1)} s, native ${((t2 - t1) / 1000).toFixed(1)} s | worst frame: ${path.join(build, 'parity_worst.jpg')}`);
fs.writeFileSync(path.join(build, 'parity_report.json'), JSON.stringify({ pass, min, mean, rows: rows.map(({ t, ssim }) => ({ t, ssim })), at: new Date().toISOString() }, null, 1));
fs.rmSync(tmp, { recursive: true, force: true });
process.exit(pass ? 0 : 1);
