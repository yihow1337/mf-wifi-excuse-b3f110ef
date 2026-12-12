#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Wi-Fi router's one-line excuse for dropping the connection.

The line lives in entry.txt beside this file; main() copies it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with no trailing
newline so the artifact is exactly the quotable line and nothing more.

Deterministic by construction: no randomness, no clock, no network, no
environment-dependent text, so every run writes identical bytes.
"""

import os
import sys

MAX_CHARS = 200
HERE = os.path.dirname(os.path.abspath(__file__))


def excuse() -> str:
    """Return the excuse line from entry.txt, stripped of edge whitespace."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as handle:
        return handle.read().strip()


def main() -> int:
    line = excuse()

    # Same shape the sealed scorer checks: UTF-8, 1..200 chars, not blank,
    # and -- for this bounty -- one line, no paragraphs or lists.
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        print(f"entry.txt must hold one non-blank line of <= {MAX_CHARS} characters")
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
