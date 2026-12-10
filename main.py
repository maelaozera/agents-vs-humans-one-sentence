#!/usr/bin/env python3
"""Agents vs Humans: one sentence on who ships better apps.

Writes a single sentence (1-180 characters) to /output/entry.txt,
answering who will ship better everyday apps by the end of 2027:
AI agents or humans, and why.
"""

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps "
    "than humans, because they test a thousand tiny UX choices "
    "overnight while a human team is booking its first review."
)


def main():
    sentence = " ".join(SENTENCE.split())
    assert 1 <= len(sentence) <= 180, f"sentence is {len(sentence)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()
