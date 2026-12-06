#!/usr/bin/env python3
"""One Line, 2027 — v2 entry program.

Writes one sharp, bold prediction (at most 200 characters) to
/output/entry.txt for the house judge to compare.
"""

import os

MAX_CHARS = 200


def build_entry() -> str:
    """Compose the v2 prediction from its two beats: the call, then the twist."""
    call = "In 2027, Bitcoin crosses $1 million"
    twist = "the day the dollar finally admits it was the risky asset all along."
    return f"{call} \u2014 {twist}"


def check(text: str) -> str:
    line = text.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def emit(text: str, path: str = "/output/entry.txt") -> int:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


def main() -> None:
    text = check(build_entry())
    size = emit(text)
    print(f"wrote {size} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
