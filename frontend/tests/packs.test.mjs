// Run: node frontend/tests/packs.test.mjs
import assert from "node:assert/strict"; import { readFileSync } from "node:fs";
const k = await import("data:text/javascript;base64," + readFileSync(new URL("../packs.js", import.meta.url)).toString("base64"));
const near = (a, b) => assert.ok(Math.abs(a - b) < .001, `${a} is not ${b}`), P = (cost, amount, extra = "no", extraAmount, unit = "g") => k.pack({ cost, amount, unit, extra, extraAmount });
const T = {
  "sauce weight known: only the food counts"() { near(P(9, 600, "known", 100).per100, 1.8); },
  "no sauce"() { near(P(8.7, 600).per100, 1.45); },
  "kg, lb and litres"() { near(P(10, 1, "no", 0, "kg").per100, 1); near(P(4.5359237, 1, "no", 0, "lb").per100, 1); near(P(2, 2, "no", 0, "L").per100, .1); near(P(9, 1, "known", 100, "kg").per100, 1); },
  "missing or impossible input"() { assert.equal(P(NaN, 1).error, "price"); assert.equal(P(0, 1).error, "price"); assert.equal(P(1, 0).error, "amount"); assert.equal(P(1, 100, "known", NaN).error, "extra"); assert.equal(P(1, 100, "known", 100).error, "too much extra"); },
  "3 for $5"() { near(k.pack({ cost: 5, count: 3, amount: 500, unit: "g", extra: "no" }).per100, 1 / 3); near(k.pack({ cost: 6, count: 2, amount: 400, unit: "g", extra: "known", extraAmount: 100 }).per100, 1);
    for (const count of [0, 1.5, NaN, -1]) assert.equal(k.pack({ cost: 5, count, amount: 500, unit: "g", extra: "no" }).error, "count"); },
  "label: one serving to 100 g"() { const l = k.label({ serving: 50, sugars_g: 2, sodium_mg: 200, fibre_g: null }); near(l.sugars_g, 4); near(l.sodium_mg, 400); assert.equal(l.fibre_g, null); assert.equal(k.label({ serving: 50, sugars_g: null }), null); near(k.label({ serving: 50, sugars_g: 0 }).sugars_g, 0); },
  "label: missing or impossible"() { assert.equal(k.label({ serving: null, sugars_g: 2 }).error, "serving"); assert.equal(k.label({ serving: 50, sugars_g: NaN }).error, "fact"); assert.equal(k.label({ serving: 50, sugars_g: 60 }).error, "too much"); },
  "which costs less"() { const v = k.versus(P(9, 600, "known", 100), P(8.7, 600)); assert.equal(v.less, "b"); near(v.by, 1.8 / 1.45 - 1); assert.equal(k.versus(P(1, 100), P(2, 100)).less, "a"); },
  "about the same"() { assert.ok(k.versus(P(1, 100), P(1.04, 100)).same); assert.ok(k.versus(P(1, 100), P(1, 100)).same); },
  "unknown sauce in the pack that looks cheaper: we can't tell"() { assert.ok(k.versus(P(1, 100, "unknown"), P(2, 100)).unknown); assert.ok(k.versus(P(2, 100), P(1, 100, "unknown")).unknown); },
  "unknown sauce in the pack that already costs more: we can tell"() { const v = k.versus(P(2, 100, "unknown"), P(1, 100)); assert.equal(v.less, "b"); assert.ok(v.atLeast); },
  "unknown sauce and nearly equal, or both unknown: we can't tell"() { assert.ok(k.versus(P(1.03, 100, "unknown"), P(1, 100)).unknown); assert.ok(k.versus(P(9, 100, "unknown"), P(1, 100, "unknown")).unknown); },
  "grams against millilitres"() { assert.ok(k.versus(P(1, 100), P(1, 100, "no", 0, "ml")).kinds); },
  "typed numbers"() { for (const [s, u, n] of [["$5.99", , 5.99], ["5,99", , 5.99], ["5,99 $", , 5.99], ["1,000", "g", 1000], ["1 000", "g", 1000], ["1,250", "kg", 1.25], ["0,750", "kg", .75], [".5", "kg", .5], ["5.", , 5]]) assert.equal(k.number(s, u), n, s);
    for (const s of ["", "abc", "-5", "500 g", "1.2.3", "$", "1e3"]) assert.ok(Number.isNaN(k.number(s, "g")), s); },
};
let bad = 0; for (const [name, f] of Object.entries(T)) try { f(); } catch (e) { bad++; console.log("WRONG", name, e.message); }
console.log(`${Object.keys(T).length - bad} of ${Object.keys(T).length} right`); process.exit(bad ? 1 : 0);
