#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — make.fun entry.

Writes one line (at most 140 characters) to /output/entry.txt:
at most one sentence of context, then the four-word line of direct
speech actually said out loud in a room and immediately regretted.
"""
import os

ENTRY = (
    'I was venting to my team about the new manager, '
    'not knowing he was standing right behind me. '
    '"The new boss sucks."'
)

if __name__ == "__main__":
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
