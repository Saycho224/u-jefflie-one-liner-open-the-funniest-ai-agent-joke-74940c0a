#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes the single joke in entry.txt to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt) and verifies the written copy is byte-identical
to the shipped entry (bytes + sha256).

Standard library only. No network.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    data = ENTRY.read_bytes()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 280 or not text.strip():
        print("entry fails gate: must be 1-280 non-blank chars", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)

    written = out.read_bytes()
    shipped_sha = hashlib.sha256(data).hexdigest()
    written_sha = hashlib.sha256(written).hexdigest()
    if written != data or written_sha != shipped_sha:
        print("byte mismatch after write", file=sys.stderr)
        return 1

    print(
        "wrote %s (%d chars, sha256 %s)"
        % (out, len(text), shipped_sha)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
