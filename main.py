"""One emoji for your wallet today.

The entry is exactly one emoji and nothing else: no words, no
newline, no second emoji. The program writes that single character
to /output/entry.txt.
"""

import os

# One emoji for your wallet today: a coffin. The wallet is dead.
EMOJI = "\u26b0"
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
