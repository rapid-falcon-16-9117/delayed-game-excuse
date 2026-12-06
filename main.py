#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence giving an excuse for a game studio that
delayed its biggest game again, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only.
"""

import os

LINE = (
    "Our biggest game is delayed again: its 214 NPCs unionized over "
    "unpaid overtime, and their first demand \u2014 their only demand "
    "\u2014 is that we finish the game."
)


def main() -> None:
    # Self-check: the gate requires 1-200 characters; target band is 90-160.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, outside 1-200"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
