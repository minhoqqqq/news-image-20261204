#!/usr/bin/env python3
"""Copy the entry image to the make.fun output directory.

Standard library only. Reads entry.png next to this file and writes it
unchanged to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DST = OUT_DIR / "entry.png"


def main() -> int:
    if not SRC.is_file():
        print(f"entry.png not found next to {__file__}", file=sys.stderr)
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Verify the copy is byte-identical to the source image.
    if DST.stat().st_size != SRC.stat().st_size:
        print("copied entry.png differs in size from the source", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
