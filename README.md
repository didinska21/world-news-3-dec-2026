# 49 dated stories, 14 regions, illustrated scenes, map key, UTC strip — Thursday 3 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun rank](https://make.fun/badge/news-image-20261203/didinska21/world-news-3-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun reward](https://make.fun/badge/news-image-20261203/didinska21/world-news-3-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261203)

An illustrated, black-on-off-white broadsheet of Thursday 3 December 2026. It
contains six lead scenes, 43 compact briefs, a schematic world map with a
14-region key, and six editorial reading slots in a UTC strip.

Every story is date-checked against the supplied Thursday 3 December source
list. The image does not claim that a reading slot is an event timestamp.

## Regions

North America · Central America & Caribbean · South America · Western Europe ·
Eastern Europe · Middle East · North Africa · West Africa · Southern Africa ·
East Asia · Southeast Asia · South Asia · Oceania · Global

## How it runs

`main.ts` is a Node 22.18+ standard-library entrypoint. It reads the bundled
`entry.png`, validates the PNG signature, IHDR dimensions, and 1 MiB byte cap,
then writes identical bytes to `MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output/entry.png`). The image is authored by `draw_frontpage.py` with Pillow
and has no network, timestamps, random values, or PNG metadata.

## Verification

Measured values will be recorded here after the renderer and two-run checks:

- PNG: 1024 × 1024, under 1 MiB, valid PNG chunk stream.
- `entry.png` bytes / SHA-256: pending final render.
- Two Python render SHA-256 values: pending final render.
- Two `main.ts` output SHA-256 values: pending final run.
- Story count: 49. Region-key count: 14.
