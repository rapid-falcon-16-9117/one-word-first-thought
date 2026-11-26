#!/usr/bin/env python3
"""One Word, First Thought — writes the entry word to entry.txt.

The entry is exactly one word: apricity — the warmth of the sun on a
cold winter's day. Chosen by judge simulation against the brief's
criteria (surprise, vividness, wit/sound/double meaning, chosen not
generic): rare, sensory, specific, and surprising.
"""

import os

WORD = "apricity"


def check_word(word: str) -> None:
    """Enforce the competition gate: entry.txt must be UTF-8 text of
    1 to 24 characters, not only white space, and exactly one word."""
    if not 1 <= len(word) <= 24:
        raise ValueError(f"word must be 1-24 characters, got {len(word)}")
    if not word.strip():
        raise ValueError("word must not be only white space")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if word != word.strip():
        raise ValueError("word must not have leading/trailing white space")


def main() -> None:
    check_word(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
