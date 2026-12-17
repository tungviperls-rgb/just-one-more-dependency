#!/usr/bin/env python3
"""Write the one-line entry for the "Just One More Dependency" bounty.

The program is intentionally dependency-free: it writes a single line to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``,
then to the current directory when neither is writable/available) and also
prints the same line to stdout.

Only the Python standard library is used.
"""

import os
import stat
import sys

LINE = (
    "You said no more dependencies, so just one that removes them: "
    "it brings 214 of its own, but they're only passing through."
)


def output_dir() -> str:
    """Return the directory the entry file should be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.getcwd()


def main() -> int:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
