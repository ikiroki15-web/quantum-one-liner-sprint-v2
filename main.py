#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line (<= 280 characters) about quantum physics
to /output/entry.txt. Deterministic: every run produces the same line.

The joke applies superposition to punctuality: the computer is both on
time and not here yet at once, and the observer effect means checking
the clock collapses the wave function for the worse.
"""

import os

# The line is chosen because it turns the everyday excuse of being late
# into a quantum fact: lateness becomes a state, not a failure.
LINE = (
    "My quantum computer is never late \u2014 it is in a superposition of "
    "on time and not here yet, and checking the clock only makes it worse."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
