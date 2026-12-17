#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun bounty entry.

Writes one formal resignation line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``).

The comedy is in the register clash. The cat plays the corporate
resignation letter completely straight — "Dear Management", "resign
effective immediately", three years of service on the 6 a.m. wake-up
shift — and then the grievance lands: the dog, the brand-new intern,
already outranks the cat at breakfast. No stock naps, boxes, or
knocking things off shelves; just the quiet humiliation every cat
owner has watched play out at feeding time, when the dog gets served
first and the senior employee waits.
"""

import os
from pathlib import Path

RESIGNATION = (
    "Dear Management, I resign effective immediately: three years of "
    "6 a.m. wake-up calls, and the new intern—the dog—already "
    "outranks me at breakfast."
)


def self_check(text: str) -> None:
    """Enforce the bounty gate before anything touches disk.

    The entry must be valid UTF-8, between 1 and 200 characters,
    at most 25 words, and a single line with no newline characters.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    words = text.split()
    assert len(words) <= 25, f"entry must be <=25 words, got {len(words)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    self_check(RESIGNATION)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RESIGNATION, encoding="utf-8")
    print(RESIGNATION)


if __name__ == "__main__":
    main()
