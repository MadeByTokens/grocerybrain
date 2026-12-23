# Market and tech research: synthesis

Date: 2026-12-23. Full findings and most sources are in `research/raw/`. Marks: **[checked]** = re-checked at the source
while writing this; **[agent]** = from an agent's report, not re-checked. This is not legal advice.

## Recommendation
**Build a thin, bilingual web app on top of Open Food Facts and Open Prices. Do not build a new price database.**
Lead with *"what am I really paying for?"*: protein and other good things for the money, and the sugar, salt, fat and
processing that come with it. Send crowdsourced prices to Open Prices. The current design is in [PLAN.md](PLAN.md).

Why:
- "Is this sale real?" is already served in Canada. Nutrition per dollar for everyday food was not found.
- That feature needs no price history and no crowd, so the first user gets value on the first day.
- Open Prices already has the data model, API, photo proofs and moderation. It lacks Canadians, not software.

## What exists
| Project | Does | Does not | Relationship |
|---|---|---|---|
| [Lowtein](https://lowtein.com/about) [checked] | One person in Windsor, ON. Flyer prices vs StatCan averages and own weekly history (since May 2026). Free; data [CC BY 4.0](https://lowtein.com/data) | Nutrition, barcodes, regular shelf prices | **Closest in spirit. Talk first.** |
| [Project Hammer](https://www.projecthammer.org/) [checked] | Price history from big grocers' sites since Feb 2024, made to increase competition | Consumer app; mostly Toronto-area prices [agent] | **Use with credit** ([terms](https://www.projecthammer.org/methodology.html) allow any use) |
| [Open Prices](https://prices.openfoodfacts.org) [checked] | Open crowdsourced prices, ~360,000 worldwide | Only 979 in CAD, 78% from two people [agent] | **Build on it** |
| [Prix Futé](https://www.prixfute.com/en) [checked] | Quebec: scanner, basket, 12-month history "exposes fake deals" (partly paid) | Closed; Quebec only | Learn from |
| [épiceries.ca](https://epiceries.ca/developers) [checked] | Six Quebec chains, free API with history and unit price | No data licence found [agent] | Ask permission |
| [CartIQ](https://cartiq.ca/about), [Loonie](https://looniegroceries.ca), [GroceryPulse](https://grocerypulse.ca) [checked] | Flyer or website price history | Closed or unlicensed; limited items or stores | Learn from |
| [PricePer](https://priceper.ca) [checked] | Price per 25 g of protein, **for supplements** | Everyday food | Watch: could expand into our gap |
| [heisse-preise](https://github.com/badlogic/heissepreise) [checked: MIT, ~1,000 stars] | Austrian open-source price history | Canada | Reuse ideas and code |

About 25 Canadian products are listed in `research/raw/01-canadian-market.md`. Repository facts for 68 open-source
projects were re-checked against the GitHub API: `research/raw/repos-verified.csv`.

## The gap (not found in Canada)
1. Nutrition per dollar for everyday food.
2. Ingredient content against price.
3. Season, origin and price together for fresh food.
4. A national consumer app that is both open source and open data.

Scanners such as Yuka already rate food quality; ours would put quality and price together. Of the four projects closest
to us, only Open Food Facts has a phone app, and it also lets people add prices to Open Prices.

"Not found" is not "does not exist": Google Play was not searched systematically and no app was installed.

## Corrections to our starting assumptions
- **Nuggets are not mostly flour.** Canadian Nutrient File, per 100 g [checked]:
  nuggets 12.4-14.4 g protein, 16 g carbohydrate, ~52% water; raw skinless breast 22.5 g protein. Compare raw with
  raw and cooked with cooked, or the result misleads.
- **Many sales are real.** The UK regulator found 92% of ~50,000 loyalty prices were genuine discounts [agent].
  No Canadian figure was found. Show the history; do not presume a scam.
- **Transparency can backfire.** Margins or prices rose after disclosure for Chilean gasoline and Danish concrete, but
  fell for Israeli supermarkets [agent]. Serve shoppers first; think before publishing live store-level feeds.
- **Unit prices alone may not cut spending**: in an Australian experiment shoppers reinvested the savings [agent].

## What the tactics are called
Confusopoly / price obfuscation (the general strategy), shrinkflation (smaller), skimpflation (worse ingredients),
reference pricing (inflated "was" price), high-low pricing (constant sale cycles), quantity surcharge (bigger pack
costs more per unit), health halo / protein-washing, maple-washing (misleading Canadian origin).

## Support and funding
- Build something people use first, and do not depend on one sponsor. Independence is this project's main asset.
- Any sponsor should fit the independence rule.
- **Better first asks**: CIRA Net Good Grants (up to $100,000, for non-profits and similar bodies, open outputs
  required; the 2026 call ran February-March; fit and 2027 dates to be confirmed), and the Open Food Facts community.
- **Good timing**: Bill C-226 (food price transparency) is at third reading in the House [checked]; the Competition
  Bureau is examining the food supply chain, including shrinkflation, with a report due in spring 2027 [agent].
