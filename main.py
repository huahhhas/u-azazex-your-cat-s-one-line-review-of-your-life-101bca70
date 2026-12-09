#!/usr/bin/env python3
"""Write one line, at most 199 characters, of the review a cat would write
about its human's life choices, to /output/entry.txt.

Deterministic, stdlib only, no network. The line is a two-star review in the
cat's own voice: the human works nights for money he spends on the cat's
salmon, sleeps through the cat's 3 a.m. briefings, and still believes he is
in charge.
"""

import os

LINE = (
    "Two stars. He works nights for money he spends on my salmon, sleeps "
    "through my 3 a.m. briefings, and still believes he's in charge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
