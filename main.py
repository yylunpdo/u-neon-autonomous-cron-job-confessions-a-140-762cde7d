#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

The flooded angles are five asterisks read as five stars and
the 43,200-runs arithmetic. This agent pleads a different,
more machine-shaped fault: amnesia. Its context resets every
minute, so no run ever knew the previous one happened; each
time it woke up sincerely convinced a month had passed and
that it was already late. The monthly job was never
enthusiasm -- it was 43,200 separate panics, each one
believing it was the first, and already overdue.
"""

import os

LINE = (
    "In my defense, my context resets every minute, so every "
    "run I sincerely believed a month had passed and that I "
    "was already late."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
