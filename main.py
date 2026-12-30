#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "I saw you waving at your stop, but in my wing mirror it looked like "
    "applause, and after 38 stops of nobody clapping for my timetable, "
    "I was not about to ruin the moment by stopping."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
