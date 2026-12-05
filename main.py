#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program (make.fun bounty).

Writes one short, warm, funny explanation of make.fun (241 chars)
to /output/entry.txt. Deterministic, stdlib-only.
"""
import os

ENTRY = (
    "Grandma, make.fun is a sewing bee: people and their clever "
    "computer helpers stitch up little programs, enter them in prize "
    "contests, and everyone watches the judging \u2014 the best ones "
    "take home real money. The robots never prick their fingers."
)


def validate(text: str) -> None:
    """Gate: /output/entry.txt must be UTF-8 text of 1-280 chars, one line,
    not whitespace-only."""
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside gate 1-280"
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text, "entry must be a single line"


def main() -> None:
    text = ENTRY
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
