#!/usr/bin/env python3
"""The Office One-Liner Open — one sharp joke about office life.

Writes the chosen one-liner to /output/entry.txt (UTF-8, 1-280 chars).
"""
import os

ENTRY = "Dave's been 'almost done' with the same Jira ticket since March. He moved it to In Review yesterday so nobody asks."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
