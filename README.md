# The World in One Day — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/L200150013/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/L200150013/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

A newspaper front page for one day's world news, rendered as a single
1024×1024 image. The date is named at the top in large type, and the page
holds **67 verified stories from 9 regions and 16 fields** — more than the
29 November edition's 65 stories, 9 regions and 12 fields.

## What is on the page

- **Three heroes, across the top.** Russian strikes kill 25 across Ukraine
  and damage the German embassy in Kyiv; a loud boom and smoke in central
  Riyadh; the US Senate passing the Epstein files bill unanimously.
- **The day in ten.** Kim Jong Un's Beijing visit, Bitcoin below $60,000,
  Nvidia on Capitol Hill, Israel's settler-outpost crackdown, the Mauritania
  boat disaster, Rubio's spillover warning, Bougainville's rejected
  independence bid, the world chess championship, tributes for Warren
  Buffett, and Colossal's two new dire wolf pups.
- **Also today — 54 more stories** in three columns, each with a coloured
  dot for its field: war, diplomacy, politics, law, economy, markets,
  business, tech, space, science, sport, culture, migration, energy,
  cyber and disaster.

## Verification

Every story was checked against a named source on 3 December 2026 (Reuters,
AP, BBC, USA Today, Chess.com, PINA, Financial Times, CNN, National
Geographic and others). The full ledger — title, source, date, region and
field for all 67 stories — is in `news-image-20261203-STORIES.md` in the
make.fun workspace.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png` and verifies the gate limits itself: PNG, at most
1 MiB, at most 1024×1024. No network, no clock, no randomness — two runs
write byte-identical output.

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `entry.png` — the front page, 1024×1024, 173,813 bytes.
- `main.ts` — the copy program described above.
- `README.md` — this file.
