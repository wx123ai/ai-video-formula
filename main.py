#!/usr/bin/env python3
"""Best AI Video Formula for Animation — make.fun entry.

Writes one compact, repeatable AI animation video formula to
/output/entry.txt: prompt template, workflow, toolchain and settings
that lock one character, one sound and one look across every scene,
applied scene by scene to Milo the Orange Cat and the Rain Lantern.
Python standard library only, no network, no randomness, no clock:
the same input always produces the same bytes.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "FORMULA \u2014 Milo the Orange Cat and the Rain Lantern\n"
    "TEMPLATE: \"[Pixar 3D] [Milo sheet] in [setting], [action], [motion], "
    "[warm light] \u2014 seed 4242, ref Milo_v1.png, 9:16, 24fps.\"\n"
    "CHARACTER: Milo=small orange tabby, big green eyes, blue knitted scarf. "
    "Same sheet+seed+ref in every prompt; reject changed scarf/eyes; "
    "re-render at ref 0.8.\n"
    "SOUND: one warm tenor voice ID for Milo; soft rain loop; gentle piano "
    "72 BPM, same stems; mix dialogue/rain/piano -12/-24/-18dB.\n"
    "QUALITY: 9:16, 1080x1920, 24fps, Pixar 3D, soft warm light, motion 0.4, "
    "no shake; upscale after lock check.\n"
    "WORKFLOW: 1 storyboard 2 lock sheet+seed+ref 3 stills 4 animate "
    "5s/scene 5 voice+SFX+score 6 lock check 7 export. "
    "TOOLS: Midjourney/Kling, ElevenLabs, CapCut, Topaz.\n"
    "S1 Milo walks alone in rain, lantern unlit. S2 lantern lights gold, "
    "rain turns to sparkles, piano swells. S3 Milo shares light with "
    "friends under one umbrella, warm meow.\n"
    "CARRY-OVER: next scene reuses last frame+sheet+seed+voice ID; "
    "change only action/setting."
)


def main() -> int:
    # Gate: 1-1000 characters, not whitespace-only.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        print("entry must be 1-1000 characters", file=sys.stderr)
        return 1
    # Completeness: every part of the formula must survive in the text.
    required = (
        "TEMPLATE:", "CHARACTER:", "SOUND:", "QUALITY:", "WORKFLOW:",
        "TOOLS:", "S1", "S2", "S3", "CARRY-OVER:",
    )
    if any(marker not in ENTRY for marker in required):
        print("entry is missing a required formula section", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("output differs from entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
