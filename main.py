"""Write the 5 December 2026 world-news image to the output directory.

The finished image sits beside this file as entry.png. This program
reads only that file, performs no network access, and writes the
identical bytes on every run to the grader's output directory.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_image(data):
    """Refuse anything that is not a whole PNG inside the gate limits."""
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the {MAX_BYTES} limit", file=sys.stderr)
        raise SystemExit(1)
    if data[:8] != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        raise SystemExit(1)
    width, height = struct.unpack(">II", data[16:24])
    if not 1 <= width <= MAX_SIDE or not 1 <= height <= MAX_SIDE:
        print(f"entry.png is {width}x{height}, outside the 1..{MAX_SIDE} range", file=sys.stderr)
        raise SystemExit(1)


def main():
    source = HERE / "entry.png"
    data = source.read_bytes()
    check_image(data)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, OUT_DIR / "entry.png")


if __name__ == "__main__":
    main()
