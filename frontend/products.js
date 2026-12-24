// Types and brands: joins the files of one food by barcode, and does the sums. No screen here. Test: node frontend/tests/products.test.mjs
const middle = a => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
export const NUTRIENTS = ["sugars_g", "sodium_mg", "fibre_g", "protein_g"];

/** The barcode as printed or as Open Food Facts writes it: we store it without leading zeros. */
export const barcode = c => c.padStart(c.length <= 8 ? 8 : 13, "0");

/** One list of products from the files we have. Store names come first, then the label, then what people added. */
export function merge({ offers, labels, seen }) {
  const all = new Map(), get = x => { if (!all.has(x.code)) all.set(x.code, { code: x.code, type: x.type, brand: x.brand, name: x.name, amount: x.amount, stores: [], seen: [], label: null }); const p = all.get(x.code); p.name ||= x.name; p.brand ||= x.brand; p.amount ??= x.amount; return p; };
  for (const x of offers?.products ?? []) get(x).stores = x.stores;
  for (const x of labels?.products ?? []) { const p = get(x); p.label = x.per_100g; p.changed = x.changed; p.leftOut = !!x.left_out; }
  for (const c of labels?.unsure ?? []) if (all.has(c)) all.get(c).unsure = true;
  for (const x of seen?.products ?? []) get(x).seen = x.prices;
  for (const p of all.values()) {
    p.title = !p.brand ? p.name : p.name.toLowerCase().startsWith(p.brand.toLowerCase()) ? p.name : `${p.brand} ${p.name}`.trim();
    p.online = p.stores.length > 0; p.price = p.online ? middle(p.stores.map(s => s.price)) : p.seen[0]?.price ?? null;      // the middle store, or the newest price on a shelf
    p.per100 = p.price && p.amount ? p.price / p.amount * 100 : null;
  }
  return [...all.values()].filter(p => p.title);
}
/** A number of a product: "per100" (dollars) or a nutrient, for 100 g. Null when we don't know. */
export const value = (p, key) => key === "per100" ? p.per100 : p.label?.[key] ?? null;

/** Low to high, leaving out the lowest and highest 1 in 10. Null for fewer than 5 products: too few to say. */
export function spread(products, key) {
  const a = products.map(p => value(p, key)).filter(v => v != null).sort((x, y) => x - y); if (a.length < 5) return null;
  const cut = Math.floor(a.length / 10); return { low: a[cut], high: a[a.length - 1 - cut], count: a.length };
}
/** The middle online price for 100 g, for a food without an official average. Null for fewer than 5 products. */
export function middleOnline(products) { const a = products.filter(p => p.online && p.per100).map(p => p.per100); return a.length < 5 ? null : { price: middle(a), count: a.length }; }
/** In order; what we don't know always goes last. */
export const order = (products, key, most) => [...products].sort((a, b) => { const x = value(a, key), y = value(b, key); return (x == null) - (y == null) || (most ? y - x : x - y) || a.title.localeCompare(b.title); });

/** Which of two numbers is lower: "a", "b", "same" (within 5%, or too small to matter) or null when one is unknown. */
export function lower(a, b, small = 0) { if (a == null || b == null) return null; const d = Math.abs(a - b); return d <= small || d <= .05 * Math.max(a, b) ? "same" : a < b ? "a" : "b"; }
