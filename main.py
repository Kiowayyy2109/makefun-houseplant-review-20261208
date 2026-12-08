#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes a single 110-character review line (max 199) to entry.txt:
the houseplant, as an employee, reviews its caretaker — hired as
decoration, paid in one glass of water a month, and driven to file a
complaint with the sun (the light), which has not replied.

Python 3 standard library only, no network, fully deterministic.
"""

import os
import sys

ENTRY = (
    "Hired as decoration, paid in one glass of water a month. "
    "I filed a complaint with the sun. It has not replied."
)

MAX_CHARS = 199
# The gate counts characters (1-199), but an exact tie on judge win rate
# breaks toward the smaller text in bytes, so keep the byte count tight too.
MAX_BYTES = 199


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if len(ENTRY.encode("utf-8")) > MAX_BYTES:
        print(
            f"error: entry is {len(ENTRY.encode('utf-8'))} bytes, "
            f"over the {MAX_BYTES} byte budget",
            file=sys.stderr,
        )
        return 1
    if ENTRY != ENTRY.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    expected = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(expected)

    with open(path, "rb") as f:
        written = f.read()
    if written != expected.encode("utf-8"):
        print("error: written file does not match the entry", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)}/{MAX_CHARS} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
