"""Dark Velvet Noir: a small-batch perfume recipe entry.

Writes the recipe to entry.txt in the chosen output directory. Standard library
only, no network, deterministic output.
"""

import os
from pathlib import Path

ENTRY = """Dark Velvet Noir - Inspired-by Black Opium Perfume (30 g batch)

An original recipe, not a proprietary formula: bitter black coffee
cut through bourbon vanilla, lit by white florals - deep gourmand,
never a cafe.

Ingredients (grams, 0.01 g scale):
Perfumer's alcohol (190 proof): 20.40
Iso E Super: 2.10
Coffee bean CO2 extract: 1.80
Vanilla absolute: 1.50
Patchouli essential oil: 1.20
Jasmine grandiflorum absolute: 1.00
Orange blossom absolute: 0.90
Pear accord: 0.60
Pink pepper essential oil: 0.30
Cedarwood essential oil: 0.20

Method: Weigh into a sterile amber bottle, base first (patchouli,
cedar, vanilla), then florals, then coffee, pear, pink pepper;
alcohol last. Cap, swirl 2 minutes until absolutes dissolve.
Macerate cool and dark 4-6 weeks, swirling weekly; chill overnight
and coffee-filter if hazy. Rest 48 hours before first wear.

Safety: Patch-test one drop on the inner wrist; wait 24 hours and
stop if irritation occurs. Keep from eyes, flames and children.
"""

def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    assert len(ENTRY) <= 1000, len(ENTRY)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt written ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
