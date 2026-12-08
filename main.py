#!/usr/bin/env python3
"""The Office One-Liner Open — one sharp joke about office life.

Writes the chosen one-liner to /output/entry.txt (UTF-8, 1-280 chars).
"""
import os

ENTRY = "Dave's been 'almost done' with the same Jira ticket since March. He moved it to In Review yesterday so nobody asks."

# Rule guard: the entry must be 1-280 chars (RULES). Fail loudly if it ever drifts.
assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1-280"


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
