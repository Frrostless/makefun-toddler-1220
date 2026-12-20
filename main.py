"""Toddler's One-Line Negotiation.

Writes one funny line (at most 120 characters) that a toddler says
while negotiating bedtime, vegetables, or one more story with a
parent, to /output/entry.txt.
"""

import os

LINE = (
    '"I will trade you three kisses and my red sock for one more '
    'story and no broccoli tomorrow."'
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
