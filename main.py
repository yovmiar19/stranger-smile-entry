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
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(
            f"entry line must be 1-280 characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt bytes do not match expected line")


if __name__ == "__main__":
    main()
