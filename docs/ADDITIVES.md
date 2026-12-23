# Colours, flavours and preservatives

Owner's request, 2026-12-23. For packaged foods, so it arrives with barcode scanning (step 5 of the [plan](PLAN.md)).

## What to show
In plain words: "Contains 2 added colours, 1 preservative, artificial flavour", then for each one: its name, what it does,
whether it is synthetic or from a natural source, and the source and date of the information.
Optional choice, kept on the phone: "Tell me when a food contains...". Then "similar foods without it", with their prices.

## What not to say
- No "toxic", "dangerous" or red warnings. Presence is a fact; harm depends on the substance and the amount, which labels
  do not give.
- Not every additive is a worry: preservatives also prevent spoilage and waste, and some are vitamins or vinegar's acid.
- "Natural" does not mean healthier, and "no artificial colours" does not make a food healthy.
- Show the official position with its date. Example: Health Canada says evidence is
  [insufficient to show](https://www.canada.ca/en/health-canada/services/food-nutrition/food-safety/food-additives/colours.html) that
  certain synthetic colours affect children's behaviour, and that it would restrict one if a safety reason arose. Some
  published studies and other countries' decisions differ; mention that where it is documented.

## Labels in Canada
- Colours must be listed by their own name, e.g. "allura red", not just "colour"
  ([CFIA](https://inspection.canada.ca/en/food-labels/labelling/industry/food-additives)). Preservatives and other additives are
  also listed, sometimes by a group name.
- Flavours: usually only "flavour" or "artificial flavour", so we cannot say what is in them. Exact rule to be checked.
- Permitted additives: [Health Canada's list of colours](https://www.canada.ca/en/health-canada/services/food-nutrition/food-safety/food-additives/lists-permitted/3-colouring-agents.html).

## Can our data do it?
100 most-scanned Canadian products on Open Food Facts, 2026-12-23: 52 list at least one additive, 8 a colour, 5 a
preservative, 2 "artificial flavour" and 30 any flavour. Small sample of popular products; found by code number (E100s, E200s)
and simple word search, so approximate.
- Works where the ingredient text exists. Only about 18% of all Canadian products are marked ingredients-complete, so
  "We don't know" will be common. An ingredients photo is the most useful fourth photo.
- E numbers are European. Show the Canadian name first. The E number groups are only a rough guide to purpose.
- **Never say "none"** unless the ingredient list is complete; otherwise "none found in the list we have".
