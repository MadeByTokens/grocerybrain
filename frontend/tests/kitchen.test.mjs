// Run: node frontend/tests/kitchen.test.mjs
import assert from "node:assert/strict"; import { readFileSync } from "node:fs";
const k = await import("data:text/javascript;base64," + readFileSync(new URL("../kitchen.js", import.meta.url)).toString("base64"));
const D = "2026-12-23", in4 = "2027-01-20", near = (a, b, e = .01) => assert.ok(Math.abs(a - b) < e, `${a} is not ${b}`);
const butter = () => k.empty("Butter", "g", 454), one = (o = {}) => k.buy(butter(), { id: "a", amount: 454, count: 1, lasts: 2, ...o }, D);
const T = {
  "3 packs lasting 2 weeks each: 6 weeks of food, 1 pack left after 4 weeks"() { const f = one({ count: 3 }); near(k.now(f, D).weeks, 6); near(k.now(f, in4).packs, 1); },
  "never below zero"() { assert.equal(k.now(one(), "2027-12-23").total, 0); },
  "unknown rate: nothing disappears by itself"() { const f = one({ lasts: null }), n = k.now(f, "2027-06-23"); near(n.packs, 1); assert.equal(n.weeks, null); },
  "earliest best before date is used first, frozen last"() { let f = one({ best: "2027-06-01" }); f = k.buy(f, { id: "b", amount: 454, count: 1, best: "2027-01-10" }, D); f = k.buy(f, { id: "c", amount: 454, count: 1, best: "2027-01-01" }, D); f = k.freeze(f, "c", D);
    assert.deepEqual(k.now(f, D).lots.map(l => l.id), ["b", "a", "c"]); assert.deepEqual(k.now(f, "2027-01-06").lots.map(l => l.id), ["a", "c"]); },
  "a different pack size keeps the known rate"() { const f = k.buy(one(), { id: "b", amount: 908, count: 1, lasts: 50 }, D); near(f.rate, 227); near(k.now(f, D).weeks, 6); },
  "buying later counts what was used since"() { const f = k.buy(one({ count: 2 }), { id: "b", amount: 454, count: 1 }, "2027-01-06"); near(k.now(f, "2027-01-06").packs, 2); },
  "none left earlier than expected: we learn it goes faster"() { const f = k.answer(one({ count: 4 }), "none", in4, "x"); assert.equal(k.now(f, in4).total, 0); near(f.rate, (227 + 454) / 2); },
  "none left when we also expected none: rate unchanged"() { near(k.answer(one(), "none", "2027-03-23", "x").rate, 227); },
  "enough, when we expected none: we learn it goes slower and keep the date"() { const f = k.answer(one({ count: 2, best: "2027-05-01" }), "enough", in4, "x"); near(k.now(f, in4).packs, 1); assert.ok(f.rate < 227); assert.equal(f.lots[0].best, "2027-05-01"); },
  "enough, as expected: nothing changes"() { const f = one({ count: 5 }), g = k.answer(f, "enough", in4, "x"); near(g.rate, 227); near(k.now(g, in4).packs, 3); },
  "a little: a quarter pack"() { near(k.now(k.answer(one({ count: 2 }), "little", D, "x"), D).packs, .25); },
  "answers on the same day never teach a rate"() { for (const a of ["none", "little", "enough"]) near(k.answer(one(), a, D, "x").rate, 227); },
  "first check, never bought in the app"() { const f = k.answer(butter(), "enough", D, "x"); near(k.now(f, D).packs, 1); assert.equal(f.rate, null); const g = k.answer(f, "none", in4, "y"); near(g.rate, 454 / 4); },
  "plan: finished before the date or not"() { const f = one(); let p = k.plan(f, 454, in4, D); near(p.weeks, 4); assert.equal(p.done, in4); assert.equal(p.late, false); p = k.plan(f, 908, in4, D); assert.equal(p.late, true); assert.equal(k.plan(butter(), 454, in4, D), null); },
  "food frozen or with a later date does not delay the new food"() { const f = one({ best: "2028-01-01" }); assert.equal(k.plan(f, 454, in4, D).done, "2027-01-06"); assert.equal(k.plan(k.freeze(one(), "a", D), 454, in4, D).done, "2027-01-06"); },
  "impossible dates"() { for (const s of ["2027-02-30", "2027-13-01", "", null, "x"]) assert.equal(k.isDate(s), false); assert.ok(k.isDate("2028-02-29")); },
  "damaged data is dropped"() { for (const x of [null, 5, {}, { ...butter(), pack: 0 }, { ...butter(), unit: "cup" }, { ...butter(), lots: 3 }]) assert.equal(k.clean(x), null); const f = k.clean({ ...one(), rate: -4, lots: [null, { id: "a", left: NaN, bought: D, best: null }] }); assert.equal(f.rate, null); assert.equal(f.lots.length, 0); assert.deepEqual(k.clean(JSON.parse(JSON.stringify(one()))), one()); },
};
let bad = 0; for (const [n, t] of Object.entries(T)) try { t(); console.log("ok  ", n); } catch (e) { bad++; console.log("FAIL", n, "->", e.message.split("\n")[0]); }
console.log(`${Object.keys(T).length} tests, ${bad} failed`); process.exit(bad ? 1 : 0);
