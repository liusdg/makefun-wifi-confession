#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line - Your Wi-Fi Router Finally Confesses.

One deadpan sentence: the router's first words as it dies at the worst moment.
Written to /output/entry.txt for the house judge.
"""
import os

LINE = "I died at 2 a.m. because your 'just one more episode' has no off switch, and neither do I anymore."


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
