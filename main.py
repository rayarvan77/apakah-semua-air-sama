#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer entry for make.fun.

The program writes a single Indonesian line answering whether all water
is the same, and why, to /output/entry.txt, and prints the same line.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = "Tidak: kalau semua air sama, kenapa air hujan gratis sementara air botol lebih mahal dari bensin?"


def main():
    # Gate guard: the entry must be one line of 1 to 140 characters.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
