#!/usr/bin/env python3
"""Writes the excuse entry to /output/entry.txt.

Single line, 19 words, 81 characters, within the 20-word gate
and the 1-140 character gate.
"""

import os

ENTRY = "Boss, the office VPN is down and IT says only I can fix it \u2014 from home, all week."


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert len(ENTRY.split()) <= 20, "entry must be at most 20 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
