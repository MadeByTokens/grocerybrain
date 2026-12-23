// Compare two packs: sums only, no screen and no data from us. Test: node frontend/tests/packs.test.mjs
export const UNITS = { g: ["g", 1], kg: ["g", 1000], lb: ["g", 453.59237], ml: ["ml", 1], L: ["ml", 1000] };
const SAME = 0.05;                                         // within 5% counts as "about the same"

/** What a person typed, as a number. "1,000" means a thousand in g or ml, but "1,250" kg is 1.25 kg. NaN if unclear. */
export function number(text, unit) {
  let s = text.trim().replace(/^\$\s*|\s*\$$/g, ""); if ((unit === "g" || unit === "ml") && /^[1-9]\d{0,2}([ ,]\d{3})+$/.test(s)) s = s.replace(/[ ,]/g, "");
  s = s.replace(",", "."); return /^(\d+\.?\d*|\.\d+)$/.test(s) ? parseFloat(s) : NaN;
}

/** One pack; count is how many you get for cost. extra: "no", "known" (extraAmount in g or ml, counted in amount) or "unknown". Gives { per100, atLeast, kind } or { error }. */
export function pack({ cost, count = 1, amount, unit, extra, extraAmount }) {
  if (!(cost > 0)) return { error: "price" }; if (!(count > 0 && Number.isInteger(count))) return { error: "count" }; if (!(amount > 0)) return { error: "amount" };
  const [kind, times] = UNITS[unit], total = amount * times; if (extra === "known" && !(extraAmount > 0)) return { error: "extra" };
  const food = extra === "known" ? total - extraAmount : total; if (!(food > 0)) return { error: "too much extra" };
  return { per100: cost / count / food * 100, atLeast: extra === "unknown", kind, food };
}

/** Which pack costs less for the food: { less: "a" | "b", by } or { same } or { unknown } (or { kinds } for g against ml).
 *  A pack with an unknown amount of sauce costs at least per100, so sometimes we still know the answer. */
export function versus(a, b) {
  if (a.kind !== b.kind) return { kinds: true };
  const [low, high, less] = a.per100 <= b.per100 ? [a, b, "a"] : [b, a, "b"], by = high.per100 / low.per100 - 1;
  if (low.atLeast || (high.atLeast && by <= SAME)) return { unknown: true };
  return by <= SAME ? { same: true } : { less, by, atLeast: high.atLeast };
}
