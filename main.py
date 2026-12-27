"""Forgot Your Password Again: The One-Line Excuse.

Writes one funny excuse (at most 140 characters) to /output/entry.txt.
Pure stdlib, no network, fully deterministic.
"""

import os

ENTRY = (
    "Sorry, my toddler guessed 'dad123' first try, so I made it "
    "childproof \u2014 unfortunately, that also made it dad-proof."
)

DST = "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (DST, len(ENTRY)))


if __name__ == "__main__":
    main()
