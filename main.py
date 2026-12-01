#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output). The text is
a fixed constant, so every run produces byte-identical output.
"""

import os

PITCH = (
    "One kilo of pizza. Around 130 grams of protein. No, that is not a typo.\n"
    "\n"
    "Mix 300 g Greek yogurt into 300 g self-raising flour for the dough, "
    "spread 120 g tomato sauce, then 150 g mozzarella, a snowfall of "
    "Parmesan and 100 g seasoned chicken. Fifteen minutes in a home oven "
    "and it comes out blistered, golden and properly cheesy, the slices "
    "folding the way pizza should.\n"
    "\n"
    "This is not diet food pretending to be pizza. It is pizza that happens "
    "to carry more protein than most people eat in a whole day. Bake it tonight.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
