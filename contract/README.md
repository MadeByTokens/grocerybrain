# The plug between backend and frontend

The backend writes a folder of plain JSON files. The frontend only reads them. Neither knows anything else about the other, so
either can be replaced. **Contract version: 1.**

```
data/
  release.json          what this release holds: read first
  foods/<food>.json     one file per food
  regions/<region>.json one file per region: seasonal foods for each month
  offers/<food>.json    optional: online store prices by product, or by type for loose food
  labels/<food>.json    optional: what the labels say (Open Food Facts)
  seen/<food>.json      optional: shelf prices people added (Open Prices)
  flyers.json           optional: this week's best flyer prices (Lowtein)
```

**To plug in new data:** replace the whole `frontend/data/` folder. No code changes and no build step. To read data from somewhere
else, change `DATA_URL` in [`frontend/config.js`](../frontend/config.js).

## release.json
| Field | Meaning |
|---|---|
| `contract` | `1`. The app refuses a version it does not know |
| `release` | Date this release was made, `YYYY-MM-DD` |
| `languages` | Languages every text has, e.g. `["en"]` |
| `regions[]` | `id`, `name` (by language) |
| `groups[]` | Optional: `id`, `name` (by language), `picture`, in the order to show |
| `foods[]` | `id`, `name` (by language), `picture` (emoji), `has_price`, optional `group`, optional `also` (by language): other words people may search for |
| `sources{}` | By id: `name`, `url`, `licence`, `credit`, `data_until` (`YYYY-MM`, or null) |
| `files{}` | Every other file: `sha256` |

## foods/&lt;food&gt;.json
| Field | Meaning |
|---|---|
| `id`, `name` | Same as in `release.json` |
| `pack` | `label` (by language), `amount`, `unit`: `g`, `ml` or `each`. Null when there is no price. Optional: `loose` (sold by weight, any amount), `one` and `many` (words for counting, e.g. egg, eggs) |
| `price{region}` | `month`, `average` in dollars for the pack, `source`; optional `past{month}`: the averages of the 12 months up to `month`, a missing month is absent; `per_dollar`: protein, fibre, energy for $1, or null |
| `movement{region}` | `source`, `month`, `year_change` (0.05 = up 5% in 12 months), `since` and `index[]` for the chart (first month = 100) |
| `nutrition` | Null if unknown, or `source`, `described_as`, `per_100g{}`. An unknown value is null, never 0 |
| `season{region}` | `cheapest_month`, `dearest_month`, `swing`, only when the pattern is clear. Otherwise the region is absent |
| `kinds` | Optional: the average mixes several kinds. `example` (by language) of how to describe one; optional `note` (by language) with its `source` |
| `types[]` | Optional: `id`, `name` (by language), in the order to show |
| `product_files[]` | With `types`: which of `offers`, `labels`, `seen` exist for this food. `offers` always does |
| `shelf` | Optional: dated shelf prices shared from store photos: `source`, `prices[]` (newest first: `day`, `store`, `product`, optional `size`, `price`, optional `regular`, optional `deal`) |
| `notes[]` | Insights: `text` (by language), `source_url`, `source_name`, `regions[]`, `from`, `until`, `written_by`, `approved_by` |

## regions/&lt;region&gt;.json
`id`, `source`, and `usually_cheaper{month 1-12}`: a list of `name`, `below` (0.12 = usually 12% below its own average for the year),
`years_agree`, `years`.

## offers, labels and seen/&lt;food&gt;.json
One file per source, because each has its own licence: never merge them. Join them by `code`. A product can be in one, two or all three.

| Field | Meaning |
|---|---|
| `id`, `source` | The food; a source in `release.json` |
| `from`, `until` (offers), `read` (others) | Dates of the data, `YYYY-MM-DD` |
| `products[]` | `code` (barcode without leading zeros), `type`, `brand` and `name` (as the source writes them, can be empty outside offers), `amount` in grams or null |
| in offers | `stores[]`: `name`, `price` (the middle price between `from` and `until`) |
| in labels | `per_100g{}` as in foods, `changed` (when the label was last edited), optional `left_out` (true when we dropped a number that looks wrong) |
| `unsure[]` (labels) | Barcodes the source has, but without numbers we can use |
| in seen | `prices[]`, newest first: `price`, `sale`, `store`, `city`, `day`, `link` |
| `by_weight[]` (offers) | Loose food without brands: `type`, `how` (`loose`, `bag`, or `pack` when we do not tell them apart), `per_kg`, `stores` (how many, at least 3) |

## flyers.json
`source`, `read` and `until` (dates, at most 7 days apart: the app hides everything after `until`), and `foods{food}`: `label` (by language), `amount`,
`unit` (the amount the prices are for), `typical` (the middle of each city's best price), `cities` (with a price) of `checked`, and `best`: the lowest `price`, its `store` and `item`.

## Rules
- Every number has a source and a month. Missing means missing: null or absent.
- Every note has a source, and a named person who approved it.
- Adding a new optional field keeps version 1. Renaming, removing or changing the meaning of a field needs version 2.
- [`backend/scripts/check_release.py`](../backend/scripts/check_release.py) enforces all of this. Nothing is published if it fails.
