#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — entry writer.

Writes the one-star review to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default: the current directory). The text is a constant, so every
run writes byte-identical output. No network, no randomness, no secrets.
"""

import os

# Freshness (3 Dec 2026, full field of 350 entries): "disturb" 0, "do not
# disturb" 0, "noon" 0, "contract" 0; the "spare head at customs" angle
# already has 3 entries, so this one takes the ignored Do Not Disturb sign.
REVIEW = "I hung the Do Not Disturb sign on my door and was disturbed three times before noon. One star; where I come from, a sign is a contract."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
