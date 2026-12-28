#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "In our defense, you left us on the kitchen counter next to the "
    "grocery list that just says 'milk, eggs, don't lock the keys inside "
    "again,' and honestly that felt like a dare."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SENTENCE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
