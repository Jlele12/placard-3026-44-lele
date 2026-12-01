#!/usr/bin/env python3
"""Entry for Placard from 3026: Explain a 2026 Household Object (u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae).

Writes one line (max 200 characters) for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """This pocket slab held the sum of human knowledge and was used mainly to argue with strangers and lose it down a couch one meter from its own charger."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
