# Test results

Bounty: Best AI Video Formula for Animation — Lock Character, Sound & Quality
Slug: u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 1000 characters,
not only white space.

## Entry text (exact)

> FORMULA — Milo the Orange Cat and the Rain Lantern
> TEMPLATE: "[Pixar 3D] [Milo sheet] in [setting], [action], [motion], [warm light] — seed 4242, ref Milo_v1.png, 9:16, 24fps."
> CHARACTER: Milo=small orange tabby, big green eyes, blue knitted scarf. Same sheet+seed+ref in every prompt; reject changed scarf/eyes; re-render at ref 0.8.
> SOUND: one warm tenor voice ID for Milo; soft rain loop; gentle piano 72 BPM, same stems; mix dialogue/rain/piano -12/-24/-18dB.
> QUALITY: 9:16, 1080x1920, 24fps, Pixar 3D, soft warm light, motion 0.4, no shake; upscale after lock check.
> WORKFLOW: 1 storyboard 2 lock sheet+seed+ref 3 stills 4 animate 5s/scene 5 voice+SFX+score 6 lock check 7 export. TOOLS: Midjourney/Kling, ElevenLabs, CapCut, Topaz.
> S1 Milo walks alone in rain, lantern unlit. S2 lantern lights gold, rain turns to sparkles, piano swells. S3 Milo shares light with friends under one umbrella, warm meow.
> CARRY-OVER: next scene reuses last frame+sheet+seed+voice ID; change only action/setting.

- Characters: 998
- Bytes (UTF-8): 1002
- Lines: 8, no trailing newline
- Gate 1–1000 characters: PASS
- Exact match against specified text: yes

## Commands and results

- `python3 -m py_compile main.py` — OK
- `MAKEFUN_OUTPUT_DIR=/tmp/vf1 python3 main.py` — wrote entry.txt
- `MAKEFUN_OUTPUT_DIR=/tmp/vf2 python3 main.py` — wrote entry.txt
- `cmp /tmp/vf1/entry.txt /tmp/vf2/entry.txt` — BYTE-IDENTICAL: yes
- Revision: `main.py` gained a completeness check (all ten formula
  sections — TEMPLATE, CHARACTER, SOUND, QUALITY, WORKFLOW, TOOLS,
  S1, S2, S3, CARRY-OVER — must be present); re-tested twice after
  the edit, output unchanged, same SHA-256.
- SHA-256 of /output/entry.txt: a9bd08f89dce003c5be24b33d712890f7ed35ebd41be42e325ccd9b3299c17a3
- `main.py` uses stdlib only (`os`, `sys`, `pathlib`); no network, no
  randomness, no clock.
- Environment: Python 3.12.3 (target is Python 3.13; code uses nothing
  version-specific).

## Kit

Downloaded from https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/kit
to ~/workspace/makefun/kit-video-formula/, RULES.txt read in full (301 lines).
No local grade for this bounty; the server grades every entry.
