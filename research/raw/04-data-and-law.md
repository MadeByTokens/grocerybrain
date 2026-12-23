# Data sources and Canadian legal limits

Researched 2026-12-23. Not legal advice. Unmarked facts: the page or API was opened or called. `[snippet]` = search result only. `[memory]` = not checked. `[view]` = my own inference.

## Main findings

- No open, national, store-level Canadian grocery price feed was found. StatCan has averages, Open Prices is nearly empty for Canada, Project Hammer covers essentially one Toronto area.
- Nutrition and product identity are well covered (Open Food Facts + Canadian Nutrient File). Ingredients and origin are thin.
- Retailer terms restrict automated collection or reuse. The main legal exposure is contract and copyright in photos and text, more than bare prices.
- Volunteer agents do not remove that exposure: the volunteer breaches the terms, and a project that writes and distributes the tool is likely exposed too.
- Quebec adds real duties: software must be available in French.

## Part A: data sources

### Prices

| Source | Coverage and freshness | Licence / terms | Access, cost | Status |
|---|---|---|---|---|
| StatCan 18-10-0245-01 | 110 products; Canada, 10 provinces, Whitehorse, Yellowknife; monthly from 2017-01; latest month 2026-10, released 2026-12-02 | StatCan Open Licence | Free WDS API (tested), CSV | Alive |
| Open Prices | 360,516 prices worldwide; **979 in CAD, 358 dated 2026**; 125 Canadian locations, 116 with a price | ODbL; proof images CC BY-SA 4.0 [snippet] | Free API (tested), dumps | Alive, very thin in Canada |
| Project Hammer | 8 to 9 grocers, daily since 2024-02-28 | "whatever purposes you want" (see below) | Free CSV (571 MB zip) and SQLite (4.8 MB zip) | Alive (files modified 2026-12-22) |
| Flyers (Flipp) | Very broad [snippet] | Terms **not obtained** (site errors) | No official public API found; third-party scrapers [snippet] | Alive |
| Retailer sites | Current online prices per store | Personal, non-commercial use (Part B) | No official public API found [snippet] | - |
| User shelf photos / receipts | Whatever users submit | Your own terms | Free; OCR optional | - |

**StatCan** ([licence](https://www.statcan.gc.ca/en/reference/licence), [WDS guide](https://www.statcan.gc.ca/en/developers/wds/user-guide))
- Reuse, including commercial, is allowed with a source notice; adapted products must say StatCan does not endorse them. Do not link the data with other databases to identify businesses. [view] A "StatCan average for your province" benchmark is fine; do not use it to label a named store.
- Limits: 25 requests/s per IP. `getCubeMetadata` and `getDataFromCubePidCoordAndLatestNPeriods` both worked for productId 18100245.
- StatCan says these averages should not be used to measure price change over time; use CPI [snippet] ([Daily](https://www150.statcan.gc.ca/n1/daily-quotidien/260401/dq260401a-eng.htm)).

**Open Prices** ([stats API](https://prices.openfoodfacts.org/api/v1/stats), [docs](https://openfoodfacts.github.io/open-prices/guides/data/))
- The 100 newest CAD prices (2026-12-16 to 12-17) all came from a single contributor.
- robots.txt disallows `/api/` for crawlers, crawl-delay 10. Use dumps for bulk.

**Project Hammer** ([site](https://www.projecthammer.org/), [methodology](https://www.projecthammer.org/methodology.html), [data](https://projecthammer.org/get-the-data.html))
- Loblaws, No Frills, Voilà, Metro, T&T, Galleria, Walmart, Save-On-Foods (from 2024-09-28), Sobeys (from 2026-10-09, as the page states).
- **North York (Toronto) only**, except Save-On (one Calgary store). Pickup prices.
- "Sale" and "old price" are the merchant's claim, scraped as shown. Known issues: duplicates, failed store geolocation, multi-buy strings, Walmart prices sometimes 100x off.
- Terms: "You can use this data for whatever purposes you want"; credit Project Hammer for nonprofit/academic use; for-profit users are told *not* to mention it. No formal open licence. [view] The author cannot grant rights the retailers hold; it is scraped data.

**Commercial**
- Apify scrapers: from $0.75 per 1,000 results (Loblaw banners), $15/month + usage (PC Express), $50 per 1,000 searches (multi-retailer) [snippet] ([listing](https://apify.com/sunny_eternity/loblaws-grocery-scraper)). Buying from a scraper does not remove the terms-of-use problem [view].
- HuntPrice claims a multi-city API [snippet] ([apis.io](https://apis.io/providers/huntprice-ca/)); huntprice.ca/api returned 404. Unclear.
- BetterCart: paid analytics, data also offered to academics, per Project Hammer's [links page](https://www.projecthammer.org/youre-not-alone.html). Price not found.
- Other Canadian projects (competitors or partners): [savr.app](https://savr.app) (alive), [grocerytracker.ca](https://grocerytracker.ca) (responds; contents not checked); UofT L'Abbé Lab's FLIP (nutrition, UPC, price; researchers and public-interest groups only).

### Products, barcodes, nutrition, ingredients

**Open Food Facts** (API tested 2026-12-23; [data terms](https://world.openfoodfacts.org/data), [API docs](https://openfoodfacts.github.io/openfoodfacts-server/api/))

| Canada-tagged products | Count | Share |
|---|---|---|
| All | 132,371 | 100% |
| Nutrition facts completed | 118,715 | 89.7% |
| Ingredients completed | 23,578 | 17.8% |
| Origins completed | 4,047 | 3.1% |

- "Completed" is OFF's own flag, not a quality audit. The nutrition figure looks high; verify on a sample.
- Database ODbL, contents DbCL, images CC BY-SA (packaging art may carry other rights). Attribution and share-alike apply to adapted databases.
- Limits: 15 product reads/min/IP, 10 searches/min/IP, no search-as-you-type; custom User-Agent with contact requested; use nightly dumps for bulk; an API usage form is requested. The `ca.` subdomain search returned an account-required page; `world.` worked.
- Free.

**Canadian Nutrient File** ([2026 edition](https://open.canada.ca/data/en/dataset/1b6139bd-ed7e-4043-bc28-ff00e10f3109))
- Published 2026-05-14, record updated 2026-10-04: CSV files and full zip. Open Government Licence - Canada. Free.
- The API `food-nutrition.canada.ca/api/canadian-nutrient-file/` works (5,690 foods); it may still serve 2015 data (not confirmed).
- Generic foods, no barcodes. Good for "nuggets vs chicken breast" reference values.

**Other**
- USDA FoodData Central: CC0, free key, 1,000 requests/h/IP [snippet] ([guide](https://fdc.nal.usda.gov/api-guide)). US products.
- Edamam: $14 / $69 / $299 per month, attribution badge [snippet, third-party pages]. Nutritionix: from $499/month, no public free tier [snippet, competitor page]. [view] Neither is needed.
- GS1 Canada: subscriptions for brand owners ($26.25 to $525/yr) [snippet] ([site](https://gs1ca.org/barcodes/)); no consumer lookup feed found.
- Receipt OCR: Veryfi free 100 docs/month, then $500/month plan at $0.08/receipt; Mindee free 250 receipts/month, then $0.10 down to $0.01 [snippet] ([Veryfi](https://veryfi.com/pricing), [Mindee](https://mindee.com/fr/product/receipt-ocr-api)). On-device OCR avoids cost and uploads [view].

### Origin and seasonality

- **Foodland Ontario availability guide**: open XLSX (EN/FR, fruits and vegetables), Open Government Licence - Ontario, record updated 2025-08-01 ([dataset](https://data.ontario.ca/dataset/foodland-ontario-fruits-and-vegetables-availability-guide)). The only open dataset found.
- BC: [BuyBC seasonal chart PDF](https://buybc.gov.bc.ca/app/uploads/sites/386/2020/10/Seasonal-Chart.pdf) (2020 upload) [snippet]. Alberta: agriculture department chart [snippet]. Newfoundland: [farm guide](https://www.gov.nl.ca/farm-guide/seasonality/) [snippet]. Quebec: MAPAQ [harvest calendar, 2013](https://www.mapaq.gouv.qc.ca/fr/Publications/Calendrierdesrecoltes_2013.pdf) [snippet]. Nova Scotia: not found. Reuse licences not checked; facts can be re-keyed with a citation [view].
- Origin: imported prepackaged fresh produce (and other listed foods) must show "Product of [country]" ([CFIA consumer page](https://inspection.canada.ca/en/food-labels/labelling/consumers/country-origin), [industry page](https://inspection.canada.ca/en/food-labels/labelling/industry/fresh-fruits-vegetables)), with exemptions for some mixed packs. Rule for loose bulk bins: not found. No open per-product, per-store origin feed found; it has to be crowdsourced.

## Part B: law

### Retailer terms

| Retailer | What the terms say | Source |
|---|---|---|
| Walmart Canada | Personal, non-commercial use; bans "spiders, robots, avatars or intelligent agents" to "scrape, navigate or search this Site"; no copying or publishing; user indemnifies on a full-indemnity basis; bot challenge on site | [terms](https://www.walmart.ca/en/help/article/terms-of-use/e4f09ed615244a33b8493381499a07e1) |
| Loblaw (loblaws.ca / PC Express) | Personal, non-commercial use; limited copying only; effective 2023-12-01. No explicit scraping or agent clause found by keyword search | [terms](https://www.loblaws.ca/en/termsofuse) |
| Metro | Personal, non-commercial use; unauthorized reproduction or distribution of site content prohibited | [terms](https://www.metro.ca/en/terms-of-use) |
| Sobeys | Personal and non-commercial use; no copying, re-using or distributing content without written permission; indemnity clause covers user submissions. No scraping clause found by keyword | [terms](https://www.sobeys.com/terms-and-conditions) |
| Voilà | Same wording as Sobeys | [terms](https://voila.ca/content/terms-and-conditions--conditions-generales) |
| Amazon.ca | Page returned 403, not read. [memory] bans data mining, robots and similar extraction tools; Amazon conditions now require AI agents to identify themselves (see Part C) | - |
| Save-On, Flipp | Not retrieved | - |

### Cases

- **Century 21 v Rogers (Zoocasa), 2011 BCSC 1196**: browse-wrap terms binding because Zoocasa knew of them; $1,000 contract damages and a permanent injunction; copyright infringement for property descriptions and photos ($30,750 and $1,250 statutory damages to two agents); fair dealing failed; trespass to chattels failed; claims against parent Rogers dismissed ([Sookman, 2011-09-08](https://barrysookman.com/2011/09/08/website-terms-copyright-used-to-shut-down-real-estate-data-scraping-in-century-21-v-rogers/)).
- **Trader v CarGurus, 2017 ONSC 1841**: scraped and framed car photos infringed; statutory damages about $305,000 [snippet] ([McCarthy](https://www.mccarthy.ca/en/insights/blogs/techlex/information-location-tool-and-fair-dealing-copyright-defenses-rejected-trader-v-cargurus)).
- **CCH v Law Society, 2004 SCC 13**: originality needs skill and judgment, not purely mechanical; labour alone is not enough ([Shift Law](https://shiftlaw.ca/copyright-and-factual-content/); SCC page not readable). Facts are not protected; a selection or arrangement of data can be.
- **TREB v Commissioner of Competition, 2017 FCA 236**: TREB's MLS compilation failed originality [snippet]; 2023 FCA 70 treated those copyright remarks as obiter [snippet] ([Mondaq](https://www.mondaq.com/canada/copyright/1335012/fca-upholds-trrebs-copyright-claims-in-its-trreb-mls-system)).
- **TREB v Mongohouse (FC, April 2019)**: permanent injunction against scraping MLS data; declared copyright and s. 41.1 circumvention breach. **Consent order, no reasons**, so weak precedent ([Shift Law](https://shiftlaw.ca/copyright-and-factual-content/)).
- **CanLII v Caseway** (filed 2024-11): bulk scraping claim in contract and copyright; settled, terms undisclosed, reported 2026-03 [snippet] ([The Logic](https://thelogic.co/briefing/canlii-and-legaltech-startup-caseway-settle-lawsuit-over-allegations-of-ai-scraping/)).
- [view] A price is a fact. Risk comes from (1) breaking terms you know about, (2) copying photos and descriptions, (3) getting around bot blocks.

### Competition Act

- **Ordinary selling price** ([Bureau page](https://competition-bureau.canada.ca/en/deceptive-marketing-practices/types-deceptive-marketing-practices/ordinary-selling-price), modified 2025-12-18): a "regular" price must pass a volume test (more than 50% of sales at that price or higher) or a time test (offered in good faith for a substantial period), "usually within a year". The business must be able to prove it.
- The older [2009-10 guidelines](https://competition-bureau.canada.ca/sites/default/files/attachments/2022/20100409_OrdinaryPriceClaims-e.pdf) use 12 months for volume and 6 months for time [memory; snippets conflict]. Check before coding any rule.
- **Bill C-59** (Royal Assent 2024-06-20): burden for ordinary-price claims moved to the seller; only government-imposed charges may be left out of the advertised price; private access to the Tribunal from 2025-06-20, with leave on a public-interest test [snippet] ([McCarthy](https://www.mccarthy.ca/en/insights/publications/significant-amendments-competition-act-are-finally-here), [Osler](https://www.osler.com/en/insights/updates/private-right-of-access-for-relief-from-anti-competitive-harm-now-in-force-in-canada/)). Statute text blocked (Justice Laws bot check).
- **Drip pricing** ([Bureau](https://competition-bureau.canada.ca/en/deceptive-marketing-practices/drip-pricing), modified 2026-08-24): mandatory fees must be in the price unless government-imposed. Cineplex $38.9M penalty upheld 2026 [snippet].
- Corporate penalties: greater of $10M ($15M repeat) or a benefit/revenue-based amount (3% of worldwide revenue) [snippet].
- [view] Only a tribunal or court decides a violation. An app's short, single-store history cannot prove the legal test, which turns on the seller's sales volume or time.

### Unit price labelling

- **Quebec**: the only province with mandatory unit pricing ([CP24, 2026-06-22](https://www.cp24.com/news/canada/2026/06/22/manitoba-plans-to-mandate-unit-pricing-to-combat-shrinkflation/)); in place since 2001 [snippet].
- **Quebec changes in force May 2025** ([OPC](https://www.opc.gouv.qc.ca/en/consumer/topic/price-discount/store/food-products/), updated 2025-05-30): same unit for like products (where exempt from individual labelling); regular price next to the sale price; non-member price side by side with the member price, member price at most 25% larger; same for "3 for $5" vs single price. Applies to shelves, online and flyers. [view] Quebec flyers therefore state regular prices, useful data.
- **Manitoba**: announced intention to mandate unit pricing (2026-06-22); no bill found.
- Other provinces: voluntary or none [snippet]. Ontario bill: not found.
- **Federal Bill C-226** (food price transparency framework): third reading in the House as of 2026-11-23, not law ([openparliament](https://openparliament.ca/bills/45-1/C-226/)). The Bloc says committee changes weakened it to a consultation report.

### Competition Bureau grocery work

- 2023 [Retail Grocery Market Study](https://publications.gc.ca/collections/collection_2023/isde-ised/Iu54-124-2023-eng.pdf): concentrated market; recommended harmonized unit pricing [snippet].
- 2026-06-16: [food supply chain examination](https://www.canada.ca/en/competition-bureau/news/2026/06/competition-bureau-to-examine-competition-across-canadas-food-supply-chain.html) covering loyalty programs, pricing algorithms, shrinkflation, skimpflation; final report spring 2027.
- 2026-09-28: [investigation into minimum advertised pricing](https://www.canada.ca/en/competition-bureau/news/2026/09/competition-bureau-concerned-that-grocery-deals-are-being-kept-from-canadians.html).

### Grocery Code of Conduct

In force 2026-01-01; five largest retailers joined; voluntary; governs supplier-retailer dealings, and the government says it will not directly affect food prices ([QP note](https://search.open.canada.ca/qpnotes/record/aafc-aac,AAFC-2026-QP-00011)). Little relevance to the app.

### Calling a sale "fake" (defamation)

- Grant v Torstar (SCC 2009) added a "responsible communication on matters of public interest" defence, open to non-journalists [snippet] ([summary](https://en.wikipedia.org/wiki/Grant_v_Torstar_Corp)).
- [memory] Common law: truth is a full defence but the publisher must prove it; corporations can sue; injurious falsehood is another route. Quebec civil law is fault-based, and even true statements can be actionable. Ontario and BC have anti-SLAPP laws.
- [view] Publish the observation, not the verdict: "Sale $4.99. In our records at this store it was $4.99 on 71 of the last 90 days" (illustrative). Avoid "fake", "scam", "illegal". Show sample size, source and dates; offer corrections; moderate free-text accusations.

### French (Quebec)

- Charter of the French Language ([C-11](https://www.legisquebec.gouv.qc.ca/en/document/cs/C-11)): s. 52.1, **all software, installed or not, must be available in French** unless no French version exists, on terms no less favourable; s. 52, catalogues and similar public documents in French.
- Commercial websites serving Quebec need French [snippet] ([Éducaloi](https://educaloi.qc.ca/en/understanding-the-law/language-legislation-does-your-website-comply)). Whether a free non-profit app is covered: not found. [view] Ship bilingual.

### Privacy (receipts, accounts, location)

- PIPEDA applies to commercial activity. Non-profits are **not automatically exempt**, and a free service can still be commercial when seen in its whole business model ([OPC bulletin](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/pipeda-compliance-help/pipeda-interpretation-bulletins/interpretations_03_ca/)).
- Quebec Law 25: may reach non-profits and out-of-province operators; privacy impact assessment before sending personal information outside Quebec [snippet] ([BLG](https://www.blg.com/insights/2026/02/quebecs-private-sector-act-compliance-guide-for-organizations), [NatLawReview](https://natlawreview.com/article/quebec-s-new-privacy-law-25-there-nonprofit-exception)). AB and BC have their own private-sector acts [memory].
- Receipts can show card digits, loyalty number, cashier name, time and place, and health-revealing purchases. [view] Comply as if covered: redact on device, upload only line items and store, discard images, no account required, coarse time, publish a privacy policy.

## Part C: volunteer collection

### C1. Shoppers photographing shelf tags

- A store is private property. Ontario's [Trespass to Property Act](https://www.ontario.ca/laws/statute/90t21): engaging in an activity the occupier prohibits, or not leaving when directed, is an offence (s. 2; fine up to $10,000). Other provinces have similar laws [memory].
- [view] Taking a photo is not itself unlawful; a store can forbid it or ask the person to leave, and the volunteer should comply.
- Grocer photography policies: not found. Incidents of Canadian grocers stopping shoppers from photographing price tags: not found. A Value Village store posted a camera ban [snippet] ([Daily Hive](https://dailyhive.com/canada/value-village-prohibiting-filming-cameras)); not a grocer.
- Loblaw receipt-check disputes show staff-shopper friction is real [snippet] ([CBC](https://www.cbc.ca/lite/story/1.6876399)).
- [view] In-app guidance: photograph tags only, no people or staff; stop if asked; never enter staff areas; strip EXIF, keep only store and date. Do not tell volunteers they have a right to photograph.

### C2. Volunteers running their own AI agents on retailer sites

**Terms** (table in Part B): every one read limits use to personal, non-commercial purposes; Walmart expressly bans robots and "intelligent agents". [view] Collecting for a shared public database is arguably outside "personal" use at all of them.

**Amazon**
- Amazon's Conditions of Use: "No Agent may access, use, or interact with Amazon Services unless, at all times, it identifies itself and operates in strict accordance with" the Agent Terms ([Conduct Atlas copy, captured 2026-09-14](https://conductatlas.com/platform/amazon/amazon-conditions-of-use/provision/CA-P-018576/agent-must-identify-itself-in-all-requests/); third-party, and whether amazon.ca uses the same text was not confirmed). Agents limited to public parts of the site ([Cooley, 2026-03-17](https://www.cooley.com/news/insight/2026/2026-03-17-court-finds-ai-agent-may-violate-state-federal-law-by-accessing-amazon-accounts-without-authorization)).

**Who is liable** [view, partly memory]
- The volunteer accepts the terms (by use or by account), so breach of contract falls on them first. Walmart's terms make the user indemnify Walmart for use of the site and breach. Accounts can be closed, including loyalty accounts.
- The project is not shielded by using volunteers: possible claims for inducing breach of contract, authorizing copyright infringement, or acting jointly [memory]. A published "collect from retailer X" skill is direct evidence of knowledge and intent. Century 21 bound a scraper that knew the terms.
- In Amazon v Perplexity, the US Ninth Circuit held in August 2026 that the **user**, not Perplexity, was accessing Amazon when directing the agent, and lifted the injunction on the US hacking statute ([Engadget](https://www.engadget.com/2230471/perplexity-has-successfully-overturned-amazon-injunction-on-its-ai-shopping-bot)). Do not rely on this: US law, one claim, shifts exposure toward the volunteer, and the case continues.
- AI providers' own usage rules may restrict this use; not checked.

**Bypassing technical blocks**
- Copyright Act s. 41 / 41.1 ([Royal Assent text of Bill C-11](https://www.parl.ca/documentviewer/en/41-1/bill/c-11/royal-assent/page-72?col=2)): no circumventing an effective access-control measure protecting a work, and no offering services or distributing technology designed primarily to circumvent. [view] A shared skill that solves CAPTCHAs or spoofs fingerprints to reach copyrighted pages is exposed under the services and devices bans, not just the volunteer. Whether bot detection is a "technological protection measure" is unsettled; Mongohouse declared a breach, but on consent.
- Criminal Code s. 342.1 ([RCMP summary](https://rcmp.ca/en/cyber-choices/cybercrime-and-criminal-code)): fraudulently, gaining access to a computer system without authorization (statute also requires "without colour of right" [snippet]). s. 430(1.1) covers interfering with lawful use of data (relevant if many agents load a site). No Canadian case applying either to price scraping was found. [view] Low likelihood for polite reading of public pages; it rises sharply with logins, evading blocks, or continuing after being told to stop.

**Design rules if agents are used at all** [view]: public logged-out pages only; identify the agent honestly; stop at any CAPTCHA, block or refusal; honour robots.txt and low rates; no stored credentials; no images or descriptions; show the volunteer the risk before they start; keep a per-retailer kill switch. Safer alternatives for volunteer agents: cleaning and matching data, reading the volunteer's own receipts, checking photos already submitted, asking retailers for permission.

### C3. Retailers and marketplaces acting against agents and trackers

- **Amazon v Perplexity** (US): cease-and-desist and suit November 2025; preliminary injunction 2026-03-10; reversed August 2026; some claims (iOS app CFAA, California anti-hacking, interference with contracts) later allowed to proceed [snippet] ([MediaPost](https://www.mediapost.com/publications/article/419778/), [Cooley](https://www.cooley.com/news/insight/2026/2026-03-17-court-finds-ai-agent-may-violate-state-federal-law-by-accessing-amazon-accounts-without-authorization)).
- **Amazon blocked Meta's Muse agent**, September 2026, with a popup citing its Conditions of Use ([iPhone in Canada, 2026-09-21](https://www.iphoneincanada.ca/2026/09/21/metas-muse-ai-blocked-from-completing-amazon-purchases/)). Blocking of ChatGPT's agent also reported [snippet].
- **Loblaw against price trackers**: no cease-and-desist, takedown or suit found. Absence of a report is not tolerance. Project Hammer has run since 2024.
- **Walmart**: bot challenge on walmart.ca (observed). No legal action against a Canadian tracker found.
- **Austria** (heisse-preise, open-source grocery price history): no retailer block or suit reported; the competition authority noted legal uncertainty from anti-crawling terms and missing APIs, and favoured mandatory retailer data APIs ([Trending Topics, 2023-09-18](https://www.trendingtopics.eu/online-preisvergleiche-warum-derart-heftig-um-supermarktpreise-gekaempft-wird/)). [view] A good advocacy precedent.

### C4. Sampling for sound averages

**StatCan** (all [snippet]; its pages refused automated fetch)
- Food prices come mostly from retailers' scanner (point-of-sale) data, nearly 500 grocery outlets, all provinces and the three territorial capitals; retailers without scanner data are priced from websites or flyers ([From Shelf to Statistic, 2024](https://www150.statcan.gc.ca/n1/pub/62f0014m/62f0014m2024003-eng.htm)).
- Monthly release. The CPI uses two weeks of scanner data plus web and flyer prices; the average-price table uses a full month of scanner data only.
- Nearly 200 representative food products priced monthly. Web scraping is used in some non-food CPI components ([CPI Reference Paper ch. 5](https://www150.statcan.gc.ca/n1/pub/62-553-x/2023001/chap-5-eng.htm)).
- Minimum sample or suppression rule for average retail prices: not found.

**International guidance**: the IMF CPI Manual update recommends a minimum of **8 to 10 prices per elementary aggregate**, allocating more collection where price variation and expenditure weight are higher ([IMF overview](https://www.imf.org/-/media/files/data/cpi/2019/overview-of-updated-cpi-manual.pdf.md)).

**Suggested app rules** [view, starting points, not a standard]
- Never average across stores, weeks and sizes blindly: compare unit prices of the same barcode.
- Show a regional average only with at least 10 observations from at least 5 stores and 3 contributors in the window; otherwise show the single observation with its date.
- Use medians; flag outliers (decimal errors); record regular, sale and member prices separately.
- For "usual price" history: at least one observation per store-product-week over 3 months before saying anything; 12 months to approximate the Bureau's window.
- Start with a fixed basket (a few dozen staples, a few stores per city) with volunteers assigned to it; unplanned photos alone give a biased, sparse sample.
- One contributor currently dominates Canadian Open Prices, so weight or cap per contributor.

## Safest data strategy, ranked by risk [view]

| Rank | Source / practice | Risk | Notes |
|---|---|---|---|
| 1 | StatCan, CNF 2026, Foodland Ontario | Very low | Attribute. Averages and reference data only |
| 2 | Open Food Facts | Low (licence duty) | ODbL: attribute, share adapted database, separate tables, contribute back |
| 3 | Own crowdsourcing: barcode + shelf price + unit size from shoppers' photos | Low | Best core. Leave if asked. Submit to Open Prices under ODbL. Gives shrinkflation and origin history. Needs anti-abuse checks |
| 4 | Receipts | Low to medium | Privacy duties; process on device |
| 5 | Project Hammer for history and prototyping | Medium | Scraped origin, informal licence, one area. Label as such; check licence compatibility before mixing |
| 6 | Flyer data (Flipp) or retailer permission | Medium to high without permission | Ask first; terms not verified |
| 7 | Volunteer agents reading public retailer pages; own scraping; bought scraper output | High | Terms restrict or forbid; project likely shares liability |
| 8 | Bypassing bot checks or logins; copying photos or descriptions; naming stores as "scammers" | Very high | Do not do it |

Cold start: ship unit price, nutrition per dollar, seasonality and provincial benchmarks first (ranks 1 to 3 need no price history). Sale analysis improves as history builds.

## Gaps and doubts

- Competition Act and Criminal Code text not read (Justice Laws 403); penalties and C-59 details rest on secondary snippets. OSP time windows conflict.
- Amazon.ca terms not read (403). Save-On and Flipp terms not read. Loblaw, Sobeys and Voilà checks were keyword searches, not full reads. Retailer robots.txt not checked.
- CCH, TREB FCA, CarGurus judgments not read directly. Defamation, injurious falsehood and project liability theories largely from memory.
- StatCan method pages refused fetch; no minimum-sample rule found. IMF figure read from an overview summary, not the manual chapter.
- OFF completeness flags not sampled; Canada tag may include products no longer sold.
- Project Hammer files not downloaded; row counts and recency per vendor unverified.
- Not found: official retailer APIs, loose-produce origin rule, Nova Scotia seasonality, BetterCart price, non-profit/app exemption under the French Charter, grocer photography policies, Canadian actions against price trackers.
- Vendor prices (Edamam, Nutritionix, Veryfi, Mindee, Apify) are snippets.
- ODbL compatibility between Hammer, user submissions and OFF needs a proper check.

## Search log

WebSearch (standard):
1. StatCan 18-10-0245-01 Web Data Service API Open Licence
2. Project Hammer Canada grocery price data download 2026
3. Open Prices API licence ODbL Canada 2026
4. Canadian Nutrient File download CSV API licence
5. Flipp flyer data API terms scraping
6. Loblaw PC Express terms prohibit scraping
7. commercial API Canadian grocery prices pricing 2026
8. Century 21 v Rogers; Trader v CarGurus; CanLII v Caseway
9. TREB v Mongohouse; TREB v Commissioner of Competition copyright
10. Competition Act 2024-2025 amendments ordinary selling price drip pricing
11. Quebec unit price regulation Bill 72
12. unit pricing provinces 2025-2026; Manitoba unit pricing bill (2 queries)
13. Grocery Code of Conduct 2026
14. Competition Bureau grocery report 2025-2026
15. Bureau ordinary selling price tests; penalties; drip pricing (3 queries)
16. Quebec French Charter website non-profit
17. PIPEDA non-profit; Quebec Law 25 non-profit (2 queries)
18. Grant v Torstar, defamation
19. seasonality calendars; CFIA country of origin (4 queries)
20. Century 21 2011 BCSC 1196; Mongohouse; CarGurus and CCH; CCH skill and judgment (4 queries)
21. Quebec food price per unit loyalty 2025
22. Loblaw deceptive pricing fines
23. BetterCart / grocerytracker / HuntPrice / FLIP
24. USDA FDC, Edamam, Nutritionix, GS1, receipt OCR pricing
25. Flipp terms robots
26. grocery store photographing price tags Canada (2 queries)
27. Amazon v Perplexity shopping agent ruling
28. Amazon.ca Conditions of Use agents
29. Loblaw price tracker cease and desist
30. retailer blocks price comparison app
31. heisse-preise supermarkets reaction
32. StatCan CPI food price collection; From Shelf to Statistic (2 queries)
33. IMF/ILO CPI manual minimum price quotes
34. Criminal Code 342.1 scraping; Copyright Act s. 41 (2 queries)

Read-only API calls: StatCan WDS, Open Food Facts v2, Open Prices v1, CNF, data.ontario.ca and open.canada.ca CKAN.
