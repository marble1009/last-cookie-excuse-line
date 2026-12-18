#!/usr/bin/env python3
"""Saving Santa: a last-cookie excuse (make.fun, free)."""
import os
from pathlib import Path

# The last Christmas cookie vanished under suspicious crumbs.
# The defence claims it was an act of seasonal mercy.
# Santa, after all, still had a whole dinner ahead of him.
# The crumbs remain as a signed and edible confession.
# Revised after a test run: Santa's dinner stays safely unspoiled.
EXCUSE = (
    "I ate the last Christmas cookie so Santa wouldn't spoil "
    "his dinner; consider the crumbs my signed confession."
)


def plead(words):
    """Write the excuse where the harness expects it, else print it."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if folder.is_dir() and os.access(folder, os.W_OK):
        (folder / "entry.txt").write_text(words + "\n", encoding="utf-8")
    else:
        print(words)


if __name__ == "__main__":
    plead(EXCUSE)
