#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one original line, in the phone's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, deterministic, no network, no input read.
"""

import os

LINE = (
    "Your therapist hears the edited version. I have your search history, "
    "your 3 a.m. typos, and 4,000 screenshots you'll never look at again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
