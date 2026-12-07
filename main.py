#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the winning formula (duel-table round 1, candidate A) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The entry is a compact,
repeatable AI-animation formula: prompt template, workflow, tool chain,
settings, character/sound/quality locks, and per-scene prompts applied to
the Milo story, all inside the 1-1000 character gate.
"""

import os
import sys

ENTRY = (
    "FORMULA: [Milo]+[action]+[setting]+[light]+[camera] \u2014 9:16, 24fps, "
    "Pixar 3D, seed 42. TOOLS: Midjourney (ref), Kling 2.1 (video), "
    "ElevenLabs (voice), CapCut (edit+grade). 1) CHARACTER: sheet \u2014 orange tabby, "
    "big green eyes, blue knitted scarf; seed 42 + ref image pasted into EVERY "
    "scene prompt. 2) WORKFLOW: sheet\u2192ref image\u21923 prompts\u2192generate"
    "\u2192sound\u2192QC. 3) SOUND: Milo = one ElevenLabs voice (warm kitten meow, "
    "same clone all scenes); rain loop + gentle piano, same mix; sparkle chime "
    "at S2. 4) QUALITY: 1080x1920, one style, motion 5, slow push-in, soft warm "
    "light, no cuts inside a scene. SCENES (5s each): S1 Milo walks alone in gentle rain, "
    "lantern unlit. S2 lantern lights warm gold, rain turns to sparkles. S3 "
    "Milo shares light with friends under one big umbrella. CARRY: last frame "
    "of S1 = first frame of S2; same seed, sheet, voice, grade in all 3. QC: "
    "same scarf, same eyes, same meow \u2014 if one drifts, regenerate that scene "
    "only."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        print("entry fails the 1-1000 char gate", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be the entry, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            print("read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
