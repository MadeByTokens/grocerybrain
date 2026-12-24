# Collecting data from people

Not in the first version. The pilot is step 4 of the [plan](PLAN.md).

## Photos
- **Front of the package, barcode, price tag.** Optional: ingredients and nutrition label, where open databases have gaps.
- **In words:** store and city. Photos often lose their date and place when sent; use the sending date if needed.
- **How to send, to be tested side by side:**
  - *Email* to a project address, forwarded by Cloudflare to a mailbox used only for this. A web page can offer the
    address or [share the photos](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/share), but not both at once.
  - *One "Send" button* with a very small Worker: easier, and no email address revealed, but needs temporary storage.
- *WhatsApp* later if asked for, with a separate number. *Google Forms* is not planned: as far as we know, photo uploads
  need a Google account.

## Processing (offline)
1. Save attachments in a quarantine folder outside git. Treat every file as unsafe; accept only images; re-encode them.
2. Remove location and other hidden data. Reject or blur faces.
3. Read the barcode, then the price tag, with software running locally. Computer available: 12 threads, 31 GB memory, 8 GB
   graphics card, Ollama. Speed and accuracy not tested.
4. Unclear results go to a person. Clear ones are spot-checked.
5. Publish the facts, send good entries to Open Prices, delete the message after the promised time.

## Rules for trustworthy numbers
Proposed starting points, not a standard (reasoning in [raw report 04](../research/raw/04-data-and-law.md), section C4):
- One person's price is shown as "seen once". Limit how much one person can influence.
- Show a typical price only with 10 or more observations, from 5 or more stores and 3 or more people. Use medians.
- Keep regular, sale and member prices apart. Compare the same product and unit.
- Start with a fixed basket in one or two cities; unplanned photos alone give a biased sample.

## Record format
Product or barcode, price, unit, size, store, city, date, price type (regular, sale, member, multi-buy), evidence, method,
contributor (pseudonymous). See [TRACEABILITY.md](TRACEABILITY.md).

## Volunteers' AI agents
- **Allowed scope at first:** the volunteer's own receipts, order emails and shelf photos; matching and checking data.
- **Store websites: only the owner's small private trial** (see [RISKS.md](RISKS.md#legal)); not for volunteers without legal advice. Walmart.ca's terms ban "intelligent agents", and using volunteers does not
  clearly protect the project. Never bypass blocks or logins. See [RISKS.md](RISKS.md#legal).

## Barcodes and QR codes
- Ordinary barcodes first; Open Food Facts is keyed by them.
- New QR codes (GS1 Digital Link, "Sunrise 2027") contain the same product number inside a web link. Read the number on the
  phone without opening the link, so shoppers are not tracked. They do not normally hold a price. No Canadian adoption
  figure was found; trade press says [Canada is ahead of the US](https://www.packaginginsights.com/news/gs1-sunrise-2027-2d-barcodes.html).
- iPhone browsers have the built-in scanner [off by default](https://caniuse.com/mdn-api_barcodedetector): bundle one, e.g.
  [zxing-wasm](https://github.com/Sec-ant/zxing-wasm).
- Loose produce, and meat packed in the store, usually have no publicly known number: use search or a photo.
