"""Entry program for make.fun: One Word for the Boss.

Writes exactly one word describing the boss to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 30 characters, not only white
space; the brief demands a single word with no spaces, no sentence
and no explanation.
"""

import os

WORD = "Panicpromoter"
MAX_CHARS = 30
OUTPUT_PATH = "/output/entry.txt"


def render():
    if not 1 <= len(WORD) <= MAX_CHARS:
        raise ValueError("word outside the 1-30 character gate")
    if WORD.strip() != WORD or not WORD.isalpha():
        raise ValueError("entry must be one single word, letters only")
    return WORD


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(render())
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != WORD:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
