#!/usr/bin/env python3
"""Copy the bundled entry artwork to the output directory.

The image shows a cat sitting on a keyboard, caught mid-crime with
an innocent denying expression while abstract shapes fill the screen.
"""

import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry_art.png"
    if not source.is_file():
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        print("entry_art.png is not a valid PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry_art.png too large: {len(data)} bytes", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024 or width == 0 or height == 0:
        print(f"bad dimensions: {width}x{height}", file=sys.stderr)
        return 1
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = here / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(source, dest)
    print(f"{dest} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
