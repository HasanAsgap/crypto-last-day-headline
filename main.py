#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

Reads entry.txt next to this script, validates it against the gate
(UTF-8 text, 1-200 characters, a single line, not whitespace-only,
no control characters), then writes it byte-for-byte to the output
directory given by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")

    if not text.strip():
        print("error: entry.txt is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over the 200 limit",
              file=sys.stderr)
        return 1
    lines = text.splitlines()
    if len(lines) != 1:
        print(f"error: entry must be a single line, got {len(lines)}",
              file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in ("\t", "\n", "\r") for ch in text):
        print("error: entry contains control characters", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
