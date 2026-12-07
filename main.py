"""One perfect Indonesian dish: sambal tempeh, written for a home cook.

This script stores a single concrete recipe — dish, ingredients with
amounts, and a short method — and saves it to /output/entry.txt. The recipe
is kept under the bounty ceiling of 1000 characters; the guard below refuses
to write anything empty or over that limit, so a mistake in the text fails
loudly here instead of at judging time. The file is UTF-8, no trailing
newline, and the recipe reads top to bottom: dish, ingredients, then method.
"""

import os

RECIPE_TEXT = (
    "Sambal Tempeh — serves two. Fry 200g of sliced tempeh until golden "
    "and crisp, then simmer it for five minutes in two tablespoons of "
    "sambal, one tablespoon of kecap manis, one teaspoon of tamarind "
    "paste and a pinch of salt. Serve hot over steamed rice."
)

if len(RECIPE_TEXT) > 1000 or not RECIPE_TEXT.strip():
    raise SystemExit(
        "recipe is %d characters; it must be non-empty and at most 1000"
        % len(RECIPE_TEXT)
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as target:
    target.write(RECIPE_TEXT)
