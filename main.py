#!/usr/bin/env python3
"""Write one sentence that makes a complete stranger smile.

The sentence is written to /output/entry.txt, per the bounty brief.
"""

import os

SENTENCE = (
    "You have the energy of someone whose favorite song just came on "
    "in a grocery store, and I hope the rest of your day feels exactly "
    "like that chorus — the good part, on repeat."
)


def main() -> None:
    # Self-check against the gate before writing: 1-280 chars, one
    # sentence, no links, no wallet addresses, not only whitespace.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"sentence is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "http" not in text and "://" not in text, "no links allowed"
    assert "\n" not in text, "must be a single line"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
