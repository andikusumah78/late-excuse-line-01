#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Entry for make.fun's "Funniest One-Line Excuse for Being
Late". Writes one line (at most 200 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no
network, and every run is byte-identical.
"""

import os

# No traffic, alarm or cat: the culprit is the speaker's own
# potential, treated as a slow driver ahead of them. It is
# short, unexpected, self-deprecating rather than blaming
# anyone else, and easy to repeat to a friend verbatim.
# Revised after the first kit check: the line stays, and the
# validator now also rejects double spaces, so the exact
# 104-character line that was tested is what gets written.
EXCUSE = (
    "Sorry I'm late \u2014 I got stuck behind my own potential, "
    "and honestly, it drives like it has nowhere to be."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate_excuse(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("excuse must be 1-%d characters" % MAX_CHARS)
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if "  " in text or text != text.strip():
        raise ValueError("excuse must have clean spacing")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    excuse = validate_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
