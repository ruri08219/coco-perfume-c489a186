import os

TEXT = """Half-Now Citrus — Pocket Mademoiselle (10 ml roller, inspired-by)

Need: 10 ml roller bottle, droppers, paper strips, perfumer's alcohol (or 190-proof vodka).

Base: patchouli 5 drops, white musk 3, vanilla 3, vetiver 2.
Heart: May rose 6, jasmine 5, lychee 4.
Top: bergamot 7, Sicilian orange (sweet orange) 6.

1. Add base drops to the bottle; swirl.
2. Add the heart drops, swirl, and smell on a paper strip.
3. Add half the top drops, fill with alcohol, shake 30 seconds.
4. Rest 24 hours in a dark cupboard, add the remaining top drops, shake. Wear tomorrow.

Twist: split citrus keeps the orange sparkle alive over patchouli instead of fading overnight.
Patch-test your inner elbow first; keep from flame/eyes; skip sun on sprayed skin (bergamot)."""


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-800 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-800")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    check_gate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
