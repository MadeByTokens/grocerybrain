# Research archive

`raw/` holds each agent's report **exactly as delivered**. They contain mistakes: read the errata first. Conclusions are in
[docs/MARKET_RESEARCH.md](../docs/MARKET_RESEARCH.md). To re-run an agent, see [agents/README.md](agents/README.md).
`analysis/` holds our own reproducible calculations. `raw/repos-verified.csv` was made by script from the GitHub API on 2026-12-23.

## Errata
| Report | Says | Correct |
|---|---|---|
| 01, 02 | Project Hammer has no licence | Its [methodology page](https://www.projecthammer.org/methodology.html) allows any use and asks for credit (report 04 has this right) |
| 05 | Card requirement for R2 not stated | R2 needs a [checkout subscription](https://developers.cloudflare.com/r2/get-started/) and bills over the free amount |
| 04 | Statistics Canada caution on averages is a snippet | Confirmed in the table's own notes: use the CPI for change over time |

Marks inside the reports: `[opened]` page read, `[snippet]` or `[search]` only seen in search results, `[memory]` from the model's
memory, `[view]` the agent's opinion.

# Original research plan

**Decision this informs:** build something new, build on something that exists, or join it?

## Streams
| # | Stream | Question | Model |
|---|---|---|---|
| 01 | Canadian market | What can a Canadian use today, and what does it not do? | sonnet |
| 02 | Free / open source | Every relevant open project, anywhere. Is it alive? What licence? | sonnet |
| 03 | International and paid | Who solved parts of this elsewhere, and what killed the ones that died? | sonnet |
| 04 | Data and law | Where can prices, nutrition and seasonality come from, and is it allowed in Canada? | sonnet |
| 05 | Cloudflare fit | What do the free limits allow? | haiku |
| 06 | Tactics and evidence | What are the pricing tactics called, and what is proven? | sonnet |

## Method
1. Each agent reads its own file in `agents/` and writes to `raw/`.
2. Repository facts (stars, last push, licence, archived) are re-checked by script against the GitHub API.
3. Claims that would change the decision are checked again at the primary source.
4. The synthesis goes in `../docs/MARKET_RESEARCH.md`, and says what stayed unverified.

## Feature rubric (used for every product)
unit price · price history · fake-sale detection · nutrition per dollar · ingredient quality ·
shrinkflation · seasonality/origin · crowdsourced · works in Canada · open data · open source
