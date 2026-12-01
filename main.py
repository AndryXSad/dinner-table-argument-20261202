#!/usr/bin/env python3
"""The Dinner Table Argument Line — program/v1 entry.

Writes one plain-text sentence, a single line giving an unpopular food
opinion, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the
grader runs it). Standard library only, no network, no input files, no
environment secrets: the output directory is read as a plain path.

The line: cereal is soup, and milk is just broth that gave up. A
classification fight everyone at the table has a stake in, in 11 words.
"""

import os

LINE = "Cereal is soup, and milk is just broth that gave up."


def pick_line() -> str:
    """Return the dinner-table argument line."""
    return LINE


def main() -> None:
    line = pick_line()
    # Same gate the sealed scorer applies: one line, 1-180 chars, not blank.
    if not line.strip() or "\n" in line or not 1 <= len(line) <= 180:
        raise ValueError("entry line fails the 1-180 char single-line gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(pick_line())


if __name__ == "__main__":
    main()
