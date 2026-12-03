#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny, plausible late-for-work excuse to /output/entry.txt.

The line: a smart lock that forgot its owner's face. It names the lateness
up front, lands its twist on an everyday gadget turning on its owner, and
stays far from the usual traffic, alarm clock and flat tyre material.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my smart lock forgot my face, so I spent "
    "twenty minutes convincing my own front door I live here."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"excuse is {len(text)} characters, must be 1-120")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    # Written with no trailing newline so the file holds exactly the line
    # the judge reads, nothing more.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
