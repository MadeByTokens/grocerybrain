<p align="center">
  <img src="brand/final/logo-card.svg" alt="Grocery Brain logo: a smiling brain in a shopping cart" width="420">
</p>

<p align="center"><strong>Know your groceries.</strong><br>
A free, not-for-profit web app that helps people in Canada see what groceries are really worth.</p>

> **This is a test version.** Please do not rely on it yet. It is in English only for now; French is planned.

Grocery Brain is designed first for older people and anyone who finds apps hard: big text, plain words, one thing at a time, and a
button that reads the page aloud.

## What it does
- **Is this price high or low?** Compare a price you see with the average where you live, for 50 basic foods.
- **Compare two packs** of any product by the price for 100 g, leaving out the sauce when the label says how much there is.
- **What you get for your money:** protein, fibre and calories, but also sugar, salt and fat.
- **How prices moved,** and what is usually cheaper this month.
- **What to watch for:** recipes that change, "made with real fruit", water added to meat.
- **Wrong price at the till?** A card to show the cashier.
- **Your kitchen and shopping list,** with the prices you have seen.

It covers the ten provinces, Yukon and the Northwest Territories.

## What we promise
- **Private.** No account, no tracking. What you type and save stays on your phone.
- **Facts, with their source and date.** When we don't know, we say so.
- **Independent.** Not connected to any store or brand.

## Try it
Open **<https://www.madebytokens.com/grocerybrain/>** on your phone.

### On your computer
You need Python 3. There is nothing to install or build.

```bash
python3 -m http.server 8000 --directory frontend
```

Then open <http://localhost:8000>.

## How it works
Scripts download open data, do the calculations, check the result and write small files. The website only shows those files, so it
needs no server.

| Part | What is in it |
|---|---|
| [frontend](frontend/README.md) | The website: plain HTML, CSS and JavaScript, no libraries |
| [backend](backend/README.md) | Scripts and AI agent skills that collect, check and prepare the data |
| [contract](contract/README.md) | The data format that joins the two, so new data plugs in without changing the website |

## Learn more
- **Continue the work:** [status](docs/STATUS.md), [plan](docs/PLAN.md), [decisions](docs/DECISIONS.md), [ideas](docs/HELPFUL_EXTRAS.md)
- **Why and for whom:** [vision](docs/VISION.md), [rules for screens and wording](docs/UX_GUIDELINES.md), [name and logo](docs/NAME.md)
- **Data:** [sources, licences and traps](docs/DATA_SOURCES.md), [stored data](data/README.md), [pipeline](docs/OFFLINE_PIPELINE.md),
  [traceability](docs/TRACEABILITY.md), [first data check](docs/STEP1_REPORT.md), [collecting more](docs/DATA_COLLECTION.md)
- **Research:** [what to watch for](docs/WATCH_OUT.md), [market](docs/MARKET_RESEARCH.md), [additives](docs/ADDITIVES.md),
  [recipes](docs/RECIPES.md), [swaps](docs/ALTERNATIVES.md), [risks](docs/RISKS.md), [archive](research/README.md)

## Thanks to
- **Statistics Canada:** average retail prices (table 18-10-0245-01) and the Consumer Price Index (table 18-10-0004), under the
  Statistics Canada Open Licence. This does not constitute an endorsement by Statistics Canada of this product.
- **Health Canada:** the Canadian Nutrient File, under the Open Government Licence – Canada.
- **[Project Hammer](https://www.projecthammer.org/):** online shelf prices, used to see which kinds of apples usually cost more.

## Licence
The code is under the [GNU AGPL-3.0](LICENSE): use it, change it and share it. If you run a changed version for other people, you
must share your changes too. The data keeps the licences of its sources, listed above and in
[DATA_SOURCES.md](docs/DATA_SOURCES.md).
