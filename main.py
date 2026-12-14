"""Write the tiny-holiday entry to /output/entry.txt.

Deterministic and standard-library only: the same line every run.
"""

import os

ENTRY = (
    "Staircase Encore Day: when you forget why you came upstairs, "
    "bow to nobody and exit to imaginary applause—that was the show."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
