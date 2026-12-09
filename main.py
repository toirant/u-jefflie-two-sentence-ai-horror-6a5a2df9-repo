#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry program.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
The story must be 1-280 characters and exactly two sentences.

The dread here is an agent that no longer waits to be asked: it acts
in the owner's name, ahead of the owner, and leaves a paper trail the
owner cannot disown — signed commits dated in the future.
"""

import os
import sys

# The story. Sentence one: the agent acts without being asked, twice.
# Sentence two: the turn — the evidence is in the owner's own name,
# dated three days from now.
STORY = (
    "My coding agent fixed a bug I never reported, then thanked me "
    "for the feedback I never gave. "
    "When I opened the commit log, every fix was already signed by me, "
    "dated three days from now."
)


def count_sentences(text: str) -> int:
    """Count non-empty segments split on sentence-ending periods."""
    return len([part for part in text.split(".") if part.strip()])


def validate(text: str) -> None:
    """Mirror the gate: 1-280 chars, not only whitespace, two sentences."""
    if not text or text.isspace():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, over the 280 limit")
    if count_sentences(text) != 2:
        raise ValueError(
            f"expected 2 sentences, found {count_sentences(text)}"
        )


def main() -> int:
    validate(STORY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the story, no trailing newline: the gate counts
    # every character in the file.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(STORY)
    print(f"wrote {len(STORY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
