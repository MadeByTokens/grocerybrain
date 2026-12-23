// What is probably at home. Pure calculations: no screens and no storage here, so it can be tested on its own.
//
// One food: { name, unit, pack, rate, asOf, lots: [{ id, left, best, frozen, bought }], skip }
//   pack: the usual pack size, in unit (g, ml or each)     rate: how much is used per week, or null if we don't know
//   left: amount left on the day `asOf`                    best: best before date, or null
const DAY = 864e5, UNITS = ["g", "ml", "each"], ISO = /^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/;
export const isDate = s => ISO.test(s) && new Date(s + "T00:00Z").toISOString().slice(0, 10) === s;
const utc = s => Date.parse(s + "T00:00Z"), good = n => typeof n === "number" && isFinite(n) && n >= 0;
export const weeksBetween = (a, b) => (utc(b) - utc(a)) / DAY / 7;
export const addWeeks = (s, w) => new Date(utc(s) + Math.round(Math.min(w, 520) * 7) * DAY).toISOString().slice(0, 10);
const sum = lots => lots.reduce((s, l) => s + l.left, 0);
/** The order we suppose food is used: earliest date first, no date next, frozen last. */
const order = (a, b) => a.frozen - b.frozen || (a.best ?? "9999").localeCompare(b.best ?? "9999") || a.bought.localeCompare(b.bought);

export const empty = (name, unit, pack) => ({ name, unit, pack, rate: null, asOf: null, lots: [], skip: false });

/** What is probably left today. Nothing is used up while we don't know the rate. */
export function now(f, today) {
  let used = f.rate && f.asOf ? f.rate * Math.max(0, weeksBetween(f.asOf, today)) : 0;
  const lots = [...f.lots].sort(order).map(l => { const u = Math.min(l.left, used); used -= u; return { ...l, left: l.left - u }; }).filter(l => l.left > f.pack * .02);
  const total = sum(lots); return { lots, total, packs: total / f.pack, weeks: f.rate ? total / f.rate : null };
}
const settle = (f, today) => ({ ...f, lots: now(f, today).lots, asOf: today });

/** Bought `count` packs of `amount`. `lasts`: weeks one of these packs lasts, only used if we don't know the rate yet. */
export function buy(f, { id, amount, count, best = null, lasts = null }, today) {
  const g = settle(f, today); if (lasts && !g.rate) g.rate = amount / lasts;
  g.lots.push({ id, left: amount * count, best, frozen: false, bought: today }); g.skip = false; return g;
}
/** The three answers when checking the kitchen: "enough", "little" or "none". Each one also teaches us how fast it is used. */
export function answer(f, what, today, id) {
  if (what === "keep") return settle(f, today);          // no answer, only bring the numbers up to today
  const before = sum(f.lots), n = now(f, today), weeks = f.asOf ? weeksBetween(f.asOf, today) : 0;
  const target = what === "none" ? 0 : what === "little" ? Math.min(n.total || f.pack / 4, f.pack / 4) : Math.max(n.total, f.pack);
  const surprise = what === "none" ? n.total > 0 : what === "little" ? n.total > f.pack / 2 || n.total === 0 : n.total < f.pack / 2;
  let rate = f.rate; const seen = weeks >= 1 && before > target ? (before - target) / weeks : 0;
  if (seen && (!rate || surprise)) rate = rate ? (rate + seen) / 2 : seen;
  let lots = n.lots;
  if (target < n.total) { let drop = n.total - target; lots = lots.map(l => { const u = Math.min(l.left, drop); drop -= u; return { ...l, left: l.left - u }; }).filter(l => l.left > 0); }
  if (target > n.total) { const last = [...f.lots].sort(order).at(-1); // still there: keep the date of the newest pack we knew about
    lots = lots.length ? lots.map((l, i) => i ? l : { ...l, left: l.left + target - n.total }) : [{ id, left: target, best: last?.best ?? null, frozen: last?.frozen ?? false, bought: last?.bought ?? today }]; }
  return { ...f, rate, lots, asOf: today, skip: false };
}
export const freeze = (f, id, today) => { const g = settle(f, today); return { ...g, lots: g.lots.map(l => l.id === id ? { ...l, frozen: true } : l) }; };

/** If we buy `more` now with this best before date: weeks of food in all, and when the new food would be finished. */
export function plan(f, more, best, today) {
  const n = now(f, today); if (!f.rate) return null;
  const first = n.lots.filter(l => !l.frozen && (!best || !l.best || l.best <= best)), done = addWeeks(today, (sum(first) + more) / f.rate);
  return { weeks: (n.total + more) / f.rate, done, late: !!best && done > best };
}
/** Keep only what we expect; null if it is damaged. */
export function clean(f) {
  if (!f || typeof f !== "object" || typeof f.name !== "string" || !UNITS.includes(f.unit) || !good(f.pack) || !f.pack || !Array.isArray(f.lots)) return null;
  const lots = f.lots.filter(l => l && typeof l.id === "string" && good(l.left) && isDate(l.bought) && (l.best === null || isDate(l.best)))
    .map(l => ({ id: l.id.slice(0, 60), left: l.left, best: l.best, frozen: l.frozen === true, bought: l.bought }));
  return { name: f.name.slice(0, 60), unit: f.unit, pack: f.pack, rate: good(f.rate) && f.rate > 0 ? f.rate : null, asOf: isDate(f.asOf) ? f.asOf : null, lots, skip: f.skip === true };
}
