# Step 1 report: is the data good enough?

2026-12-23. Scripts and stored results: [data/README.md](../data/README.md). Problems met:
[NOTEBOOK.md](../research/analysis/NOTEBOOK.md).

## Answer
**Yes for basic foods. Yes for "real usual price", mostly in Toronto. Not yet for packaged foods in general.**

| Question | Result | Verdict |
|---|---|---|
| Price history for 10 staples | 9 of 10, monthly since January 2017, by province | Ready |
| Nutrition for 10 staples | 10 of 10, nothing missing | Ready |
| Seasons | Clear for much of the produce; use each province's own pattern | Ready |
| Usual price and sale frequency | Works for about 62,000 products at 7 online stores, mostly Toronto | Ready, with that label |
| Nutrition for common packaged foods | 43 of 60 (72%; likely 59 to 81%) | Borderline |
| Nutrition for any packaged food | 15 of 30 (50%; likely 33 to 67%) | Not enough |
| Ingredients (for additives) | 25 of 60 common, 12 of 30 any (about 40%) | Not enough |
| Package size | Store data gives it, and agrees with Open Food Facts in 26 of 28 checks | Ready |

Our rule was to rethink if more than about 1 in 4 packaged foods lacked size or nutrition. Common foods miss it slightly (28%) and
the wider range clearly (50%). The sample is small and includes a few items that need no nutrition label.

## What sales look like
In the last year, 185,000 sale starts with enough earlier data. In the 90 days before, the "old price" had been charged:
at least half the days in 81% of sales; under a quarter of the days in 6%. In 8% the sale price was no better than usual.
Example: a 200 g instant coffee was "on sale" 149 of 169 days from July 2, 2026. Its $12.99 "old price" applied on 20 of
those days; the usual price was $9.99.

## What this changes
1. **Basic foods first**, as planned. They need no packaged-food database.
2. **Packaged foods as a checked list**, starting with those that already have nutrition, instead of "scan anything".
3. **Label photos are the most valuable contribution**: nutrition and ingredients are the real gap. Send them to Open Food Facts.
4. **"Usual price" can come early** as a Toronto feature, clearly labelled, showing facts and counts only.
5. Additives wait until enough ingredient lists exist.

## Not tested
Other cities, in-store against online prices, Walmart, French product names, and whether people understand the wording.
The last one is step 2.
