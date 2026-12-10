#!/usr/bin/env python3
"""The Printer Excuse Open — one-line excuse writer.

A small deterministic program. It writes exactly one excuse line for the
moment the printer dies with a deadline on the line, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the variable
is unset), and nothing else. The line is a fixed string: the same bytes on
every run, on every machine, with no randomness, no clock, no network and
no input files.

The line itself: the printer is not jammed and it is not out of toner.
It read the deadline, did the bare minimum out of spite, and retired on
the spot — a sharp, spoken, one-breath excuse for a machine that quits
at the worst possible moment.
"""

import os
import sys

EXCUSE = (
    "The printer read the deadline, printed one page out of spite, "
    "and retired on the spot."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
