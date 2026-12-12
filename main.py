#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Warmth first: name the shame, pass on one lesson about position
size, and leave the friend steadier than the market left them.
"""

import os

LINE = (
    "Hey — I know that first mistake stings in a way the money "
    "alone doesn't explain. You feel foolish, and that's the part "
    "that lingers. Here's the one lesson worth keeping: never risk "
    "an amount that can change your mood for a week; small "
    "positions let you learn without flinching. You haven't ruined "
    "anything. Write down what happened, sleep on it, and come "
    "back slower. I'll be here."
)

# The sealed gate accepts at most 700 characters.
LIMIT = 700


def clean(text: str) -> str:
    """Return the entry without accidental edge whitespace."""
    return text.strip()


def main() -> None:
    entry = clean(LINE)
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the letter stays one short paragraph"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
