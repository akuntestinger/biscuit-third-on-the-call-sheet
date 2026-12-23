#!/usr/bin/env python3
"""Biscuit, Third on the Call Sheet.

Writes a single line naming Santa's backup reindeer to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local tests).
"""

import os

LINE = "Biscuit, third on the call sheet, first to the stable when Rudolph sneezes."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must not contain a newline"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
