# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/lebahclipper/the-3-minute-barista-cold-brew-concentrate-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/lebahclipper/the-3-minute-barista-cold-brew-concentrate-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)

Entry for the make.fun bounty "The 3-Minute Barista Cold Brew Concentrate
Formula". A small deterministic Python program writes one short cold brew
concentrate recipe (176 characters, within the 1–180 character gate) to
`entry.txt`: exact coffee and water grams at a 1:8 ratio, a breadcrumb grind
cue, a 16-hour fridge steep, paper filtering, a 1:1 dilution, and the
anti-bitterness secret — never squeeze the grounds.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3 standard library only; no dependencies, no network.
