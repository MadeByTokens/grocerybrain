# Risks

Not legal advice. Sources and detail: [raw report 04](../research/raw/04-data-and-law.md). Most legal points come from that
report and were not re-checked; get a lawyer's view before relying on them.

## Legal
| Risk | Our rule |
|---|---|
| Calling a sale fake could be defamatory | Publish observations with dates and counts. Offer a corrections address |
| Store website terms (personal use only; Walmart bans agents) | No crawling of whole stores. Since 2026-12-24 the owner allows a small private trial: a short list, once a week, results not published ([skill](../backend/skills/collect-store-prices/SKILL.md)). Sobeys, IGA and FreshCo terms: personal, non-commercial use, no re-posting of content. Get legal advice before publishing |
| Bypassing blocks or logins | Never |
| Mixing licences (ODbL, CC BY, informal) | Separate files per source; credit on every number and a "Thanks to" page |
| Suggesting that Statistics Canada, a store or a politician endorses us | State the source and that it does not endorse us |
| Copying store or brand photos | Use our own or openly licensed pictures |
| Quebec: software must be available in French | English and French from the first public version |
| Photographing in stores (private property) | Tags and packages only, no people; stop if asked |

## Privacy
- First version: no personal data at all. No analytics that identify people.
- Emails show names and addresses; photos can show faces and places. Federal law (PIPEDA) often does not cover
  non-commercial groups, but there is
  [no blanket exemption](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/r_o_p/02_05_d_19/).
  Whether Quebec's Law 25 applies to us is **unresolved**.

## Health
- Someone may rely on us for diabetes, kidney disease or an allergy. No medical or allergy advice; "Check the label" always.

## People and operations
| Risk | Our rule |
|---|---|
| The one maintainer stops | Written steps; everything needed to rebuild is in git; second backup |
| Old data misleads | Show the date; stop giving answers past a limit set per source |
| A source closes or changes its terms | No source is essential; keep dated copies where the licence allows |
| Spam, poisoned prices, unsafe files | Quarantine, limits per person, human check, start with 5 people |
| Public store-level prices could help stores coordinate (seen in Chilean gasoline and Danish concrete) | Publish averages first; think before publishing live store-level prices |

## Before inviting the public to send photos
- [ ] Privacy notice in plain English and French, with a deletion date and how to ask for removal
- [ ] Consent sentence for sharing the facts and product photos
- [ ] Legal advice on privacy (including Quebec), liability and data licences
- [ ] Decision on forming a non-profit; until then the owner carries the risk personally
- [ ] Pilot done with 5 people, and time needed for weekly checking measured
