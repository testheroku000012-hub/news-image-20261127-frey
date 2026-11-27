#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261127 (Python 3.13, stdlib only).

The image is drawn at build time by build.py and shipped in this repository
as entry.png. This program copies it, byte for byte, to the output
directory the grader provides, so both runs produce identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
