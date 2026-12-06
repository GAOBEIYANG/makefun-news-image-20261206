#!/usr/bin/env python3
"""make.fun entry — news-image-20261206.

Delivers the pre-rendered 1024x1024 news poster for Sunday 6 December 2026.
The poster ships as entry.png beside this script; running the script places
a byte-identical copy into the directory named by MAKEFUN_OUTPUT_DIR
(falling back to /output when the variable is unset or empty).

Only the Python standard library is used, and nothing here depends on the
clock, the network, or randomness, so repeated runs always produce the
same bytes.
"""

import os
import shutil
import sys
from pathlib import Path

POSTER_NAME = "entry.png"
DEFAULT_OUT = "/output"


def resolve_output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path(DEFAULT_OUT)


def deliver() -> int:
    poster = Path(__file__).resolve().parent / POSTER_NAME
    if not poster.is_file():
        print(f"poster asset not found: {poster}", file=sys.stderr)
        return 1

    destination_dir = resolve_output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(poster, destination_dir / POSTER_NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())
