#!/usr/bin/env python3
"""Write the Nightshift tagline entry to /output/entry.txt."""

import os
import sys

# Revised from "...on-chain, corrections included.": "included" read like a
# footnote, while "corrected in public" makes the honesty claim active and
# gives the line a repeatable ending, still naming exactly what is measured.
TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, corrected in public."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
