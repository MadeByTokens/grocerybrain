# Pricing tactics and evidence (researched 2026-12-23)

Tags: **[opened]** primary or near-primary page read; **[search]** seen only through the search tool's summary (treat like a snippet); **[snippet]**; **[memory]** from model memory, verify before quoting.

## 1. Assumptions to correct

**Chicken nuggets are not "mostly flour".** Canadian Nutrient File 2015 CSV, computed locally [opened] ([download page](https://www.canada.ca/en/health-canada/services/food-nutrition/healthy-eating/nutrient-data/canadian-nutrient-file-2015-download-files.html)). Per 100 g:

| Food (CNF FoodID) | Protein g | Fat g | Carbs g | Water g | kcal |
|---|---|---|---|---|---|
| Nuggets, dark+white, frozen, not heated (502236) | 12.4 | 16.1 | 16.3 | 53.2 | 260 |
| Nuggets, white meat, same (502237) | 14.4 | 15.4 | 16.2 | 51.9 | 261 |
| Breast, skinless, raw (841) | 22.5 | 2.6 | 0 | 73.9 | 120 |
| Breast, roasted (842) | 31.0 | 3.6 | 0 | 65.3 | 165 |

- Nuggets have 55-64% of the protein of raw breast, or 40-46% of roasted breast. The roasted comparison is not like-for-like.
- Water is the largest component. Carbs (breading, starch) are about 16 g, roughly the same as fat. The user is right about "much less protein", wrong about "mostly flour".
- Per 100 kcal: about 4.8-5.5 g protein for nuggets against 18.8 g for roasted breast.
- A 2013 autopsy of **two** US fast-food nuggets found about 40-50% muscle, the rest fat, connective tissue, etc. [search] ([UMMC](https://WWW.UMC.EDU/news/News_Articles/2013/October/Chicken-nugget-autopsy-finds-meat--bone--connective-tissue--fat--and-poor-health-implications.html)). Tiny sample; do not generalise.
- A newer CNF release (2026) is reported, with 2015 kept as interim [search]. Check before building on 2015.

**Other corrections**
- "Unit prices save people money": not reliably (section 3).
- "More transparency lowers prices": sometimes; it can also raise margins (section 4).
- "Sales are fake": in the UK, 92% of about 50,000 loyalty prices were genuine discounts against the usual price, although 55% of people believed usual prices were inflated ([CMA, Nov 2024](https://www.gov.uk/government/news/groceries-loyalty-prices-offer-genuine-savings-says-cma)) [opened]. Fake reference prices exist but must be shown per item, not assumed. "Genuine against usual" also does not mean cheapest.

## 2. Tactics

Detectability: **A** = automatic from price history plus pack size; **B** = needs label or ingredient data; **C** = needs crowdsourced in-store observation; **D** = hard or not detectable.

| Tactic | Definition | Best source | Canadian evidence | App detection |
|---|---|---|---|---|
| Confusopoly | Sellers make offers hard to compare so competition weakens. Term popularised by Scott Adams [memory] | Ellison & Ellison 2009, Econometrica 77(2) on obfuscation [search] ([MIT](https://economics.mit.edu/research/publications/search-obfuscation-and-price-elasticities-internet)); electronics retail, not grocery | Bureau: increasingly complex grocery pricing may make comparison harder ([CP via BNN, 2026-11-30](https://www.bnnbloomberg.ca/business/economics/2026/11/30/competition-bureau-says-canadians-concerned-about-complex-grocery-pricing-practices/)) [opened] | Umbrella term; no single signal |
| Price obfuscation | Actions that raise the cost of finding the true price or attributes | same | same | Normalise to effective unit price |
| Shrinkflation | Smaller quantity, same or higher price | [StatCan 11-627-M2025016, 2025-02-18](https://www150.statcan.gc.ca/n1/pub/11-627-m/11-627-m2025016-eng.htm) [search; page returned 403] | StatCan 2021-23: 29.6% of eligible items; 49.5% of adjustments in 2022; name brands 77.6% of cases; top foods margarine, pasta mixes, cookies/crackers, mozzarella, cereal, cheddar. CPI already counts it as price increase | **A**: same barcode or successor product with changed net quantity. New barcodes need product matching |
| Skimpflation | Cheaper reformulation at same price | [St. Louis Fed 2022](https://www.stlouisfed.org/publications/page-one-economics/2022/12/01/beyond-inflation-numbers-shrinkflation-and-skimpflation) [search]; UK Which? examples: sausage pork 97% to 90% | Named in Bureau 2026 review ([June 2026](https://www.canada.ca/en/competition-bureau/news/2026/06/competition-bureau-to-examine-competition-across-canadas-food-supply-chain.html)) [opened]. No Canadian dataset found | **B**: diff ingredient list and nutrition table over time (needs dated label photos) |
| Fictitious was-price / reference pricing | Advertised "regular" price that was not genuinely charged | [Bureau, Nov 2025](https://www.canada.ca/en/competition-bureau/news/2025/11/businesses-make-sure-your-black-friday-deals-are-real.html) [opened]: must pass a **volume test** (over 50% of sales at that price or higher, usually within a year) or a **time test** (offered in good faith at that price or higher for a substantial period) | Old Navy/Gap court order Nov 2026, ongoing, not grocery, no finding ([Bureau](https://www.canada.ca/en/competition-bureau/news/2026/11/old-navy-and-gap-marketing-practices-investigation-to-advance-upon-court-order.html)) [search]; Canadian Tire Quebec plea, about $1.3M, Feb 2026 [search]. No grocery was-price ruling found | **A, partly**: history can test price-over-time; it cannot see sales volume. Say "we rarely saw this price", never "illegal" |
| High-low pricing | Alternating high shelf price and deep promotions (against everyday low price) | [memory] Lal & Rao 1997, Marketing Science | None found | **A**: price cycle, share of days on sale, typical low |
| Drip pricing | Mandatory fees revealed late, so the advertised price is unattainable | Competition Act; [Bureau food-sector page, June 2026](https://www.canada.ca/en/competition-bureau/news/2026/06/competition-bureaus-work-in-the-food-sector.html) [opened] | Bureau legal action against DoorDash, June 2025 (allegation) | **C**: compare checkout total with listed price; mostly delivery apps |
| Charm pricing | 9-endings read as cheap | Anderson & Simester 2003, QME 1:93-110: $9 endings raised demand in 3 field experiments ([Kellogg](https://www.kellogg.northwestern.edu/academics-research/research/detail/2003/effects-of-9-price-endings-on-retail-sales-evidence/)) [search] | None found | Trivial (**A**); low value |
| Decoy sizes | A dominated option makes the target look good | [memory] Huber, Payne & Puto 1982, JCR; real-shelf strength is disputed | None found | **D** for intent; showing unit price neutralises it |
| Quantity surcharge | Bigger pack costs more per unit | German scanner study 2006: almost 10% of products ([ageconsearch](https://ageconsearch.umn.edu/record/21419/files/sp06ab01.pdf)); NZ 2026: 26% ([VUW](https://www.wgtn.ac.nz/news/2026/09/the-supermarket-surcharge-you-may-not-know-youre-paying), 403) [search] | No Canadian study found | **A**, high value and easy |
| Multi-buy offers ("2 for $5") | Deal that anchors higher quantity; single price may differ | Manning & Sprott 2007, J. Retailing 83(4) [snippet, reference list]; effect on perishables waste ([PMC12102269](https://pmc.ncbi.nlm.nih.gov/articles/PMC12102269/)) [search] | Flagged by respondents to Bureau 2026 review [opened] | **A/C**: need single and multi price; flag when no saving or single price equals the unit of the "deal" |
| Member-only prices | Lower price conditional on loyalty data | [CMA review 2024](https://www.gov.uk/government/publications/review-of-loyalty-pricing-in-the-groceries-sector) | Flagged in Bureau review | **A/C**: store both prices; flags per offer |
| Health halo | One healthy cue makes the whole food or meal seem healthy | Chandon & Wansink 2007, JCR 34(3) ([RePEc](https://econpapers.repec.org/RePEc:oup:jconrs:v:34:y:2007:i:3:p:301-314)) [search]; restaurant context. Wansink's lab had later retractions [memory]; this paper's status not checked | Front-of-pack "high in" symbol for sat fat, sugars, sodium mandatory since 2026-01-01 ([Health Canada](https://www.canada.ca/en/health-canada/services/food-nutrition/nutrition-labelling/front-package.html)) [search] | **B**: compare claims with nutrition table |
| Protein-washing | "High protein" claim on a food otherwise poor, or with little protein per kcal or dollar | Spanish market study, 4,325 foods: about 90.8% of protein-claim foods "less healthy" ([PMC11679597](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11679597/)) [search] | Canadian "source of protein" claims require quantity and protein-quality (protein rating) minimums ([Health Canada](https://www.canada.ca/en/health-canada/services/food-nutrition/legislation-guidelines/acts-regulations/notices-proposal-notices-modification/table-permitted-nutrient-content-statements-claims.html)) [search], so a legal claim is not arbitrary | **B**: protein per 100 kcal and per dollar |
| Electronic shelf labels / personalised (surveillance) pricing | Remote price changes; price set from data about the individual. ESLs alone are not personalisation | [Manitoba S.M. 2026 c.41](https://web2.gov.mb.ca/laws/statutes/2026/c04126.php?lang=en) [opened], assented 2026-06-01 [search] | Act covers charging more through personalised algorithmic pricing on ESL items and online. Loblaw, Sobeys, Metro say they do not use it [search]. No proof of grocery use in Canada found | **D/C**: only by many users reporting the same item, store and time; online needs controlled comparisons |
| Underweight packs | Net quantity includes packaging | CBC investigation, Jan 2025 ([CBC](https://www.cbc.ca/lite/story/1.7440150)) [search] | Proposed Federal Court class action (Loblaw, Sobeys, Walmart) filed 2025-01-09; unproven; no certification or settlement found | **C**: user weighs item, compares with label (needs tolerance rules; report to CFIA) |
| Price-fixing | Competitors coordinate prices | [Bureau, June 2026](https://www.canada.ca/en/competition-bureau/news/2026/06/competition-bureaus-work-in-the-food-sector.html) [opened] | Canada Bread fined $50M (June 2023); GWL/Loblaw immunity, and $500M civil settlement ([CBC](https://www.cbc.ca/lite/story/1.7274820)) [search]; Bureau still investigating Metro, Sobeys, Walmart, Giant Tiger, Maple Leaf (allegations) | **D** for an app; history may show parallel moves, which is not proof |
| Minimum advertised price (MAP) | Floor on the advertised price | [Bureau, 2026-09-28](https://www.canada.ca/en/competition-bureau/news/2026/09/competition-bureau-concerned-that-grocery-deals-are-being-kept-from-canadians.html) [opened] | Investigation open | **C**: shelf price below advertised floor is only visible in store |
| Maple-washing | Imported food presented as Canadian | [CFIA statement, 2026-03, corrected 2026-12-14](https://www.canada.ca/en/food-inspection-agency/news/2026/03/food-businesses-face-penalties-for-mislabelling-products-as-canadian.html) [opened] | $40,000 in origin penalties since 2025-04-01 at time of publication (corrected figure; news reports say $47,000), incl. $10,000 to a Fortinos. Complaints: 403 (2024-11 to 2026-05) [search]. "Product of Canada" = all or virtually all Canadian; "Made in Canada" allows imports; both voluntary [search] | **B/C**: compare shelf sign with package origin; user photo reports |

Seasonality and origin of fresh produce are not a "tactic" with a regulator case; they were not researched here beyond maple-washing.

## 3. Does unit price information or comparison change behaviour?

- Australian 20-week longitudinal field experiment: shoppers did **not** simply save; they moved to mid-range unit-priced products and spent the "savings" within the same budget; large category differences ([J. Retailing & Consumer Services 49, 2019](https://econpapers.repec.org/RePEc:eee:joreco:v:49:y:2019:i:c:p:346-356)) [opened, abstract].
- Unit prices shift choice more between pack sizes of one brand than between brands; an online shelf experiment found no brand-choice effect [search] ([UK qualitative report](https://assets.publishing.service.gov.uk/media/65b7a5e9c5aacc000da68468/__Unit_pricing_qualitative_research_report_-_Basis_Social.pdf): about half the sample used unit prices; use tied to analytical mindset and price consciousness).
- Russo 1977 (JMR 14): better-displayed unit price lists lowered average unit prices paid, on the order of a few percent [memory for the result; citation seen in a reference list].
- Israel: mandatory online supermarket prices; price levels and dispersion fell significantly ([Ater & Rigbi, AEJ Micro 2023](https://www.aeaweb.org/doi/10.1257/mic.20200337)) [opened, abstract]; working paper: 4-5% more than controls ([2018 version](https://falk.huji.ac.il/sites/default/files/falkheb/files/paper_18-04.pdf)) [opened]. Mechanism relied on media and chains advertising comparisons, not only individual apps.
- UK: loyalty prices save 17-25% on those products [opened, CMA] (not an information effect).
- **Not found:** any causal study showing a consumer price-comparison app lowers grocery spending or market prices in Canada.

## 4. Transparency can backfire

- Chile gasoline: mandatory online disclosure **raised margins 9% on average**, varying with local search intensity ([Luco, AEJ Micro 2019](https://econpapers.repec.org/RePEc:aea:aejmic:v:11:y:2019:i:2:p:277-305)) [opened, abstract].
- Danish ready-mixed concrete: government publication of firm prices was followed by a **15-20% price rise** in reported grades (Albaek et al.) ([RePEc](https://ideas.repec.org/p/kud/kuieci/1997-03.html)) [opened, abstract].
- Perth petrol: public price data coexisted with tacit coordination after 2010 (Byrne & de Roos, [working paper](https://www.ftc.gov/system/files/documents/public_events/945353/byrne_deroos.pdf)) [search].
- Design implication [judgement, not evidence]: aim data at shoppers (history, unit price, lows), not a real-time rival-monitoring feed; consider delaying or limiting bulk/API access to current competitor prices. The Bureau itself raises coordination as a concern for MAP.

## 5. How Canadians judge price, and policy state

- [Canadian Food Sentiment Index, Fall 2026](https://www.dal.ca/sites/agri-food/research/canadian-food-sentiment-index-volume-3--no--1.html) [opened] (2,998 online, non-probability, 2026-09): sale-seeking is the top tactic at 45.5%; coupons fell 30.5% to 20.3% and cheaper stores 24.9% to 21.0% over two years; **perceived food inflation 7.9% against 2.8% official grocery inflation** (the August reference); 32% used savings or borrowed for food.
- Noticing shrinkflation: 92% at least once, 62% regularly (Omnisend/Cint, June 2026, n=1,068; commercial survey) [search].
- **Not found:** a recent Canadian figure for how many people use unit prices or check flyers.
- Unit pricing is mandatory only in Quebec [opened, CP/BNN]. [Bill C-226](https://openparliament.ca/bills/45-1/C-226/) (national price transparency / unit pricing framework) was at House third reading on 2026-11-23 [opened]; per the Bloc, committee changes reduced it to a consultation report within up to 2.5 years. Manitoba was considering mandatory unit pricing (June 2026) [search].
- Bureau food supply chain review: final report expected spring 2027 [opened].

## 6. Food insecurity, skills, digital literacy

- Food insecurity: **24.0%, about 9.8 million people, 2.4 million children**, 2025 ([PROOF on StatCan CIS 2024](https://proof.utoronto.ca/?p=8132)) [opened]. StatCan labels the same data "2024"; PROOF explains the questions were asked in 2025. Previous year 25.5% [search].
- PIAAC 2022 (16-65): **19% at literacy level 1 or below, 20% numeracy** (OECD 26% and 25%) [search, percentages]; Canada above OECD average ([StatCan](https://www150.statcan.gc.ca/n1/daily-quotidien/241210/dq241210a-eng.htm)) [opened]. One in five adults implies the app must give a verdict in words or colour, not a table of ratios.
- Digital: 95% of people 15+ used the internet in 2022 [search]; seniors: 58.0% used online banking, 55.4% government online services [search]. **Not found:** a single national "low digital literacy" figure, or a 65+ smartphone rate.

## 7. What an app can do, ranked by data cost

1. Price per unit, price per 100 g protein, quantity surcharge, multi-buy check: one observation plus pack size.
2. Was-price check, typical low, sale frequency, shrinkflation: months of dated history per store.
3. Skimpflation, protein claims, origin mismatch: dated label photos.
4. Underweight packs, personalised pricing: many independent user measurements; show as reports, not accusations.

Defamation care [judgement]: present observed facts and dates, not claims of deception.

## Gaps and doubts

- StatCan shrinkflation page and several news pages refused fetching (403); those figures come from search summaries.
- Huber et al., Lal & Rao, Russo result, Adams origin of "confusopoly", Wansink retraction note: memory.
- No Canadian data on quantity surcharges, skimpflation, fake grocery was-prices, or unit-price use.
- Underweight-meat class action status after January 2025 unknown; check the Federal Court docket.
- Maple-washing penalty totals differ by source and date; use the CFIA corrected page.
- CFIA "Product of Canada" wording: one news search summary says a 2025 update loosened it; not verified against CFIA guidance.
- Competition Act ordinary-selling-price burden of proof after the 2024 amendments not verified against the statute.
- Protein-washing evidence is composition data plus halo studies, not a direct Canadian consumer experiment.

## Search log

- Competition Bureau grocery deceptive pricing 2026 fictitious regular price
- underweighted meat class action CFIA 2025 2026; certification 2026
- bread price-fixing settlement 2026
- Statistics Canada shrinkflation CPI quantity changes
- maple washing CFIA Product of Canada; fines 2026
- electronic shelf labels personalised pricing Canada 2026 Manitoba
- Competition Bureau grocery call for information pricing practices
- Canada unit pricing regulation 2025 2026
- Ater Rigbi Israel supermarket transparency
- transparency tacit collusion concrete / gasoline; Luco Chile
- unit price information effect field experiment
- deShazo chicken nugget autopsy; Canadian Nutrient File download
- Competition Bureau regular price 2025 2026 court; CBC Marketplace grocery fake sales
- Canada's Food Price Report survey; shrinkflation survey Canadians
- food insecurity 2024/2025; PIAAC 2022 Canada
- health halo, protein washing, quantity surcharge, decoy, $9 endings, obfuscation
- Health Canada protein claims and front-of-package symbol
- CMA loyalty pricing and unit pricing
- Canada grocery class action / Quebec OPC fines 2026
- Canadian Internet Use Survey seniors digital literacy
- skimpflation Canada examples
