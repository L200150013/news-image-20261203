# news-image-20261203 v2 — "The World in One Day"

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/L200150013/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/L200150013/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

A resubmission for the make.fun `news-image-20261203` bounty: one image
summing up the world news of Thursday 3 December 2026.

## What changed vs v1 (submission 01a239a4)

|               | v1 | v2 |
|---------------|----|----|
| Stories       | 67 | **89** |
| Regions       | 9  | **11** |
| Fields        | 16 | **20** |

The 22 added stories are all verified against a named source and marked
`[NEW]` in `STORIES.md`. The two new regions are **Central Asia** (winter
smog in Tashkent/Bishkek, intra-regional trade, Kazakhstan freight plan)
and the **Caribbean** (Salvadoran troops helping retake sites in Haiti's
Carrefour). The four new fields are **environment** (record El Niño,
Central Asia smog, Botswana elephants), **health** (first Bundibugyo
Ebola vaccine trial in the DRC), **human rights** (Council of Europe
urging restraint in France), and **transport** (Kazakhstan freight
strategy with China).

## Files

- `entry.png` — the front page, 1024×1024, rendered locally (see below).
- `main.ts` — the entrypoint: copies `entry.png` to `/output/entry.png`
  (or `$MAKEFUN_OUTPUT_DIR`), then reports any gate limit it is past.
  Deterministic by construction: a byte copy, no network, no randomness.
- `STORIES.md` — the full verified ledger: 3 hero + 15 medium + 71 also,
  each with source, date, region and field.
- `render.py` — the Pillow script that drew `entry.png` from the ledger.
  Run it with `python3 render.py`; it only writes `entry.png`.

## Verification (local)

- `python3 render.py` → `entry.png`, 1024×1024, ~204 KB (limit 1 MiB).
- `main.ts` run twice with `MAKEFUN_OUTPUT_DIR` → exit 0 both times,
  outputs byte-identical (same sha256).
- The image was viewed directly: hero decks complete, no text cut
  mid-word, no overflow past the frame, footer legible.

## Honesty notes

- Two items are dated 2 Dec, not 3 Dec, and are labelled as such in the
  ledger: the NYT Hormuz report (M1) and the Papua unrest (M3). The v1
  entry already carried 2 Dec items the same way.
- The M1 figures (15 ships hit, 69 drones lost) come from the NYT citing
  unnamed US officials; the Pentagon disputes them. The image words it as
  a NYT report ("NYT: Iran hit 15 US-escorted ships..."), not as fact.
- The Bitcoin item that circulated later on 3 Dec (a 12% plunge below
  $53,000) was left out: it is the same story family as the v1 medium
  item and the two prices conflict across the day.
- The image shows 89 stories; 17 further verified stories found in
  research (e.g. Bolivia, Nepal, Gaza floods are in; Gambia migrants,
  Egypt academy, Trump/John Wayne airport, Alice Huang,
  US Army Port Shuaiba review, Nvidia satellite-AI report,
  Britain smart-glasses ban, Canary Islands arrivals, Afghan deportations
  are not) were left out for legibility — the page holds no more without
  shrinking the type below what reads.
