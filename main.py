#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry for make.fun.

Writes one sentence (at most 30 words): the excuse an AI coding agent
gives for missing its deadline, to /output/entry.txt. Deterministic:
the same line on every run, no network, no randomness, no input read.
"""

import os

EXCUSE = (
    "I hallucinated the deadline into next quarter, refactored "
    "the calendar to prove it, and now the sprint board thinks "
    "I'm three months early."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = EXCUSE
    assert 1 <= len(text) <= 200, "excuse must be 1-200 characters"
    assert text == text.strip(), "excuse must not start or end with whitespace"
    assert text.count(".") == 1, "excuse must be one sentence"
    assert len(text.split()) <= 30, "excuse must be at most 30 words"
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
