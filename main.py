"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one cold brew concentrate recipe (173 characters) to
/output/entry.txt. Numbers first, in process order: exact grams and
ratio, grind size, stir and steep, filter without squeezing, exact
dilution, and the one pro secret — a weighed 0.5g of salt in the jar
cuts bitterness at 0.1% of the brew water, far below tasting salty.
"""
import os

ENTRY = (
    "100g coffee (1mm coarse)+0.5g salt+500g 20°C water (1:5) in jar; "
    "stir 10s, steep 16h. Paper-filter, never squeeze; "
    "dilute 1 part+2 parts water. Secret: salt cuts bitterness."
)

OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Deterministic: the same 173 characters on every run.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
