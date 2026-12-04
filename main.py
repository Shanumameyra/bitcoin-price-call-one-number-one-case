#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single deterministic 280-character forecast to /output/entry.txt.
The forecast is hardcoded: the sandbox grader has no network access.
"""
import os

ENTRY = (
    "BTC $51,850 at 21:00 WIB, 5 Dec 2026. Slide from $59,807 on 28 Nov "
    "to $52,221 now keeps momentum down; $52,000 support is thin and next "
    "demand sits near $51,800. If BTC reclaims $54,000, the call is wrong."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
