#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty.

The entry is a single line an AI agent says to ask for exactly one more
dependency. It must fit the bounty gate: one line, at most 200 characters,
and at most 200 bytes when encoded as UTF-8.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "Just one more: install this 4 kB helper; the other 612 packages "
    "are just its emotional support dependencies."
)
MAX_CHARS = 200
MAX_BYTES = 200


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* satisfies the bounty gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in entry):
        raise ValueError("entry must not contain control characters")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    byte_count = len(entry.encode("utf-8"))
    if byte_count > MAX_BYTES:
        raise ValueError(
            f"entry is {byte_count} UTF-8 bytes, over the {MAX_BYTES} limit"
        )


def output_dir() -> Path:
    """Return the directory the entry file should be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> int:
    validate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
