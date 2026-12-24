# Decisions and corrections

Newest last. "Owner" = decided or asked for by the project owner. "Proposed" = in the plan, open to change.

## Decisions (all 2026-12-23)
| # | Decision | By | Why |
|---|---|---|---|
| 1 | Not for profit, for Canadians, hosted on Cloudflare | Owner | Owner already uses it; the free plan is enough |
| 2 | Build on Open Food Facts and other open projects, with credit | Owner | They have data and tools; they lack an easy view for Canadians |
| 3 | Show nutrition value and also sugar, salt, fat, processing, additives | Owner | People worry about both sides |
| 4 | Every fact keeps its source and history; companies may contribute but are labelled | Owner | Trust |
| 5 | Design first for older people and people who find apps hard | Owner | They gain most and are served least |
| 6 | Static data only for the proof of concept; calculate offline | Owner | No server, cost or user data |
| 7 | Contributions by photo (front, barcode, price tag) through familiar tools | Owner | Lowest effort for people |
| 8 | An agent skill for volunteers, starting with their own receipts and photos | Owner / proposed limits | Collecting from store sites carries legal risk |
| 9 | Launch without photos; pilot them after | Proposed | Avoids most privacy and legal risk at first |
| 10 | Test email against one "Send" button | Proposed | A web page cannot pre-fill the address and attach photos together |
| 11 | Facts, never verdicts such as "fake sale" or one health score | Proposed | Accuracy and liability |
| 12 | CPI for movement, average prices for level | Proposed | Statistics Canada's own guidance |
| 13 | Suggest alternatives by season and economic events | Owner | Helps people act, not just compare |
| 14 | Seasons are calculated; causes need a named source | Proposed | Prices alone cannot show why they moved |
| 15 | Update daily to every two weeks, never live; do heavy work offline | Owner | Allows richer features at no running cost |
| 16 | Offer healthy, tasty, low-cost recipes, helped by AI agents | Owner | Turns price facts into meals |
| 17 | People cook-test recipes; no medical or weight-loss diets | Proposed | Safety and trust |
| 18 | Add six helpful extras, wrong-price card and lessons first | Owner | Useful even without price data |
| 19 | Packaged foods start as a checked list, after basic foods | Proposed | Step 1: nutrition missing for 28 to 50% of them |
| 20 | Collected raw data stays private; only our own results are published | Owner | It is for research and tests |
| 21 | Host on GitHub Pages under MadeByTokens, not Cloudflare (replaces that part of 1) | Owner | 100% open source; raw data still stays private |
| 22 | Working name: Grocery Brain | Owner | About more than price; no conflict found: [NAME.md](NAME.md) |
| 23 | Logo: smiling brain in a shopping cart | Owner | Chosen from six ideas: [NAME.md](NAME.md) |
| 24 | Two parts, frontend and backend, joined only by a versioned data format | Owner | New data plugs in without code changes: [contract](../contract/README.md) |
| 25 | Personal data stays in the browser, saved only when the person presses Save | Owner | Private and needs no server: [extras](HELPFUL_EXTRAS.md) |
| 26 | Before testing with people, add only what helps judge a price | Owner | Avoids feature creep |
| 27 | Kitchen check, shopping list and buying are one circle; stock is estimated, never typed in as an inventory | Owner | Making a list is checking what you have: [extras](HELPFUL_EXTRAS.md) |
| 28 | One table, `backend/foods.csv`, defines all foods; value for $1 is left out when peel, bones or liquid make it unclear | Proposed | One line adds a food; no misleading numbers |
| 29 | Code under AGPL-3.0; data keeps its sources' licences | Owner | Changed public versions must stay open too |
| 30 | The public repository starts with one clean commit; test site hidden from search engines | Owner | Early notes stay private; a real launch needs French |
| 31 | Types and brands for packaged food, one file per source, joined by barcode | Owner | Nutrition cannot be compared without them; each source has its own licence |
| 32 | Open Food Facts is the main source for products, and we send people there to add prices and labels | Owner | Do not redo their work; what people add helps everyone |
| 33 | Cover Health Canada's National Nutritious Food Basket (2019), checked by a test; sections like a supermarket's aisles | Owner asked for a standard basket and aisles; this list and these sections are proposed | An official list, not our taste: [source](https://www.canada.ca/en/health-canada/services/food-nutrition/food-nutrition-surveillance/national-nutritious-food-basket/contents.html), read 2026-12-24 |
| 34 | Food without an official average price (fresh spinach, white fish, oats, ground turkey, beef round roast, dinner rolls) shows usual online store prices by type | Proposed | Better than leaving it out; the page says where the prices come from |
| 35 | When Statistics Canada has an average for a food, every type, brand and product page of it shows that average, in the same unit. When it has none, the page says so | Owner | People need the average to judge one brand's price |
| 36 | The item is the centre: each has its dated prices from every source, each with its label, never blended into one number | Owner | Stores differ item by item, so people track the item and choose for themselves |
| 37 | When a food has no shop prices, the averages of the past 12 months are the guide, as lowest, highest and a list by month, with Statistics Canada's caution in plain words. Price change over time still comes from the CPI | Owner | For most foods the average is the only price we have |
| 38 | Show Lowtein's flyer prices beside the average for one week, then hide them; link to Flipp for the newest flyers, without copying its data | Owner | Promotions are only useful while they last |
| 39 | Collect store prices with an agent and a browser, not a fully automatic crawler: the agent finds its way, one script checks and saves. Light and honest: no hiding, stop at any block. Private trial with IGA, Sobeys, FreshCo | Owner (the agent idea); limits proposed | Automatic collectors break when a site changes |

## Corrections to things said earlier
- **Project Hammer does state terms.** We first noted "no licence, ask permission". Its
  [methodology page](https://www.projecthammer.org/methodology.html) says "You can use this data for whatever purposes you
  want", and asks non-profit users to mention it (and for-profit users not to). It is not a formal open licence, and the
  prices were collected from store websites, so keep it separate. Writing to the author is courtesy, not a condition.
- **Average prices are not a price history.** Statistics Canada says they "should not be used as a representative measure
  of pure price change through time". Use the CPI for that.
- **Nuggets are not mostly flour.** About 16% carbohydrate, 12-14% protein and 52% water.
- **R2 storage is not card-free:** it needs a checkout subscription and bills over the free amount.
