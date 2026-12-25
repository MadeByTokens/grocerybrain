# Contributing to Grocery Brain

Grocery Brain is free, not-for-profit, and open source. Anyone can help add dated grocery prices—no coding required.

## Privacy rules (read first)
- **Shelf tags and packages only.** Never upload photos showing people, faces, licence plates, or receipts with personal/payment details.
- **No personal location needed.** We only publish the **date (`YYYY-MM-DD`)** and the **supermarket chain name** (or `"Store not shown"`). Never commit raw photos, GPS coordinates, or `data/raw/`.
- By submitting price facts, you agree they can be shared openly on Grocery Brain.

## Three ways to contribute shelf prices

### 1. On a phone (no GitHub account needed) — Open Prices
Add shelf tags or receipts at [prices.openfoodfacts.org](https://prices.openfoodfacts.org/). Grocery Brain pulls from Open Prices automatically, and your data helps every open food project.

### 2. One to a few photos (with a GitHub account) — Open an Issue
1. Open a new **[Shelf price photo](https://github.com/MadeByTokens/grocerybrain/issues/new?template=shelf-prices.yml)** issue.
2. Fill in the **Date** (`YYYY-MM-DD`) and **Supermarket chain** (no street address needed).
3. Drag and drop your shelf-tag photos into the box. *(GitHub automatically strips EXIF/GPS metadata from uploaded images.)*

### 3. A folder of photos (keep photos & GPS private) — Local script + Pull Request
If you have many photos and want to keep the images and GPS strictly on your own computer:
1. Extract your photos into `inbox/` (gitignored).
2. Scan EXIF dates and optional local GPS clusters:
   ```bash
   python3 backend/scripts/inspect_photos.py scan inbox/my-photos inbox/manifest.json
   ```
3. Inspect the photos locally (for example with `backend/scripts/photo_workflow.py`) and export only the anonymized facts (`day, store, food, brand, product, amount, unit, price, regular, deal`) with `inspect_photos.py export`.
4. Append your reviewed rows to `backend/shelf_prices.csv` (using food IDs from `backend/foods.csv`, and `"Store not shown"` if the chain is unknown) and open a pull request.

## Adding a food or fixing data
- Foods and sections live in `backend/foods.csv` and `backend/sections.csv`. Check changes with `python3 backend/scripts/catalog.py`.
- Never edit `frontend/data/` by hand—`python3 backend/update.py --publish` generates and checks it.
