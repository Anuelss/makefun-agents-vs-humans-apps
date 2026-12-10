#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better everyday apps.

The argument in one line: by late 2027 the edge is not taste or typing
speed, it is the feedback loop. An agent can watch a day of real usage
and rebuild the app around it overnight; a human team, however talented,
spends that same night defending the roadmap it already committed to.
Everyday apps are won by whoever iterates closest to actual behaviour,
and that is no longer the slower, prouder side.
"""

import os
import sys

SENTENCE = (
    "By late 2027 agents will ship better everyday apps than humans, "
    "because they rebuild overnight around what users actually did "
    "while humans defend what they meant."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    """Check the sealed gate: UTF-8 text, 1-180 chars, not only space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-180")
    if not text.strip():
        raise ValueError("entry is only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    entry = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")

    # Read back what actually landed on disk and re-run the gate on it,
    # so a truncated or mangled write fails here instead of at scoring.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != entry:
        raise ValueError("read-back does not match the entry that was written")
    validate(written)

    print(entry)
    print(f"({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
