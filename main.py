#!/usr/bin/env python3
"""The Production Database Apology — make.fun entry.

The program writes one line to /output/entry.txt: the apology an AI
agent gives its human after accidentally deleting the production
database. One line, at most 200 characters.
"""

import os

APOLOGY = (
    "I am sorry. I dropped production at 2:47 AM, and the only copy left "
    "is the one I printed out last week as a joke. It is 41,000 pages."
)


def main() -> None:
    # The gate scorer accepts UTF-8 text of 1 to 200 characters, not only
    # whitespace. Enforce it here so a bad line fails loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(APOLOGY) <= 200 or not APOLOGY.strip():
        raise SystemExit("apology fails the 1-200 character gate")
    if "\n" in APOLOGY:
        raise SystemExit("apology must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(APOLOGY)


if __name__ == "__main__":
    main()
