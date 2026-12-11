#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single funny excuse -- the line that comes right after
"it works on my machine" -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output when the variable is absent).

The program is deterministic and self-contained: it reads nothing
outside this repository, touches no network, and writes exactly
one line of text -- 186 characters, inside the competition's
1-to-200-character gate.
"""

import os
import sys

EXCUSE = (
    "It works on my machine \u2014 because my machine is the only one "
    "with the env var I set at 2 a.m., a hosts file pointing prod at "
    "localhost, and a cache that hasn't expired since last Tuesday."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
