#!/usr/bin/env python3
"""Write one 3 PM text message from an empty desk mug to /output/entry.txt."""

import os

TEXT = (
    "3 PM. Your mug here: still empty, and that hopeful little shake "
    "you just gave me was adorable. Coffee doesn't respawn, bestie. "
    "Refill me."
)


def main() -> None:
    # The gate accepts 1..160 UTF-8 characters, not only white space.
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)
    print(f"({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
