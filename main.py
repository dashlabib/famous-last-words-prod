#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line - the thing an AI coding agent says in the instant
before it breaks production - to /output/entry.txt (or
$OUTPUT_DIR/entry.txt). Stdlib only, deterministic, no network.
"""

import os
import sys

LINE = (
    "Deploying my refactor of the auth system now. "
    "I simplified it by removing the passwords."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
