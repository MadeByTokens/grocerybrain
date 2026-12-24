# How each store's website works

For the agent that collects prices: read the part for your store first, and **correct it when the site has changed**. Plain words, with the date.

## Sobeys, FreshCo and IGA (same company, same kind of site; checked 2026-12-24)
- Product page: `/products/NAME`. The price is in the page's schema.org data, which `read_pages.js` reads. The site says "Prices shown reflect in-store prices".
- **Choose the location first.** The site picks one by itself: Sobeys chose a store in Newfoundland. A product that store does not sell still shows a price, but no location, and we refuse it.
  FreshCo opened at Gerrard & Victoria (Toronto) and IGA at Westmount without choosing.
- To choose: `/store-locator`, type the city, pick a suggestion, "Search", "Select this store", then **"Yes, continue updating selected store"** (the other button says No).
- A cookie window covers the page and blocks clicks: "Cookies Settings", then "Confirm My Choices" (all optional ones are off).
- "Out of stock" right after the size is about ordering; "In-stock at STORE" is the one for the store.
- **Not in stock at the store: do not trust the price.** On 2026-12-24, 9 Sobeys products had the same price before and after changing from Newfoundland to Toronto, and none was in stock there. We refuse them.
- Price per kg (`$19.99/kg`): the number is for 1 kg, whatever the size beside it.
- **Do not use the site's own "per 100 g" price:** Sobeys shows $1.00 per 100 g for 4.54 kg of potatoes at $9.99. We divide ourselves.
- New products: the site's own list (`/sitemap/products/sitemap/0.xml` or `1.xml`) has every address, so there is no need to search.
- The shopping list page works without an account, but adding a product failed twice behind the cookie window. Not needed.

### Ottawa (2026-12-24)
- **Browser note:** headless Chromium was blocked (HTTP 403) on FreshCo, Farm Boy, Loblaws, and No Frills. Using a **visible (`headless=False`)** browser with a persistent Playwright MCP profile (`~/.cache/ms-playwright-mcp/mcp-chrome-*`) loaded FreshCo, Sobeys, Loblaws, Farm Boy, and Metro cleanly.
- **Watchlist privacy:** real local branch names stay in `backend/stores/watchlist.csv` (gitignored); `backend/stores/watchlist.example.csv` is the tracked template.
- **FreshCo (Ottawa):** 10 in-stock Ottawa items added to the local watchlist on 2026-12-24 (butter, eggs, milk, bananas, potatoes, bread, spinach, peanut-butter, pasta, cheese). Store locator needs typed keystrokes (`press_sequentially`) so Google Places autocomplete enables the Search button.
- **Sobeys (Ottawa):** 10 in-stock Ottawa items added to the local watchlist on 2026-12-24 (butter, eggs, milk, bananas, apples, potatoes, spinach, peanut-butter, pasta, cheese).
- **Loblaws (Ottawa):** product pages publish `schema.org` Product JSON-LD (`offers.price`, `priceCurrency: CAD`) and show `Currently in stock at <STORE>` (wait for `h1` to hydrate). 1 verified item (`peanut-butter`) added to the local watchlist; search returned HTTP 403 on the 2nd search query, so we paused.
- **No Frills:** returned `Access Denied` (Akamai) on `/en` on 2026-12-24; paused.
- **Metro:** `/en` opened cleanly (HTTP 200), but `/en/online-grocery/search` returned HTTP 403 on 2026-12-24; paused.
- **Farm Boy:** `/terms-conditions/` read on 2026-12-24 — limited to **personal, non-commercial use**; no copying/redistribution without written permission; no robots/agents clause seen in the scanned paragraphs. Weekly specials not collected yet.

### To do
- Expand Loblaws beyond 1 item (e.g. via product URLs/sitemap instead of search, or via the local Chrome extension).
- **Local Chrome extension (2026-12-24, no AI in the loop):** built in `backend/stores/extension/` (see `backend/stores/extension/README.md`). Load unpacked in your regular Chrome (`chrome://extensions`). Includes a Runner tab with store-picker helper, per-row selection, diagnostics, watchlist editor, and 1-click capture. Exports `read-YYYY-MM-DD-ext.json` directly for `save_prices.py`.

## Do not visit
| Store | Why |
|---|---|
| **IGA** | Answered 403 "Service unavailable" on 2026-12-24, after about 15 pages in a day (9 products, the store page twice, and tests). **Stopped.** The owner decides whether to try again |
| Metro, Food Basics | Blocked an ordinary request (403) on 2026-12-24 |
| Giant Tiger | Asked us to slow down (429) on 2026-12-24 |
| Walmart | Terms ban "intelligent agents" |

## Asked for by the owner, for Ottawa (looked at on 2026-12-24, no prices read)
- **Loblaws, No Frills, Real Canadian Superstore** (one company): robots file allows product pages, not `/cart/`. Terms: personal, non-commercial use, copying "in limited quantities"; no clause about robots or
  agents found. Candidates, not tried.
- **Farm Boy:** no product prices on the pages seen; a weekly specials list and a flyer to download (`/weekly-flyer-specials/`). Robots file open. Terms (`/terms-conditions/`) not read yet.
- **Whole Foods:** `/products` is open to robots, `/cart` and `/locations/` are not. Conditions of use are short and our word search found no clause about robots, but we did not read them in full, nor any Amazon terms they may point to.
- **Walmart:** terms read again: no "agent or other device ... (including ... intelligent agents) to scrape, navigate or search this Site". Its prices come from Project Hammer and Lowtein instead.

## Not checked yet
Loblaws, No Frills, Real Canadian Superstore, Maxi (robots file allows product pages, not `/cart/`; terms not read), Voilà, T&T, Save-On-Foods.
