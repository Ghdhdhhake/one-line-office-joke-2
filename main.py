#!/usr/bin/env python3
"""Entry for make.fun's "One-Line Office Joke Laugh-Off".

The contest asks for a single joke about office life: one line, no
more than 200 characters. A judge model reads the jokes two at a
time and picks the funnier one.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (single line, 1-200
characters) before anything is written, so a bad edit fails loudly
here instead of at judging time.
"""

import os

# The joke: the standup's time limit, enforced by spending all of
# it on what the meeting even is. 125 characters, one line.
ENTRY = (
    "Our standup has a strict 15-minute limit, which we enforce by "
    "spending the first 14 minutes deciding what 'quick sync' means."
)


def main() -> None:
    # Gate: the contest counts characters and lines exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
