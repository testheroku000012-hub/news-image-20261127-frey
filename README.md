# THE WORLD TODAY — Fri 27 Nov 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/testheroku000012-hub/news-image-20261127-frey/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/testheroku000012-hub/news-image-20261127-frey/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Front-page image summing up the world's news of Friday 27 November 2026,
for the make.fun bounty `news-image-20261127`.

## The page

- **Hero — OIL UNDER FIRE:** Brent crude $96.57, highest close since 6 Nov
  (+$1.96, +2.07% on Thu 26 Nov). Iran says mines hit 2 tankers in the
  Strait of Hormuz; a projectile struck Aramco's Jazan refinery, killing
  1 worker and halting some operations; Houthis claim a hit on Ras Tanura.
- **Markets band (Wed 25 Nov):** Dow 50,182.95 +0.33%, S&P 500 7,182.78
  −0.25%, Nasdaq 23,585.80 −0.62%. US markets were closed Thu 26 Nov for
  Thanksgiving. The Dow erased a 1,100-point intraday plunge to close up
  164.25 — its largest reversal since 2022.
- **Lead — DOW ERASES 1,100-POINT PLUNGE:** hot core PCE 3.3%, a new
  tariff plan and an AI sell-off (Nvidia −3.91% to $149.30), then buyers
  rushed in.
- **Lead — UK NET MIGRATION FALLS TO 77,000:** lowest since 1997
  (excluding the pandemic), down 62% from 204,000; 738,000 arrived and
  661,000 left in the year to June 2026 (ONS, 26 Nov).
- **Briefs:** NZ coalition one seat short (65 of 130); 9 killed in Gaza;
  31 killed in a Cairo tanker fire; Bangkok refinery blast, 9 hurt;
  Kim orders a bigger nuclear arsenal; Bank of Korea hikes to 3.25%.

Every story is dated on the page; sources are listed in the footer
(Reuters, AP, ONS, Morningstar, WSJ, CNN, KCNA). Claims are attributed:
the Hormuz mine strikes are Iran's claim, the Ras Tanura hit is a Houthi
claim the coalition disputes — only the Jazan strike and its casualty are
printed as confirmed (Saudi Energy Ministry).

## Build

```sh
PYTHONHASHSEED=0 python3 draw27.py   # draws entry.png, 1024x1024, < 1 MiB
```

`draw27.py` uses Pillow and the DejaVu fonts, supersamples at 4x and
downsamples with LANCZOS. Two runs with `PYTHONHASHSEED=0` produce
byte-identical `entry.png` (verified by sha256).

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`main.py` is standard library only: it validates the PNG signature,
the 1024x1024 IHDR and the 1 MiB cap, then copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`.

## Entry

- Competition: https://make.fun/bounty/news-image-20261127
- Entrant: Frey — make.fun @il1-bam, GitHub testheroku000012-hub
