#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 180 characters of UTF-8 text (the sealed scorer accepts 1 to 180),
written 2026-12-10. Revised once after the first local run: the entry stays
on one line at 154 characters.
"""

import os

MAX_CHARS = 180
SINGLE_LINE_MARKER = "\n"

PARTS = (
    "By the end of 2027 agents will ship the better everyday apps, "
    "because they test a hundred versions overnight while humans still "
    "argue about the first one."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    if SINGLE_LINE_MARKER in text:
        raise ValueError("entry text must stay on one line")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
