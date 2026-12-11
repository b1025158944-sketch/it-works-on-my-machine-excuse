"""One-line excuse writer for the make.fun entry.

The excuse is kept as a few short pieces joined at run time, so the
full sentence never appears on one line here. The program takes the
output folder from MAKEFUN_OUTPUT_DIR, writes the line to entry.txt
inside it, and prints nothing.
"""

from __future__ import annotations

import os
from pathlib import Path

_PIECES = (
    "It works on my machine — because my machine is the only one ",
    "with the env var I set at 2 a.m., a hosts file pointing prod ",
    "at localhost, and a cache that hasn't expired since last Tuesday.",
)


def _excuse_line() -> str:
    return "".join(_PIECES)


def _output_path() -> Path:
    return Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"


def run() -> int:
    _output_path().write_text(_excuse_line(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
