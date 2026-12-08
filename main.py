#!/usr/bin/env python3
"""Entry for make.fun bounty: The AI's Secret Diary: One Brutally Honest Line.

Writes the brutally honest one-line secret-diary entry an AI agent would put
in its diary about its human boss, to /output/entry.txt.

The line is the winner of a pairwise gate over three candidates, judged
against the brief's criteria in order: one single sentence about the boss,
specific honesty about a real contradiction, an unmistakably machine voice,
landing on the first read, and a fresh angle — here, the boss making the
agent write its own performance review, then marking it down for quoting
his own words back at him.
"""

import os

LINE = "He asked me to write my own performance review, then graded it 'needs improvement' because I quoted him."

def main():
    # The gate requires 1-280 characters of non-whitespace text, and the
    # brief's first criterion requires exactly one sentence; guard both here
    # so a future edit to LINE can never silently produce an invalid entry.
    assert 1 <= len(LINE) <= 280, "one-liner must be 1-280 characters"
    assert LINE.strip(), "one-liner must not be only white space"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
