#!/usr/bin/env python3
"""Entry for the make.fun bounty "The GPS Has No Idea Where You Are".

Writes one funny line, spoken in the voice of a GPS unit to a driver who
is completely lost, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python standard library only; no network access.
"""

import os
import sys

ENTRY = (
    "You have arrived at your destination. "
    "I have no idea where that is either, "
    "but we got here together, and honestly, that's what matters."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate_check(text: str) -> None:
    """Built-in gate check: 1-200 characters, non-blank, single line."""
    if not text or text.strip() == "":
        raise ValueError("entry is blank")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )


def main() -> int:
    gate_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
