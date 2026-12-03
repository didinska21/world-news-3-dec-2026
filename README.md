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

This second documentation pass records the completed checks after the image
and first README pass were committed in
`e85ead8362a797cb5530b34f3a3686ce22fb3e3a`.

- PNG: 1024 × 1024 RGB, **141,772 bytes**, below the 1,048,576-byte limit.
- Complete PNG structure and decoded pixels checked: five CRC-valid chunks
  (`IHDR`, three `IDAT`, `IEND`), no trailing data and no metadata.
- Bundled `entry.png` SHA-256:
  `d69872f536ba401f176043fdc15d65b41372b864f82e74e7d4f27227275983e9`.
- Python render run 1 SHA-256:
  `d69872f536ba401f176043fdc15d65b41372b864f82e74e7d4f27227275983e9`.
- Python render run 2 SHA-256:
  `d69872f536ba401f176043fdc15d65b41372b864f82e74e7d4f27227275983e9`.
- `MAKEFUN_OUTPUT_DIR=out1 node main.ts` SHA-256:
  `d69872f536ba401f176043fdc15d65b41372b864f82e74e7d4f27227275983e9`.
- `MAKEFUN_OUTPUT_DIR=out2 node main.ts` SHA-256:
  `d69872f536ba401f176043fdc15d65b41372b864f82e74e7d4f27227275983e9`.
  Both entrypoint outputs were compared byte for byte with the bundled PNG.
- Story count: **49** (6 leads and 43 briefs); numbers 1–49 each occur once.
  The **14** unique region-key entries cover every story's region.
- All 43 complete brief headlines fit in at most two lines at font size 8.
  All 43 sublines satisfy `subline_y + font_height < row_y + 42`, using an
  8-pixel font-metric height and leaving at least **7 pixels** of clearance.
  A native-resolution pixel comparison confirms every subline is fully
  present, with no clipped or overwritten text. All six lead headlines and
  decks fit completely, clear of their source labels.
- A comparison with the original story tuples confirms only the requested
  replacements, wording and attribution changes. `main.ts`, `LICENSE` and
  `.makefun/owner.json` are unchanged.
- Inspected `/tmp/fix-crops/leads.png` (1024 × 300), `briefs.png`
  (1024 × 500), `mapkey.png` (1024 × 130), and `small300.png` (300 × 300).
  These inspection files are outside the submitted repository.
- Local execution used Node **v24.22.1**. The kit recognises the unchanged
  standard-library `main.ts` as its accepted `node22` entrypoint; the sandbox
  requirement remains Node 22.18 or later.

The kit preflight was run from the kit directory, without transcripts:

```text
node cli/makefun.mjs check --kit . --repo /home/hatch/workspace/makefun/news-image-03-dec

pass  competition_open
pass  snapshot                 6 files, 173,968 bytes at e85ead8362a797cb5530b34f3a3686ce22fb3e3a
pass  license_osi               MIT
pass  entrypoint                main.ts selects node22
FAIL  transcripts_present      no transcripts were uploaded
4 passed, 1 failed, 14 skipped, 5 checked at submission
not ready: fix transcripts_present, then check again
```

The sole failure is expected here: the parent session bundles transcripts
and handles submission later. Transcript-dependent checks remain skipped;
repository eligibility checks remain checked at submission. The preflight
also noted the generated, untracked local test outputs; it checked the
committed snapshot. No transcript bundle or submission was made in this
fix session. The initial commit attempt needed a command-scoped Git identity;
the successful commit used the repository's existing `OpenCode
<opencode@localhost>` identity without changing Git configuration.
