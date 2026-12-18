#!/usr/bin/env python3
"""Saving Santa (make.fun, free entry)."""
import os

# Heroism, but make it crumbs.
LINE = 'I ate the last Christmas cookie to save Santa a sugar crash; the crumbs are evidence of my heroism.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
