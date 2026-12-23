# Recipes and eating ideas

Owner's idea, 2026-12-23. **After the proof of concept** (step 3 of the [plan](PLAN.md)), starting with about 10 recipes.

## What makes ours different
Built from this month's cheap foods, with the cost per serving calculated from our price data, and the same plain facts as
everywhere else: protein, fibre, sugar, salt, saturated fat.

## Recipe rules
- Few ingredients, few steps, basic equipment, one step per screen, "Read it to me", and a printable version.
- Sizes for one or two people, with what to do with leftovers. Swaps shown ("no romaine? use cabbage").
- Dishes from the many cultures in Canada, not one idea of "healthy".
- **AI drafts, people cook.** A person cooks and tastes each recipe before it is published; "tasty" cannot be calculated.
  Show who tested it and when.
- Cooking temperatures and storage times come from Health Canada, never from the AI.
- Do not copy recipe text or photos from other sites. Write our own, or use openly licensed ones with credit.
- Costs say place and month, and count the amount used as well as the packages one must buy.

## Facts for each recipe
Calculated by script from weights, **never estimated by an AI**: calories, protein, fibre, total sugars, saturated fat and
sodium per serving, plus cost per serving and the cost of buying every package.

Working demo ([script](../research/analysis/recipe_facts.py)): lentil and sweet potato stew, per serving, for two people.
Average Canadian prices, October 2026. **Nobody has cooked it yet.**

| Calories | Protein | Fibre | Sugars | Saturated fat | Sodium | Cost used | All packages |
|---|---|---|---|---|---|---|---|
| 506 kcal | 22 g | 15 g | 14 g | 0.7 g | 435 mg | $1.38 | $26.10 |

- **Show rounded numbers and "about"**: brands, portions and cooking change them.
- **Total sugars** include those naturally in vegetables, fruit and milk. Say so; added sugar is often unknown.
- **Salt is the least certain**: "to taste" can change it more than all the ingredients. Always give a measured amount.
- Use raw weights with raw values. Fat left in the pan, or drained liquid, is not accounted for.
- Peeling losses in the demo are assumed (10 to 15%). Herbs, spices and salt are left out of the cost.
- A missing value makes that total "We don't know", not a lower number.
- Packaged ingredients: use Open Food Facts, or the generic food when the product is not there.

## Diets
- **Yes:** general ideas in line with [Canada's Food Guide](https://food-guide.canada.ca/en/), and simple filters: meatless, more
  protein, less salt, soft foods.
- **Only with a dietitian's review:** weekly meal plans.
- **No:** diets for weight loss or for illness (diabetes, kidney disease, swallowing problems), or for allergies. Say
  "ask your doctor, pharmacist or dietitian". A filter such as "soft foods" is a preference, not a treatment.
- Allergens: show the ingredients and "Check the label". Never say a recipe is "safe" for an allergy.

## To check first
- Whether Canada's Food Guide recipes may be reused, and under which terms. If so, start by costing those.
- A volunteer dietitian, perhaps through a university nutrition program.
