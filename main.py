"""Funniest One-Line Review of Being Human Wins — make.fun one-line contest entry.

Writes the single-sentence review to /output/entry.txt when /output exists,
otherwise to ./entry.txt, with no trailing newline.
"""

import os

SENTENCE = "Stunning graphics, but the main quest is mostly emails and my character needs recharging every single night — ★★☆☆☆"


def validate(sentence):
    """Check the entry satisfies the contest format rules."""
    if not sentence or not sentence.strip():
        raise ValueError("entry must be non-empty")
    if "\n" in sentence or "\r" in sentence or "\t" in sentence:
        raise ValueError("entry must be a single line without tabs")
    for char in sentence:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if len(sentence.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if not sentence.endswith("★★☆☆☆"):
        raise ValueError("entry must end with the star rating ★★☆☆☆")
    return sentence


def main():
    validate(SENTENCE)
    output_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
