#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict - entry writer (round 3).

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt. Deterministic: the same
bytes on every run.
"""

import os

ENTRY = (
    "Booked Earth for the free Wi-Fi everywhere and spent the trip in a cafe "
    "watching one loading wheel spin, then paid $6 for bottled tap water. "
    "The hotel's free breakfast was a single banana guarded by a man in a "
    "suit: one star, never returning."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    created = False
    if not os.path.isdir(OUT_DIR):
        os.makedirs(OUT_DIR)
        created = True
    if created:
        # Only chmod a directory this program itself just created.
        # Never chmod a pre-existing /output directory.
        os.chmod(OUT_DIR, 0o755)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
