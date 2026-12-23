# Free/open-source projects: grocery value, prices, nutrition per dollar, shrinkflation

Checked 2026-12-23. Stars, push date and licence come from `gh api` that day. "Alive" = pushed or updated in the last few months. Unmarked product claims come from a page, README or API response that was opened; [snippet] = search result only; [desc] = GitHub repo description only; [memory] = not verified.

## Main findings
- No open-source project found that covers the whole idea (Canada + unit price + price history / fake-sale detection + nutrition per dollar + shrinkflation + seasonality/origin, crowdsourced).
- Most useful Canadian inputs are data, not code: Project Hammer (8-9 chains, daily since Feb 2024, Toronto area) and épiceries.ca (6 Quebec chains, free public JSON API with history; source code not found).
- Open Prices has the right data model and licence but almost no Canadian data: 979 CAD prices of 360,516 (0.27%).
- Canadian open-source code is small and mostly scrapers or MCP servers on undocumented APIs.
- Fake-sale detection: no ready open-source implementation found for Canada. Project Hammer lists it as a research question.

## Ranked table
| # | Project | What | Stars | Last push | Licence | State | Canada |
|---|---|---|---|---|---|---|---|
| 1 | openfoodfacts/open-prices (+ frontend) | Crowdsourced price database, API | 118 / 65 | 2026-12-22/23 | AGPL-3.0 (code); ODbL (data) | alive | 979 CAD prices |
| 2 | Project Hammer (projecthammer.org) | Daily scraped price history, CSV/SQLite | not a repo | data file 2026-12-22 | "use for whatever purposes you want" | alive | yes |
| 3 | Open Food Facts (server, smooth-app) | Product, nutrition, barcode database and app | 1234 / 1488 | 2026-12-23 | AGPL-3.0 / Apache-2.0; data ODbL | alive | products |
| 4 | badlogic/heissepreise | Scrape, merge price history, static search and charts | 1042 | 2026-02-17 | MIT | alive, slowing | no (AT, DE, SI) |
| 5 | épiceries.ca (+ plcharbonneau/epiceries-ca-skill) | Free hosted API: price history, barcode, unit price | 0 (skill) | 2026-09-23 | skill MIT; service terms unclear | alive (prices dated 2026-12) | Quebec |
| 6 | snacsnoc/grocery-app | Multi-grocer search (PC/Superstore, Safeway, Save-On, Walmart) | 49 | 2026-07-11 | GPL-3.0 | alive, self-called experimental | yes |
| 7 | senko/cijene-api | Daily chain price crawler + API, Croatia | 127 | 2026-12-23 | AGPL-3.0 | alive | no |
| 8 | flipp tools: ashwnn/flipp-mcp, FriendlyUser/flipp_flyer_parser, Kiizon/flippscrape | Flyer deals by postal code | 0 / 20 / 17 | 2026-11 / 2025-08 / 2025-05 | MIT / Apache-2.0 / none | unofficial endpoint; flipp-mcp alive | yes |
| 9 | FireBall1725/pcexpress-mcp-server | Loblaw banners search/cart via reverse-engineered API | 15 | 2026-10-13 | AGPL-3.0 | alive, fragile | yes |
| 10 | jez500/pricebuddy | Self-hosted generic URL price tracker | 1850 | 2026-12-21 | GPL-3.0 | alive | generic |
| 11 | grocy/grocy | Self-hosted pantry, stores purchase prices [memory] | 9802 | 2026-12-20 | MIT | alive | generic |
| 12 | TomBursch/kitchenowl | Self-hosted list and recipes | 3960 | 2026-11-30 | AGPL-3.0 | alive | generic |
| 13 | dgtlmoon/changedetection.io | Page change / price watcher | 36610 | 2026-12-23 | Apache-2.0 | alive | generic |
| 14 | clucraft/PriceGhost | Self-hosted price tracker [desc] | 1209 | 2026-02-03 | none | unclear | generic |
| 15 | Javex/hotprices-au | heissepreise fork, Australia, Python backend | 26 | 2026-08-06 | MIT | alive | no |
| 16 | lesecuritae/Korbuino | Offer comparison, Android + Docker, Germany | 58 | 2026-12-11 | BSD-3 | alive | no |
| 17 | OpenIsraeliSupermarkets/israeli-supermarket-scarpers | Scraper package, Israel | 52 | 2026-12-23 | non-standard | alive | no |
| 18 | L480/rewe-price-data | Daily REWE CSV | 22 | 2024-12-12 | Apache-2.0 | stale | no |

### Smaller but relevant
- Canada: mcpware/grocery-price-mcp (1*, 2026-11-21, no licence; T&T and Pattison banners in Vancouver); dearlordylord/voila-sdk (1*, 2026-08-24, MIT); akbaruddink/pcexpress-mcp (1*, MIT); tikkamasalla/pcx-morphe-patches (1*, patches the PC Express app [desc]); shmick/pcexpress-pickup (archived); madriz/basketbrain (0*, MIT, frozen April 2026 snapshot of 30 staples, 7 Toronto retailers); Jagjotbrar13/shrinkflation-monitor (1*, no licence, 2026-05); Rodrigolmti/frugal, nupoor1/Grocer, alexoutest2000-del/grocery-price-tracker (Quebec, Flipp), thomasm444/loblaws-price-data (no real README), manudeepp/costco-canada-price-tracker, ianstewart4/grocery-price-tracker (2023, dead), roselynh100/listry (2022, dead), normcyr/bouffer_les_prix (2021, dead): all 0-2*, mostly no licence.
- heissepreise forks: xsuchy/heissepreise-cz (22*, 2024-11, stale), Herover/heissepreise (DK, 37*, 2025-08), heisse-preise/heisse-preise-template (17*, 2023). No Canadian fork with traction (bourquejayson/heissepreise, 0*, 2024-03, content not checked).
- Shrinkflation: aansensei/shrinkflation-detective (2*, MIT, US data), ralegionc/shrinkflation-measured (0*, MIT; measures size change from Open Food Facts barcode revision history, useful method), emirmrkaljevic/shrinkwatch-eu (1*, MIT, extension showing price per kg/L [desc]), KanadeK/pricewitness (1*, receipt text to unit-price history [desc]), PrShield/PriceShield (0*, GPL-3.0, crowdsourced [desc]).
- Nutrition per dollar: only tiny projects; best found peaktwilight/protein (2*, MIT, [desc]). rizzonicola/Yumi (7*, GPL-3.0, Yuka alternative [desc]). davidhealey/waistline (765*) and simonoppowa/OpenNutriTracker (3289*, GPL-3.0) are calorie trackers on Open Food Facts, without price [memory].
- Unit price apps (F-Droid): mablanco/pricegrab (MIT, 2026-12), brentvollebregt/price-per-unit (Apache-2.0), ZornsLemma/my-price-log (25*, MIT, offline price log across shops), jdfossapps/shop-with-mom (GPL-3.0), wbpxre150/android-shoppinglist (price tracking). Also Grocy Android (repo says no longer developed) and aisleron/aisleron (list only).
- Receipt OCR: Receipt-Wrangler/receipt-wrangler (314*, alive, no licence reported by API), icereed/paperless-gpt (MIT), mindee/doctr (Apache-2.0, OCR library). No grocery-specific receipt parser with traction found.
- Non-Canadian, for ideas: PrijsProfeet/supermarkt-api (NL/BE/DE), olgasafonova/tilbudstrolden-mcp (Nordics), rocwang/grocery-wise (NZ, archived), tonsmets/SupermarketScraper (NL, 2015, dead), OffCrazyFreak/Disscount (HR), CloCkWeRX/alltheprices (schema.org price spiders), alltheplaces/alltheplaces (store locations).
- Commercial scraper repos (ScrapingBee, omkarcloud, BlackFalconData-org/loblaws-scraper etc.) are front ends to paid APIs or Apify [desc]; excluded.
- Toy repos: 30 of the GitHub queries re-run at limit 100 returned 668 unique repos, 636 with 0-1 stars (598 with 0). This includes off-topic matches and a few relevant small ones listed above; the rest are excluded.

## Open Prices in depth
Source: https://prices.openfoodfacts.org/api/v1/ (stats, prices, locations; read 2026-12-23), https://github.com/openfoodfacts/open-prices (docs/).

**Size, global**: 360,516 prices; 157,376 products with a price; 36,791 discounted (10.2%); 142,075 proofs (128,565 price tags, 13,489 receipts); 8,301 locations; 8,955 users, 4,084 with a price; 129 countries.

**Canada** (`/prices?currency=CAD`, all 979 rows analysed; 974 located in CA):
- By year created: 2024: 212; 2025: 403; 2026: 364, of which 261 in December 2026.
- 61 contributors; the top two supplied 765 (78%). 125 locations with country CA.
- Mostly Metro Vancouver (New Westminster 374, Vancouver 170, Burnaby 109, Coquitlam 96); then Montréal 41, Ottawa 37.
- Walmart 185, Superstore 122, London Drugs 89, Save-On-Foods 87, Costco 58.
- 767 distinct products or categories; only 39 have 3 or more observations, so there is no usable history yet.
- 299 marked discounted, 257 with the pre-discount price, 43 with a discount type. 49 category (non-barcode) prices.

**API**: REST, OpenAPI schema at `/api/schema`, docs at `/api/docs`. Reads need no key. Writes need a bearer token from an Open Food Facts account. Rate limit 2 req/s average per IP (bursts about 120); they ask for a User-Agent with app name and contact. Staging server: prices.openfoodfacts.net.
**Bulk**: daily JSONL dumps (`/data/prices.jsonl.gz`, proofs, locations, products) and Parquet at https://huggingface.co/datasets/openfoodfacts/open-prices.
**Licence**: data ODbL (attribution; docs warn not to combine with non-free data you cannot release as open data); code AGPL-3.0. Open Food Facts photos are CC BY-SA.
**Contribution flow**: upload a proof (receipt or price-tag photo), pick an OpenStreetMap store and date, then enter or verify prices. ML detects price tags; Gemini extracts tags and receipts; there is receipt anonymization. Flags, moderators and daily outlier detection handle quality.
**Discounts**: yes: `price_is_discounted`, `price_without_discount`, `discount_type` (QUANTITY, SALE, SEASONAL, LOYALTY_PROGRAM, EXPIRES_SOON, PICK_IT_YOURSELF, SECOND_HAND, OTHER).
**Price per unit**: `price_per` = UNIT, KILOGRAM or LITER, for loose items. For barcoded goods, derive it from the product's `product_quantity` and `product_quantity_unit`.
**Fresh produce**: CATEGORY prices with `category_tag`, `origins_tags`, `labels_tags`. This fits origin and seasonality tracking.

## Project Hammer notes
- https://www.projecthammer.org/methodology.html and /get-the-data.html: Loblaws, No Frills, Voila, Metro, T&T, Galleria, Walmart (from 2024-02-28), Save-On-Foods (from 2024-09-28, Calgary), Sobeys (from 2026-10-09). Others priced for North York, Toronto, in-store pickup.
- Columns include current_price, old_price (merchant's claimed sale), price_per_unit (as shown, may be wrong), units, brand, UPC (weakest for T&T and Voila).
- Downloads: CSV zip 571 MB (Last-Modified 2026-12-22). The 4.7 MB "SQLite" zip did not open as a zip when fetched on 2026-12-23 (possibly being re-uploaded).
- Known issues: gaps on failed days, duplicates, "2/$7" multibuys, occasional 100x Walmart errors.
- Scraper code: no public repository found.

## épiceries.ca notes
- https://epiceries.ca/developers: public, read-only JSON, no key, CORS `*`, endpoints search/product/history/barcode/storeproduct/categories; prices refreshed weekly; asks to cache and stay under a few requests per second.
- Maxi, IGA, Super C, Metro, Provigo, Walmart. History seen back to 2024-12 on a sample query (responses appeared capped at 100 points).
- No data licence or reuse grant found. Ask the operator before storing or redistributing.

## Top 8: reuse and stance
1. **Open Prices**: reuse the data model, discount enum, location (OSM) and proof flow, and the API as the crowdsourcing backend. **Build on and contribute to.** Caveats: contributors need an OFF account; ODbL applies; scraped retailer data should not be bulk-pushed there without asking the maintainers [judgement].
2. **Project Hammer**: import as the historical baseline for fake-sale detection (compare each "sale" with the prior 60-90 day prices) and for shrinkflation (units changing under one UPC). **Build on** as a data input; contact Jacob Filipp. Keep it in a separate dataset from ODbL data until licence compatibility is settled. It is one person's scrape of one region, so do not depend on it for live prices.
3. **Open Food Facts**: nutrition facts, ingredients, Nutri-Score, quantity, barcode lookup; revision history for shrinkflation (see ralegionc). **Build on**; contribute missing Canadian products.
4. **heissepreise**: MIT code for price-history merging, unit normalization, search and charts, client-side over static JSON (suits cheap hosting [memory]). **Reuse code selectively / learn**; store modules are Austrian and must be rewritten.
5. **épiceries.ca**: Quebec history and barcode lookup. **Use if the operator agrees**; learn from the UI. Not open source as far as found.
6. **snacsnoc/grocery-app**: notes on undocumented grocer APIs (HACKING.md). **Learn from**; GPL-3.0 applies if code is copied; endpoints may have changed.
7. **cijene-api**: architecture for a daily multi-chain crawler with an open API. **Learn only** (Croatia, AGPL).
8. **Flipp tools**: flyer deals by postal code; flipp-mcp is MIT and deploys to Cloudflare Workers. **Learn from / reuse the client**; unofficial endpoint, terms of use risk.

Scraping retailer sites or private APIs may breach their terms; this was not analysed here.

## Gaps and doubts
- Codeberg search was refused (HTTP 429, "high influx"), so Codeberg is covered only through F-Droid links. GitLab search returned nothing relevant.
- GitHub search matches names and descriptions; projects with vague names may be missed. No GitHub code search done.
- grocerytracker.ca needs JavaScript and was not examined; open-source status unknown. savr.app looks commercial (no source link seen).
- épiceries.ca: who runs it, completeness, and reuse terms unknown.
- Project Hammer: latest price date not verified inside the file (571 MB not downloaded). Its old post and the new methodology page disagree on Loblaws UPC reliability; the new page says reliable.
- Grocy, KitchenOwl, PriceBuddy features not opened in detail; Canadian retailer compatibility of generic trackers not tested.
- No Canada-specific open-source seasonality or origin tool found. Government seasonal-produce and StatCan data were out of scope (Project Hammer points to StatCan table 18-10-0245-01).
- None of the unofficial scrapers were run, so "working" is inferred from push dates only.

## Search log
`gh search repos`: grocery price tracker; grocery price comparison; loblaws scraper; loblaws; pcexpress; pc express api; metro / sobeys / voila / walmart canada / no frills scraper; costco canada price; costco scraper; walmart.ca, metro.ca, voila.ca; save-on-foods; T&T, farm boy, food basics, maxi, iga quebec scraper; project hammer grocery; open food facts price; openfoodfacts price; open prices; heisse-preise; heissepreise; hotprices; supermarket price history; supermarket scraper; supermarkt preise; preisrunter; prezzi supermercato storico; historique prix supermarché; precios supermercado historico; receipt ocr grocery; receipt scanner groceries; receipt OCR price tracker; shrinkflation; shrinkflation tracker; nutrition / protein per dollar; food cost per protein; unit price calculator; price per unit extension; unit price browser extension grocery; comparateur prix épicerie; prix épicerie quebec; glouton / rabais / circulaire epicerie; epiceries.ca; bouffer les prix; canada / ontario grocery prices; flipp flyer scraper; flipp flyers; flyer deals canada; weekly flyer scraper; seasonal produce; seasonal food / origin canada; grocy; kitchenowl; price buddy; price tracker self-hosted; yuka alternative. Topics: grocery-prices, supermarket-prices, shrinkflation, price-comparison, open-food-facts.
Codeberg API (refused), GitLab API (grocery, grocery price, supermarket, heissepreise), F-Droid index-v2.json.
Web: "open source grocery price tracker Canada github Loblaws Metro Walmart Project Hammer"; "heisse-preise fork supermarket price tracker open source country"; Canadian flyer price history self-hosted; logiciel libre comparateur de prix épicerie Québec.

## REPOS
openfoodfacts/open-prices
openfoodfacts/open-prices-frontend
openfoodfacts/openfoodfacts-server
openfoodfacts/smooth-app
badlogic/heissepreise
plcharbonneau/epiceries-ca-skill
snacsnoc/grocery-app
senko/cijene-api
ashwnn/flipp-mcp
FriendlyUser/flipp_flyer_parser
Kiizon/flippscrape
FireBall1725/pcexpress-mcp-server
jez500/pricebuddy
grocy/grocy
TomBursch/kitchenowl
dgtlmoon/changedetection.io
clucraft/PriceGhost
Javex/hotprices-au
Javex/hotprices-au-rs
lesecuritae/Korbuino
OpenIsraeliSupermarkets/israeli-supermarket-scarpers
L480/rewe-price-data
mcpware/grocery-price-mcp
dearlordylord/voila-sdk
akbaruddink/pcexpress-mcp
tikkamasalla/pcx-morphe-patches
shmick/pcexpress-pickup
madriz/basketbrain
Jagjotbrar13/shrinkflation-monitor
Rodrigolmti/frugal
nupoor1/Grocer
alexoutest2000-del/grocery-price-tracker
thomasm444/loblaws-price-data
manudeepp/costco-canada-price-tracker
ianstewart4/grocery-price-tracker
roselynh100/listry
normcyr/bouffer_les_prix
xsuchy/heissepreise-cz
Herover/heissepreise
heisse-preise/heisse-preise-template
bourquejayson/heissepreise
aansensei/shrinkflation-detective
ralegionc/shrinkflation-measured
emirmrkaljevic/shrinkwatch-eu
KanadeK/pricewitness
PrShield/PriceShield
peaktwilight/protein
rizzonicola/Yumi
davidhealey/waistline
simonoppowa/OpenNutriTracker
mablanco/pricegrab
brentvollebregt/price-per-unit
ZornsLemma/my-price-log
jdfossapps/shop-with-mom
wbpxre150/android-shoppinglist
patzly/grocy-android
aisleron/aisleron
Forceu/barcodebuddy
Receipt-Wrangler/receipt-wrangler
icereed/paperless-gpt
mindee/doctr
PrijsProfeet/supermarkt-api
olgasafonova/tilbudstrolden-mcp
rocwang/grocery-wise
tonsmets/SupermarketScraper
OffCrazyFreak/Disscount
CloCkWeRX/alltheprices
alltheplaces/alltheplaces
