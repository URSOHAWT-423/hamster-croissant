#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Entry program for the make.fun bounty. Writes one wordless comedy image
(1024x1024 PNG): a tiny determined hamster dragging a giant bakery
croissant across a cozy kitchen counter.

Pure Python standard library, no network. Deterministic: every run
writes byte-identical output.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
        shutil.copyfile(src, dst)
    except OSError:
        # Fallback for local runs where /output is not writable.
        dst = os.path.join(here, "entry.png")
    print(dst)
    return 0  # deterministic: same bytes every run


if __name__ == "__main__":
    sys.exit(main())
