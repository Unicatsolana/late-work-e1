#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single excuse line to /output/entry.txt (or <dir>/entry.txt).
"""
import os
import sys

LINE = ("Sorry I'm late: my bus stopped for a duck, the duck stopped "
        "for us, and nobody wanted to be rude first.")


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output"
    if out.endswith(".txt"):
        path = out
        folder = os.path.dirname(os.path.abspath(path))
    else:
        folder = out
        path = os.path.join(out, "entry.txt")
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
