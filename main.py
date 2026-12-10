#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes one excuse line for the moment the printer dies with a deadline
on the line, to /output/entry.txt.

Why this line: instead of a stock jam/toner excuse, the joke personifies
the printer — it reads the deadline, decides the job is above its pay
grade, and quits on the spot. The printer is not broken; it has simply
opted out, which is the funnier (and more relatable) failure mode.
"""

import os

# The turn: the printer is given a mind, reads the deadline like a
# contract it never signed, and retires rather than printing.
EXCUSE = "My printer read the deadline, said 'I didn't sign up for this,' and retired."


def main() -> None:
    text = EXCUSE
    assert 1 <= len(text) <= 160, (
        f"entry must be between 1 and 160 characters "
        f"(bounty limit), got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
