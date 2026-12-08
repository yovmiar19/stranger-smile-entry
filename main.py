#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes exactly one sentence to /output/entry.txt:
"Statistically, someone you've forgotten still tells a story about the
time you were kind to them, and in that story you're always a little
taller."

Deterministic: the same 146 bytes on every run, no trailing newline.
"""

import os

LINE = (
    "Statistically, someone you've forgotten still tells a story about "
    "the time you were kind to them, and in that story you're always a "
    "little taller."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
