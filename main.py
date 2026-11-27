#!/usr/bin/env python3
"""make.fun entrypoint for news-image-20261127.

Copies this repo's entry.png into the output directory named by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output, then
./output). Runs fully offline and always produces byte-identical output
because it copies the committed entry.png verbatim.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def pick_output_dir():
    candidates = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        candidates.append(env)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    for cand in candidates:
        try:
            os.makedirs(cand, exist_ok=True)
            if os.path.isdir(cand) and os.access(cand, os.W_OK):
                return cand
        except OSError:
            continue
    return None


def main():
    if not os.path.isfile(SRC):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    if out_dir is None:
        print("no writable output directory found", file=sys.stderr)
        return 1
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("copied entry.png ->", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
