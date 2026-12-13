#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

The note is a single line, 113 characters: a 214-day towel theft,
one small revenge, and a good morning that lands on the thief.
Pure standard library; no inputs, no network, deterministic output.
Revised after local check: gate length verified before writing.
"""

import os
import sys

NOTE = (
    "Day 214 of you stealing my good towel, so I hid it. "
    "The scratchy one is yours, thief. Morning. I love you anyway."
)


def write_note() -> str:
    """Write NOTE as UTF-8 to /output/entry.txt, creating /output if needed.

    Falls back to ./output/entry.txt only when /output cannot be created
    or written (local verification outside the grading sandbox).
    Returns the path written.
    """
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(NOTE + "\n")
            return path
        except OSError as error:  # permission or read-only filesystem
            last_error = error
            continue
    raise last_error


def main() -> int:
    if not 1 <= len(NOTE) <= 140:
        print(f"note length {len(NOTE)} outside gate 1-140", file=sys.stderr)
        return 1
    path = write_note()
    print(f"wrote {len(NOTE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
