---
name: add-insight
description: Draft a short, sourced note for the Grocery Brain website, such as why a food's price changed. Use when asked to explain a price change or add an insight. A person must approve it before it is published.
---
# Add an insight

1. Find a real change in `frontend/data/foods/<food>.json` (`movement`: a change over a year). Use the index, never two averages.
2. Find a reliable source that **names the cause for this food**: Statistics Canada, the Bank of Canada, Agriculture Canada, or
   named news reporting. Read the page itself. No such source, no note: never guess a cause.
3. Write one or two short sentences for a tired shopper. Say what, where and when. No blame, no prediction, no health advice.
4. Show the owner the draft, the link and the exact quote. **Ask for approval. Never approve it yourself or fill in their name
   without a clear yes.**
5. After approval, add it to the list in `backend/notes/<food>.json`:

```json
[{"text": {"en": "..."}, "source_url": "https://...", "source_name": "...", "regions": [], "from": "2026-12-01",
  "until": "2027-03-01", "written_by": "agent", "approved_by": "<name the person chose to show>"}]
```
   `regions` empty means everywhere. `until` is at most three months later: old explanations mislead. `approved_by` is public.
6. Run the `update-grocery-data` steps. Unapproved or unsourced notes are refused.

More rules: `docs/ALTERNATIVES.md`.
