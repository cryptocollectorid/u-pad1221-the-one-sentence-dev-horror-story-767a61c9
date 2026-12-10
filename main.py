#!/usr/bin/env python3
"""Write one one-sentence developer horror story to /output/entry.txt."""

import os

STORY = (
    "I ran rm -rf in the wrong folder, and the backup that was supposed "
    "to save us had been failing silently for a year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
