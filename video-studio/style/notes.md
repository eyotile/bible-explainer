# House notes

Lessons learned from feedback now live in `vs lessons` (per brand in `library/<Brand>/LESSONS.md`, house rules in
`style/LESSONS.md` via `vs lessons add --global`). Lines here still show up in `vs lessons brief`.

- Always show the cut list / storyboard before rendering anything longer than 10 s.
- Drafts render with `--preview`; full quality only after approval.

## Providers (bible-explainer only, not Hyperscale)
- kie.ai, called directly at api.kie.ai. The key is held by the environment's network proxy, never in files or env vars.
- Images: Image 2. Voice: ElevenLabs via kie.ai. Video: kie.ai video models.
- Every generation is quoted and approved before it runs.
