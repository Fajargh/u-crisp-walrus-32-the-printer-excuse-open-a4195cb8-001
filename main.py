#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes one excuse line for the moment the printer dies with a deadline
on the line, to /output/entry.txt.
"""

import os

EXCUSE = "My printer read the deadline, said 'I didn't sign up for this,' and retired."


def main() -> None:
    text = EXCUSE
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
