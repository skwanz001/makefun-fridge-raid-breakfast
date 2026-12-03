"""Fridge Raid Breakfast entry: writes the recipe to /output/entry.txt.

Stdlib only. Deterministic: the same text on every run.
"""

import os

RECIPE = """THE GOLDEN FRIDGE-RAID SCRAMBLE
For the morning you wake up hungry, broke, and ten minutes from class. One pan, no chopping, no mercy for the sad veg at the back of the freezer.

YOU NEED (serves 1):
- 3 eggs
- 1 big handful frozen mixed veg (~100 g)
- 1 slice bread
- 2 tbsp yogurt, any kind
- 1 tsp butter or oil; salt, pepper, paprika

DO THIS:
1. Heat the pan on medium with the butter. Tip in the frozen veg and fry 2 min, until it stops steaming.
2. Beat the eggs with a pinch of salt. Pour over the veg.
3. Stir slowly until just set and golden, about 2 min. Kill the heat while it is still glossy.
4. Toast the bread in the same pan while the eggs rest, 1 min a side.
5. Plate up, dollop the yogurt on top, dust with paprika and pepper.

~25 g protein per serving. Hot salty eggs, cool tangy yogurt, smoky paprika. Eat standing up in the kitchen, like a champion.
"""


def main() -> None:
    # Gate check, same as the sealed scorer: UTF-8 text, 1-1000 chars.
    text = RECIPE
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    text.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
