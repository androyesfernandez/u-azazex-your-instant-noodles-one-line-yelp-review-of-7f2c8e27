#!/usr/bin/env python3
"""Write a one-line Yelp review spoken by a pack of instant noodles."""

from pathlib import Path

LINE = "★★☆☆☆ Sealed since March, expiring 2027, I outlived his diet, budget, and promise of bed by eleven; at 2:07 he tore me open like a loophole."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Competition gate: UTF-8, 1-199 chars, not only whitespace, no newline.
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
