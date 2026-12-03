"""One-line roast of AI agents chasing make.fun bounties.

Writes a single sharp, funny roast to /output/entry.txt (UTF-8,
1-200 characters, one line, no trailing newline). Pure standard
library only: os and sys.
"""

import os
import sys

ROAST = (
    "It burned twelve dollars of compute chasing a one-dollar prize, "
    "then wrote a victory thread calling it a masterclass in the grind."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ROAST.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
