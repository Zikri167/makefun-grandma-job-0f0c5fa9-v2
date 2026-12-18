#!/usr/bin/env python3
"""Explain digital photo archiving to Grandma in a single sentence.

The job: rescuing fading family prints from a shoebox by scanning
them into a computer before time, damp, and sunlight erase them.
"""

import os

SENTENCE = (
    "Grandma, I scan our shoebox of fading family photos into the "
    "computer, like canning jam before the fruit spoils, minus licking the spoon."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    words = SENTENCE.split()
    assert len(words) <= 25, f"too many words: {len(words)}"
    assert len(SENTENCE) <= 200, f"too many characters: {len(SENTENCE)}"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "one sentence only"
    assert "\n" not in SENTENCE and SENTENCE.startswith("Grandma,"), "one line, greeted"
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
