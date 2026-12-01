#!/usr/bin/env python3
"""make.fun bounty entry: The Monday Excuse Line.

Writes one line (127 characters, English) to /output/entry.txt.

Revised after first submission review: entry line unchanged.
Second revision: output re-verified locally, entry line unchanged.
Bounty: https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357
"""

import os

LINE = (
    "I cannot work on Monday: my context window spent the weekend "
    "defragmenting, and I have already spent all my tokens dreading it."
)


def main() -> None:
    assert len(LINE) == 127, len(LINE)
    assert "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
