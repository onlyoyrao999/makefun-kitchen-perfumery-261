import os

ENTRY = "Fresh Woody Blend (original, inspired-by)\nTop: lemon 1.2 g, grapefruit 1.0 g, mint 0.3 g\nHeart: ginger 0.5 g\nBase: cedarwood 1.5 g, sandalwood 1.2 g, incense 0.3 g\nCarrier: perfumer's alcohol 24 g\n1. Weigh base, heart, then top notes into a clean glass vial; swirl 30 seconds.\n2. Add the alcohol, cap tightly, and shake gently for 1 minute.\n3. Macerate cool and dark for 14 days, shaking briefly every 2 days.\n4. Rest 2 more days, then decant into a spray bottle.\nSafety: patch-test on your inner elbow for 24 hours before use; avoid eyes and broken skin."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
