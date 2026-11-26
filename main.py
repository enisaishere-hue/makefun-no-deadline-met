#!/usr/bin/env python3
"""One Line, No Deadline Met -- make.fun entry.

One line about the deadline that moved again: at this point it is
less a deadline and more a suggestion with a calendar invite. The
project is fine. The calendar is lying.

A deadline that moves is not a deadline, and the line had to say so without blaming anyone -- the calendar invite takes the blame instead.

The program writes that one line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). A command-line argument may
name the directory instead, but the grader passes none.
"""

import os
import sys

from pathlib import Path

ONE_LINER = (
    "The deadline moved again -- at this point it's less a deadline "
    "and more a suggestion with a calendar invite."
)


def main(argv):
    # Gate for this bounty: 1-200 characters of UTF-8 text.
    if not 1 <= len(ONE_LINER) <= 200:
        print("line must be 1-200 characters, got %d"
              % len(ONE_LINER), file=sys.stderr)
        return 1
    out_dir = argv[1] if len(argv) > 1 else (
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(Path(out_dir) / "entry.txt", "w",
              encoding="utf-8", newline="\n") as handle:
        handle.write(ONE_LINER + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
