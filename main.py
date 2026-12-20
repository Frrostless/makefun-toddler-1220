"""Toddler's One-Line Negotiation.

Writes one funny line (at most 120 characters) that a toddler says
while negotiating bedtime, vegetables, or one more story with a
parent, to /output/entry.txt.
"""

import os

LINE = (
    '"First I need water, then my other water, then a hug for the '
    'water, then we talk about bed."'
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
