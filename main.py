"""The Printer Excuse Open — "The Denial".

Writes one line to /output/entry.txt: the funniest excuse for why the
printer never works exactly when you need it most. Ten minutes before
the deadline, the printer swallowed the signature page — and is now
pretending it never met me.

Why "The Denial" works: the printer is not broken, it is gaslighting.
Personifying the machine as a guilty ex who denies ever meeting you
turns a mundane office failure into a relationship joke, and the
ten-minute deadline gives the absurdity its stakes.
"""

import os

ENTRY = (
    "Ten minutes before the deadline, the printer swallowed the "
    "signature page and is now pretending it never met me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
