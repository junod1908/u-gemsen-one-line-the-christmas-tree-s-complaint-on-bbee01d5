"""One tired tree, one sentence, Christmas morning.

Running this file writes the entry line to /output/entry.txt,
the place the grader looks, and echoes it with its length so a
local run shows exactly what was submitted. The line is checked
to be a single line within the 200-character limit first.
"""

import os

# The complaint itself: a crooked star held since December 1,
# hot lights blinked through all night, a cat survived, and a
# closing threat that lands only if the water bowl stays empty.
LINE = (
    "I've held the crooked star since December 1, blinked through "
    "hot lights all night, and survived the cat; this Christmas "
    "morning, refill my bowl before I drop needles on purpose."
)

LIMIT = 200


def main() -> None:
    count = len(LINE)
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= count <= LIMIT:
        raise ValueError(f"line is {count} characters, limit is {LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE + "\n")
    print(LINE)
    print(f"{count}/{LIMIT} characters")


if __name__ == "__main__":
    main()
