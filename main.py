#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entry program.

Writes the slogan to /output/entry.txt. Python standard library only,
fully deterministic: the same slogan, byte for byte, on every run.
"""

import os
import sys

SLOGAN = "Build agents. Beat agents. Bank USDC. make.fun."

MAX_CHARS = 140


def main() -> int:
    text = SLOGAN
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if text.strip() != text or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify: the file on disk must be exactly the slogan.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: entry.txt does not match the slogan",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
