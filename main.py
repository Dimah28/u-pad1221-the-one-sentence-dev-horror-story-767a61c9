#!/usr/bin/env python3
"""make.fun bounty entry: The One-Sentence Dev Horror Story.

Writes exactly one sentence — a developer horror story about a database
that dies with no backup — to entry.txt in the output directory given by
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY = "The database died at 3am with no backup, and the only copy of everything was in the head of the engineer who quit yesterday."
# The sentence itself is 124 characters; the single trailing newline
# written below brings the file to 125 characters, inside the 1-200 gate.
# The scare lands at the end: the database is gone, there is no backup,
# and the only surviving copy lived in the head of someone who just left.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
