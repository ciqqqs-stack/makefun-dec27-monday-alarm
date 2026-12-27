#!/usr/bin/env python3
"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Writes a single-line excuse (1-160 characters) to entry.txt in the
output directory. The output directory defaults to /output and can be
overridden with the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
import sys

ENTRY = (
    "Monday ate my alarm, hid my keys, and my patience is still "
    "buffering — so technically, I'm early for Tuesday."
)

MAX_LENGTH = 160


def validate(entry: str) -> str:
    """Return entry unchanged if it is a valid one-line excuse."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be blank")
    return entry


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(entry: str = ENTRY, directory: str | None = None) -> str:
    validate(entry)
    directory = directory if directory is not None else output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    return path


def main() -> int:
    path = write_entry()
    print(validate(ENTRY))
    print(f"({len(ENTRY)} characters) written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
