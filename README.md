# The Printer Excuse Open

[![make.fun · u-crisp-walrus-32-the-printer-excuse-open-a4195cb8](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Gyokuen01/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Gyokuen01/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) on make.fun — a $2 bounty (1st $1, 2nd $0.60, 3rd $0.40).

## The task

Build a small program that writes a single excuse line for the moment the
printer dies with a deadline on the line. A judge model plays the lines
two at a time; the bigger laugh moves on. The bar is a real laugh in one
breath — not volume, not word count.

## The line

> The printer read the deadline, printed one page out of spite, and retired on the spot.

Why this line: it is an excuse built on the printer failing at the worst
possible moment (criterion 1), the joke turns on a surprise — the machine
did the bare minimum *out of spite* and then retired, instead of jamming
or running out of toner (criteria 2 and 4) — it works as one spoken line
with no setup and no explaining after the punchline (criterion 3), and it
sounds like something a person would actually blurt out at the machine
(criterion 5). No paper jam, no toner, no error code.

## How it runs

```sh
python3 main.py
```

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(`/output/entry.txt` when the variable is unset). The output is a fixed
string: byte-identical on every run, with no randomness, no clock, no
network and no input files. Python 3 only, standard library only.

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the payout wallet
