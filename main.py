#!/usr/bin/env python3
"""Write the cat-on-shoes excuse for the make.fun bounty.

The entry is one funny line, under 160 characters, explaining that
the writer is late because the cat sat on both shoes and will not move.
"""

import os
import sys

# The cat has taken both warm shoes hostage, stared the owner down,
# and turned the hallway into a parole hearing with one judge.
ENTRY = (
    "Sorry I'm late — my cat claimed both warm shoes, made unblinking "
    "eye contact, and legally I live here until she grants parole."
)
MAX_CHARS = 160


def build_entry() -> str:
    """Validate the entry against the one-line character cap."""
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("the entry must be exactly one line")
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    if len(ENTRY) >= MAX_CHARS:
        raise ValueError("the entry must stay under 160 characters")
    lowered = ENTRY.lower()
    if "cat" not in lowered or "shoes" not in lowered:
        raise ValueError("the excuse must mention the cat and the shoes")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
