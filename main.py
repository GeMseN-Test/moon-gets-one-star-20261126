#!/usr/bin/env python3
"""The Moon Gets One Star — writes the one-star review to /output/entry.txt.

One line, 85 characters: a first-person review, one concrete Moon-only
grievance (tides twice a day + never stays full), judgement at the end.
"""

import os

LINE = "One star. Bills me in tides twice a day, can't stay full a week. Worst landlord ever."


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must fit the 120-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
