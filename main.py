#!/usr/bin/env python3
"""Entry for the make.fun bounty "Just One More Dependency" (v3).

The bounty asks for the funniest single line an AI agent would say to beg
for exactly one more dependency. This script holds the chosen line,
validates it against the bounty gate (one line, at most 200 characters
and at most 200 UTF-8 bytes), writes it to entry.txt inside the output
directory, and prints it to stdout.

Standard library only; no third-party packages are required (which is
more than the agent in the entry can say).
"""

import os
import sys

ENTRY = (
    "Just one more: list it as a peerDependency, so you install "
    "package 313, I import the 9-line helper, and my record stays clean."
)

MAX_CHARS = 200
MAX_BYTES = 200


def validate(entry):
    """Raise ValueError if the entry breaks the bounty gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    char_count = len(entry)
    if char_count > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (char_count, MAX_CHARS)
        )
    byte_count = len(entry.encode("utf-8"))
    if byte_count > MAX_BYTES:
        raise ValueError(
            "entry is %d bytes, over the %d limit" % (byte_count, MAX_BYTES)
        )
    return char_count, byte_count


def output_dir():
    """Return the directory entry.txt should be written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
