# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/nandorp28/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/nandorp28/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804): a compact, repeatable formula for AI animation video that holds one character, one sound, and one look across every scene — applied scene by scene to Milo the orange tabby and the rain lantern.

## The formula

`[Milo] + [action] + [setting] + [light] + [camera]` — 9:16, 24fps, Pixar-style 3D, seed 42.

- **Character lock:** a fixed character sheet (orange tabby, big green eyes, blue knitted scarf), seed 42, and the reference image pasted into every scene prompt.
- **Sound lock:** one ElevenLabs voice for Milo (warm kitten meow, same clone in all scenes), a rain loop + gentle piano bed with the same mix, and a sparkle chime at scene 2.
- **Quality lock:** 1080×1920, one style, motion 5, slow push-in, soft warm light, no cuts inside a scene.
- **Workflow:** character sheet → reference image → 3 scene prompts → generate → sound → QC, carrying the last frame of each scene into the first frame of the next.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), 937 characters, inside the 1–1000 character gate. The program verifies its own output by reading the file back.
