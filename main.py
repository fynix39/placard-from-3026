#!/usr/bin/env python3
"""Placard from 3026 — write one museum wall card to /output/entry.txt.

The program writes a single sentence of year-3026 gallery copy explaining an
ordinary 2026 household object, the television remote control, to future
archaeologists. The text is fixed and written verbatim, so every run produces
byte-identical output. No network, no input, no randomness.
"""

import os
import sys

TEXT = (
    "Recovered from between sofa cushions, this remote control changed "
    "television channels from across the room and was lost by its household "
    "an average of eleven times a week."
)


def validate(text: str) -> None:
    """Fail loudly if the placard ever violates the competition gate.

    The gate is 1-280 characters, UTF-8, not whitespace only, and the entry
    must read as one sentence. The text is fixed, so this check passes on
    every run today; it exists so a future text change can never silently
    produce an unjudgeable entry.
    """
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 280):
        sys.exit(f"gate: placard is {len(text)} chars, must be 1-280")
    if not text.strip():
        sys.exit("gate: placard is whitespace only")
    if text.strip() != text:
        sys.exit("gate: placard has leading or trailing whitespace")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        sys.exit("gate: placard must be exactly one sentence ending in '.'")
    if len(encoded) != len(text):
        # ASCII text only: keep the entry plain and byte-count == char count.
        sys.exit("gate: placard must be plain ASCII")


def main() -> None:
    validate(TEXT)
    out_dir = os.environ.get("PLACARD_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
