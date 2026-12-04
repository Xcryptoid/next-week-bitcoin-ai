#!/usr/bin/env python3
"""Entrypoint for One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy sentence predicting what Bitcoin and AI agents do
next week to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Standard library only. No network, no reading anything else: the judge
sees exactly the bytes of this one line.
"""
import os
import sys

ENTRY = (
    "Next week Bitcoin storms back to $55,000 while the AI agents that "
    "scared it to $50,000 with quantum warnings quietly buy the dip "
    "they created."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main():
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars (gate {MIN_CHARS}-{MAX_CHARS})",
              file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        sys.exit(1)
    # One sentence, one idea: the entry must end with a single full stop
    # and carry no second sentence, so the judge reads exactly one claim.
    if not text.endswith(".") or text.count(".") != 1:
        print("entry must be exactly one sentence", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
