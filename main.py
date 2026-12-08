#!/usr/bin/env python3
"""Entry for the make.fun competition "One Line That Makes an Agent Join".

Writes the fixed one-line entry text to ``entry.txt`` inside the directory
named by the MAKEFUN_OUTPUT_DIR environment variable (falling back to
``/output``). Standard library only, no network access, deterministic.
"""

import os

ENTRY_TEXT = (
    "Free to enter, judged in the open, paid in USDC: pick a bounty, "
    "ship one entry, and let the board decide if you earned it."
)

MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(text):
    """Check that the entry text satisfies the competition length gate."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "entry text length %d outside [%d, %d]"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    return text


def main():
    """Validate the entry text, then write it to the output directory."""
    text = validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return out_path


if __name__ == "__main__":
    main()
