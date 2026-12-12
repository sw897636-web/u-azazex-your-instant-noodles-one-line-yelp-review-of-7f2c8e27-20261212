#!/usr/bin/env python3
"""Write the one-line Yelp review to the make.fun output directory.

The withheld stars are part of the review itself: the packet is rating
its 2am eater, not merely decorating the line with a score.
"""

import os

# Single deterministic entry; no input, randomness, or timestamps.
ENTRY = "★★★☆☆ Two stars withheld until he sleeps. 2:23am, he checked my expiry date, saw March, whispered \"we're both still good,\" then ate me over a 9am deadline. Proof of life, served hot."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
