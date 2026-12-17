#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single excuse line to /output/entry.txt (or <dir>/entry.txt).
"""
import os
import sys

LINE = ("Sorry I'm late: my bus stopped for a duck, the duck stopped "
        "for us, and nobody wanted to be rude first.")


def resolve_path(out):
    """Return (folder, path) for a directory or a .txt file argument."""
    if not out or not out.strip():
        raise ValueError("output path must not be empty")
    if out.endswith(".txt"):
        return os.path.dirname(os.path.abspath(out)), out
    return out, os.path.join(out, "entry.txt")


def main(argv):
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-empty line")
    folder, path = resolve_path(argv[1] if len(argv) > 1 else "/output")
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
