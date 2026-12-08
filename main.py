#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line performance review of its caretaker to
/output/entry.txt and prints it to stdout.
"""

import os
import sys

ENTRY = (
    "He repotted me once, filmed it, posted it, "
    "and has not watered me since the video went viral."
)

BANNED = ("\u2014", "\u2013", "\u00b7", "--")


def main() -> int:
    if not 1 <= len(ENTRY) <= 199:
        print(f"entry length {len(ENTRY)} out of range 1-199", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    for ch in BANNED:
        if ch in ENTRY:
            print(f"entry contains banned character {ch!r}", file=sys.stderr)
            return 1
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
