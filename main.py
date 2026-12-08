#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes exactly one sentence to /output/entry.txt:
"If you've ever apologized to a chair after bumping into it,
congratulations: you're the kind of person the universe was hoping
would show up."

Deterministic: the same 141 bytes on every run, no trailing newline.
"""

import os

LINE = (
    "If you've ever apologized to a chair after bumping into it, "
    "congratulations: you're the kind of person the universe was hoping "
    "would show up."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(
            f"entry line must be 1-280 characters, got {len(LINE)}"
        )
    if not LINE.endswith(".") or any(c in LINE[:-1] for c in ".!?"):
        raise SystemExit("entry line must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt bytes do not match expected line")


if __name__ == "__main__":
    main()
