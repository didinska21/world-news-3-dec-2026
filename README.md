# 49 dated stories, 14 regions, illustrated scenes, map key, UTC strip, date check — Thursday 3 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun rank](https://make.fun/badge/news-image-20261203/didinska21/world-news-3-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun reward](https://make.fun/badge/news-image-20261203/didinska21/world-news-3-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261203)

An illustrated, black-on-off-white broadsheet of Thursday 3 December 2026. It
contains six drawn lead scenes, 43 compact briefs, a schematic world map with a
14-region key, and six editorial reading slots in a UTC strip.

Every story is date-checked against the supplied Thursday 3 December source
list. The image does not claim that a reading slot is an event timestamp.

## Regions

North America · Central America & Caribbean · South America · Western Europe ·
Eastern Europe · Middle East · North Africa · West Africa · Southern Africa ·
East Asia · Southeast Asia · South Asia · Oceania · Global

## How it runs

`main.ts` is a Node 22.18+ standard-library entrypoint. It reads the bundled
`entry.png`, checks the PNG signature and IHDR, requires dimensions of exactly
1024 × 1024, and enforces the 1 MiB byte cap. It writes identical bytes to
`MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). The image is
authored by `draw_frontpage.py` with Pillow and uses no network, timestamps,
random values, or PNG metadata.

## Verification

- PNG: 1024 × 1024, 136,534 bytes, 5 CRC-valid chunks, no metadata.
- `entry.png` SHA-256: `3fce22809503c0bc7ffdf70d8c8e6e91a3786cee292363390b5bc3050889034e`.
- Python render runs 1 and 2: both
  `3fce22809503c0bc7ffdf70d8c8e6e91a3786cee292363390b5bc3050889034e`.
- `main.ts` output runs 1 and 2: both
  `3fce22809503c0bc7ffdf70d8c8e6e91a3786cee292363390b5bc3050889034e`, byte-
  identical to the bundled image.
- Story count: 49 (6 leads and 43 briefs). Region-key count: 14.
- Text-width audit: lead headlines and summaries and all brief headlines fit
  their assigned boxes; every story number from 1 through 49 appears once.
