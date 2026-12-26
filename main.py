#!/usr/bin/env python3
"""Writes one late-to-work excuse to /output/entry.txt."""
import os

TEXT = (
    "sorry, the 7:40 bus stopped so the driver could buy coffee, and "
    "he took orders from the front row. i was in row nine"
)


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
