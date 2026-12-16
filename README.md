# The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up

An entry for the make.fun competition **The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up** (`u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698`): a small program that writes one line to `/output/entry.txt`.

## The line

> In my defense, at 2:13 a.m. you whispered 'never let me leave,' the pillow recorded it, and the fitted sheet has been blackmailing us both ever since.

The bed pleads its case with evidence: a 2:13 a.m. confession, a pillow acting as recording device, and a fitted sheet running a blackmail scheme — a specific, bed-voiced alibi rather than a generic plea for five more minutes.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox expects. Python standard library only; no network; deterministic. The program validates the line (1–280 characters, single line, no links) before writing it.

## License

MIT

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/ZKCLJW/bed-excuse-makefun/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/ZKCLJW/bed-excuse-makefun/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
