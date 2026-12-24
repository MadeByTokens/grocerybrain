# Helpful extras

Agreed by the owner on 2026-12-23, in this order. Test for any new idea: does it save people money or stress, and can we do
it with what we already have? Until 3 to 5 older people have tried the site, build only what helps someone judge a price;
everything else is written down here and waits.

## First version
1. **"The price was wrong at the till."** A large-print card to show the cashier, on screen and on paper.
   - Stores that joined the voluntary [Scanner Price Accuracy Code](https://www.moneysense.ca/spend/shopping/scanner-price-accuracy-code/):
     if an item scans above its shelf price it is free under $10, or $10 off above that. Not for items sold by weight or with
     their own price sticker.
   - Quebec: a legal policy with a $15 limit
     ([OPC](https://www.opc.gouv.qc.ca/en/consumer/topic/price-discount/store/higher-price/price-accuracy-policy)).
   - Checked 2026-12-23: Quebec's $15 rule and exceptions at the OPC, and the $10 rule at the
     [Competition Bureau](https://competition-bureau.canada.ca/en/node/131) (page dated 2022). Still to confirm before publishing:
     the Code's current text and list of stores (the Retail Council page blocks our checker), and complaint contacts.
2. **"Don't get fooled": two or three one-minute lessons.** Shrinking packages, "2 for $7", bigger packs that cost more.
   Made-up products, no brand names. Also printable.

## Built
**Prices I've seen** (owner's idea, 2026-12-23). After comparing, the person may save the price and the store. The food page then
shows their last prices and the lowest one. Only on the phone (`frontend/mine.js`), never automatic, with delete, save a copy
and bring back a copy. Phones can erase it, and all sites under one `github.io` address share storage: our own address is safer.

**Kitchen, list and buying as one circle** (owner's idea, 2026-12-23: making a shopping list *is* checking what you have).
1. *Kitchen check*, one question per screen: "Do you have butter?" Enough, a little, none, or we don't buy this. Each tap updates
   the kitchen and the list together.
2. *Shopping list*: from the check, typed, or pasted. Things we have no data about are welcome too.
3. *"I'm buying it"*, after comparing a price: how many, best before date (optional), how long one pack lasts (asked once). It
   says how many weeks you would have, and warns if you would probably finish after the date. Then it updates everything.
4. *My kitchen*: a guess of what is left, always with "probably", and what to use first.

How it guesses: stock goes down by itself at the family's rate, earliest date first, frozen food last. Unknown rate: nothing goes
down. Answers a week or more apart correct the rate ([kitchen.js](../frontend/kitchen.js), with tests). Best before wording follows the
[CFIA](https://inspection.canada.ca/en/food-labels/labelling/consumers/date-labels-food): quality, not safety, unopened only.
It never tells anyone to throw food out.

**Keep it small:** no categories, shelves, barcodes, reminders or family accounts. This also replaces "My usual foods".

*Not built:* the waste rule. **If a price is 20% lower, the saving is gone once more than 20% is thrown away.** (Paying 1-d and using a
share 1-w costs (1-d)/(1-w) per pack used, below 1 only when w < d.)

*Weight against pieces* (owner, 2026-12-23): food is sold by the kg but eaten by the slice or piece. We never ask for slices: "How long
will this last at your home?" covers every way of counting. Food sold by weight is entered in kg or lb, and once we know the pace,
the app says how much to buy for one or two weeks.

## Done: "Compare two packs"
From the owner's nuggets-with-dip example. Works for any product, with no data from us; nothing is saved.
- For each pack: price, amount, and whether the amount includes something else, like sauce.
- Answer: price per 100 g (or 100 ml) of the food, side by side. Within 5% is "about the same".
- If the label does not say how much is sauce, we say so. The price of the food alone is then at least the price of the whole
  pack, so sometimes we can still tell which costs less; otherwise we say "We can't tell".
- We never say why a company does it: we can't know.
- It also handles "3 for $5", and reminds people that price is not everything.
- **Label rules** ([CFIA, net quantity](https://inspection.canada.ca/en/food-labels/labelling/industry/net-quantity), page dated
  2026-02-13, read 2026-12-23): when two foods sold together are each completely labelled, the amount of each must be shown.
  When they are not, one combined amount is allowed. A solid with a liquid may show the combined weight, or the weight of the
  solid and the volume of the liquid. So an unknown sauce amount is a normal case, not an error.

## Done: "What to watch for"
One tip on size and price, which leads to "Compare two packs", one on pounds and kilograms, and four on what the price can't show: changed recipes, "made with
real ...", "multigrain" and "whole wheat", and water added to meat. A low price per kg can also mean a lower-quality food, so a
price tool alone could mislead. Sources, and the tips left out: [WATCH_OUT.md](WATCH_OUT.md).

## Next, proposed
**"My portions"**, only if testers want it: the person names their own unit ("1 kg is about 8 pieces") and sees amounts in it.

## Next
3. **How long does it keep?** Storage and freezing times for food without a date, from Health Canada or CFIA only.
5. **Help for someone you care for.** Prepare a short list, then print it or share it as a link. No names in the link.
6. **Monthly public report.** What got smaller, dearer, or is in season, for local news, seniors' groups and food banks.

## Done: "Which kind?" (from the owner: apple prices vary by variety and origin)
Six foods say "This average mixes all kinds" (`backend/kinds.json`); only apples say which cost more, because only apples were
measured. When saving a price of any food, people can write the kind, such as "Honeycrisp, Ontario, loose". Their lowest price is
then shown for each kind. Later, if testers want it: a price for each variety, which needs more data.

Statistics Canada has one price for all apples. What we measured on 2026-12-23 ([script](../research/analysis/apple_kinds.py)):
- **Variety matters.** Loose, for 1 kg: about $5.50 (Ambrosia, Cortland, Empire) to $8.80 (Honeycrisp). Online shelf prices of the
  chains in Project Hammer, middle value over a year; only 3 to 8 products for each variety, so rough.
- **Bags matter as much.** Cheaper for 1 kg than loose in 11 of 12 varieties, for example McIntosh $4.40 against $6.60.
- **Origin: no clear answer.** Wholesale prices, same week, city and variety, 74 pairs: US apples were 25% dearer at the middle, but
  the middle half ran from 17% cheaper to 63% dearer. Western cities only. Do not show an origin effect.
- Do not turn these into "the average Honeycrisp price in Ontario": the sources and methods differ from Statistics Canada's.

## Done, not published yet: types and brands
The owner's point: without types and brands, comparing packaged food (price and nutrition) is almost useless.
- **Screens:** food, then type, then product; two products side by side (price, sugar, salt, fibre, protein for the same 100 g, then
  the same in words, never "better"); a product against a pack at home, with its label typed into "Compare two packs".
- **How it works:** start from products with a store price, then ask Open Food Facts for those barcodes, 100 at a time. That found a
  label for 195 of 225 breads, against 36 when we started from their bread category. So any food with barcodes can be added: write
  its rules in `backend/types.json` and run the steps in the
  [update skill](../backend/skills/update-grocery-data/SKILL.md).
- **Size, 2026-12-23:** 1,329 products: 277 breads, 371 yogurts, 390 pastas, 159 peanut butters, 132 nuggets, and 12 types of apples.
  1,185 have a label. Some are only at Open Food Facts, with no price yet (Kirkland, Compliments). Its yogurt catalogue and the last
  peanut butter pages did not answer that day: run `fetch_products.py` again.
- **Open Food Facts first** (the owner's goal: use it as much as possible, and send people there). Each product says that we depend
  on it and links to "Add the price you saw" and "See or fix the label". When a label is missing, or a number looks wrong, the page
  says so and asks for help. "Help improve prices and labels" explains the account, and that photos and usernames are public.
- **Prices:** Project Hammer: per store, the middle price of the last 90 days. Open Prices: each price as seen, with store, city
  and day, never as an average. Loose apples: middle price for 1 kg by type, when at least 3 stores have it.
- **Checks on labels:** left out when calories do not fit fat, carbohydrate and protein, when the parts pass 100 g, or when sugar is
  more than all carbohydrate. Numbers too low for that food are dropped,
  with limits per food in `types.json` (a bread with 0.3 mg of sodium, a peanut butter with no protein; but plain pasta has almost
  no sodium).
- **Limits:** prices are online and mostly from around Toronto. Types come from words in the name, so some are in the wrong one.
  Numbers rounded on the label for a small serving are rough for 100 g. Loblaws, Walmart and Voilà lack many barcodes.
- **Not planned:** sending prices from inside our app: it would need people's passwords or keys, and moderation.
- **To ask Open Prices:** a "Canada" challenge (only their admins create them), and tell them how we use their data.

## On hold: scan a barcode
Paused by the owner on 2026-12-23. What we know so far:
- **Use:** the barcode is the product's unique number. The person names it once; later scans bring back their saved prices and the
  size, in "Compare", "I'm buying it" and "My kitchen". Kept on the phone only.
- **Reading it:** use the browser's `BarcodeDetector` where it exists (Chrome on Android; off by default on iPhone), and a small
  reader of our own elsewhere, loaded only on "Scan". Fallback: ZBar, 177 KB compressed (ZXing: 414 KB; all our JavaScript: 19 KB).
  Typing the number must always work. The camera needs an https address.
- **No Rust or WebAssembly rewrite:** the app shows text and does small sums, so it would not feel faster, and it adds a build step.
- **Price:** barcodes usually do not hold it, so people type it. Food weighed in store often has a code starting with 2 that can
  include the price, but each store chooses the format. Reading printed prices needs a big library and could pick the wrong number.
- **Not asked live:** Open Food Facts would receive every scanned code, against our privacy promise, unless the person agrees.
- **First step when we resume:** photos of about 10 shelf tags with their products, and 3 or 4 weighed-food labels, from two or
  three chains, to see whether tags use the product's barcode. Then a scanner test page on real phones.

## Later
More languages, checked by native speakers. Links to local help such as food banks and 211.

## Not planned
Chatbot, points and badges, social features, price predictions, online ordering: they add confusion, cost or risk, and others
already do several of them.
