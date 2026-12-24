# Data sources: developer reference

Tested on 2026-12-23 unless marked **[agent]** (from a research report, not re-checked). Read the licence column before
publishing anything. More sources: [raw report 04](../research/raw/04-data-and-law.md).

## Summary
| Source | Gives | Licence | In first version |
|---|---|---|---|
| Statistics Canada 18-10-0245-01 | Average price, 110 foods, by province | [StatCan Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence) | Yes |
| Statistics Canada 18-10-0004 (CPI) | Price movement over decades | Same | Yes |
| Canadian Nutrient File | Nutrition of basic foods | Open Government Licence - Canada [agent] | Yes |
| Open Food Facts | Packaged products, nutrition, ingredients | ODbL; photos CC BY-SA [agent] | Yes |
| Lowtein | Weekly best flyer prices | CC BY 4.0 | Optional |
| Project Hammer | Daily prices of single products | Informal: free to use, credit asked | Optional |
| Open Prices | Crowdsourced prices | ODbL [agent] | Later: also receives ours |
| Foodland Ontario guide | Local seasons | Open Government Licence - Ontario [agent] | Later |

**Keep each source in its own files.** ODbL requires adapted databases to be shared under ODbL; Project Hammer's informal
terms may not allow that. Join them on the phone at display time, or get advice first.

## Statistics Canada: average prices
- Bulk: `https://www150.statcan.gc.ca/n1/tbl/csv/18100245-eng.zip` (1.7 MB; about 144,000 rows).
- Columns used: `REF_DATE` (YYYY-MM), `GEO`, `Products` (includes the size, e.g. "Butter, 454 grams"; some have trailing
  spaces), `VALUE`. File starts with a byte-order mark: read as `utf-8-sig`.
- Coverage: January 2017 to October 2026, released 2026-12-02 (about two months late). Canada and 10 provinces.
  Whitehorse and Yellowknife since September 2025, not all foods. No Nunavut.
- Notes API: POST `[{"productId":18100245}]` to `https://www150.statcan.gc.ca/t1/wds/rest/getCubeMetadata`.
  [API guide](https://www.statcan.gc.ca/en/developers/wds/user-guide).
- **Traps:** an average mixes brands and quality, so a budget brand always looks cheap. "Should not be used as a
  representative measure of pure price change through time." More stores were added from January 2024. Values get revised.
  No chicken nuggets.

## Statistics Canada: price index (CPI)
- Bulk: `https://www150.statcan.gc.ca/n1/tbl/csv/18100004-eng.zip` (15 MB). Up to November 2026, monthly.
- By region: milk, butter, eggs, chicken. Canada only: bread, rice, apples, potatoes. Chicken breast and ground beef have
  their own index only since April 2024, Canada only.
- **Trap:** it is an index (base year = 100), not dollars. Say "butter costs 12% more than two years ago" (made-up
  number). Some series use a different base, shown in the name, e.g. `(202404=100)`: never mix bases.

## Canadian Nutrient File
- API, no key: `https://food-nutrition.canada.ca/api/canadian-nutrient-file/food/?lang=en&type=json` (list) and
  `.../nutrientamount/?lang=en&type=json&id=841` (per 100 g). French: `lang=fr` (not tested).
- [2026 edition files](https://open.canada.ca/data/en/dataset/1b6139bd-ed7e-4043-bc28-ff00e10f3109) [agent]. The API may still
  serve older data: prefer the files.
- Codes checked, protein per 100 g: raw skinless chicken breast 841 (22.5), grilled 7322 (30.5), nuggets 7034 (12.4) and
  7035 (14.4). **Trap:** compare raw with raw and cooked with cooked.

## Open Food Facts
- One product: `https://world.openfoodfacts.org/api/v2/product/0068100084245?fields=product_name,quantity,product_quantity,product_quantity_unit,nutriments,nova_group,additives_tags,rev`
- [API docs](https://openfoodfacts.github.io/openfoodfacts-server/api/). Limits: 15 product reads and 10 searches per minute
  per IP address. For more than a few hundred products, download the bulk files.
- Send a User-Agent naming the app. They ask for a contact email in it: use a project address, never a personal one.
- About 132,000 Canadian products; about 90% marked nutrition-complete, 18% ingredients-complete, 3% origins [agent].
- **Package size is there:** 98 of the 100 most-scanned Canadian products have a parsed size. An earlier result of 1 in 100
  was our mistake. Request `quantity` together with `product_quantity`.
- **Traps:** the search service was often unavailable (503) under light use. Missing is not zero. Data is entered by people.

## Lowtein
- [Data page](https://lowtein.com/data). `https://lowtein.com/data/ca-prices.csv` (36 foods, this week) and
  `https://lowtein.com/data/ca-tracker.csv` (7 foods, weekly since 2026-05-18: chicken breast, ground beef, pork chops, steak,
  bacon, eggs, butter).
- **On the site** since 2026-12-24 (`backend/scripts/build_flyers.py`, column `flyer` in `foods.csv`), for one week after each download.
- **Trap:** a flyer price is not always low: on 2026-12-24 the typical one was above the national average for 11 of 30 foods. Its kind can differ too
  (peameal bacon as bacon, small cartons of milk), so the page shows the product's name.
- **Trap:** these are the best *advertised* prices, not ordinary shelf prices. Credit: "Lowtein (lowtein.com), CC BY 4.0".

## Flipp (flyers of most large stores; reebee now opens Flipp)
- **We only link to it** (`https://flipp.com/en-ca/search/butter`). Its terms page was broken on 2026-12-24, so we don't know what it allows: do not collect
  its data before reading the terms or asking. The flyers themselves belong to the stores, not to Flipp, and a price is a fact; the open question is
  only the automatic use of Flipp's website.

## InfoHort, weekly wholesale prices (Agriculture and Agri-Food Canada)
- [Dataset](https://open.canada.ca/data/en/dataset/b52424ca-ebb8-4847-808e-d525120b55df), Open Government Licence - Canada. CSV of the
  last 55 weeks (17 MB) or since 2015 (166 MB). Variety, grade, country and province, package.
- Traps: **wholesale, not shelf prices**; recent apple rows cover only Winnipeg, Calgary, Edmonton and Vancouver; about half the
  apple rows have no weight, so no price per kg.

## Project Hammer
- [Site](https://www.projecthammer.org/) · [download](https://www.projecthammer.org/get-the-data.html) ·
  [method and terms](https://www.projecthammer.org/methodology.html). 571 MB zipped CSV, 84 million prices.
  Downloaded and tested: [data/README.md](../data/README.md), [NOTEBOOK.md](../research/analysis/NOTEBOOK.md).
- Since February 2024: Voilà, T&T, Loblaws, No Frills, Metro, Galleria, Walmart, Save-On-Foods.
- **Traps** [agent]: Toronto area (one Calgary store for Save-On); duplicates; missing days; "2 for $7" kept as text; some
  Walmart prices 100 times too high. "Old price" is the store's claim, not a verified regular price.

## Open Prices
- [Site](https://prices.openfoodfacts.org/) · [API docs](https://prices.openfoodfacts.org/api/docs) ·
  [bulk data guide](https://openfoodfacts.github.io/open-prices/guides/data/).
- **Reuse (checked 2026-12-23):** licence ODbL (credit, share alike); proof photos CC BY-SA. They ask, but do not require, that we
  tell them how we reuse it (reuse@openfoodfacts.org).
- **For our backend:** daily files, no key: `https://prices.openfoodfacts.org/data/{prices,products,locations,proofs}.jsonl.gz`
  (24, 22, 1 and 10 MB). Join `prices` to `locations` and keep country `CA`. Same prices on
  [Hugging Face](https://huggingface.co/datasets/openfoodfacts/open-prices).
- **API, for small questions:** `/api/v1/prices?location__osm_address_country_code=CA&size=100`. 2 requests a second on average. Reading
  needs no key, writing needs an Open Food Facts account. It accepts requests from our website's address.
- Useful fields: `product_code`, `price`, `price_per`, `price_is_discounted`, `price_without_discount`, `discount_type`,
  `origins_tags`, `location_osm_id`, `date`, `proof_id`, `duplicate_of`.
- **Send someone to add a price:** `https://prices.openfoodfacts.org/prices/add/single?code=BARCODE` fills in the product, and
  signing in returns to that page (read in their code, not tried with an account).
- **In Canada, 2026-12-23:** 978 prices from 59 people, 78% from two of them; 79% from five cities around Vancouver, 14 prices from
  Toronto; 354 dated 2026, 261 of those from December. 738 products, 340 also in Project Hammer. Every price has a photo of a tag or
  receipt. About 3 in 10 are marked as discounted.
- **Traps:** the photo, date, store and username are public, and receipts can show personal details. Test writing on their test site
  (prices.openfoodfacts.net), never on the real one. Do not send them Project Hammer prices.

## Other public price data in Canada (searched 2026-12-24)
Looked in the open data catalogues of Canada, Alberta, Ontario, Quebec, British Columbia and Toronto, and on the web. Files marked (kept) are in
`data/raw/other-prices/`. None is used on the website yet.

**Worth using**
| Source | Gives | Limits |
|---|---|---|
| [Agriculture Canada, report 031N](https://agriculture.canada.ca/en/market-information-system/rp/index-eng.cfm?action=pR&r=116&pdctc=) | Average retail prices by province every 4 weeks, to 2026-11-28: 9 cuts of chicken and ground chicken, turkey and ground turkey, 6 types of eggs, 5 cuts of pork. 2009 to 2026, XLSX (2026 kept) | **The form asks to prove you are a person: a person answers it, never a script.** Source: The Nielsen Company, not all sales. No duck prices in 2026. Terms: below |
| [Nunavut Food Price Survey 2025](https://www.assembly.nu.ca/sites/default/files/2026-04/TD-004-7%282%29-EN-2025_Nunavut_Food_Price_Survey_Report.pdf) (kept) | March 2025, 24 items by region with Ottawa beside them, more items per kg or litre. Fills our missing territory | PDF; one month; no licence in the report: ask statsbureau@gov.nu.ca. Do not compare with 2019 |
| [Statistics Canada 18-10-0002](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000201) (kept) | Average prices 1995 to February 2022, 62 products | Canada only, ended; other sizes and method than 18-10-0245: never join the two lines |
| [Newfoundland and Labrador, Memorial University](https://zenodo.org/records/7712681) (kept) | About 4,700 prices with store, town, brand and size, October 2020 to December 2021, CC BY 4.0 | Old; collected by volunteers. For history and remote towns, not for today's price |

**The rest of Agriculture Canada's animal and horticulture sections** (175 pages read on 2026-12-24)
- Store prices: only report 031N, and the raw files behind the poultry (038, from 2008) and egg (040) reports. Their
  [format](https://agriculture.canada.ca/en/sector/animal-industry/poultry-and-egg-market-14) has codes for low, high and average store prices by province; whether
  recent years still contain them is not checked. Same "prove you are a person" form.
- Beef, lamb and dairy: no store prices of their own. They link to Statistics Canada 18-10-0245, which we use. The other price reports are farm or livestock prices.
- Fruit and vegetables: wholesale prices, daily and weekly, as open data (InfoHort, above).

**Terms, Agriculture Canada reports 031N, 038 and 040** (read 2026-12-24; not legal advice)
- The report pages link to the general [canada.ca terms](https://www.canada.ca/en/transparency/terms.html) (dated 2025-09-05), not to the Open Government Licence.
- Non-commercial copying is allowed without asking, if we take care that it is accurate, give the full title and author, and say it is a copy of
  the version at its address. Commercial redistribution needs written permission.
- **Not settled:** the files name **The Nielsen Company**, a private firm, as the source, and the terms say some content may belong to others. Our data is also public, so a
  business could copy it from us. **Ask aafc.poultry-volaille.aac@agr.gc.ca before publishing.** Until then: private comparison only.
- **Compared with Statistics Canada, January to October 2026** (`backend/scripts/compare_aafc.py`): usual gap in the same province and month 8% for chicken breast and whole
  chicken, 10% drumsticks, 11% eggs and ribs, 13% pork chops; single months differ by up to 62%. The two mix different stores and cuts: never join them in one line.
  Ground turkey in Ontario: $16.78 for 1 kg in November, close to the $17.33 we show from online stores.
- Nunavut: no terms found (their pages refused automatic reading). Ask before publishing.

**Only the total cost of a basket:** [Nutrition North Canada](https://www.nutritionnorthcanada.gc.ca/eng/1780496077219) (124 northern communities, to March 2025);
BC Centre for Disease Control (2022) and Public Health Ontario (May 2024) [agent].

**Dead ends**
- [Alberta's monthly average prices](https://open.alberta.ca/publications/alberta-average-retail-prices-for-selected-products): a copy of Statistics Canada 18-10-0245.
- Ontario's [Nutritious Food Basket](https://data.ontario.ca/dataset/nutritious-food-basket-nfb): listed, but "not available right now" [agent]. Quebec, BC and Toronto catalogues: no
  food prices found. Quebec's ministry uses NielsenIQ, which is private [agent].
- Northwest Territories: a community price index, newest 2019 [agent]. Yukon: its catalogue blocks automatic reading. Look at both by hand.
- Not settled: Manitoba, Saskatchewan and the Atlantic provinces other than Newfoundland and Labrador.

## Official "high in" limits
Canada's front-of-package rules for saturated fat, sugars and sodium:
[CFIA](https://inspection.canada.ca/en/food-labels/labelling/industry/nutrition-labelling/fop-nutrition-symbol). Copy the exact
limits and exemptions from there when building; they are not recorded here yet.

## Hosting limits (GitHub Pages, chosen 2026-12-23)
- Site up to 1 GB, about 100 GB of traffic a month, 10 builds an hour (soft limits), no commercial sites
  ([limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)).
- Static files only: a "Send" button would need another service. Email, or Cloudflare below, still work for that.

## Cloudflare free plan (alternative)
- Static files: requests free and unlimited; 20,000 files per version; 25 MiB per file
  ([static assets](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/),
  [limits](https://developers.cloudflare.com/workers/platform/limits/)).
- Incoming email: 25 MiB per message ([limits](https://developers.cloudflare.com/email-service/platform/limits/)).
- If a "Send" button is built, KV gives 1 GB and 1,000 writes a day ([limits](https://developers.cloudflare.com/kv/platform/limits/)).
  Avoid R2: it needs a billing subscription ([start](https://developers.cloudflare.com/r2/get-started/)).

## Project Hammer: how complete is the year? (checked 2026-12-24, 12 foods with types or brands)
- Prices on nearly every day from 2025-12-22 to 2026-12-21. Of 5,647 listings (one product in one store), **3,214 have prices in 40 or more weeks and are still
  current**: enough for "lowest in 12 months" in that store.
- **Sobeys: 12 weeks at most, so no yearly low.** Walmart: 209 of 912 listings are complete enough.
- Middle listing: the lowest price is 16% under the usual one, and it is at the lowest on 13% of the days. The low was seen on only 1 or 2 days for under 1%.
