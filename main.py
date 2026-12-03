#!/usr/bin/env python3
"""Entry: one-line excuse for replying 'k' to a three-paragraph message.

Writes a single original line to /output/entry.txt (1-280 chars).
Stdlib only; output path is the fixed path RULES.txt mandates.
"""
import os

LINE = (
    "I read your three paragraphs twice, spent twenty minutes drafting a "
    "four-paragraph reply, then my two-year-old grabbed my phone, typed k, "
    "hit send \u2014 and honestly his summary of my feelings was more "
    "accurate than mine."
)


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
