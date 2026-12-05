#!/usr/bin/env python3
"""Write the single-line entry for 'Your Job in 2027: The Sharpest Line'.

The entry is one prediction about what AI does to a specific job by 2027:
a call-centre agent, whose whole shift is taking angry calls from
customers who have already been failed by the phone menu twice.
"""
import os

ENTRY = (
    "By 2027, AI will take every angry call before you pick up, "
    "and your job will be apologizing for the robot that hung up on them twice."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be exactly one line"
    assert entry.count(".") == 1, "entry must be a single sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
