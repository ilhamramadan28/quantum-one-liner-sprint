#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
The line must be 1-280 UTF-8 characters, one line, no explanation of the
physics: the joke is the turn of wit itself.
"""

import os


LINE = (
    "I keep my secrets in superposition: I both told you and didn't, "
    "and the moment you ask, I collapse into 'I never said that.'"
)


def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, "line outside the 1-280 character gate"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
