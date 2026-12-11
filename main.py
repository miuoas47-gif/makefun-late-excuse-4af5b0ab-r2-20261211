#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to entry.txt.

The excuse is a single line, written to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Fully deterministic: no clock, no randomness,
no network, no arguments.
"""

import os

EXCUSE = (
    "A goose stole my car keys at 7 a.m. and held them hostage for "
    "breadcrumbs; the ransom talks ran long, and honestly, the goose "
    "drives a hard bargain."
)


def main():
    # The excuse must stay exactly one line: guard against any
    # accidental newline sneaking into the text.
    assert "\n" not in EXCUSE and "\r" not in EXCUSE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
