# What offline processing makes possible

Principle (owner, 2026-12-23): nothing here needs to be live. Updating daily to every two weeks is enough, so we can afford
heavy calculations and publish only the results.

## How often
| Rhythm | What | Limited by |
|---|---|---|
| Daily, if useful | Project Hammer prices, Open Prices, Open Food Facts bulk files | Sources update about daily [agent] |
| Weekly (default release) | Everything below, plus Lowtein, printable sheets | Time for a person to review |
| Monthly | Statistics Canada averages and CPI | Their release dates |

Start weekly. Move to daily only for data that really changes daily, and only when checks run without a person.
The app shows the date of each number, so mixed rhythms are fine.

## Ideas, by value and effort
**First version**
- Seasons and swaps for every food and province ([ALTERNATIVES.md](ALTERNATIVES.md)).
- "Read it to me" recorded ahead with a good English and French voice, instead of the phone's own voice.
- Printable sheets for every province.

**Next** (needs Project Hammer's product history; mostly Toronto)
- **Real usual price** of a product, and how often it is "on sale": "On sale 7 of the last 12 weeks" (made-up numbers).
- **Sale rhythm:** "Usually goes on sale about every 5 weeks" (made-up). A pattern, not a promise.
- **Shrinking packages:** same product, smaller size, same or higher price.
- **Bigger pack, worse price:** list the sizes that cost more per 100 g.
- **Store-brand matches:** similar ingredients and nutrition, lower price.

**Later**
- **Cheapest good basket:** the lowest-cost set of foods that meets chosen limits. Needs a dietitian's review.
- **Ingredient changes** over time, from Open Food Facts history.
- **Event notes drafted by AI:** a local model reads official releases and drafts "why" notes with the quoted source.
  A person approves each one.

## Safety checks before each release
Because nobody watches live, the scripts must refuse to publish when something looks wrong:
- A source is missing, much smaller than last time, or its columns changed.
- Prices jump beyond a set limit, e.g. the 100-times-too-high errors known in Project Hammer.
- A number has no source or date. AI-written text has no human approval.
- If a run fails, the last good release stays online and its date shows its age.

## Limits
- GitHub Pages (chosen): site up to 1 GB.
- Cloudflare (alternative): 20,000 files per version, 25 MiB each. 50 foods x 13 regions x 2 languages is only 1,300 files. All 132,000
  Canadian barcodes must be grouped, e.g. about 26 per file with 5,000 files.
- The scarce resource is people's review time, not computing.
