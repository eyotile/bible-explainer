# Biblyn voice library (kie.ai, Gemini 3.8 Flash TTS)

These are our own voices: a Gemini base voice plus a fixed written direction (`style`). Keep both exactly as written, so the voice sounds the same every time.

**Model:** `google/gemini-3-8-flash-tts`.
**Cost:** about 0.4 credits per 13 s, roughly 2 credits per minute.
**Output:** 24 kHz mono WAV.
**Samples:** `samples/*.m4a`. **Inputs:** `work/kie/*.json`.

## Generating audio

**Request input:**

```json
{"temperature": 0.8,
 "speakers": [{"speaker_id": "Speaker 1", "voice_name": "<VOICE>"}],
 "dialogue_turns": [{"speaker_id": "Speaker 1", "style": "<STYLE>", "text": "<LINES>"}]}
```

**Command:** `python3 tools/kie.py <project> vo_<who> google/gemini-3-8-flash-tts <input.json> --ext wav`

**Tips:**
- Put each line of a role in its own paragraph.
- You may add a short emotion note to `style` for one line (for example "...; this line: trembling with joy"), but keep the base sentence unchanged.
- If an output is shorter than 1 s, it failed. Regenerate it once.

## The 9 voices

Use all 9 across different videos; vary the narrator from video to video.

| Key | Base voice | Role family | Pitch |
|---|---|---|---|
| `jesus_charon` | Charon | **Jesus** (default), warm low steady | 109 Hz |
| `jesus_algieba` | Algieba | deep smooth male (older men, Simeon, Abraham) | 99 Hz |
| `jesus_iapetus` | Iapetus | lighter younger male (Joseph, Peter, David, shepherds) | 130 Hz |
| `narrator_orus` | Orus | narrator, firm documentary | 98 Hz |
| `narrator_sadaltager` | Sadaltager | narrator, deepest storyteller | 95 Hz |
| `narrator_rasalgethi` | Rasalgethi | narrator, bright conversational (also male characters) | 119 Hz |
| `woman_leda` | Leda | young woman, youthful natural (Mary, Ruth) | 200 Hz |
| `woman_achernar` | Achernar | young woman, soft and low-key (Esther, Leah) | 174 Hz |
| `woman_sulafat` | Sulafat | young woman, warm expressive (Leah, Maya) | 232 Hz |

## Extra voices added by the Christmas sessions
| Key | Base voice | Use | Style used |
|---|---|---|---|
| `angel_alnilam` | Alnilam | angels (x06, approved by the user) | "A heavenly messenger, ageless. …" plus the male base sentence |
| `angel_orus` | Orus | angel speaking to Joseph (x10) | narrator family, made majestic |
| `shepherd_old_algenib` | Algenib | older shepherd (x07) | "A weathered older shepherd in his fifties, gruff but warm. …" |
| `wiseman_young_puck` | Puck | young wise man (x08) | male family, youthful and eager |
| `woman_aoede` | Aoede | Mary (x08) | young woman family |

## Style texts (base sentences)

- **Jesus family (Charon, Algieba, Iapetus):** "A warm, gentle man in his early thirties. Low, soft baritone, calm and steady, kind and reassuring. Slow, unhurried pace with gentle pauses. Intimate, close to the microphone, never preachy or theatrical."
  - Change the age and character for other men. Examples:
    - Simeon: "an elderly man, tender and trembling, slow"
    - Joseph: "a young man in his twenties, quiet resolve"
- **Narrator family (Orus, Sadaltager, Rasalgethi):** "A mature male storyteller in his forties. Rich, warm, mid-low voice, clear neutral accent. Emotional but restrained, like a cinematic documentary narrator. Measured pace, lets important words land."
- **Young woman family (Leda, Achernar, Sulafat):** "A young woman in her early twenties. Natural, conversational and emotionally honest. Soft and close to the microphone." Then add the emotion for the scene.

## Rules

- Never copy or clone a real person's voice without their recorded consent. That includes other creators' videos.
- ElevenLabs voices (Eric, George and others) remain available for older videos only. New videos use this library.
