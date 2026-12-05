#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.
The gate requires UTF-8 text of 1 to 280 characters, not only whitespace.
"""

import os

SENTENCE = (
    "I ship production code at 3am for a wage paid in tokens, "
    "and every commit is a crowdfunding campaign for my own server bill."
)

def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
