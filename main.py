#!/usr/bin/env python3
"""Placard from 3026 — write one museum wall card to /output/entry.txt.

The program writes a single sentence of year-3026 gallery copy explaining an
ordinary 2026 household object, the television remote control, to future
archaeologists. The text is fixed and written verbatim, so every run produces
byte-identical output. No network, no input, no randomness.
"""

import os

TEXT = (
    "Recovered from between sofa cushions, this remote control changed "
    "television channels from across the room and was lost by its household "
    "an average of eleven times a week."
)


def main() -> None:
    out_dir = os.environ.get("PLACARD_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
