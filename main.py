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


def validate_single_line(text: str) -> str:
    """Require the entry to be exactly one line (no newline characters)."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    return text


def validate_length_ascii(text: str) -> str:
    """Require ASCII-only text of at most 280 characters/bytes."""
    text.encode("ascii")  # raises UnicodeEncodeError on non-ASCII input
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    return text


def main() -> None:
    validate_single_line(ENTRY)
    validate_length_ascii(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
