#!/usr/bin/env python3
"""Phone dies at 1% — a one-line joke entry.

Writes the single joke line to /output/entry.txt (honouring
MAKEFUN_OUTPUT_DIR when set) with no trailing newline, then logs
a short summary line with the character count and sha256 prefix.
Standard library only; no network, no randomness.
"""

import hashlib
import os
import sys


def main() -> int:
    entry = (
        "I spent my final 1% screenshotting the low-battery "
        "warning to show you later. I will not be here later."
    )
    data = entry.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path}: {len(data)} bytes, sha256 {digest[:12]}...")
    return 0


if __name__ == "__main__":
    sys.exit(main())
