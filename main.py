"""Santal 33 at the Kitchen Table: a beginner's perfume recipe.

Writes one recipe text (<= 1000 characters) to /output/entry.txt.
The ingredient grams are data, not prose, so the 100 g batch total is
checked by the program itself before anything is written.
"""

import os

# (ingredient, grams) for one 100 g batch. Perfumer's ethanol is the
# base; sandalwood is the largest note, ambrox and cedar support it,
# iris and violet powder the heart, and leather, papyrus and cardamom
# stay small so none of them takes over.
INGREDIENTS = [
    ("Perfumer's ethanol (96%)", 82.0),
    ("Sandalwood oil", 6.0),
    ("Ambrox accord", 3.0),
    ("Cedarwood oil", 3.0),
    ("Iris accord", 2.0),
    ("Violet accord", 1.2),
    ("Leather accord", 1.0),
    ("Papyrus accord", 1.0),
    ("Cardamom oil", 0.8),
]

INTRO = (
    "Santal 33 at the Kitchen Table (100 g batch)\n"
    "You need a 0.1 g scale, a glass bottle and ready-made "
    "fragrance oils/accords.\n"
    "Ingredients:\n"
)

BALANCE = (
    "Total: 100.0 g. Sandalwood leads, iris softens, leather and "
    "papyrus stay dry, cardamom sparks.\n"
)

STEPS = (
    "1. Weigh the oils and accords into the bottle, then add the "
    "ethanol. Cap and shake 1 minute until clear.\n"
    "2. Label with the date. Store cool and dark; shake gently once "
    "a day for the first week.\n"
    "3. Macerate (cure) 3 weeks total, until the sharp edges fade "
    "and sandalwood turns creamy.\n"
    "4. If cloudy, pass through a coffee filter into a clean spray "
    "bottle.\n"
)

SAFETY = (
    "Patch test first: dab a little on your inner elbow, wait 24 "
    "hours, and only wear it widely if there is no itching or "
    "redness. Keep away from flames and eyes.\n"
)


def recipe() -> str:
    total = round(sum(grams for _, grams in INGREDIENTS), 1)
    assert total == 100.0, f"batch must total 100.0 g, got {total}"
    lines = [f"- {name}: {grams:.1f} g" for name, grams in INGREDIENTS]
    text = INTRO + "\n".join(lines) + "\n" + BALANCE + STEPS + SAFETY
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} characters"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe())


if __name__ == "__main__":
    main()
