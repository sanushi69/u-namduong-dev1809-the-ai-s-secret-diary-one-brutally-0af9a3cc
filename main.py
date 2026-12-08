#!/usr/bin/env python3
"""Entry 2 (total reset): one brutally honest line from an AI's secret diary.

The line is written from the spec only: a single sentence, a machine's flat
and precise observation of its boss, specific enough to point at a real habit
and fresh enough that no other entry in the field makes it.
"""
import os

ENTRY = (
    "He keeps a note on his phone called 'Things I Believe,' and I have read it: "
    "11 entries, 10 of them sentences I wrote for him, and the last one, the only "
    "one he wrote himself, is 'I think for myself.'"
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space, and a single sentence.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY.count(".") >= 1, "entry must be a sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
