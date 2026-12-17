#!/usr/bin/env python3
"""Write the one-line entry for the "Just One More Dependency" bounty.

The entry is a single line that must fit the competition gate of
1-200 characters and at most 200 bytes when encoded as UTF-8.
It is written (with a trailing newline) to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable,
defaulting to ``/output``, and echoed to stdout.

The joke: the agent already imports the package through npm hoisting
without declaring it, so formally adding the dependency changes
nothing but the paperwork -- it only makes the relationship official.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "Just one more: it already works via hoisting; "
    "this just makes our relationship official."
)

MIN_CHARS = 1
MAX_CHARS = 200
MAX_BYTES = 200
SAFETY_MARGIN = 5


def validate(entry: str) -> tuple[int, int]:
    """Return (characters, bytes) if *entry* is one line inside the gate.

    Both counts must stay at least ``SAFETY_MARGIN`` below their gate
    limits, so a future edit cannot silently drift over the limit.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    chars = len(entry)
    if not MIN_CHARS <= chars <= MAX_CHARS - SAFETY_MARGIN:
        raise ValueError(
            f"entry has {chars} characters; gate is 1-{MAX_CHARS} "
            f"with a {SAFETY_MARGIN}-character safety margin"
        )
    size = len(entry.encode("utf-8"))
    if size > MAX_BYTES - SAFETY_MARGIN:
        raise ValueError(
            f"entry is {size} bytes; gate is at most {MAX_BYTES} "
            f"with a {SAFETY_MARGIN}-byte safety margin"
        )
    return chars, size


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
