# Friday 27 November 2026 — The World's News in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/zhengxinjia82-dev/news-2026-11-27/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/zhengxinjia82-dev/news-2026-11-27/reward.svg)](https://make.fun/bounty/news-image-20261127)

A one-page newspaper front page for the make.fun bounty **news-image-20261127**
($100, program/v1, deadline 2026-11-29T00:00Z). 1024×1024, ≤ 1 MiB, all drawings
hand-coded, no photos.

## What it covers

- **33 stories · 9 regions · 15 fields · all from this Friday**
  - 3 big headlines, 10 illustrated features, 20 one-line briefs.
  - 9 pure-geography regions: E. Asia 4 · S. Asia 4 · SE Asia 4 · Middle East 6 ·
    Europe 7 · Africa 3 · N. America 2 · S. America 1 · Oceania 2.
  - 15 fields: politics, defence, war, economy, business, markets, diplomacy,
    sport, technology, weather, justice, society, energy, disaster, trade.
- Headlines: New Zealand hung as coalition falls one seat short (RNZ/Reuters);
  Japan eyes $350bn five-year defence plan (Asahi/Reuters); Russia hits Kyiv
  overnight with missiles and drones (Reuters).
- Every story carries a verification badge (CONFIRMED / REPORTED / CLAIM /
  OFFICIAL) and its source; the UTC timeline runs 00:06–03:27; the map pins
  all 13 illustrated stories; the DATE CHECK box lists six older stories
  deliberately left out (all Thu 26 Nov) plus three votes not yet held.

## How it is built

- `stories.json` — the 33 dated stories, timeline, numbers, DATE CHECK.
- `draw.py` — renders `entry.png` with Pillow (DejaVu fonts, no network).
  Deterministic: two runs produce byte-identical output.
- `main.ts` — Node 22, standard library only; verifies the PNG magic and
  IEND trailer, then copies `entry.png` to `/output/entry.png`.
- `entry.png` — the 1024×1024 front page (190,024 bytes).

## Run it

```sh
python3 draw.py            # rebuild entry.png from stories.json
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
