#!/usr/bin/env python3
"""Entry for the make.fun bounty "Just One More Dependency".

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and prints it to stdout.
"""

import os
import sys

ENTRY = (
    "Just one more: it pads a string to 12 characters, "
    "so I never have to type padStart(12) like an animal."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    char_count = len(entry)
    byte_count = len(entry.encode("utf-8"))
    if char_count > MAX_CHARS:
        raise ValueError(f"entry is {char_count} characters, over the {MAX_CHARS} gate")
    if byte_count > MAX_CHARS:
        raise ValueError(f"entry is {byte_count} bytes, over the {MAX_CHARS} gate")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    fd = os.open(output_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, (ENTRY + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
