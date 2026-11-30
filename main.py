#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the recipe entry to /output/entry.txt, with a validate() gate
mirroring the bounty gate (1-1000 UTF-8 chars, not whitespace-only)
and a read-back check that the file is byte-for-byte what was intended.
Deterministic: stdlib only, no network, no randomness, no timestamps.
"""

import os
import sys

ENTRY = (
    "1 KG HIGH-PROTEIN DONUTS - TOASTED MILK TWIST\n"
    "\n"
    "Dough: 1720 g total, 24 donuts, 70 g, 7 g protein each: 1000 g "
    "high-protein flour (13%), 12 g instant yeast, 90 g sugar, 18 g salt, "
    "30 g toasted milk powder, 3 eggs (150 g), 340 ml warm milk (38C), "
    "80 g soft butter. Twist: toasted milk powder adds nutty caramel depth.\n"
    "\n"
    "Mix dry. Add eggs and milk; knead 10 min until smooth and elastic. "
    "Knead in butter, 3 min more. Rest 15 min so rings hold shape. Proof "
    "75 min at 26C until doubled. Roll 1.5 cm thick, cut 8 cm rings, proof "
    "35 min until puffy. Fry 175C, 70 sec a side, deep gold and crisp. "
    "Drain 2 min on a rack.\n"
    "\n"
    "Toppings: (A) Brown-butter miso glaze - 60 g brown butter, 40 g white "
    "miso, 120 g icing sugar, 2 tbsp milk. (B) Espresso-cinnamon sugar - "
    "100 g sugar, 1 tsp cinnamon, 1 tsp instant espresso.\n"
    "\n"
    "Tips: keep oil at 175C - cooler turns greasy, hotter browns outside, "
    "raw centre. Poke test: dough should spring back slowly, or donuts "
    "stay dense. Cool 5 min before glazing so it sets."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Mirror the bounty gate: 1-1000 chars, UTF-8, not whitespace-only."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not (1 <= len(text) <= 1000):
        raise ValueError(
            "entry must be 1-1000 characters, got %d" % len(text)
        )
    text.encode("utf-8")  # raises if not encodable
    return True


def main():
    validate(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: file must be byte-for-byte what was intended.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: file differs from intended entry")
    if written.encode("utf-8") != ENTRY.encode("utf-8"):
        raise SystemExit("read-back mismatch: bytes differ from intended entry")
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()
