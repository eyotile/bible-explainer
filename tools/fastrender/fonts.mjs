// The exact web fonts HyperFrames renders with. HF inlines bundled font files (Nunito, Montserrat, EB Garamond,
// plus Google supplements) into its compiled page at render time; nothing on disk has them. We take them from a
// one-frame `hyperframes render --debug` and cache the @font-face CSS per HyperFrames version.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

export function hfCommand() {
  // Stage 0: the installed binary is ~5 s faster per call than `npx --yes hyperframes` (registry lookup)
  if (process.env.VS_HF_CMD) return process.env.VS_HF_CMD.split(' ');
  const npx = path.join(os.homedir(), '.npm/_npx');
  const bins = fs.existsSync(npx) ? fs.readdirSync(npx).map((d) => path.join(npx, d, 'node_modules/.bin/hyperframes')).filter((p) => fs.existsSync(p)) : [];
  bins.sort((a, b) => fs.statSync(b).mtimeMs - fs.statSync(a).mtimeMs);
  return bins.length ? [bins[0]] : ['npx', '--yes', 'hyperframes'];
}

export function hfFontCss(buildDir) {
  const [cmd, ...pre] = hfCommand();
  const ver = (spawnSync(cmd, [...pre, '--version'], { encoding: 'utf8' }).stdout || 'unknown').trim();
  const fam = [...new Set((fs.readFileSync(path.join(buildDir, 'compositions/story.html'), 'utf8').match(/'[A-Z][A-Za-z ]+'/g) || []))].sort().join(',');
  const dir = path.join(os.homedir(), '.cache/fastrender');
  const file = path.join(dir, `hf-fonts-${ver}-${Buffer.from(fam).toString('base64url').slice(0, 40)}.css`);
  if (fs.existsSync(file)) return fs.readFileSync(file, 'utf8');
  fs.mkdirSync(dir, { recursive: true });
  const r = spawnSync(cmd, [...pre, 'render', '-o', path.join(os.tmpdir(), `fastrender-fonts-${process.pid}.mp4`), '--start', '0', '--end', '0.1',
    '--workers', '1', '--debug', '--quiet'], { cwd: buildDir, encoding: 'utf8', env: process.env });
  const m = (r.stdout + r.stderr).match(/"workDir":"([^"]+)"/);
  if (!m) throw new Error('fonts: could not find the HyperFrames debug dir:\n' + (r.stdout + r.stderr).slice(-600));
  const html = fs.readFileSync(path.join(m[1], 'compiled/index.html'), 'utf8');
  // only the @font-face rules (+ HF's text-rendering rule); the composition's own CSS comes from story.html
  const css = 'html,body,*{text-rendering:geometricPrecision}\n' + (html.match(/@font-face\s*\{[^}]*\}/g) || []).join('\n');
  fs.rmSync(m[1], { recursive: true, force: true });
  if (!/@font-face/.test(css)) throw new Error('fonts: no @font-face in the compiled page');
  fs.writeFileSync(file, css);
  return css;
}
