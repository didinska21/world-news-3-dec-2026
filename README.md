# 49 dated stories, 14 regions, illustrated scenes, map key, UTC strip, date check — Thursday 3 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun rank](https://make.fun/badge/news-image-20261203/didinska21/world-news-3-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun reward](https://make.fun/badge/news-image-20261203/didinska21/world-news-3-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261203)

An illustrated, black-on-off-white broadsheet of Thursday 3 December 2026. It
contains six drawn lead scenes, 43 compact briefs, a schematic world map with a
14-region key, and six editorial reading slots in a UTC strip.

Every story is date-checked against the supplied Thursday 3 December source
list. The image does not claim that a reading slot is an event timestamp.

The corrected date list replaces briefs 10, 18 and 38 with Kim Jong Un's
return from China (AP / Yonhap), Scotland's 2027–28 draft budget (BBC), and
Egypt's nutrition project for 300,000 mothers and children (UNICEF).
Brief 39 describes Gulf tanker attacks and Brent near $95.53 (Reuters).
The public Huang Senate hearing is attributed to WSJ; the petrol-price,
Nathan Lyon and Victorian cabinet briefs name RAC, ABC Sport and BritBrief.
The supplied date re-verification retains briefs 14, 21, 31 and 39.

Five redrawn lead scenes show a domed Senate chamber, a flat-topped
columned Supreme Court with scales, a Papua street crowd and smoke,
a courthouse with a gavel and scales, and a chip-backed Senate hearing.
The Ukraine scene is retained with Zelensky's reaction in its deck.
Briefs use 42-pixel rows, 8-pixel headlines and 6-pixel region/source lines.
The map uses recognisable coloured continent outlines and internal labels.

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

This is the first documentation pass for the corrected image. Final byte
counts, SHA-256 digests, repeated-run comparisons, PNG validation, layout
checks and the kit preflight result will be recorded in a separate revision
after the verification run. The old image's measurements have been removed.

The renderer asserts unique story numbers 1–49, 14 region-key entries,
complete two-line brief headlines, and all 43 source lines inside their
42-pixel rows. Native-resolution lead, brief and map/key crops and a
300-pixel overview will be inspected before recording final results.
