# Plan: an easy grocery value web app for Canadians

Version 13, 2026-12-23. Reasons are in [DECISIONS.md](DECISIONS.md).

**Goal:** a proof of concept where anyone can look up a food and see, in plain words, its price history and its value.

## How it works
Two parts that only share a data format ([contract](../contract/README.md)), so new data plugs in without touching the site:
[backend](../backend/README.md) (scripts and agent skills) and [frontend](../frontend/README.md) (the website).
- **Offline, on a volunteer's computer:** scripts download, clean and calculate, then write small ready-made files.
- **Online:** a static website and those files, on GitHub Pages under MadeByTokens, 100% open source. No server, database or accounts.
- **Updates:** weekly at first, daily later where it helps. Nothing needs to be live, so heavy calculations are welcome:
  [OFFLINE_PIPELINE.md](OFFLINE_PIPELINE.md). Each published release is committed to git.
- Files are split by food and province, so a phone downloads very little. Foods already opened work without a signal.

## What the person sees
1. **Pick a food** from about 50 staples with big pictures, or search by name.
2. **Price:** "In October, butter cost $5.66 on average in Canada." Then whether prices went up or down, with a simple chart.
3. **Value:** what you get (protein, energy, fibre) and what comes with it (sugar, salt, saturated fat, processing, additives).
4. **"I see it for...":** type the shelf price and size; the phone says if it is below, near or above the average.
5. **"What else could I buy?":** foods that are usually cheap this month, and up to two simple swaps. When a trusted source
   explains a price jump, one sentence says why. Rules: [ALTERNATIVES.md](ALTERNATIVES.md).
6. **Printable sheet:** one page per province, including this month's cheap foods, for people without a smartphone, caregivers, libraries and food banks.
7. **Two extras that need no price data:** a card for when the till charges the wrong price, and short "Don't get fooled"
   lessons. These and the later extras: [HELPFUL_EXTRAS.md](HELPFUL_EXTRAS.md).

Screen and wording rules: [UX_GUIDELINES.md](UX_GUIDELINES.md).

## Data for the first version
- **Price level:** Statistics Canada average prices. **Price movement:** Statistics Canada's price index (CPI), because the
  averages are not meant for comparing over time.
- **Nutrition:** Canadian Nutrient File for basic foods, Open Food Facts for packaged products.
- **Extra:** Lowtein (weekly deals) and Project Hammer (single products, mostly Toronto), both with credit.
- Details, licences and traps: [DATA_SOURCES.md](DATA_SOURCES.md).

## Steps, each ending with something you can try
1. **Data check: done** ([report](STEP1_REPORT.md)). Basic foods are ready. "Usual price" works, mostly for Toronto. Only about
   half to three quarters of packaged foods have nutrition, so they start as a checked list.
2. **Clickable mock-up: built** as a first working site in `frontend/`, with real data for 50 foods. **Still to do:** test with 3 to 5 older people, at home and in a store. Fix what confuses them.
3. **Proof of concept online:** 50 staples, seasons and swaps, both languages, printable sheets, tested on a cheap Android phone and an iPhone.
4. **Photos:** pilot with 5 people and 50 products ([DATA_COLLECTION.md](DATA_COLLECTION.md)). Open it to everyone only after
   the checklist in [RISKS.md](RISKS.md#before-inviting-the-public-to-send-photos).
5. **Barcode scanning** for a checked list of packaged foods, with colours, flavours and preservatives ([ADDITIVES.md](ADDITIVES.md)), and about 10 low-cost recipes ([RECIPES.md](RECIPES.md)). Later: agent skill, local harvest and origin, shrinkflation history.

**Success:** 4 of 5 testers answer "how does this price compare?" alone, in under a minute, and can explain why.

## Undecided (owner)
- Whether the first 10 staples are right (files are already built): milk, eggs, butter, bread, rice, chicken breast, nuggets, ground beef, apples, potatoes.
- Whether to buy `grocerybrain.ca` ([NAME.md](NAME.md)).
- Who finds 3 to 5 older testers, and who checks unclear photos each week.
- Whether to write to Lowtein, Project Hammer and Open Prices now.
- When to form a non-profit.
