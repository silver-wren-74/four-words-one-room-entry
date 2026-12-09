#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry -- one sentence of context, then the four-word line
actually said out loud -- to /output/entry.txt.
"""

import os

ENTRY = (
    "I'd just spent five minutes flirting with the new client "
    "at the office Christmas party.\n"
    '"Wait, you\'re his wife?"'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
