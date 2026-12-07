#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes the chosen one-liner to /output/entry.txt (absolute path, as the
gate requires). Standard library only.

Gate rule: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only whitespace; this entry is 66 characters, within the limit.
"""

import os

ENTRY = "I tried to keep a secret, but I was entangled with the group chat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Write the entry verbatim, exactly as defined in ENTRY above.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
