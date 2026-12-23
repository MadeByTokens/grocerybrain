# Lab notebook: problems, solutions and caveats

Add an entry whenever data or a tool surprises you. Scripts are listed in [data/README.md](../../data/README.md).

## Data problems
| Source | Problem | Solution or caveat |
|---|---|---|
| Statistics Canada averages | Not meant for comparing over time; mix of brands changes | Level from averages, movement from the CPI |
| Statistics Canada averages | Some product names end with a space; file starts with a byte-order mark | Strip names; read as `utf-8-sig` |
| Statistics Canada averages | No chicken nuggets; northern data only since September 2025 | Say "We don't know"; use store data for nuggets |
| CPI | Chicken breast and ground beef series start in April 2024, Canada only | Show a shorter history |
| Seasons | National pattern fits only 78% of food-province pairs | Calculate per province; show none when the swing is small |
| Nutrient File | Searching by the start of a name found no raw potato | Fixed code per food; check that no nutrient is missing |
| Project Hammer | "2/$7.00" stored as text, so 1.4 million prices failed to convert | Read as 3.50 each. Caveat: the store may require buying two |
| Project Hammer | Walmart: most sizes missing and many prices wrong by large factors | Left out of the sale analysis |
| Project Hammer | Barcodes lack leading zeros, sometimes the check digit | `ean()` in `packaged_coverage.py` rebuilds and validates them |
| Project Hammer | Barcodes for 97% of Save-On, 75% of Metro, but 2 to 14% of T&T, Voilà and Sobeys | Matching between stores needs names too |
| Project Hammer | 2,122 product ids in the prices have no product record | Dropped by the join |
| Project Hammer | No food category | Rough filter: size in g, kg, ml or l, and no household word. A few other goods remain |
| Open Food Facts | Search often answers 503, and blocks parallel requests | One request at a time, with pauses; use bulk files for more |
| Open Food Facts | Limit of 15 product reads per minute | 4 seconds between reads |
| canada.ca | Does not answer `curl` (timeouts) | Read through a browser or page reader; link checks show `000` |

## Analysis choices that change the answer
- **"Real sale" depends on the threshold.** Old price charged on 50% of the previous 90 days: 81% pass. On 70%: 53% pass.
  Always publish the rule with the number.
- "On sale" means the store displays an old price above the current one. Sales without an old price are missed.
- Prices are online, from about one location per chain, mostly Toronto. Do not generalize to Canada.
- The first run included Walmart and non-food; cleaning changed the main result by one point (80% to 81%).
- "Usual price" is the median of daily prices over a year, so a few wrong prices do not move it.

## Mistakes made and what they taught
- We repeated an agent's claim that Project Hammer had no terms of use. **Check claims that matter at the source.**
- We first treated averages as price history. **Read a table's notes before using it.**
- A query returned a package size for only 1 of 100 Open Food Facts products. Asking again with the `quantity` field included
  gave 98 of 100. The likely cause is that the parsed size is derived from that field. **Test a surprising result a second way.**
- Early test data sat in a temporary folder. **Store data in `data/raw/` from the start.**

## 2026-12-23: downloads from Python hang or are refused
- **Problem:** the update sat for minutes at the Statistics Canada download.
- **Cause:** Python's `urllib` tried broken IPv6 addresses first (about 24 s for a 0.6 s download), and the server answers 403 to
  Python's default client name.
- **Solution:** `backend/update.py` uses `curl` with time limits. The whole update takes about 10 seconds.
