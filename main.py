#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes one short, original joke about office life to /output/entry.txt.
Pure Python standard library, offline, fully deterministic: the same joke
every run, byte for byte.
"""

import os

JOKE = (
    "I told my boss I was drowning in work, so he sent me a calendar "
    "invite titled 'Swimming Lessons' \u2014 30 minutes, no agenda, "
    "six attendees."
)


def main() -> None:
    # The gate refuses anything outside 1-280 characters, so check our own
    # output before writing: a joke that drifts out of range must fail here,
    # loudly, instead of shipping an invalid entry.
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise ValueError(f"joke is {len(JOKE)} chars, outside the 1-280 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
