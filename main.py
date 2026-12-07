#!/usr/bin/env python3
"""Best One Line of Python entry: write one surprising, clever line of Python.

The line is a quine: run it and it prints its own source code.
Deterministic: every run writes the exact same bytes to /output/entry.txt.
"""

import os

ENTRY = "s='s=%r;print(s%%s)';print(s%s)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
