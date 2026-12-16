#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.

program/v1 gate: UTF-8 text of 1 to 120 characters, one line.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = "wake up. my bowl is 40% empty, which legally counts as empty. bring the good treats, not the apology ones."

assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
