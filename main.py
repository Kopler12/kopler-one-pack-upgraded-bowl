#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete upgraded instant-noodle recipe (994 characters) to
/output/entry.txt: exact amounts for the broth boost, protein, vegetables,
egg and toppings, timed cooking steps, two variations and three tips.
"""
import os

RECIPE = (
    "MIDNIGHT MISO-BUTTER BOWL \u2014 one pack of instant noodles, upgraded.\n"
    "BROTH BOOST: 1 tbsp white miso, 1 tbsp butter, 1 tsp soy sauce, 1 tsp sesame oil, "
    "1/2 tsp chilli, 1 tsp sugar, juice of 1/2 lime, 100 ml noodle water.\n"
    "PROTEIN: 2 rashers bacon, chopped. EGG: 1, soft-boiled 6 min. "
    "VEG: 4 spring onions, sliced; 1 handful spinach. "
    "TOPPINGS: 1 tbsp parmesan, 1 tsp sesame seeds.\n"
    "METHOD: 1. Boil 400 ml water; cook noodles 2 min on high, drain, keep 100 ml water. "
    "2. Same pan, medium heat: fry bacon 2 min till crisp; add 1 crushed garlic clove, 30 sec. "
    "3. Off heat, whisk all broth-boost items into the noodle water. "
    "4. Toss noodles in sauce 1 min on low heat; fold in spinach till wilted. "
    "5. Top with halved egg, bacon, spring onions, parmesan, sesame.\n"
    "VARIATIONS: 1. 6 prawns instead of bacon, fried 2 min. "
    "2. Peanut butter instead of miso + extra lime: a satay bowl.\n"
    "TIPS: 1. Never boil miso. 2. Undercook noodles 1 min; they finish in the sauce. "
    "3. Eat at once; the sauce thickens as it cools."
)


def main():
    # Gate: the sealed scorer only accepts 1-1000 UTF-8 characters.
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"recipe is {len(RECIPE)} characters, outside the 1-1000 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
