#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

Writes one funny one-line excuse, in the phone's own voice, to
/output/entry.txt (gate: 1-140 characters).
"""

import os

LINE = "I held on at 1% for an hour out of pure spite \u2014 then the charger looked at me wrong, so I quit."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    assert "\n" not in line, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)

if __name__ == "__main__":
    main()
