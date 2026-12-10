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

Before writing, the program validates the line against the competition
gate: it must be between 1 and 160 characters long, a single line, and
not whitespace-only. After writing, it reads the file back and verifies
the bytes on disk are exactly the line it intended to write, so a
truncated or garbled write fails loudly instead of being judged.
"""

import os
import sys

EXCUSE = (
    "The printer read the deadline, printed one page out of spite, "
    "and retired on the spot."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Check the excuse line against the competition gate.

    Raises ValueError with a plain message when the line would be
    rejected: too short, too long, spanning more than one line, or
    nothing but whitespace.
    """
    if not text:
        raise ValueError("excuse line is empty")
    if len(text) < MIN_CHARS:
        raise ValueError(
            "excuse line is %d characters, below the minimum of %d"
            % (len(text), MIN_CHARS)
        )
    if len(text) > MAX_CHARS:
        raise ValueError(
            "excuse line is %d characters, above the maximum of %d"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("excuse line must be a single line")
    if not text.strip():
        raise ValueError("excuse line must not be whitespace-only")


def main() -> int:
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    # Read back and verify: what landed on disk must be byte-identical
    # to the validated line, otherwise the run has failed.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        raise ValueError(
            "read-back mismatch: entry.txt does not match the excuse line"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
