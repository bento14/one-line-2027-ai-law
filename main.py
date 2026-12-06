#!/usr/bin/env python3
"""One Line, 2027 — entry writer.

Writes the single-sentence 2027 prediction to /output/entry.txt.
The sentence is the whole entry: one bold, specific prediction about
AI in 2027, kept under the 200-character limit.
"""

import os

ENTRY = (
    "By 2027, an AI will write the law that regulates AI "
    "\u2014 and Congress will pass it without reading a word."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry text to the output path, creating it if needed."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
