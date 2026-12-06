#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

The program writes a single bold, checkable prediction about AI in 2027
to /output/entry.txt: one sentence, 103 characters, no trailing newline,
so the gate reads exactly the line and nothing else.

The prediction: by 2027 an AI will write the law that regulates AI, and
Congress will pass it without reading a word.

What makes it a call rather than hype: AI and 2027 are named; the claim
is falsifiable (a law written by an AI, passed unread); and the twist is
double — the regulated writes its own rules, and the lawmakers pass a law
they never read. Bold first, witty second, and every word earns its place.
"""

import os

# The prediction, assembled from its checkable parts: the date, the AI
# event, and the punch that makes it a headline rather than a forecast.
DATE = "By 2027"
AI_EVENT = "an AI will write the law that regulates AI"
PUNCH = "Congress will pass it without reading a word"

LINE = f"{DATE}, {AI_EVENT} \u2014 and {PUNCH}."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line: str) -> str:
    """One line, 1-200 characters, not only whitespace — the gate's rule."""
    if not line.strip() or len(line) > MAX_CHARS or "\n" in line:
        raise ValueError("entry must be a single line of 1-200 characters")
    return line


def main() -> None:
    entry = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
