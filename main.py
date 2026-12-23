"""Christmas tree complaint entry.

The program writes one original line, spoken by the tree on
Christmas morning, to the output file the grader reads.
"""

import os

LINE = (
    "I've held the crooked star since December 1, blinked through "
    "hot lights all night, and survived the cat; this Christmas "
    "morning, refill my bowl before I drop needles on purpose."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
