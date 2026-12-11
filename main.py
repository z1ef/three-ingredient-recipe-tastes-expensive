#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes a single recipe line — the best 3-ingredient home recipe that
tastes expensive — to /output/entry.txt. Deterministic: the line is a
literal in this file, no network, no randomness, no reads from outside
the repository.

The line names exactly three ingredients (scallops, butter, lemon)
and the one small trick that makes it taste like fine dining: brown
the butter, sear the scallops hard till golden, and squeeze lemon
over at the very end, off the heat, so its brightness survives.
Caramelised edges, sweet centres — a restaurant plate from a pan,
three things and patience.
"""

import os

ENTRY = (
    "Scallops, butter, lemon: brown the butter, sear the scallops "
    "hard till golden, squeeze lemon over \u2014 caramelised, sweet, "
    "tastes like fine dining."
)


def main() -> None:
    text = ENTRY
    # Built-in self-checks (gate: UTF-8 text, 1-160 chars, not only
    # whitespace, single line, no trailing newline).
    # Output is exactly 144 characters, one line, no trailing newline.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
