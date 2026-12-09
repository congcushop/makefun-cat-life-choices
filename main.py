#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Cat's One-Line Review of Your Life Choices"""
import os

TEXT = "Two stars: he bought a standing desk to fix his back, then sat on the floor with me for six hours — the desk is my scratching post now, and honestly, an upgrade."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
