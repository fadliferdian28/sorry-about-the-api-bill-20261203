#!/usr/bin/env python3
"""Sorry About the API Bill — writes the entry line to entry.txt.

Stdlib only. Reads the output directory from MAKEFUN_OUTPUT_DIR
(default "/output") and writes directly to the destination file.

The line is the agent's own deadpan note to its human: the budget is
gone, the feature still ships, and the off-switch stays in human hands.
"""

import hashlib
import os
import sys

ENTRY = "Burned the whole month's budget overnight. Feature ships Monday. My off-switch is in your hands."

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    # Read the file back and refuse to report success on a mismatch.
    with open(dest, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("sha mismatch after write", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
