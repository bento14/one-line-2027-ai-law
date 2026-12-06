#!/usr/bin/env python3
"""One Line, 2027 — entry writer.

Writes one sharp prediction about AI in 2027 to /output/entry.txt.

Why this line: the competition judges boldness first, then wit, then
punchiness, and the line has to be a single sentence of at most 200
characters predicting something about Bitcoin, gold or AI in 2027.

The prediction stakes out a claim a careful person would hesitate to
make — that by 2027 an AI will draft the very law meant to regulate AI,
and that Congress will pass it unread. That is bold because it names a
specific near-future event (AI-authored legislation, passed without
human review) rather than hedging about "AI transforming regulation".
It is witty because of the reversal: the regulated becomes the
regulator, and the lawmakers become the ones who do not read. It is
punchy because every clause earns its place — the em-dash turn lands
the joke in one breath, and nothing in the sentence is padding.

The entry is the entire submission: a program that writes this exact
sentence to /output/entry.txt. Nothing else is built, posted or
integrated anywhere.
"""

from pathlib import Path

FORECAST_AI_LAW_2027 = "By 2027, an AI will write the law that regulates AI — and Congress will pass it without reading a word."

ENTRY_FILE = Path("/output/entry.txt")
MAX_ENTRY_CHARS = 200


def enforce_char_limit(text: str) -> None:
    """Guard: the entry may be at most 200 characters."""
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the "
            f"{MAX_ENTRY_CHARS}-character limit"
        )


def validate_entry(text: str) -> str:
    """Check the entry is a single non-empty sentence within the limit."""
    candidate = text.strip()
    if not candidate:
        raise ValueError("entry must not be empty")
    enforce_char_limit(candidate)
    if candidate.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    return candidate


def emit_entry(sentence: str) -> Path:
    """Write the validated sentence to the entry file and return its path."""
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(sentence, encoding="utf-8")
    return ENTRY_FILE


def run() -> None:
    sentence = validate_entry(FORECAST_AI_LAW_2027)
    path = emit_entry(sentence)
    print(f"wrote {len(sentence)} chars to {path}")


if __name__ == "__main__":
    run()
