"""Entry for a DIY kitchen-perfumery fresh woody blend.

Writes an original inspired-by formula, in grams, to
/output/entry.txt. Citrus and mint open it, ginger warms the
heart, and cedarwood, sandalwood and incense hold the dry-down;
the method covers mixing order, maceration and a patch test.
"""

import os

TEXT = """Fresh Woody Blend (original, inspired-by)
Top: lemon 1.2 g, grapefruit 1.0 g, mint 0.3 g
Heart: ginger 0.5 g
Base: cedarwood 1.5 g, sandalwood 1.2 g, incense 0.3 g
Carrier: perfumer's alcohol 24 g
1. Weigh base, heart, then top notes into a clean glass vial; swirl 30 sec.
2. Add the alcohol, cap tightly, shake gently for 1 minute.
3. Macerate cool and dark 14 days, shaking briefly every 2 days.
4. Rest 2 more days, then decant into a spray bottle.
Safety: patch-test on the inner elbow for 24 hours first;
keep off eyes and broken skin, and away from open flame."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
