#!/usr/bin/env python3
"""One Funny Line -- make.fun entry.

Writes a single original one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure standard library, no network, no randomness,
no wall-clock reads: two runs produce byte-identical output.
"""

import os
import sys

LINE = "I bought a standing desk to stand more; now I just sit on a taller chair."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    line = LINE

    # Gate self-check: 1-200 characters, one line, not only whitespace.
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(f"line is {len(line)} chars, outside 1-200", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not line.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if line != line.strip():
        print("line must not start or end with whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"cannot create output dir {out_dir}: {exc}", file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")

    # Write the line with no trailing newline: the file is exactly the line.
    try:
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(line)
    except OSError as exc:
        print(f"cannot write {out_path}: {exc}", file=sys.stderr)
        return 1

    # Re-read and verify the bytes we wrote.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("verification failed: file does not match the line", file=sys.stderr)
        return 1

    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
