# Frontend: the website

Plain HTML, CSS and JavaScript. No build step and no packages. It only reads `data/`, described in
[`contract/`](../contract/README.md), so new data needs no code change.

Try it: `python3 -m http.server 8000 --directory frontend`, then open <http://localhost:8000>.

- `config.js`: where the data is. `app.js`: the screens. `mine.js`: what the person saves, only in their browser.
  `kitchen.js`: what is probably left at home. Test it: `node frontend/tests/kitchen.test.mjs`. `packs.js`: compare two packs. Test it: `node frontend/tests/packs.test.mjs`. `products.js`: types and brands. Test it: `node frontend/tests/products.test.mjs`. `sw.js`: keeps the app, and foods already opened, working without a signal. Test it: `node frontend/tests/offline.test.mjs`.
- Screen and wording rules: [UX_GUIDELINES.md](../docs/UX_GUIDELINES.md).
- Publishing: [`.github/workflows/pages.yml`](../.github/workflows/pages.yml) checks the data, then puts this folder on GitHub Pages.
