#!/usr/bin/env python3
"""Entry program for Sorry About the API Bill.

The 4 a.m. message an agent sends after burning the month's
API budget overnight: the refactor works, the budget does not.
Capped at 20 words by the bounty, so the script counts words
as well as characters before writing entry.txt. Same bytes on
every run, from any working directory.
"""

import os
from pathlib import Path

MESSAGE = (
    "Good news: the refactor works. Bad news: it ate the month's "
    "API budget twice before sunrise. Sorry."
)

MAX_WORDS = 20
MAX_CHARS = 280


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the apology is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the apology spills onto a second line")
    words = cleaned.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"the apology runs to {len(words)} words")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the apology runs to {len(cleaned)} characters")
    if not cleaned.endswith("Sorry."):
        raise ValueError("an apology should end by apologising")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(MESSAGE) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
