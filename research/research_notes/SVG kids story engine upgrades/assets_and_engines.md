# Open-source engines and openly licensed assets for a code-based SVG kids' Bible-story cartoon engine (as of 2026-12-13)

Method note: GitHub API access was blocked in this session (both `gh` and unauthenticated api.github.com were refused), so the "last update", licence and size figures come from the **npm registry** (`npm view`: licence field, `time.modified`, `dist.unpackedSize`) and the **PyPI JSON API**, queried 2026-12-13. Primary licence texts were fetched from the asset sites or raw LICENSE files where possible. Star counts could not be collected.

## Q1. Which engines/libraries are actively maintained in 2025-2026, permissively licensed, and reusable directly?

### Takeaway
The safest permissive building blocks for a Python+JS per-frame SVG engine are: lottie-web (MIT) or ThorVG/dotLottie (MIT, very active) for playing Lottie clips; anime.js v5 (MIT), svg.js (MIT) and flubber (MIT) for per-frame SVG tweening and shape morphing; Motion Canvas or Revideo (MIT) as code-first video frameworks; and Manim (MIT) on the Python side. Avoid Spine runtimes (each user needs a paid Spine Editor licence). Remotion is source-available and free only for individuals and companies with up to 3 employees. GSAP is free under its own "no charge" licence, which is not an OSI licence. python-lottie is AGPL. Meta's AnimatedDrawings (MIT) is the only open "auto-rig a child-style drawing" engine, but it is archived and does not output SVG.

### Cited Findings
**Lottie playback and rendering**
- lottie-web (Airbnb): MIT, v5.13.0, last npm publish 2025-05-21, unpacked 25.4 MB. It is mature but its release pace has slowed (no publish in about 19 months as of Dec 2026). It can render to SVG, so a frame can be grabbed by seeking with `goToAndStop`. — [npm lottie-web](https://www.npmjs.com/package/lottie-web)
- @lottiefiles/dotlottie-web: MIT, v0.83.2, published 2026-12-09 (very active), 7.3 MB. — [npm](https://www.npmjs.com/package/@lottiefiles/dotlottie-web)
- ThorVG: MIT C++ engine that supports SVG (Tiny spec), Lottie, GIF, PNG/JPEG/WebP and TTF/OTF text. Backends are CPU/SIMD, OpenGL/ES, WebGL and WebGPU. The core can build at about 170 KB. Lottie expressions are off by default and are enabled with `-Dextra="lottie_exp"`. Latest version cited is v1.1. — [ThorVG README](https://raw.githubusercontent.com/thorvg/thorvg/main/README.md)
- @thorvg/lottie-player and @thorvg/webcanvas: MIT, v1.1.4, published 2026-11-20. — [npm @thorvg/lottie-player](https://www.npmjs.com/package/@thorvg/lottie-player)
- thorvg-python on PyPI: v1.1.4, uploaded 2026-12-09. The PyPI licence field reads LGPL, although the ThorVG core is MIT. This gives Python a native Lottie/SVG rasteriser. — [PyPI thorvg-python](https://pypi.org/project/thorvg-python/)
- rlottie-python (Python binding of Samsung rlottie): LGPL, v1.3.8, last upload 2025-08-23. — [PyPI rlottie-python](https://pypi.org/project/rlottie-python/)
- python-lottie (`lottie` on PyPI, by Mattia Basaglia): **AGPL-3.0**, v0.7.2, last upload 2025-05-01. It can build and convert Lottie from Python, but the AGPL is a copyleft risk if the engine is ever distributed or offered as a service. — [PyPI lottie](https://pypi.org/project/lottie/); [GitLab](https://gitlab.com/mattbas/python-lottie/)
- @lottiefiles/relottie (MIT, 2026-08-04) and @lottiefiles/lottie-js (MIT, 2026-08-04) are libraries for parsing and editing Lottie JSON. lottie-colorify (MIT) recolours Lottie files, but it was last published 2022-05-08 (stale). — [npm relottie](https://www.npmjs.com/package/@lottiefiles/relottie); [npm lottie-js](https://www.npmjs.com/package/@lottiefiles/lottie-js); [npm lottie-colorify](https://www.npmjs.com/package/lottie-colorify)

**Per-frame SVG animation and tweening (JS)**
- anime.js: MIT, v5.0.1, published 2026-12-08. — [npm animejs](https://www.npmjs.com/package/animejs)
- @svgdotjs/svg.js: MIT, v3.2.10, published 2026-12-13. — [npm](https://www.npmjs.com/package/@svgdotjs/svg.js)
- flubber (SVG shape morphing, useful for mouth shapes and blink morphs): MIT, v0.4.2, last published 2022-06-18 (stale but small and stable). — [npm flubber](https://www.npmjs.com/package/flubber)
- GSAP: licensed under "Standard 'no charge' license: https://gsap.com/standard-license", not MIT. v3.15.1, published 2026-12-11. — [npm gsap](https://www.npmjs.com/package/gsap)
- @theatre/core: Apache-2.0, last published 2024-05-19 (**older**; activity has slowed). — [npm @theatre/core](https://www.npmjs.com/package/@theatre/core)
- @rive-app/canvas runtime: MIT, v2.59.0, published 2026-12-09. Note that authoring `.riv` files needs the Rive editor, which is proprietary. — [npm](https://www.npmjs.com/package/@rive-app/canvas)

**Code-to-video frameworks**
- Motion Canvas (@motion-canvas/core): MIT, v3.17.2, last published 2025-02-16. Nothing has been published in about 22 months, so maintenance looks stalled. — [npm](https://www.npmjs.com/package/@motion-canvas/core)
- Revideo (@revideo/core): MIT, v0.11.0, published 2026-07-10. The repository field now points to github.com/midrender/revideo. — [npm](https://www.npmjs.com/package/@revideo/core)
- Remotion: v4.0.549, published 2026-12-07, licence "SEE LICENSE IN LICENSE.md". The free licence covers individuals, "a for-profit organization with up to 3 employees", non-profits, and evaluation. Larger for-profit organisations need a company licence. — [npm remotion](https://www.npmjs.com/package/remotion); [Remotion LICENSE.md](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)
- Manim Community (Python): MIT, v0.22.1, uploaded 2026-10-27. — [PyPI manim](https://pypi.org/project/manim/)
- Python SVG tooling: svgelements is MIT (v1.9.6, 2023-08-17, older). CairoSVG is LGPL-3.0-or-later (v2.9.1, 2026-09-07). skia-python is at v144.1, uploaded 2026-10-20 (licence field empty on PyPI). — [PyPI svgelements](https://pypi.org/project/svgelements/); [PyPI CairoSVG](https://pypi.org/project/CairoSVG/); [PyPI skia-python](https://pypi.org/project/skia-python/)

**Skeletal and cut-out rig runtimes**
- Spine runtimes (@esotericsoftware/spine-core 4.3.13, published 2026-08-30) carry a "LicenseRef-LICENSE" custom licence. Under the Spine Runtimes License, each user must obtain their own Spine Editor licence (with a Section 2 exception), and products "do not substitute for the Spine Editor in creating or editing skeletons or animations". This makes Spine unsuitable as a free or open dependency. — [npm](https://www.npmjs.com/package/@esotericsoftware/spine-core); [Spine Runtimes License](https://esotericsoftware.com/spine-runtimes-license)
- DragonBones JS (npm `dragonbones.js` fork): MIT, v5.7.4, last published 2022-04-29. The project is **stale**. — [npm dragonbones.js](https://www.npmjs.com/package/dragonbones.js)
- Meta AnimatedDrawings automatically rigs drawings of human-like figures (segmentation, joint prediction, As-Rigid-As-Possible deformation) and retargets BVH motion capture onto them, including non-human skeletons. It outputs MP4 or transparent GIF, not SVG. Code, weights and the Amateur Drawings dataset are MIT; the ChildlikeSHAPES dataset is CC-BY 4.0. It needs TorchServe/Docker (about 16 GB RAM recommended). **The repository is archived**: the author "won't be able to maintain this repository anymore". — [AnimatedDrawings README](https://raw.githubusercontent.com/facebookresearch/AnimatedDrawings/main/README.md)

**Procedural character generators**
- DiceBear: the code is MIT (@dicebear/core v11.2.0, published 2026-12-09, very active). The licence page states that the MIT code licence does not cover the avatar styles; each style has its own licence (see Q2). — [npm @dicebear/core](https://www.npmjs.com/package/@dicebear/core); [DiceBear licences](https://www.dicebear.com/licenses/)
- avataaars React package: MIT, v2.0.0, last published 2022-04-11 (stale). — [npm avataaars](https://www.npmjs.com/package/avataaars)
- Multiavatar: commercial use is allowed and attribution is optional. However, "It is not allowed to re-package the existing set of avatar designs" and the licence "does not include the right to replicate a similar or competing product/service". The npm package was last published 2022-04-06. — [Multiavatar LICENSE](https://raw.githubusercontent.com/multiavatar/Multiavatar/main/LICENSE); [npm](https://www.npmjs.com/package/@multiavatar/multiavatar)

### Inferences
- A suitable stack would keep the engine's own rig and keyframe system in SVG, use anime.js or plain interpolation plus flubber for tweening and morphs, and render frames headless with Chromium (Playwright). Lottie clips for effects (sparkles, rain, fire) can be composited with ThorVG, through thorvg-python or @thorvg/webcanvas, or with lottie-web's SVG renderer seeked frame by frame. Every one of these is MIT.
- None of the open 2D skeletal runtimes (DragonBones, AnimatedDrawings) is both maintained and SVG-native. The practical path is a home-grown hierarchical `<g transform>` bone rig, with simple two-bone IK written in the engine (about 50 lines of math), rather than adopting a runtime.
- Revideo looks better maintained than Motion Canvas, judging by publish dates.

### Gaps
- GitHub star counts, repository sizes and exact last-commit dates were not retrievable because the GitHub API was blocked. npm and PyPI publish dates were used as a proxy.
- I could not verify the maintenance status of Samsung rlottie upstream, Synfig, OpenToonz or Glaxnimate this session.
- "Talekit", an MCP server that turns AI-authored SVG and JSON scripts into rigged 2D animated videos for children's stories, turned up in search, but its page returned HTTP 429. Its licence and whether it is open source are **unverified**.

## Q2. Which asset packs allow commercial use in monetized social videos, and what attribution or restrictions apply?

### Takeaway
Packs that are clean for monetized video with no attribution needed are: Open Peeps (CC0), Humaaans (CC0), Kenney (CC0), the CC0 DiceBear styles (Lorelei, Notionists, Open Peeps, and the DiceBear-made styles), Fluent Emoji Flat (MIT), Noto Emoji (Apache-2.0) and Tabler/Lucide icons (MIT/ISC). Packs that are allowed but need attribution are: Twemoji graphics (CC-BY 4.0), game-icons.net (CC-BY 3.0), several DiceBear styles (CC BY 4.0) and Sweet Publishing Bible illustrations (CC BY-SA 3.0, share-alike). OpenMoji is CC-BY-SA 4.0, so attribution plus share-alike, which is awkward for derivative rigs. unDraw and Blush allow commercial use but forbid redistribution, and unDraw also explicitly forbids AI training. Most FreeBibleImages sets are non-commercial.

### Cited Findings
- **Open Peeps** (Pablo Stanley): "Free for commercial and personal use under CC0 License". It is modular ("vector arms, legs, and emotions": hair, faces, facial hair, poses), with 584,688+ combinations, downloadable as SVG and PNG. — [openpeeps.com](https://www.openpeeps.com/)
- **Humaaans** (Pablo Stanley): "Free for commercial or personal use. CC0 Public Domain License." Hairdos, tops and pants are swappable, and body elements can be rotated and positioned. — [humaaans.com](https://www.humaaans.com/). The npm `humaaans` package has no licence field and was last published 2022-05-05. — [npm](https://www.npmjs.com/package/humaaans)
- **Kenney**: "all game assets on the asset pages are public domain licensed (CC0)". Use is allowed "even in commercial projects", and "Attribution is not required". The only stated restriction is not to use the Kenney logo on its own. The site says nothing about reselling or AI. — [kenney.nl/support](https://kenney.nl/support)
- **DiceBear styles** (each style is licensed separately):
  - CC0 1.0: Lorelei, Lorelei Neutral, Notionists, Open Peeps, plus about 45 DiceBear-made styles including Bears, Cats, Dogs, Critters, Jonna Kids, Thumbs and Landscape.
  - CC BY 4.0 (attribution required): Adventurer, Big Smile, Personas, Micah, Croodles, Fun Emoji, Toon Head, Big Ears, Dylan, Miniavs and others.
  - Artist's own terms, "free for personal and commercial use": Avataaars and Bottts.
  - MIT: Icons. — [DiceBear licences](https://www.dicebear.com/licenses/)
- **OpenMoji**: CC-BY-SA-4.0 (npm `openmoji` v17.0.0, published 2026-04-23, 43 MB). Attribution and share-alike are required. — [npm openmoji](https://www.npmjs.com/package/openmoji)
- **Fluent Emoji Flat** (Microsoft): MIT, per Iconify's @iconify-json/fluent-emoji-flat (published 2026-08-27). — [npm](https://www.npmjs.com/package/@iconify-json/fluent-emoji-flat)
- **Noto Emoji** (Google): Apache-2.0, per @iconify-json/noto (published 2026-10-28, 25.5 MB). — [npm](https://www.npmjs.com/package/@iconify-json/noto)
- **Twemoji**: the code is MIT (@twemoji/svg, last published 2023-12-10), but the graphics are CC-BY-4.0. Iconify labels @iconify-json/twemoji as CC-BY-4.0, and jdecked/twemoji's LICENSE-GRAPHICS file contains the CC BY 4.0 text. Attribution is needed. — [npm @iconify-json/twemoji](https://www.npmjs.com/package/@iconify-json/twemoji); [LICENSE-GRAPHICS](https://raw.githubusercontent.com/jdecked/twemoji/main/LICENSE-GRAPHICS)
- **game-icons.net**: CC-BY-3.0 (@iconify-json/game-icons, 2026-04-24). Attribution is required. — [npm](https://www.npmjs.com/package/@iconify-json/game-icons)
- **Tabler Icons**: MIT, v3.58.0 (2026-12-12). **Lucide**: ISC, v1.91.0 (2026-12-12). — [npm @tabler/icons](https://www.npmjs.com/package/@tabler/icons); [npm lucide](https://www.npmjs.com/package/lucide)
- **Blush**: "You can use Illustrations for commercial and non-commercial purposes". No credit is required. However: "You can’t re-sell, or re-distribute Blush Illustrations", and you can't compile them "to replicate a similar or competing service". Videos are not named, but "You can distribute the End Product through multiple media". — [blush.design/license](https://blush.design/license)
- **unDraw**: commercial use is allowed and no credit is needed. Assets can't be redistributed in packs, and the licence "explicitly prohibits the use of unDraw assets, vectors, and images for training" AI or ML without written permission. — [undraw.co/license](https://undraw.co/license)
- **Multiavatar**: commercial use is allowed and attribution is optional, but the avatar set may not be repackaged (see Q1). — [LICENSE](https://raw.githubusercontent.com/multiavatar/Multiavatar/main/LICENSE)
- **Sweet Publishing Bible illustrations**: mirrors report CC BY-SA 3.0 Unported, which requires credit to Sweet Publishing with a link where possible and share-alike on derivatives. I could not confirm this on sweetpublishing.com itself. — [Orature readme](https://content.bibletranslationtools.org/WA_Training/Orature_Illustrations/src/branch/master/sweet_publishing/readme.md); [St-Takla gallery](https://st-takla.org/Gallery/Bible/Illustrations/sm.html)
- **FreeBibleImages**: Sweet Publishing sets use a CC licence that allows commercial reuse with attribution. "Most other sets" allow reuse only if the project is not sold and does not earn money. Images marked "No-derivatives" or "All rights reserved" can't be used in video or film without written permission, and LUMO photographic images can't be reused in video or film at all. Credits must name the copyright holder and FreeBibleImages. — [FreeBibleImages reuse](https://www.freebibleimages.org/help/reuse/). The site also says it plans to recreate the Sweet Publishing images with AI. — [search summary of freebibleimages.org](https://freebibleimages.org/about/history/)

### Inferences
- For a monetized YouTube or TikTok channel, the zero-friction pool is the CC0, MIT and Apache sets. CC-BY assets (Twemoji, game-icons, CC-BY DiceBear styles) are usable with an on-screen or description credit. CC-BY-SA material (OpenMoji, Sweet Publishing) would arguably force the derived artwork, such as a rigged character built from it, to carry CC-BY-SA. Keep SA assets out of the reusable rig library.
- Do not import Blush or unDraw files into a redistributable open-source asset repository; their licences forbid redistribution. Using them inside rendered videos is fine.

### Gaps
- The Blush free plan versus Pro terms (for example, whether the free tier requires attribution) were not distinguished on the licence page.
- Neither Kenney nor Open Peeps addresses AI training; both are CC0.
- I could not confirm the Sweet Publishing licence from the primary source.
- I could not fetch the licence or README for Fluent Emoji from the repository (the README is silent on the licence); MIT is taken from Iconify's metadata.

## Q3. Free Lottie animation libraries: real licence terms and native renderers

### Takeaway
LottieFiles' free animations use the "Lottie Simple License". It allows commercial use, modification and distribution with no attribution required, but modifications must carry the same terms, and you may not compile files into a competing service. It does not mention AI training. Native renderers: ThorVG (MIT, active, Python wheel available) and rlottie (LGPL Python binding).

### Cited Findings
- The Lottie Simple License covers "public animation files available for download at the LottieFiles site". It grants rights "to download, reproduce, modify, publish, distribute" the files, including "commercial purposes".
  - Any distribution "must contain (and be subject to) the same terms and conditions of this license", and derivatives fall under the same terms.
  - The licence does not grant a right to collect or compile files from LottieFiles to build a competing service.
  - Attribution is not required but "strongly encouraged".
  - The text is silent on AI training and trademarks. — [LottieFiles licence](https://lottiefiles.com/page/license)
- ThorVG and dotLottie renderer details are in Q1. — [ThorVG README](https://raw.githubusercontent.com/thorvg/thorvg/main/README.md)

### Inferences
- Rendering a free LottieFiles clip inside a video is publication and is allowed. The "same terms" clause matters mainly if the `.json` files themselves are shipped in an open repository.
- Each LottieFiles animation's style varies by author, so recolouring (relottie or lottie-js) to the engine's palette is advisable.

### Gaps
- I did not verify whether individual LottieFiles uploads can carry different terms from the Simple License, or how premium and marketplace animations differ.
- I did not survey other free Lottie libraries (for example IconScout or Lordicon free tiers) or their licences.

## Q4. Open fonts for kids' captions

### Takeaway
All of the following are OFL-1.1 on Fontsource (updated 2026-12-06) and safe for commercial video: Fredoka, Baloo 2, Andika (designed for beginning readers), Comic Neue, Atkinson Hyperlegible, Lexend, Patrick Hand and Sniglet. Chewy is Apache-2.0.

### Cited Findings
- Fredoka (OFL-1.1, 299 KB), Baloo 2 (OFL-1.1, 1.28 MB), Andika (OFL-1.1, 1.14 MB), Comic Neue (OFL-1.1), Atkinson Hyperlegible (OFL-1.1), Lexend (OFL-1.1), Patrick Hand (OFL-1.1), Sniglet (OFL-1.1) and Chewy (Apache-2.0). All have Fontsource v5.3.1, published 2026-12-06. — [npm @fontsource/fredoka](https://www.npmjs.com/package/@fontsource/fredoka); [@fontsource/andika](https://www.npmjs.com/package/@fontsource/andika); [@fontsource/baloo-2](https://www.npmjs.com/package/@fontsource/baloo-2); [@fontsource/chewy](https://www.npmjs.com/package/@fontsource/chewy)

### Inferences
- Fredoka or Baloo 2 suit rounded, friendly titles. Andika and Atkinson Hyperlegible suit readable captions for early readers, and Baloo 2 also covers Devanagari for localisation. OFL allows embedding in videos; it only restricts selling the font files on their own.

### Gaps
- I did not verify each font's glyph coverage for Hebrew or Arabic, which would be useful for Bible-name overlays.

## Q5. Open-source projects that already produce kids' cartoon or story videos from code

### Takeaway
No mature, maintained open-source "kids' cartoon from code" engine was found. The closest are Scriptimate (MIT, scripted animation of SVG to video), Kahaani (an academic children's story pipeline) and AnimatedDrawings (archived).

### Cited Findings
- Scriptimate (devforth): an MIT, open-source SVG animation tool that animates SVG files exported from Figma or other vector editors via a scripting language and renders webm, mp4 or gif. — [npm scriptimate](https://www.npmjs.com/package/scriptimate); [GitHub](https://www.github.com/devforth/scriptimate)
- Kahaani: a multimodal co-creative storytelling system for children that outputs a text story, narrated audio and an animated video with background music. — [arXiv 2409.11261](https://arxiv.org/html/2409.11261v6)
- Talekit: listed as an MCP server that turns AI-authored SVG and JSON scripts into rigged 2D animated videos with synchronised speech and SFX, targeting children's stories. Its open-source status is unverified. — [mcpmarket listing (via search)](https://mcpmarket.com/server/talekit)

### Inferences
- These projects are best mined for ideas (script DSL, timeline format) rather than adopted wholesale.

### Gaps
- I did not verify Kahaani's licence or render method, or Scriptimate's last release date.

## Q6. Style fit for ages 4-10, Bible-relevant content, and import effort into an SVG rig

### Takeaway
Open Peeps and Humaaans are the best modular, layered human builders (CC0). They are hand-drawn and somewhat adult, flat-coloured "startup" in style, so they need palette and proportion tweaks for a kid look. Kenney (CC0) gives game-style animals, nature and props. Fluent Emoji Flat (MIT) and Noto (Apache) give bright, kid-friendly flat icons for animals, weather, food and effects; these are flat single-layer art and work as props, not rigs. Ancient Near East scenery and props in open vector form are scarce: Sweet Publishing (CC BY-SA) is the main openly licensed Bible illustration set, and it is raster with share-alike.

### Cited Findings
- Open Peeps is modular by design ("building blocks made of vector arms, legs, and emotions"). — [openpeeps.com](https://www.openpeeps.com/)
- Humaaans parts are swappable, and body elements can be rotated and positioned. — [humaaans.com](https://www.humaaans.com/)
- DiceBear includes Jonna Kids, Cats, Dogs, Bears and Critters, all CC0. — [DiceBear licences](https://www.dicebear.com/licenses/)
- Sweet Publishing illustrations cover Old Testament and New Testament story sets. — [FreeBibleImages OT set page (search result)](https://freebibleimages.org/illustrations/jj-old-testament)

### Inferences
Estimated import effort into an SVG rig (my estimate, not sourced):
- **Low (already layered):** Open Peeps and Humaaans (separate head, body and pose parts), and DiceBear (parameterised SVG generated in code; faces only, no bodies).
- **Medium:** Kenney vector packs (separate sprites, easy to use as props and backgrounds), and Lottie effects (drop-in overlays).
- **High:** flat emoji, icons and illustrations (Fluent, Noto, Twemoji, unDraw), which need manual splitting into limbs. AnimatedDrawings could auto-rig raster drawings, but it outputs raster video, not SVG.
- For Middle-East and ancient-world props (tents, clay jars, sandals, camels, palm trees, robes), plan to draw original SVG parts in-house, keyed to one palette, and use the CC0 packs only for generic nature and animals.

### Gaps
- I found no verified CC0 or MIT vector pack specifically of ancient Near East props or scenery.
- I did not check Openclipart (said to be public domain) or Wikimedia Commons SVG categories this session.
- I did not verify Kenney's animal and nature pack names or sizes.
