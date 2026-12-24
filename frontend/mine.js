// What the person chooses to keep. It lives only in this browser (localStorage) and is never sent anywhere.
// The names start with "grocerybrain." because every site under the same github.io address shares one storage.
import { clean as cleanFood } from "./kitchen.js";
const P = "grocerybrain.", KEY = "prices", MAX = 2000;
export const getText = k => { try { return localStorage.getItem(P + k); } catch { return null; } };
export const setText = (k, v) => { try { localStorage.setItem(P + k, v); return true; } catch { return false; } };

const text = (x, n) => typeof x === "string" ? x.slice(0, n) : "", good = n => typeof n === "number" && isFinite(n) && n > 0;
/** Keep only what we expect, so a damaged or odd file cannot break the page. */
function clean(e) {
  if (!e || typeof e !== "object" || !/^[a-z-]{1,40}$/.test(e.food) || !good(e.cost) || !good(e.amount) || !["g", "ml", "each"].includes(e.unit)) return null;
  if (!/^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/.test(e.date) || !text(e.id, 60)) return null;
  return { id: text(e.id, 60), food: e.food, name: text(e.name, 60) || e.food, cost: e.cost, amount: e.amount, unit: e.unit, store: text(e.store, 40), kind: text(e.kind, 40), date: e.date };
}
/** All saved prices, newest first. */
export function all() {
  try { const a = JSON.parse(getText(KEY) ?? "[]"); return Array.isArray(a) ? a.map(clean).filter(Boolean) : []; } catch { return []; }
}
const save = a => setText(KEY, JSON.stringify(a.sort((x, y) => y.date.localeCompare(x.date)).slice(0, MAX)));
const today = () => { const d = new Date(), z = n => String(n).padStart(2, "0"); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; };
export function add(e) { const c = clean({ ...e, id: `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`, date: today() }); return !!c && save([c, ...all()]); }
export const remove = id => save(all().filter(e => e.id !== id));

const json = (k, d) => { try { return JSON.parse(getText(k) ?? "") ?? d; } catch { return d; } }, okId = x => /^[a-z-]{1,40}$/.test(x);
export const newId = () => `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
export { today };

/** What is at home, by food. The meaning of each field is in kitchen.js. */
const kitchenOf = o => Object.fromEntries(Object.entries(o && typeof o === "object" ? o : {}).filter(([k]) => okId(k)).map(([k, f]) => [k, cleanFood(f)]).filter(([, f]) => f));
export const kitchen = () => kitchenOf(json("kitchen", {}));
export const keep = (id, f) => setText("kitchen", JSON.stringify({ ...kitchen(), [id]: f }));

/** Shopping list: { id, food (or null for something we have no data about), name } */
const listOf = a => (Array.isArray(a) ? a : []).map(e => e && text(e.name, 60).trim() && text(e.id, 60) ? { id: text(e.id, 60), food: okId(e.food) ? e.food : null, name: text(e.name, 60).trim() } : null).filter(Boolean).slice(0, 300);
export const list = () => listOf(json("list", []));
const saveList = a => setText("list", JSON.stringify(a));
const sameItem = (a, b) => a.food && a.food === b.food || a.name.toLowerCase() === b.name.toLowerCase();
export function want(name, food = null) { const a = list(), e = { id: newId(), food, name }; return a.some(x => sameItem(x, e)) || saveList([...a, e]); }
export const got = id => saveList(list().filter(e => e.id !== id));
export const dontWant = food => saveList(list().filter(e => e.food !== food));

export const clear = () => { for (const k of [KEY, "kitchen", "list"]) try { localStorage.removeItem(P + k); } catch { /* nothing saved */ } };
export const copy = () => JSON.stringify({ app: "Grocery Brain", version: 2, prices: all(), kitchen: kitchen(), list: list() }, null, 1);
/** Add things from a saved copy, without replacing what is here. Returns how many were new; throws if it is not our file. */
export function load(s) {
  const f = JSON.parse(s); if (f?.app !== "Grocery Brain" || ![1, 2].includes(f.version) || !Array.isArray(f.prices)) throw new Error("not our file");
  const old = all(), ids = new Set(old.map(e => e.id)), prices = f.prices.map(clean).filter(e => e && !ids.has(e.id) && ids.add(e.id));
  const k = kitchen(), foods = Object.entries(kitchenOf(f.kitchen)).filter(([id]) => !k[id]), l = list(), items = listOf(f.list).filter(e => !l.some(x => sameItem(x, e)));
  if (prices.length && !save([...old, ...prices]) || foods.length && !setText("kitchen", JSON.stringify({ ...k, ...Object.fromEntries(foods) })) || items.length && !saveList([...l, ...items])) throw new Error("not saved");
  return prices.length + foods.length + items.length;
}
