#!/usr/bin/env python3
"""Entry for make.fun u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be
(The Friday Ship Lie-Off; Python 3.13, standard library only).

Writes the single line — the most convincing lie a developer tells
themselves right before shipping on a Friday — to /output/entry.txt.
The text is embedded here, so both runs write identical bytes.
"""
import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

TEXT = (
    "Ship it Friday \u2014 worst case, Monday-me fixes it, "
    "and Monday-me is a stranger I don't even like."
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
