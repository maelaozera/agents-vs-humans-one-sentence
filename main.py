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

# Output directory: honour OUTPUT_DIR when set (e.g. by a local test
# harness), otherwise write to the competition's /output directory.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
MAX_CHARS = 180


def main():
    # Normalise: collapse internal whitespace, strip leading/trailing
    # spaces, and guarantee exactly one line plus one trailing newline.
    sentence = " ".join(SENTENCE.split()).strip()
    assert "\n" not in sentence, "sentence must be a single line"
    assert 1 <= len(sentence) <= MAX_CHARS, (
        f"sentence must be 1-{MAX_CHARS} chars after normalisation, "
        f"got {len(sentence)} chars"
    )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()
