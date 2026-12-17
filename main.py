#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun bounty entry.

Writes one formal resignation line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``).

The joke: the cat plays the resignation register completely straight —
"Dear Management", "effective immediately", years of 6 a.m. service —
then lands the sting: the dog, the new intern, already outranks the
cat at breakfast. Anyone who has watched a dog get fed first while the
cat waits will feel that demotion in their bones.
"""

import os
from pathlib import Path

RESIGNATION = (
    "Dear Management, I resign effective immediately: three years of "
    "6 a.m. wake-up calls, and the new intern—the dog—already "
    "outranks me at breakfast."
)


def self_check(text: str) -> None:
    """Enforce the bounty gate: UTF-8, 1-200 chars, <=25 words, one line."""
    text.encode("utf-8")  # raises if not encodable as UTF-8
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be <=25 words, got {len(text.split())}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    self_check(RESIGNATION)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RESIGNATION, encoding="utf-8")
    print(RESIGNATION)


if __name__ == "__main__":
    main()
