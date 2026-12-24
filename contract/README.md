# The plug between backend and frontend

The backend writes a folder of plain JSON files. The frontend only reads them. Neither knows anything else about the other, so
either can be replaced. **Contract version: 1.**

```
data/
  release.json          what this release holds: read first
  foods/<food>.json     one file per food
  regions/<region>.json one file per region: seasonal foods for each month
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
| `foods[]` | `id`, `name` (by language), `picture` (emoji), `has_price`, optional `group` |
| `sources{}` | By id: `name`, `url`, `licence`, `credit`, `data_until` (`YYYY-MM`, or null) |
| `files{}` | Every other file: `sha256` |

## foods/&lt;food&gt;.json
| Field | Meaning |
|---|---|
| `id`, `name` | Same as in `release.json` |
| `pack` | `label` (by language), `amount`, `unit`: `g`, `ml` or `each`. Null when there is no price. Optional: `loose` (sold by weight, any amount), `one` and `many` (words for counting, e.g. egg, eggs) |
| `price{region}` | `month`, `average` in dollars for the pack, `source`; `per_dollar`: protein, fibre, energy for $1, or null |
| `movement{region}` | `source`, `month`, `year_change` (0.05 = up 5% in 12 months), `since` and `index[]` for the chart (first month = 100) |
| `nutrition` | Null if unknown, or `source`, `described_as`, `per_100g{}`. An unknown value is null, never 0 |
| `season{region}` | `cheapest_month`, `dearest_month`, `swing`, only when the pattern is clear. Otherwise the region is absent |
| `kinds` | Optional: the average mixes several kinds. `example` (by language) of how to describe one; optional `note` (by language) with its `source` |
| `notes[]` | Insights: `text` (by language), `source_url`, `source_name`, `regions[]`, `from`, `until`, `written_by`, `approved_by` |

## regions/&lt;region&gt;.json
`id`, `source`, and `usually_cheaper{month 1-12}`: a list of `name`, `below` (0.12 = usually 12% below its own average for the year),
`years_agree`, `years`.

## Rules
- Every number has a source and a month. Missing means missing: null or absent.
- Every note has a source, and a named person who approved it.
- Adding a new optional field keeps version 1. Renaming, removing or changing the meaning of a field needs version 2.
- [`backend/scripts/check_release.py`](../backend/scripts/check_release.py) enforces all of this. Nothing is published if it fails.
