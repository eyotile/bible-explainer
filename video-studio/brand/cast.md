# Biblyn cast (locked)

Sheet: `cast_sheet.png` (re-render: `python3 tools/svgkit/castsheet.py`). Presets live in `tools/svgkit/chars.py`.
**Two drawing styles, one cast.** Every story picks one, set per character in the story file:
- **Kids style** (default): big heads, big eyes. Kids' Corner.
- **Storybook style**: grown-up proportions, small dot eyes. Emotional and daily-reading stories. Use `{preset: jesus, style: storybook}`.
Both use the same rig, so every action (talk, walk, point, pray, sad, ...) works in either. Never mix the two styles in one video.

Never change a locked character's skin, hair, beard, eye colour or clothes for a single video. New looks become a new preset.

| Who | Preset | Role in the content | Signature |
|---|---|---|---|
| Jesus | `jesus` | Every pillar. Calm, warm, never preachy. Speaks short lines. | Warm-light skin (#dfb08a), long wavy brown hair parted in the middle, full neat brown beard, brown eyes, cream-white robe, **red-terracotta sash** (Biblyn colour) |
| Leah | `leah` | Emotional + Daily Reading. 20s, the overthinker: anxiety, loneliness, plans, phone. | Dusty-blue top, long dark hair |
| Sam | `sam` | Emotional. 30s dad, the busy one: work, money, anger, pride. | Orange shirt, short black hair + beard |
| Eli | `eli` | Emotional. 19, the guarded one: anger, family, forgiveness. Voice: Liam. | Sage-green hoodie with strings and front pocket, short black hair |
| Maya | `maya` | Emotional. 17, the comparer: self-worth, social media. Voice: Jessica. | Rose top, long dark hair in two braids with gold tips |
| Nana | `nana` | Emotional + Kids. The faithful grandmother: wisdom, grief, prayer. | Rose cardigan, pink head scarf, grey hair |
| Theo / Ava | `kid` / `girl` | Kids' Corner hosts, product demos with printables. | Blue polka-dot pyjamas / pink top |
| Mary, Joseph, Jesus (12) | `mary` `joseph` `jesus12` | Bible-story episodes. | Blue / brown robes |
| Pip the lamb | guide | Kids' Corner question asker. | White lamb, blue bell |

Bible-story extras (David, Noah, shepherds, wise men, ...) are presets too and stay the same whenever they come back.

**Locked voices (kie.ai ElevenLabs):** Jesus = George `JBFqnCBsd6RMkjVDRZzb`; Leah = Sarah `EXAVITQu4vr4xnSDxMaL`; Eli = Liam `TX3LPaxmHKxFdv7VOQHJ`; Maya = Jessica `cgSgspJ2msm6clMCkdW9`; kids narrator = Brian `nPczCjzI2devNBz1zQrb`.

## Core Bible cast: cut-out puppets (from our own GPT Image 2 artwork)

These are the main characters from now on. Source art: `jesus_design/` (Jesus = design B) and `cast_design/` (the 12 figures, made from B as the style reference). Each puppet is in `puppets/<name>/` (`art.svg` traced, `art.png`, `rig.json`).

**Use in a story:** `cast: {jesus: {puppet: jesus}}`.

**Engine actions:**
- All characters: talk (lip sync), blink, look, nod, happy, sad, lean, walk bob, breathing and head tilt.
- Jesus only: arm gestures. `welcome`, `raise`, `point` and `cheer` swing his arms from the open-arms pose.

**Puppets:** jesus, mary, joseph, moses, noah, abraham, david, daniel, esther, peter, paul, john (the Baptist), ruth.

**Rules:**
- Never redraw or recolour these characters for one video.
- A new costume or pose means new artwork with the same reference, and that is a quoted generation first.
- Modern-day characters (Leah, Sam, Nana, Eli, Maya, Theo, Ava) stay code-drawn until we design them the same way.
