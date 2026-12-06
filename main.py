#!/usr/bin/env python3
"""The Friday Ship Lie-Off — one line, 140 characters or fewer.

The most convincing lie a developer tells themselves right before
shipping on a Friday: the pager is silenced, and so is the shipper.
"""

import os

LINE = "It's fine \u2014 the on-call phone is on silent, and so am I."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
