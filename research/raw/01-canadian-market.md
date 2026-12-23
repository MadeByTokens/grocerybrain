# Canadian grocery value products (research date: 2026-12-23)

Tags: no tag = primary page or store listing opened/queried; [snippet] = search result only; [memory] = not verified.
"Alive" = app updated or site data dated in late 2026. App Store data comes from the iTunes search/lookup API (ca storefront), under `https://apps.apple.com/ca/app/id<ID>`.
Feature claims are mostly the vendor's own. No app was installed or tested.

## Summary
- The space is crowded, with many launches in 2026. Unit price, price history and "is this sale real?" are each already offered by several free products.
- Most are young, short on history, partial in coverage (a few banners, one province, or flyers only), closed source, and depend on scraping or flyers.
- Not found anywhere for Canada: nutrition per dollar across ordinary groceries, or ingredient content weighed against price.
- Open, crowdsourced shelf prices barely exist here: Open Prices had 979 CAD prices.

## 1. Price history, fake-sale detection, unit price

| Product | Owner; price; platforms | Status | Data | Offers | Main weakness |
|---|---|---|---|---|---|
| [Prix Futé](https://www.prixfute.com/en) | Innovel Studio; free, Futé+ $7.99/mo or $69.99/yr; iOS, Android; FR/EN/ES | Alive (app upd 2026-09-06; 2 iOS ratings) | Own collection (method not stated) plus community reports | 10.7-13.5M prices (page figures differ), ~1,000+ stores; barcode scan; basket; 12-month history "exposes fake deals" (the free/paid split of history reads inconsistently); crowdsourced price and stock reports | Quebec only; closed |
| [CartIQ](https://cartiq.ca/about) | "A MarketingLabs.ca project"; free; web | Alive (flyers of Dec 23) | Flyers, 30+ chains | Weekly staple price history per city since 2026-05-29; cheapest chain ([guide](https://cartiq.ca/weekly/best-grocery-flyer-apps-canada), checked 2026-11-11) | Flyer prices and ~20 staples only; 7 cities ranked |
| [GroceryPulse](https://grocerypulse.ca/city/toronto) | Unnamed publisher (London, ON address); free site and API, B2B data plans; web EN/FR | Alive (data to 2026-12-17/23) | Public retailer websites, weekly; 22 banners, 146 stores | 50-item basket, item history, unit-price calculator, weekly alerts, [shrinkflation tracker](https://grocerypulse.ca/shrinkflation) | Fixed 50 items; no Walmart shrink data, no Costco; a price index more than a shopping tool |
| [Loonie Groceries](https://looniegroceries.ca) ([repo](https://github.com/Ayaan2266/grocery-tracker)) | Individual; free; web | Alive (repo pushed 2026-12-21) | Nightly scrape, 10 stores | 89k products, 5M observations, 94 days; graphs and "good or typical" verdict; basket | Loblaw banners only, mostly GTA; no licence found |
| [Nedan](https://apps.apple.com/ca/app/id6839831177) | Kaspar Wetsch; free; iOS | Alive (launched 2026-11-29; 1 rating) | Flyer and shelf prices, 13 regions | Unit price; separates flyer from regular price; flags 90-day lows "when we have the history" | Very new, little history; iOS only |
| [LVA](https://apps.apple.com/ca/app/id6779314843) | Quebec numbered company; free tier, $13/mo or $108/yr; iOS | Alive (upd 2026-12-16; 6 ratings) | Not stated | "Real" % off regular price, grocery and pharmacy | Method for "regular price" not disclosed |
| [SAVR](https://apps.apple.com/ca/app/id6783386543) | Dep Lane Technologies; free download; iOS (FR/EN) | Alive (launched 2026-08; upd 2026-12-19; 13 ratings) | Regular and flyer prices | Basket compare, multi-store route, "deal ratings" | Basis of rating unknown |
| [PriceGoose](https://apps.apple.com/ca/app/id6804120078) | Alessio Symons; free; iOS | Alive (launched 2026-08; upd 2026-12-21; 41 ratings) | Not stated | Barcode to nearby prices, sort by unit price, list pricing | No history claim seen |
| [PricePer](https://priceper.ca) | Daniel Hyde; free, affiliate links; web, iOS | Alive (launched 2026-12-13; prices dated 12-23) | Retailer offers; 168-177 stores; Costco partly estimated | Cost per useful unit, incl. per 25 g protein (protein powder); "verified drops"; shrinkflation watch | Household/health categories and supplements, not fresh or staple food |
| [Gofer.run](https://gofer.run) | One Red Maple, North Bay ON; free; iOS, Android; English | Alive (upd 2026-10-21; 238 ratings) ([Retail Insider, 2026-03-10](https://retail-insider.com/retail-insider/retailer-news/2026/03/canadian-tech-company-launches-the-trivago-of-groceries-app/)) | Shelf and flyer prices; method not stated | Cheapest basket, unit price per 100 g/mL, photo search, Canadian-product icon | No history or sale check seen |
| [Deal Dish](https://dealdish.ca) | Kai Ohno; free with weekly limits, Pro $3.99/mo or $34.99/yr; iOS, Android; FR/EN | Alive (upd 2026-12-19; 71 ratings) | Flyers, 35 banners, 3,500+ stores | Compare, barcode, recipes from sales | Trusts the flyer "regular price" |
| [Glouton](https://apps.apple.com/ca/app/id1566486200) | Recettes Glouton Inc; free with ads, Extra $120/yr [snippet, [F. Charron](https://francoischarron.com/vie-pratique/economies-rabais/economisez-a-lepicerie-avec-lapplication-quebecoise-glouton/pzvxqcvhgj/) 2026-09-03] | Alive (upd late 2026; ~1,500 ratings) | Flyers | Score /10 per deal; frequency and seasonality in score [snippet]; partial per-100 g [snippet]; recipes | Quebec, flyers only; no visible history |
| [eezly](https://eezly.com) | eezly; app with subscription [snippet], now also free "Nana" MCP assistant in AI apps; plans to sell anonymised trends | Alive | 600M+ prices, 31k stores, US/CA/UK/FR | Compare, basket, "is this a good price" | History and unit price not stated on page; needs an AI client for Nana; data closed |
| [Flipp](https://apps.apple.com/ca/app/id725097967) / [reebee](https://apps.apple.com/ca/app/id558297215) | Flipp Corp; free, ad/retailer funded; iOS, Android, web | Alive (upd 2026-12-10; 873k / 406k ratings). Acquisition of reebee dated 2022 or July 2023 by different sources [snippet] | Retailer flyers | Search, lists, watch list | No price history (reebee ranked it 3rd in user requests, not on 2025 roadmap [snippet]); no unit-price focus |

Smaller or unclear:
- [Peek](https://apps.apple.com/ca/app/id6787338643): free, iOS, Ontario prices and recipes; calories per recipe; alive, 2 ratings.
- [Kydel](https://apps.apple.com/ca/app/id6762034220): net price after card and loyalty rewards on flyer deals; last upd 2026-04; 2 ratings.
- [GoFlyer](https://apps.apple.com/ca/app/id1580987749): Asian and multicultural flyers, EN/FR/ZH; alive.
- [Petite Liste](https://apps.apple.com/ca/app/id6782407789): Quebec flyers to recipes; alive.
- [Stowe](https://retail-insider.com/retail-insider/2026/11/stowe-adds-grocery-price-tracking-and-canadian-spending-breakdown-to-money-app/) (2026-11-30): money app tracking what you paid per item, plus Canadian-ownership share of spend.
- [PriceGuard](https://apps.apple.com/ca/app/id6844408613): Costco price-adjustment alerts from receipts (launched 2026-12-19).
- [Many Penny](https://mobilesyrup.com/2024/01/12/many-peny-helps-users-find-cheapest-groceries-neighbourhood-stores/) (2024): comparison and alerts [snippet]; 2026 status unclear (not found in App Store search; guessed domain did not resolve).
- Price Ping ([RedFlagDeals thread](https://forums.redflagdeals.com/price-ping-free-app-help-canadians-track-grocery-prices-2817166/)): crowdsourced, history charts, unit price, Android "coming soon" [snippet]; page not readable (HTTP 402). Not the same as the "PricePing" iOS tracker.
- Savvie, Shoppy Scan (TrendHunter 2026-02), DealQC (general goods, "Deal Score"): [snippet]/minor; Savvie status not found.
- [Vynn](https://vynn.ai/data): B2B-leaning dataset, 82 stores, 18 chains, nightly; mentions a shopper app.
- [Groceries Tracker](https://groceriestracker.com/blog/best-grocery-price-comparison-apps-2026): receipt-based personal price history, freemium.

## 2. Shrinkflation
| Product | Notes | Weakness |
|---|---|---|
| [GroceryPulse tracker](https://grocerypulse.ca/shrinkflation) | 115 verified events (47 high confidence), 2026-03-31 to 10-15; automated from retailer pages | Closed; 6 retailer families; no Walmart/Costco |
| PricePer "Shrinkflation Watch" | See above | Narrow categories |
| [ShrinkLedger](https://datawithdon.github.io/shrinkledger/) | Open repo; receipt photos to per-100 g history; in-browser, no server | Single user only |
| [ShrinkScan](https://github.com/datawithdon/shrinkscan) | MIT PWA; barcode, Open Food Facts size history, shelf-tag OCR EN/FR; "not crowd-shared" | OFF Canadian size data is patchy (its own page) |
| [Shrinkflation Monitor](https://github.com/Jagjotbrar13/shrinkflation-monitor) | Student/portfolio dashboard, last push 2026-05 | No licence detected; likely dormant |
| [Shrunk](https://apps.apple.com/ca/app/id6805856154) | $2.99/mo Pro | Prices come from Kroger (US), so little use in Canada |

## 3. Open source, hobby, student
(Star counts are tiny; activity from GitHub search.)
- [Project Hammer](https://jacobfilipp.com/hammer/): best open dataset. 8 vendors (Loblaws, No Frills, Metro, Walmart, Save-On, Voila, T&T, Galleria), daily since 2024-02-28, CSV and SQLite, sale detection possible via struck-out price. Toronto pickup prices, gaps, unreliable UPCs for some vendors, no licence stated. Not a consumer app.
- [Cart Rate](https://github.com/redivonaut/cart-rate): MIT browser extension; $/100 g, personal history, cross-store flag. Desktop web only.
- [isthatadeal.ca](https://isthatadeal.ca) ([repo](https://github.com/itad-55/isthatadeal)): 110 items against StatCan averages and Flipp; Ontario; benchmark labelled 2026-01; no licence stated.
- [ShrinkLedger/ShrinkScan](https://github.com/datawithdon), above.
- Flipp scrapers: [flippscrape](https://github.com/Kiizon/flippscrape) (17 stars, last push 2025-05), [flipp-cli](https://github.com/thomas-chong/flipp-cli) (MIT), [ha-flipp](https://github.com/l3enjamin/ha-flipp) (MIT). From GitHub API only.
- Others seen only in the GitHub API: ianstewart4/grocery-price-tracker (MIT, stale 2023), evanpersinger/price-tracking (MIT, receipts), ameerhamzagh3-png/weekday-fork-prices (BC price book), travisjmurphy/price-ledger-mcp (MIT), ADK2702/prixlo, Kashish-Soni-Explore/basketwise-canada, eezly-group/nana-mcp (client only for a hosted service).

## 4. Public, non-profit, crowdsourced-open
- [Open Food Facts Open Prices](https://prices.openfoodfacts.org): open data, open source (AGPL-3.0 code [snippet]). Public API on 2026-12-23: **979 CAD prices** (latest 2026-12-17), 125 Canadian locations, of 360,758 price records returned by the unfiltered API. Infrastructure exists; Canadian use is negligible. No fake-sale or nutrition-per-dollar view seen.
- Statistics Canada [average retail price tool](https://www150.statcan.gc.ca/n1/pub/71-607-x/71-607-x2024005-eng.htm) and table 18-10-0245: monthly averages, not store-level [snippet; site returned 403].
- [Competition Bureau](https://www.canada.ca/en/competition-bureau/news/2026/09/competition-bureau-concerned-that-grocery-deals-are-being-kept-from-canadians.html): 2026 probe into minimum advertised pricing; no tool. It reportedly says unit pricing is mandatory only in Quebec and recommends others adopt it; final grocery report due spring 2027 [snippet].
- [Foodland Ontario availability guide](https://www.ontario.ca/foodland/page/availability-guide) and Metro/Sobeys harvest guides: seasonality, no prices [snippet].
- Federal or non-profit consumer price comparator: not found (includes Protégez-Vous tools page [snippet]).

## 5. Adjacent: origin, nutrition, cashback, food waste
- Buy Canadian scanners: [Maple Scan](https://apps.apple.com/ca/app/id6741467577) (upd 2026-09; ~4k ratings), Buy Beaver (upd 2026-09; ~4.5k ratings; community reviews plus AI), O SCANada. They disagree with each other ([Canadian Press, 2026-09-21](https://www.cp24.com/news/canada/2026/09/21/heres-how-buy-canadian-scanner-apps-did-on-identifying-food-origins/) [snippet]). Origin only, no price.
- Nutrition/ingredients: Yuka (sold in Canada), Open Food Facts app (Nutri-Score computed for Canadian products) [snippet]; [BetterCart iOS](https://apps.apple.com/ca/app/id6762185656) (NOVA ultra-processing scanner, 0 ratings, unrelated to BetterCart Analytics). No prices.
- Season: "In Season" apps, not clearly Canada-specific [snippet]. PROMO (Quebec) is a produce seller, not a comparator.
- Cashback/loyalty: [Checkout 51](https://apps.apple.com/ca/app/id577333970) (alive, upd 2026-11), Caddle [snippet], Receipt Hog, PC Optimum, Scene+, Moi. They reward purchases and do not judge value.
- Food waste: FoodHero (App Store) (alive, upd 2026-11; ~8k ratings), Flashfood, Too Good To Go. Discounts near best-before only.

## 6. Shutdowns and pivots
- BetterCart (Saskatoon): 2019 consumer comparison app; company moved to B2B price analytics [snippet, [Innovation Sask](https://innovationsask.ca/news/bettercart-analytics-is-transforming-the-grocery-industry-with-its-competitive-intelligence-platform), 403 on fetch]. In [CP24, 2025-12-05](https://www.cp24.com/news/canada/2025/12/05/heres-how-canadians-can-save-at-the-grocery-store/) it planned a new consumer app for 2026 showing real sale depth; no launch found.
- reebee was absorbed by Flipp (still runs).
- No 2024-2026 shutdown of a Canadian grocery price app was found. Why others failed: not found.

## Feature matrix
Y = claimed, ~ = partial/narrow, - = not seen. UP unit price, PH price history, FS fake-sale check, N$ nutrition per dollar, IQ ingredient quality, SH shrinkflation, SO season/origin, CS crowdsourced, CA works in Canada, OD open data, OS open source.

| Product | UP | PH | FS | N$ | IQ | SH | SO | CS | CA | OD | OS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Flipp / reebee | - | - | - | - | - | - | - | - | Y | - | - |
| Prix Futé | ? | Y | Y | - | - | - | - | Y | QC | - | - |
| CartIQ | ? | ~ | ~ | - | - | - | - | - | Y | - | - |
| GroceryPulse | Y | Y | ~ | - | - | Y | - | - | ~ | ~ (free API; licence not checked) | - |
| Loonie Groceries | ? | ~ | ~ | - | - | - | - | - | GTA | - | ~ (public repo, no licence) |
| Nedan | Y | ~ | ~ | - | - | - | - | - | Y | - | - |
| LVA / SAVR | ? | ? | ~ | - | - | - | - | - | ~ | - | - |
| PricePer | Y | ~ | ~ | ~ (protein) | - | Y | ~ (ownership) | - | Y | - | - |
| Gofer.run | Y | - | - | - | - | - | ~ (Canadian icon) | - | Y | - | - |
| Glouton | ~ | - | ~ | - | - | - | ~ | - | QC | - | - |
| Cart Rate | Y | ~ (own) | ~ | - | - | - | - | - | Y | - | Y |
| ShrinkScan/Ledger | Y | ~ (own) | - | - | - | Y | - | - | Y | - | Y |
| Project Hammer | ~ | Y | ~ (raw data) | - | - | ~ (raw) | - | - | Y | ~ | ? |
| Open Prices | ~ | ~ | - | - | - | - | ~ | Y | ~ | Y | Y |
| Buy Canadian scanners | - | - | - | - | - | - | ~ (origin) | ~ | Y | - | - |
| Yuka / OFF app | - | - | - | - | Y | - | ~ | ~ (OFF) | Y | OFF only | OFF only |

## Features nobody offers in Canada (within what was searched)
1. Nutrition per dollar across everyday food (protein, fibre etc. per $). Only protein-powder-type cases found.
2. Ingredient content against price (e.g. meat share or protein of nuggets vs chicken breast per dollar).
3. A value view for fresh food joining season, origin and price history ("cheap for this month?").
4. National, open-licensed, crowdsourced price history with a consumer front end. Pieces exist (Open Prices, Hammer) but not joined.
5. In-store shelf-price contribution at scale in English Canada (Prix Futé does a version in Quebec; Price Ping may, unverified).
6. One product combining unit price, long history, shrinkflation and nutrition.
7. A not-for-profit, open-source consumer app with all of the above. Plain unit price, history and sale checks alone are NOT open ground.

## Gaps and doubts
- Vendor claims were not tested; app ratings counts suggest very small user bases for most 2026 entrants.
- Coverage is not exhaustive: the App Store search returned many more small list/price-book apps that were not reviewed; Google Play was not systematically searched, so Android-only apps may be missed.
- Legality and terms-of-service status of scraping retailer sites was not researched.
- Loblaw, Walmart, Metro and Sobeys own apps (incl. Loblaw's ChatGPT app, 2026-02 [snippet]) were not assessed.
- Costco coverage is weak nearly everywhere.
- Several government and news pages refused automated fetch; those facts are [snippet].
- "?" in the matrix means not stated on the pages read.

## Search log
WebSearch: "Canada grocery price comparison app 2026"; "Canadian grocery price history tracker website fake sale detection Loblaws Sobeys Metro"; "application comparer prix épicerie Québec 2026"; "shrinkflation tracker Canada app"; Show HN/reddit Canadian grocery tracker; "Project Hammer..."; BetterCart (x2); price tracker website per 100g (extended); app shutdowns (x2, one extended); receipt/cashback apps; Glouton (x2); nutrition scanner apps; protein per dollar; government tools; seasonal produce apps; Buy Canadian scanners (x2); GitHub scrapers; Open Prices; launch 2026 unit price/fake sale (extended); Flipp/reebee price history; Protégez-Vous/fermeture (FR); SAVR/PriceGoose/Nedan; Yuka Canada; unit-pricing law; Many Penny/Savvie; PricePer.
Direct: GitHub repository search API (grocery price canada; loblaws price; shrinkflation canada; épicerie prix; flipp grocery); HN Algolia (no relevant results); iTunes search/lookup (grocery price; épicerie prix; shrinkflation; protein per dollar; unit price; app names); Open Prices API.
