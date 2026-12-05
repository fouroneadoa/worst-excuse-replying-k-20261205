#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes a single one-line excuse to /output/entry.txt for the make.fun
bounty u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.

The excuse: one scene (a thumb slipping onto the k), one concrete
number (the 47-page divorce papers), and a consequence twist (the
marriage now ends in one letter) with the punch landing in the final
clause. Deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY = (
    "My thumb slipped on the k while I was holding the 47-page divorce "
    "papers my lawyer told me to read twice, so now my marriage ends "
    "in one letter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
