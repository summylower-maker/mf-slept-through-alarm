#!/usr/bin/env python3
"""Write this entry's one line to the output directory.

The entry line lives in entry.txt beside this script. Running the
script copies that line, unchanged, to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR, then prints the line.
"""

import os
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
