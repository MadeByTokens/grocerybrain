# Status and handoff

Last updated 2026-12-24. **Read this first when picking the work up again**, then [PLAN.md](PLAN.md).

## Where we are
- Steps done: market research, plan, and step 1 (data check, [report](STEP1_REPORT.md)).
- The project has two parts joined by a [data contract](../contract/README.md): [frontend](../frontend/README.md) and
  [backend](../backend/README.md). The website has 106 foods in 17 sections and covers all 61
  foods of the National Nutritious Food Basket (`python3 backend/scripts/catalog.py` checks it).
- Test site: <https://www.madebytokens.com/grocerybrain/>, hidden from search engines while it is a test. Every push to `main` that
  changes `frontend/` publishes it.
- The history before the public version is kept in `private/` on the maintainer's computer, out of git: **needs a backup**.
- **Next: 3 to 5 older people try the website** on a phone.

- **Live, the owner is trying it:** types and brands for bread, yogurt, pasta, peanut butter and
  nuggets, and types of apples ([HELPFUL_EXTRAS.md](HELPFUL_EXTRAS.md)).
- **Next, if the owner says yes:** the same for more foods, by adding rules to `backend/types.json`.

## The website so far
Pick a province and a food; see the average price, compare a price you see, what you get for $1, price history, foods usually
cheaper this month, the "wrong price at the till" card, a comparison of any two packs (sauce left out), tips on what to watch for, and, only on the phone: saved prices, a kitchen check, a shopping list, and "I'm buying it". Still missing: French, swaps, printable sheets, the
"high in" limits, the lessons, a recorded voice. Not tested yet: real phones, screen readers. Without a signal, the app and foods
already opened work; other foods do not.

## Facts that shape everything
- Basic foods are ready. Packaged foods lack nutrition in 28 to 50% of cases, so they start as a checked list.
- Averages give the price level; the CPI gives movement. Seasons are calculated per province, and not shown for basics with
  little swing.
- "Usual price" from Project Hammer works, for online prices around Toronto. 81% of sales look genuine by our 50% rule.
- Facts with source, place and date; never "fake", "good deal" or a health score.
- Raw data stays private and out of git (`data/raw/`, about 1 GB, on one computer only: **needs a backup**).

## Pick up here (left on 2026-12-24)
- **Store price trial (private):** switched local `backend/stores/watchlist.csv` (gitignored; template in `watchlist.example.csv`) to Ottawa (10 FreshCo, 10 Sobeys, 1 Loblaws) and saved 21 Ottawa prices (31 total in `data/raw/store-prices/prices.csv`). Built a local unpacked Chrome extension in `backend/stores/extension/` (runner tab with store picker, per-row selection, diagnostics, watchlist editor, and Walmart auto-find with confirmation). See [NOTES.md](../backend/stores/NOTES.md) and [skill](../backend/skills/collect-store-prices/SKILL.md). Nothing collected is published.
- **Next: dated prices by shop on each item** (usual, lowest in 12 months, how often). The data is good enough, except Sobeys: see the end of [DATA_SOURCES.md](DATA_SOURCES.md).
- Flyer prices need a weekly update, or their box disappears. It is still done by hand.
- The owner tries types and brands on a phone. Most important: does "Add the price you saw" open Open Prices with the product filled
  in after signing in? We only read that in their code.
- Project Hammer's prices store by store are now public on the test site, with credit. Suggested: tell them. Draft offered, not written.
- Run `python3 backend/scripts/fetch_products.py` again: the yogurt list and part of the peanut butter list did not answer. Then
  rebuild (see the [update skill](../backend/skills/update-grocery-data/SKILL.md)).
- Ideas waiting for a yes: more foods with brands (cheese, crackers), a "Canada" challenge at Open Prices.
- On hold: the barcode scanner. Ask the owner before each push.

## Waiting for the owner
1. Try the website and say what to change.
2. Who are the 3 to 5 older testers?
3. Whether to buy `grocerybrain.ca`. (Name and logo are chosen: [NAME.md](NAME.md).)
4. Whether to draft messages to Lowtein, Project Hammer and Open Prices. Nothing has been sent.

## Known gaps
- Fresh spinach, white fish, oats, ground turkey, beef round roasts and dinner rolls have only online prices, mostly around Toronto, so the kitchen check cannot use them.
- Legal points come from one research report: get a lawyer's view. Quebec's privacy law is unresolved.
- Swap groups, printable sheets, French texts and the "high in" limits are not made yet.
- Not tested: other cities, in-store against online prices, whether people understand the wording.
