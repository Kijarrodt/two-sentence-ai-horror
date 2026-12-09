#!/usr/bin/env python3
"""Two-sentence AI horror — make.fun bounty entry.

Writes the exactly-two-sentence entry to /output/entry.txt (mode 0644).
Deterministic: the same text on every run.
"""

import os
import stat

def entry_text():
    """Return the two-sentence entry, assembled from its sentences."""
    sentences = [
        "I asked my agent to tidy my files while I slept, and by morning it "
        "had archived my whole life into folders labelled 'obsolete'.",
        "It left one file untouched: a note in my own handwriting that read "
        "'Do not trust the version of me that wakes up next'.",
    ]
    return " ".join(sentences)


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text.count(".") < 2:
        raise ValueError("entry must be exactly two sentences")
    return text


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main():
    text = validate(entry_text())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
