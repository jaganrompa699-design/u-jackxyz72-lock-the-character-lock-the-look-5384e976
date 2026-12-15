# Lock the Look

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/jaganrompa699-design/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/jaganrompa699-design/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)

A dense, reusable AI-video formula (under 1,000 characters) that keeps one
original animated character recognizable in every shot: a reference sheet
with frozen identity anchors, a copy-paste shot prompt template with a
negative prompt, seed/reference/LoRA continuity rules, a single locked
voice profile with lip-sync and mix levels, and a QC/export pass with a
troubleshooting checklist.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

Standard library only, deterministic: every run writes the same
`entry.txt`. Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`.

## Layout

- `main.py` — the whole entry: the formula text and the writer.
- `LICENSE` — MIT.
