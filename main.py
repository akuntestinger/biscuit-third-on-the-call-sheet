#!/usr/bin/env python3
"""Deliver one line: the name of Santa's backup reindeer.

Running this script produces ``entry.txt`` holding a single line.
By default the file lands in ``/output``; setting the environment
variable ``MAKEFUN_OUTPUT_DIR`` redirects it somewhere else, which
is handy for local test runs.
"""

import os
import sys
from pathlib import Path

# The whole entry. Nothing else is submitted, so this string is
# the joke, the name, and the pitch all at once.
ENTRY = (
    "Biscuit, third on the call sheet, "
    "first to the stable when Rudolph sneezes."
)

MAX_LENGTH = 160
DEFAULT_DIR = "/output"
FILENAME = "entry.txt"


def check(line):
    """Reject anything that is not exactly one short line."""
    if not line:
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; limit is %d" % (len(line), MAX_LENGTH)
        )
    return line


def destination():
    """Work out where entry.txt should go."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(override) if override else Path(DEFAULT_DIR)
    return folder / FILENAME


def main():
    line = check(ENTRY)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print("Wrote %s (%d characters)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
