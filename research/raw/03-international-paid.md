# Closed-source, paid and non-Canadian products (research as of 2026-12-23)

Markers: **[opened]** = primary or cited page fetched; **[snippet]** = search result only; **[memory]** = not checked. Unmarked URLs in a row were opened. WebFetch summarises pages through a small model, so verify exact figures before quoting publicly.

Feature codes: UP unit price, PH price history, FS fake-sale detection, N$ nutrition per dollar, IQ ingredient quality, SH shrinkflation, SO seasonality/origin, CS crowdsourced, CA works in Canada, OD open data, OS open source. Only features marked "yes" (+) or "partial" (~) are listed; anything unlisted was **not seen**, not proven absent.

## 1. Summary

- No product found combines price history, fake-sale detection, nutrition per dollar and shrinkflation. Each does one or two.
- Closest foreign-built thing that already works in Canada: **Lowtein** (flyer prices for fresh staples against StatCan averages, open CSV/JSON).
- Where retailers or tax systems must publish prices (Israel, Croatia, Brazil-Paraná, Argentina, Greece), comparison tools get data without scraping or crowds. Canada-side legal position: not researched here.
- Price trackers elsewhere mostly run on scraped retailer data, not on crowds. Data access is the recurring threat.

## 2. Price comparison and history

| Product | Owner / price / platforms | Status (Dec 2026) | Data source | Features | Main weakness |
|---|---|---|---|---|---|
| [Trolley.co.uk](https://www.trolley.co.uk/about/) (UK) | Four volunteers; free, sponsors; web, iOS, Android | Alive: [price index](https://www.trolley.co.uk/grocery-price-index/brand/) compares Dec 2025 with Dec 2026 [snippet] | Not stated; pays licences. In 2022 received a licence demand (s. 7) | +PH (help guide [snippet]), price alerts, barcode | UK only; closed; depends on data licences |
| [Heisse Preise](https://github.com/badlogic/heissepreise) (AT) | M. Zechner; free; web; MIT | Unclear: repo and site referenced, last commit date not visible | Daily fetch from chain sites (LIDL, SPAR, BILLA, HOFER, DM, MPREIS...), plus donated history | +UP +PH +OD +OS | Scraper upkeep; no nutrition. Open source, included as a model |
| [hotprices-au](https://github.com/Javex/hotprices-au) (AU fork) | Hobby; MIT | Unclear; README says no website yet | Scrapes the two big chains | +PH +OS | Barely a product |
| [Halfy](https://apps.apple.com/au/app/id6447465608) (AU) | Deucks Pty Ltd; freemium (listing shows $9.99 and $49.99 Pro); iOS | Alive (v2.8, 16 Nov, 2026 copyright) | Not stated | +UP +PH ~FS ("lowest price in months"), barcode, meal ideas | AU only; closed |
| Smart Deals, CrazyGrocery, Shoplytic, Bargeroo (AU) [snippet] ([search hit](https://www.ozbargain.com.au/node/954671)) | Indie, mostly freemium | Listed/posted | Not checked | +PH | Many near-identical small apps |
| [Grocer.nz](https://consumer.org.nz/shopping/supermarkets/the-3-best-grocery-price-comparison-tools-in-new-zealand) (NZ; review dated 2025-12-12) | Indie; free, Pro NZ$6/mo; web, app | Alive | Scraped public data per [2023 coverage](https://www.rnz.co.nz/news/national/505015/supermarkets-support-grocery-price-comparison-app-developer) [snippet]; developer said chains could shut it down [snippet] | +PH (3 months free, unlimited Pro) | History paywalled; terms-of-service risk |
| Grosave, Price Pulse (NZ; same review) | Free; app / browser extension (Price Pulse had "launching any day" wording) | Unclear | Not stated | Grosave: alerts; Price Pulse: +PH 6 months | Small |
| [Kassalapp](https://kassal.app/api) (NO) | Owner not named; API free for non-commercial (60/min, 10k/month), business NOK 750/month | Alive | Not stated; says Rema 1000, Kiwi, Coop prices are not current | +PH (90 days, 365 premium), EAN API | Coverage holes in the largest chains |
| Matpriskollen (SE) [snippet] ([press](https://swedenherald.com/article/new-app-helps-you-find-the-lowest-food-price)) | Matpriskollen Sverige AB; consumer app | Alive (2025-26 coverage) | Collection method not found; company cites millions of price points daily | barcode compare, offers, own food price index | Method opaque |
| Prisjakt (SE/NO) | [memory] general price comparison, weak on groceries | not checked | - | - | - |
| [Basket](https://techcrunch.com/2015/12/16/baskets-new-app-helps-you-find-the-best-prices-on-groceries/) (US) | Grocery Shopping Labs; bought by Canada's [Fobi AI](https://betakit.com/fobi-ai-inks-deal-to-acquire-basket-and-bolster-coupon-aggregator-offering/) (announced May 2022) | Unclear/fading: App Store listing seen [snippet] with login and stale-price complaints; Fobi under a BC cease-trade order in 2025-26 [snippet] | Crowdsourced (2015), seeded by StockUp's paid in-store "missions" | +PH +CS | Volunteers thin (StockUp had 20-50 members per metro); owner distressed |
| Receipt scanners (Grocyy, Price Book, Smart Grocery Tracker, etc.) [snippet] ([example](https://apps.apple.com/app/id6759123013)) | Indie, freemium; iOS mostly | Alive, small | Your own receipts/scans | +PH (personal only) | No pooled data seen |
| [Lowtein](https://lowtein.com/) (US, CA, AU, UK) | Indie ([coverage](https://www.notebookcheck.net/This-neat-free-tool-uses-government-data-to-tell-you-if-your-grocery-store-s-sale-is-actually-a-good-deal.1318379.0.html), 2026-06-09); free, no login; web | Alive | Store flyers vs StatCan/BLS regional averages | +UP +PH ~FS +OD (CC BY 4.0) +CA | Fresh staples and flyer items only; no nutrition, barcodes or shrinkflation; code openness not found |

Germany: no grocery price-history tracker confirmed (searches thin).

## 3. Government and regulator schemes

| Scheme | What it does | Status / evidence | Weakness |
|---|---|---|---|
| Israel Food Act 2014, in force May 2015 | Chains must publish all prices online; private sites followed (MySupermarket.co.il, Pricez, Zapmarket) | [Ater & Rigbi, Dec 2018](https://falk.huji.ac.il/sites/default/files/falkheb/files/paper_18-04.pdf): dispersion fell, prices down 4-5%. Pricez monthly page views about 100k to over 300k, yet the three sites reached under 2% of households; authors credit media price surveys. Pricez still supplies data in a [2026 TAU study](https://english.tau.ac.il/node/3958) | Raw files hard to use; effect depended heavily on media |
| Same, lesson from 2026 | A government "basket" of 100 discounted items | TAU: about -35% on basket items at Carrefour, but prices rose in 46 of 76 categories | Fixed tracked baskets get gamed |
| Croatia | Daily machine-readable price lists from 2025-05-15 ([ESM](https://www.esmmagazine.com/index.php/retail/croatian-retailers-to-publish-daily-price-lists-287803)); later "anchor price" rules, effective date reported inconsistently [snippet] | Third-party sites/APIs appeared, e.g. cijene.dev [snippet] | Inconsistent file formats [snippet] |
| Greece [PosoKanei](https://www.euronews.com/2026/06/18/greeces-posokanei-app-lets-shoppers-compare-supermarket-prices-in-real-time) (2026-06-18) | Government app: about 10,000 products, daily, cross-EU prices, at least 2 months history; replaces e-katanalotis [snippet] | Alive, new | Short history; data source not stated |
| Brazil, Paraná [Menor Preço](https://www.parana.pr.gov.br/aen/Noticia/Com-nova-interface-Menor-Preco-mostra-onde-lista-de-compras-fica-mais-barata) (2024-12-16) | Prices come from electronic fiscal receipts in real time; shopping-list optimiser; free app (launched 2016 [snippet]) | Alive; Rio Grande do Sul has its own version [snippet] | Depends on tax e-invoicing Canada lacks [memory] |
| Argentina [SEPA / Precios Claros](https://datos.gob.ar/ar/dataset/produccion-precios-claros---base-sepa) [snippet] | Supermarkets report daily; open datasets | Datasets dated July 2026 [snippet]; fetch failed | Official status not confirmed |
| Mexico Profeco "Quién es Quién en los Precios" [snippet] ([2025](https://www.elimparcial.com/dinero/2025/03/05/profeco-lanza-nuevo-sitio-web-para-comparar-precios-de-productos-basicos-y-ahorrar-dinero/)) | Surveyed reference prices; used to check Buen Fin fake deals | Alive (Nov 2026) | Reference only, limited items |
| Cyprus e-kalathi, UAE, Barbados PriceCheck, Malaysia PriceCatcher [snippet] ([Cyprus](https://cyprus-mail.com/2026/04/20/e-kalathi-app-has-failed-to-see-supermarkets-drop-prices)) | Government comparison of limited baskets | Alive 2026 (Barbados launched 2024) | Cyprus criticised for limited range and no price effect |
| Australia | ACCC won "was price" cases: Coles, 13 of 14 sample "Down Down" tickets misleading ([CHOICE, May 2026](https://www.choice.com.au/about-us/media/media-releases/2026/may/federal-court-finds-coles-misled-consumers-with-down-down-promotions)); Woolworths ruling reported later [snippet]. Price API only proposed [snippet] | Not a tool | Test is "reasonable period", no fixed number of days |
| France shrinkflation signage (from 2024-07-01) | Stores over 400 m2 must flag shrunk products | [Que Choisir, 2024-07-10](https://www.quechoisir.org/actualite-shrinkflation-l-obligation-d-affichage-peu-respectee-n128118/): no notice in about 95% of 423 stores | Early snapshot; no later evaluation found |

## 4. Food-quality and nutrition-per-dollar tools

| Product | Owner / price / platforms | Status | Data | Features | Weakness |
|---|---|---|---|---|---|
| [Yuka](https://yuka.io/en/) | Yuka (FR); free, pay-what-you-choose premium about $10-20/yr [snippet]; 2025 premium revenue $11.9M ([independence](https://yuka.io/en/independence)); iOS, Android | Alive; site counter about 91M users | [Own database](https://help.yuka.io/l/en/article/5a4z64amnk) since Jan 2018 (left Open Food Facts): users add photos, control systems, brand feeds | +IQ (60% Nutri-Score, 30% additives, 10% organic; [method](https://help.yuka.io/l/en/article/ijzgfvi1jq)) +CS ~CA [memory] | No price at all; closed data; additive scoring debated [snippet] |
| Protein-per-dollar calculators ([ProteinBro](https://proteinbro.pages.dev/tools/protein-per-dollar-calculator), CalcTune, Nutrola) [snippet] | Free web pages / vendor content | Alive | USDA nutrition plus typed or average prices | +N$ (protein only) | Static or manual prices; ignores calories and protein quality |
| Costco nutrition calculator [snippet] ([site](https://costcoguides.com/costco-nutrition-calculator/)) | Fan site | Alive | Costco items | ~N$ | One store |

No mainstream app joining live local prices to nutrition was found.

## 5. Shrinkflation trackers

- [Mogelpackungsliste](https://www.vzhh.de/mogelpackungsliste) (Verbraucherzentrale Hamburg): consumer-submitted form (old/new size and price, photos) plus staff checks and manufacturer replies; about 1,000 entries, latest December 2026; reports per-unit increase. Alive, best model seen. Germany only; not offered as open data as far as seen. +UP +SH +CS.
- Consumer World / Mouse Print (Edgar Dworsky, US), active 2026 [snippet]; hand-picked examples, not a database.
- Shrinkflation Tracker (Sam Lader, 2023, [BoingBoing](https://boingboing.net/2023/09/15/shrinkflation-database-tracks-diminishing-size-of-food-products.html)) [snippet]: early, mostly UK sweets; status unclear.
- [Open Prices](https://prices.openfoodfacts.org) (Open Food Facts, open source, covered elsewhere): API check 2026-12-23 shows about 360,000 prices, of which **979 in CAD**. Useful backend; Canada is nearly empty.

## 6. Crowdsourcing references

### MyFitnessPal
- Launched 2005, ad-funded; 40M users 2013; bought by Under Armour 2015 for $475M (about 80M users); 150M-account breach 2018; sold to Francisco Partners 2020 for $345M; bought Cal AI 2026 ([Wikipedia](https://en.wikipedia.org/wiki/MyFitnessPal)).
- Database grew from user-added entries. Official help says [some entries are inaccurate or incomplete](https://support.myfitnesspal.com/hc/en-us/articles/360032622691-Some-food-information-in-the-database-is-inaccurate-Can-I-edit-it) [snippet]; review could not keep up with submissions, and Nutritionix data was brought in ([Syndigo case study](https://syndigo.com/?p=75550), [snippet]). Green-check "verified" meaning is disputed by users [snippet].
- Barcode scan moved to Premium, 2022-10-01 ([official blog](https://blog.myfitnesspal.com/barcode-scan-moving-to-myfitnesspal-premium/), [snippet]): data contributed by users ended up behind a paywall.
- Database size and growth curve: not found. Public API closure: [memory], not verified.

### GasBuddy
- Founded 2000 as a volunteer-style community site; for-profit 2004; bought by OPIS (UCG) 2013; PDI Technologies 2021 ([Wikipedia](https://en.wikipedia.org/wiki/GasBuddy)). Revenue: business services and data; location-data sale dispute surfaced 2017.
- Contribution works through points and prize draws, timestamps on every price, and reportedly geofenced submissions [snippet]. Weakness: stale prices in quiet areas [snippet].
- Why it works and groceries do not (my inference): a station has a few prices on a visible sign; a supermarket has tens of thousands.

## 7. Failures and near-failures

| Service | What happened | Documented reason |
|---|---|---|
| mySupermarket (UK) | Comparison service closed 2020-03-01 after about 14 years ([coverage](https://betterretailing.com/mysupermarket-grocery-price-comparison-closes), [snippet]) | Only "shift attention to other business areas". No real postmortem found |
| Trolley (near-failure, 2022) | [MSE 2022-06-28](https://www.moneysavingexpert.com/news/2022/06/supermarket-comparison-site-could-be-forced-to-close-down-due-to/): could not afford a data licence, crowdfunded £28,800. Survived; [MSE funded a year](https://www.trolley.co.uk/our-sponsors/) | Data licensing (a cease-and-desist from a data broker per other coverage [snippet]) |
| Favado (US) | Closed April 2019 ([Coupons in the News](http://couponsinthenews.com/2019/04/03/favado-grocery-app-is-shutting-down-for-good-this-time/)) | Too little customer interest. Contributors (bloggers) left after being charged for the coupon database; stores vanished from the app |
| PoachIt (US, general price tracker) | Closed 2015 ([TechCrunch](https://techcrunch.com/2015/05/18/price-tracking-service-poachit-shuts-down)) | No confirmed cause; article suggests weak demand, email deliverability, item-tracking difficulty |
| Basket (US) | Sold to Fobi 2022; app apparently neglected [snippet] | Not documented |

I found **no published postmortem of a crowdsourced grocery-price startup**. Do not claim a documented pattern of why they die.

## 8. Lessons for a volunteer Canadian project

1. **Do not start from an empty crowd.** Basket seeded with paid missions; Yuka started on Open Food Facts; CAD Open Prices is under 1,000 entries. Seed with flyers/public data (Lowtein shows this works for fresh goods), let people fill gaps.
2. **Treat data access as the main risk.** Trolley's crisis and Grocer.nz's stated exposure. Know the source and licence of every price before launch; keep a source that survives a blocked scraper (receipts, shelf photos, flyers, StatCan).
3. **Never tax contributors.** Favado lost its contributors by charging them; MFP's paywalled barcode scanner was unpopular. Publish data under an open licence to make that promise credible.
4. **Moderate from day one.** MFP shows volume beats review capacity. Require photo, date, store, and size; show entry age; keep verified and unverified apart.
5. **Shrinkflation is the easiest crowd task** (one form, rare event, lasting value): copy the Hamburg fields and publish manufacturer replies.
6. **Fake-sale detection needs your own dated history.** Start collecting immediately, even before the UI exists. Show "usual price over N weeks" rather than asserting a sale is illegal; courts use "reasonable period".
7. **Few users is normal.** Israel's sites reached under 2% of households; media price surveys carried the effect. Plan monthly journalist-ready reports.
8. **Fixed public baskets get gamed** (Israel 2026). Vary or keep broad what you measure.
9. **Advocacy lever:** ask for mandatory machine-readable price publication (Israel, Croatia). One volunteer-friendly file format beats scraping many sites.

## Gaps and doubts

- Not confirmed: German price trackers, Prisjakt, Romania Monitorul Prețurilor, Slovenia/Italy schemes, Portugal, UK regulator actions.
- Argentina and ACCC primary pages failed (502, 403); status rests on snippets or CHOICE.
- Matpriskollen, Kassalapp and Trolley do not state how data is collected.
- Feature cells list only what was seen; apps were not installed or tested.
- Seasonality/origin: none of these products showed it; it was not searched on its own.
- Yuka availability in Canada is from memory. Basket's current state is unclear.
- Whether Lowtein's "Canada" coverage is usable in smaller cities was not tested.
- Canadian products (e.g. Flipp) are deliberately left to the Canadian-market agent.

## Search log

- supermarket price comparison price history tracker Trolley.co.uk 2026
- heisse-preise.io Austrian grocery price tracker open source
- German supermarket price history tracker app shrinkflation 2026 Smhaggle OR marktguru OR Preisradar Supermarkt
- Australia Coles Woolworths price history tracker app 2026 fake discounts ACCC
- New Zealand Grocer.nz OR PriceSpy supermarket price comparison 2026
- Norway Sweden Denmark grocery price comparison app price history Prisjakt Kassalapp Matpriskollen 2026
- Basket app grocery price comparison US crowdsourced 2026 shut down
- Kassalapp Norway grocery price history API app kassal.app
- Matpriskollen app Sweden food prices who owns how it collects data
- Israel price transparency law supermarkets mandatory price publication Pricez CHP evaluation
- government supermarket price comparison platform 2026 Argentina Greece Romania Portugal Brazil Mexico
- Grocer.nz supermarket price comparison app price history
- "Precios Claros" Argentina 2025 2026 SEPA
- Monitorul Preturilor OR "Menor Preço" OR Profeco 2026
- UK CMA / EU government grocery price publication law 2025 2026
- Croatia daily price lists apps
- Yuka 2026 business model database Canada criticism
- nutrition per dollar / protein per dollar tool 2026
- MyFitnessPal database history accuracy acquisitions
- GasBuddy crowdsourced incentives owner accuracy
- shrinkflation tracker database crowdsourced 2026
- crowdsourced grocery price comparison startup shut down; mySupermarket closure
- Australian grocery price history app Frugl WiseList 2026
- mySupermarket closing 2020 reason The Grocer
- grocery price comparison app shutting down blocked scraping cease and desist
- Fobi Basket acquisition cease trade order
- Yuka methodology; Yuka own database user additions
- MyFitnessPal barcode scanner premium, API, database size
- Trolley.co.uk price history data collection; 2022 crowdfunding outcome
- why crowdsourced grocery price apps fail postmortem (extended)
- France réduflation affichage bilan
- Nota Paraná Menor Preço 2026; Profeco Quién es Quién 2026; Matpriskollen datakälla (Swedish)
- US grocery price history app 2026 receipt scanning crowdsourced
- cijene.dev / usporedicijene Croatia 2026
