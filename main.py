import os

ENTRY = 'Pandan Coconut Donuts, Salted Gula Melaka Glaze (10)\nDough: 300g bread flour, 40g sugar, 5g instant yeast, 6g salt, 1 egg (50g), 140ml warm coconut milk (40C), 1 tsp pandan extract, 40g soft butter.\n1. Whisk flour, sugar, yeast, salt. Add egg, coconut milk, pandan; mix to a shaggy dough, rest 10 min.\n2. Knead in butter gradually, then 8-10 min more, until smooth, elastic, stretching thin without tearing.\n3. Cover; proof warm 60-75 min, until doubled.\n4. Roll to 12mm on a floured bench. Cut ten 8cm rounds (reroll scraps once), poke 2.5cm holes. On floured parchment, cover, proof 25-30 min, until puffy and a fingertip dent springs back slowly.\n5. Heat 1L neutral oil to 175C/350F. Fry 3 at a time, 60-90 seconds per side, deep golden. Drain on a rack 5 min.\nGlaze: whisk 120g icing sugar, 1 tbsp warm coconut milk, 1 tbsp melted gula melaka (or dark brown sugar), 1/4 tsp salt, until it ribbons. Dip warm donuts; shower with 30g toasted desiccated coconut. Eat within 2 hours.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
