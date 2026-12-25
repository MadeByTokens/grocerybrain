"""Dynamic workflow: inspect all photos in a manifest JSON using cheap flash_lite sub-agents.
Runs in sequential chunks of ~12 parallel batches (8 photos per batch) with checkpoint saves
after each chunk, so large albums complete quickly and reliably.
"""
import json, pathlib

manifest_path = pathlib.Path(args["manifest"])
out_path = pathlib.Path(args["out"])
batch_size = int(args.get("batch_size", 8))
chunk_batches = int(args.get("chunk_batches", 12))

manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
photos = manifest["photos"]
batches = [photos[i : i + batch_size] for i in range(0, len(photos), batch_size)]

ITEM_SCHEMA = {
    "type": "object",
    "properties": {
        "file": {"type": "string"},
        "is_supermarket_food": {"type": "boolean"},
        "reject_reason": {"type": "string"},
        "store_hint": {"type": "string"},
        "product": {"type": "string"},
        "size": {"type": "string"},
        "price": {"type": ["number", "null"]},
        "regular_price": {"type": ["number", "null"]},
        "deal": {"type": "string"},
        "per_unit": {"type": "string"},
        "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
        "notes": {"type": "string"},
    },
    "required": [
        "file", "is_supermarket_food", "reject_reason", "store_hint", "product",
        "size", "price", "regular_price", "deal", "per_unit", "confidence", "notes",
    ],
}
BATCH_SCHEMA = {"type": "array", "items": ITEM_SCHEMA}

def make_prompt(batch):
    listing = "\n".join(f"- {p['file']} (date: {p['day']}, path: {p['path']})" for p in batch)
    return f"""Inspect each photo below using read_file with ImageOptions={{"MediaResolution": "medium"}}.
For every photo, decide if it is a supermarket / grocery store FOOD price photo (shelf tag, food product with price tag, food flyer, or grocery receipt showing food price).
Filter OUT non-food and non-supermarket photos (hardware, electronics, household cleaners, personal care/toiletries, restaurant menus, home objects, blurry unreadable images, people, outdoors): set is_supermarket_food=false and give a short reject_reason.

Photos to inspect:
{listing}

Rules:
- Read ALL photos listed above (you may call read_file in parallel).
- Never guess a price. If unreadable or missing, set price=null and explain in notes.
- Fields:
  - file: exact filename (e.g. IMG_0001.HEIC)
  - is_supermarket_food: true ONLY for grocery/supermarket food items with a visible price or shelf tag
  - reject_reason: "" if kept, else short reason (e.g. "hardware store item", "non-food personal care", "no price visible")
  - store_hint: chain name if clearly identifiable from visible store branding/loyalty/private-label on the tag/sign:
    "Walmart" (Walmart/Rollback/Great Value), "Metro" (Metro/Moi/Irresistibles/Selection), "Food Basics",
    "Loblaws", "No Frills", "Real Canadian Superstore", "Independent", "Sobeys", "FreshCo", "Farm Boy",
    "Costco" (Kirkland/Costco tag), "Giant Tiger", "Shoppers Drug Mart", "T&T", "Adonis";
    if PC/No Name tag without banner name use "PC/Loblaws-group"; otherwise "".
  - product: clear product name + brand if visible
  - size: weight/volume/count if visible (e.g. "454 g", "12 count", "4 L", "per lb", "per kg"), else ""
  - price: main/current CAD price as a number (e.g. 5.47), or null if unreadable
  - regular_price: regular/was price as a number if on sale, else null
  - deal: multi-buy or promo wording if shown (e.g. "2 for $5", "PRICE DROP", "SAVE $2.00"), else ""
  - per_unit: unit price if shown on tag (e.g. "$1.20/100g", "$6.59/kg"), else ""
  - confidence: "high", "medium", or "low"
  - notes: brief note if ambiguous (e.g. "member-only price", "multiple items on tag"), else ""
- Return the JSON array via finish with one object per photo in the exact order listed."""

out_path.parent.mkdir(parents=True, exist_ok=True)
all_results = []
total_chunks = (len(batches) + chunk_batches - 1) // chunk_batches

for c_idx in range(total_chunks):
    start = c_idx * chunk_batches
    chunk = batches[start : start + chunk_batches]
    phase(f"Chunk {c_idx + 1}/{total_chunks} ({len(chunk)} batches)")
    res = await parallel(
        [(start + j + 1, b) for j, b in enumerate(chunk)],
        lambda pair: agent(
            prompt=make_prompt(pair[1]),
            schema=BATCH_SCHEMA,
            role=f"Photo Batch {pair[0]}/{len(batches)}",
            type_name="research",
            model="flash_lite",
        ),
    )
    for sub in res:
        all_results.extend(sub)
    out_path.write_text(json.dumps(all_results, indent=1), encoding="utf-8")
    log(f"Checkpoint after chunk {c_idx + 1}/{total_chunks}: {len(all_results)}/{len(photos)} photos done")

kept = [x for x in all_results if x.get("is_supermarket_food") and x.get("price") is not None]
rejected = [x for x in all_results if not x.get("is_supermarket_food")]
log(f"Finished: {len(all_results)} inspected | {len(kept)} supermarket food prices | {len(rejected)} filtered out | tokens={tokens_used()}")
print(json.dumps({"inspected": len(all_results), "kept": len(kept), "rejected": len(rejected), "out": str(out_path), "tokens": tokens_used()}, indent=1))
