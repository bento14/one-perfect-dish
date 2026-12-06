"""One Perfect Dish: Ayam Betutu (Balinese slow-roasted spiced chicken).

Writes one concrete Indonesian recipe to /output/entry.txt: the dish,
its ingredients with amounts, and clear steps a home cook can follow.
"""

from pathlib import Path

RECIPE = """AYAM BETUTU - Bali's slow-roasted chicken in spice paste (serves 4)

Ingredients: 1 whole chicken (1.4 kg); 8 shallots, 6 garlic cloves,
5 red chillies, 3 cm ginger, 3 cm galangal, 3 cm fresh turmeric,
2 stalks lemongrass, 4 candlenuts, 1 tsp shrimp paste, 1 tsp coriander,
1/2 tsp black pepper, 2 tsp salt, 1 tbsp palm sugar, 3 kaffir lime
leaves, 2 bay leaves, 2 tbsp coconut oil, banana leaf for wrapping.

Pound everything except the chicken and banana leaf into a smooth,
golden paste. Rub it over the bird and inside the cavity; rest
30 minutes so the spices sink in. Wrap tightly in banana leaf, then
foil, the way Balinese kitchens seal in the steam. Roast at 160°C
for 2 hours, until the meat falls off the bone and the juices run
clear. Rest 10 minutes. Unwrap at the table: smoke, lemongrass and
turmeric rise off the leaf, and the flesh turns saffron-gold,
shredding at a touch. Carve, spoon the dark, oily paste over each
piece, and serve with warm rice and sambal matah."""

assert 1 <= len(RECIPE) <= 1000, f"entry must be 1-1000 chars, got {len(RECIPE)}"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(RECIPE, encoding="utf-8")
print(f"wrote {len(RECIPE)} characters to {out}")
