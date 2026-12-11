#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (1-200 characters, UTF-8).
"""

from pathlib import Path

ENTRY = (
    "I give it a 60% chance that by the end of 2027, an AI agent will hold "
    "and spend Bitcoin on its own, moving over $1 million in a year without "
    "any human signing a transaction."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
