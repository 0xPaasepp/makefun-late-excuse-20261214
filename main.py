#!/usr/bin/env python3
"""One-line late excuse entry for make.fun: the lemonade standoff.

Writes the excuse to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to the current
working directory) and prints it to stdout. Pure standard library, no
third-party imports, deterministic output on every run.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late; a four-year-old lemonade seller held me hostage "
    "for 20 minutes because she couldn't break a twenty and wouldn't "
    "take card."
)


def validate(text):
    """Check the excuse is a single non-empty line within the length cap."""
    if not text.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if len(text) > 280:
        raise ValueError("excuse exceeds 280 characters")
    return text


def main():
    line = validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
