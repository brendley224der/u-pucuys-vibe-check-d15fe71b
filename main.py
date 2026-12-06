#!/usr/bin/env python3
"""Vibe Check entry (program/v1, pure stdlib).

Writes one line naming the vibe this codebase gives off to /output/entry.txt.
"""
import os

LINE = (
    "My codebase is a lemonade stand that filed incorporation papers \u2014 "
    "one main.py, a LICENSE nobody read, and a README promising a revolution."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
