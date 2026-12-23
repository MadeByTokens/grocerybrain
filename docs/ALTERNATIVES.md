# Suggesting alternatives: seasons, events and swaps

Owner's request, 2026-12-23: suggest what to buy instead, by season or because of the economy.

## 1. Seasons: calculated from data (first version)
Tested on Statistics Canada averages, 2017 to 2026 ([script](../research/analysis/seasonality.py)). 26 of 110 foods move 15% or
more with the season. Compared with their usual level at that time:

| Food | Usually cheapest | Usually dearest |
|---|---|---|
| Strawberries | May (-24%) | December (+39%) |
| Romaine lettuce | July (-31%) | December (+19%) |
| Tomatoes | June (-17%) | January (+32%) |
| Peppers | September (-28%) | January (+14%) |
| Carrots | November (-17%) | June (+19%) |
| Sweet potatoes | December (-17%) | August (+13%) |

These held in every year of data for the foods above, nationally. So in December the app could say: *"Strawberries usually cost the most
now. Sweet potatoes usually cost the least."* This also works around the two-month delay in the averages.

**Use each province's own pattern.** The cheapest month is within one month of the national one in 78% of 260 food-province
pairs ([script](../research/analysis/seasonality_by_province.py)). Strawberries, tomatoes and potatoes agree in only 6 of 10
provinces, cucumbers in 5, oranges in 1. For basics such as milk, eggs, bread, rice and chicken breast the swing is about 5% or less:
show no season for them.

Limits: averages can shift with the mix of products sold; cheapest month is not the
same as local harvest. For local seasons use Foodland Ontario ([DATA_SOURCES.md](DATA_SOURCES.md)).

## 2. Events: "why is this expensive?" (written by people, with a source)
Prices show *that* something changed, never *why*. So a cause appears only when a named source gives it for that food.
- **Good example:** in November 2026 tomato prices were up 20.3% in a year, reported as due to poor growing conditions in
  producing countries (from search results; confirm in Statistics Canada's release before publishing).
- **Iran war, 2026:** the effect on Canadian food is indirect, through diesel and fertilizer costs rather than food imports
  ([University of Guelph](https://www.uoguelph.ca/news/archive/2026/04/will-the-iran-war-make-already-high-food-prices-worse/)).
  It presses on many foods at once, so we found no basis to blame it for one product or to name one safe swap.
- **Each note has:** the food, the period, one plain sentence, the source, and an end date after which it disappears.
- **Sources, in order:** Statistics Canada, Bank of Canada, Agriculture Canada, universities. News only if it names its source.
- Describe effects on prices only. No opinions on governments, wars or companies. No price predictions.

## 3. Swaps: "try this instead"
- Swap only within groups people cook the same way, e.g. salad vegetables, cooking vegetables, fruit, meats, dried beans.
  A person writes the groups; the computer ranks them.
- Suggest a swap when it costs clearly less for the same amount *and* is not worse on the official "high in" limits.
- Say why in one line: "Cabbage costs less than romaine right now, and also works in salads."
- At most two suggestions, never pushy, and always fine to ignore. Budgets, culture, teeth, diets and time to cook all matter.
- No medical claims; "Check the label" as everywhere.

## Traceability
Seasonal numbers link to the script and data date. Event notes link to their source and author. Old notes stay in history.
