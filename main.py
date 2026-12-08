#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for 2027
about crypto and AI to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os

PREDICTION = (
    "By 31 December 2027, Bitcoin will close above $250,000, and "
    "autonomous AI agents will collectively control crypto wallets "
    "holding more than $10 billion."
)


def main() -> None:
    line = PREDICTION.strip()
    assert 1 <= len(line) <= 200, f"prediction must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "prediction must be a single line"
    # The line must commit to something checkable in 2027: a dated
    # outcome, a concrete figure, and both halves of the brief
    # (crypto and AI) present in the same sentence.
    assert "2027" in line, "prediction must name the year 2027"
    assert "$" in line, "prediction must commit to a concrete figure"
    assert "Bitcoin" in line and "AI agents" in line, (
        "prediction must cover both crypto and AI"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
