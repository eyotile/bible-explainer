import { loadScene } from './scene.mjs';
const s = loadScene('/home/user/bible-explainer/video-studio/projects/x12-peter-water/svg/build/compositions/story.html');
const root = s.svg.parentNode;
const ovl = [...root.children].filter((e) => e !== s.svg);
const seen = new Set(); let visible = 0; const N = Math.round(s.dur * 30);
for (let f = 0; f < N; f++) { s.pose(f / 30);
  const sig = ovl.map((e) => { const st = e.getAttribute('style') || ''; return /opacity:\s*0(;|$)|visibility:\s*hidden/.test(st) ? '' : e.outerHTML; }).join('|');
  if (sig.replace(/\|/g, '')) visible++; seen.add(sig); }
console.log({ frames: N, framesWithOverlay: visible, uniqueOverlayStates: seen.size, overlayEls: ovl.length });
