# Traceability (design requirement)

Owner's requirement, 2026-12-23: git-like history, so users always know where each piece of information came from.
Companies are welcome to improve data about their products, but users must see that it came from the company.

## Rules
1. **Never overwrite.** Every change is a new entry; old ones stay readable. A correction points to what it corrects.
2. **Source per fact, not per product.** Sugar may come from a label photo and origin from the manufacturer.
3. **Each entry records:** value, source type, who (organization, or pseudonymous contributor), when observed, when
   submitted, evidence (photo or link), method (typed, photo read by AI, import, agent), and the entry it replaces.
4. **Source types shown in plain words:** label photo · shopper · manufacturer · retailer · government · estimated.
5. **Conflicts are shown, not hidden.** If the company and a label photo disagree, show both with dates.
6. **Companies are verified and labelled, and get no extra control.** They cannot delete others' entries, pay for
   placement or edit prices reported by shoppers.
7. **Personal data is the exception to rule 1.** It must be erasable, so keep it out of the history.

## What Open Food Facts already provides (checked 2026-12-23)
- A numbered revision history per product, and the apps and organizations that contributed.
- A free [platform for producers](https://world.pro.openfoodfacts.org/). Example: Nutella (3017620422003) has 1,063
  revisions, names Ferrero as owner, and lists which fields Ferrero supplied.
- Caution: its [producer guide](https://world.openfoodfacts.org/producers) says regular automated imports from
  companies replace contributors' updates, except for reported obvious errors. So rule 5 needs work on our side.

## Proposed implementation
Send companies to the existing producer platform instead of building our own. In our app, show a source label beside
each fact, with a "history" view. The published data is static files, so each weekly release is committed to git: that is the history.
Keep contributed facts in an append-only file. Raw photos and emails never go into git, because they must stay erasable.
Record for each release: source file, download date, checksum and script version, so anyone can reproduce a number.

Side benefit: the same history can reveal shrinkflation (size changes) and skimpflation (ingredient changes).
