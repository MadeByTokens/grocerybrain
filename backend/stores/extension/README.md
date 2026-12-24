# Local Chrome Extension — Grocery Brain Price Capture

Private helper for your own Chrome browser (no AI in the loop, never published). Reads only the visible price, store location, stock wording, product name, and URL, and downloads JSON in the exact format `backend/scripts/save_prices.py` expects.

## Install once (30 seconds)
1. Open `chrome://extensions` in your regular Chrome.
2. Turn on **Developer mode** (top right).
3. Click **Load unpacked** and select this folder: `backend/stores/extension`.

## Two ways to use it
1. **Capture open tabs (recommended for Walmart, No Frills, or while shopping):**
   - Pick your Ottawa store on the website as usual and open any product pages you want.
   - Click the extension icon → **Capture this tab** (or **Capture all store tabs**) → **Download JSON**.
2. **Automated watchlist runner (1 click, no AI):**
   - Click the extension icon → choose `backend/stores/watchlist.csv` (remembered in local storage).
   - Click **Run watchlist**. It opens **one tab at a time** (6 s load pause + 2 s between tabs), skips `walmart` automatically (capture-only), and **pauses immediately** with the tab left open if any store shows a block or CAPTCHA.
   - Click **Download JSON** when finished.

## Save privately
```bash
python3 backend/scripts/save_prices.py ~/Downloads/read-YYYY-MM-DD-ext.json --dry
python3 backend/scripts/save_prices.py ~/Downloads/read-YYYY-MM-DD-ext.json
```
