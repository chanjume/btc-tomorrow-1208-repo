#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to /output/entry.txt: direction, the single
key catalyst, and an exact invalidation level. One coherent thesis,
two sentences, no hedge.
"""

import os


ENTRY = (
    "BTC pushes toward $50,000 tomorrow as the quantum-fear rebound "
    "keeps squeezing shorts after Saturday's $40,800 washout. "
    "Invalid if BTC closes below $45,800."
)


def main():
    # One coherent thesis: direction + catalyst + invalidation, no hedge.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 400, "entry must be 1-400 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"entry ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
