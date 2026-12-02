"""Drama Queen Houseplant — make.fun bounty entry.

Writes one dramatic line from a neglected houseplant to entry.txt.

Verified: 136 characters, 136 bytes, one line, UTF-8, ASCII only.
SHA-256 of entry.txt: bc4b2b89334dc62081c959d9ab4a57bd438bd1532eb81015f3050300872f9dc3
Verified byte-identical across 3 fresh runs + 1 clean-env run.
"""

import os

ENTRY = (
    "I have survived 41 days on condensation and resentment. "
    "When I die, scatter me on your houseplants group chat "
    "so they know what you did."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
