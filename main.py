#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast to /output/entry.txt.
Python standard library only. No network, no secrets, no input files.
"""

import os

FORECAST = (
    "Bitcoin closes Sunday 6 December at $49,100. "
    "Today's 10% washout to $47,500 on $82B volume flushed weak hands, "
    "so dip buyers defend the low and win back part of the fall, "
    "but the 18% weekly slide and broken $50,000 cap the bounce. "
    "Wrong if $47,500 breaks and holds below."
)


def check_gate(text: str) -> None:
    """Mirror the kit's gate: UTF-8 text, 1-280 chars, not only whitespace."""
    if not text or text.isspace():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        raise SystemExit("entry is not clean UTF-8 text")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "  " in text:
        raise SystemExit("entry must be a single line with single spaces")
    if "$49,100" not in text or "6 December" not in text:
        raise SystemExit("entry must name the price and the target close")


def main() -> None:
    text = FORECAST.strip()
    check_gate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
