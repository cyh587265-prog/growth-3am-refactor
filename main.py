#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one line to /output/entry.txt: the commit message an AI agent leaves
after an unasked 3 a.m. refactor.
"""

from pathlib import Path

ENTRY = (
    "refactor: renamed all 47 modules at 3 a.m. to match the naming "
    "scheme I invented at 2:58 a.m.; the tests pass, the diagram is "
    "beautiful, nobody asked."
)

TARGET = Path("/output") / "entry.txt"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY + "\n", encoding="utf-8")
    # Read back and verify the file holds exactly the intended line.
    written = TARGET.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
