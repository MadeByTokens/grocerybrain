"""Demo: nutrition and cost per serving of a recipe, from open data.  Not a tested recipe: nobody has cooked it.

Nutrition: Canadian Nutrient File API (raw ingredients, per 100 g).
Cost: Statistics Canada 18-10-0245-01, Canada average, October 2026.
Run: python3 -I research/analysis/recipe_facts.py
"""
import json, time, urllib.request
API = "https://food-nutrition.canada.ca/api/canadian-nutrient-file/nutrientamount/?lang=en&type=json&id="
WANT = {"Energy (kcal)": "kcal", "Protein": "protein g", "Fibre, total dietary": "fibre g", "Sugars, total": "sugars g",
        "Fatty acids, saturated, total": "sat fat g", "Sodium, Na": "sodium mg"}
SERVINGS = 2
# name: (nutrient file code, grams eaten, share left after peeling [assumed], price $, package grams)
R = {"dried lentils": (3392, 150, 1.0, 3.60, 900), "sweet potato": (2240, 300, .85, 3.85, 1000),
     "carrots": (2380, 150, .9, 3.25, 1360), "onion": (2401, 100, .9, 4.35, 1360),
     "canola oil": (451, 14, 1.0, 11.05, 3000 * .92)}     # 0.92 g/mL
SALT_G = 1.5                                               # about 1/4 teaspoon; 39.3% sodium; cost ignored
tot = dict.fromkeys(WANT.values(), 0.0); cost = basket = 0.0; missing = []
for name, (code, g, keep, price, pack) in R.items():
    rows = {r["nutrient_web_name"]: r["nutrient_value"] for r in json.load(urllib.request.urlopen(API + str(code), timeout=30))}
    for k, v in WANT.items():
        if k in rows: tot[v] += rows[k] * g / 100
        else: missing.append((name, k))
    cost += price * (g / keep) / pack; basket += price; time.sleep(.3)
tot["sodium mg"] += SALT_G * 1000 * .393
print("per serving:", {k: round(v / SERVINGS, 1) for k, v in tot.items()}, "| cost $%.2f" % (cost / SERVINGS))
print("buying every package: $%.2f" % basket, "| missing values:", missing or "none")
