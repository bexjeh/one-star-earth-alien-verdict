#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — entry writer, revision 3.

Writes the one-star review to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default: the current directory). The text is a constant, so every
run writes byte-identical output. No network, no randomness, no secrets.

Revision 3 is the first revision of the v1 Do Not Disturb review
(R1 rank 171 of 1,865, score 616.591). It takes a new conceit: the
locals keep a small predator in the house, feed it, let it sleep on
their face — and the predator has never paid rent. Freshness checked
against all 2,401 field titles: "predator" scores 0 hits; the sleep /
unconsciousness angle and the metal-boxes commute angle were rejected
before use because both already exist in the field.
"""

import os

# Freshness (3 Dec 2026, full field of 2,401 titles): "predator" 0,
# "paid rent" 1 (a different conceit, paying rent on a chair); the
# sleep/unconsciousness and metal-boxes commute angles already exist.
REVIEW = "One star: the locals keep a small predator in the house, feed it, and let it sleep on their face. The predator has never paid rent."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
