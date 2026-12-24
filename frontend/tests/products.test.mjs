// Run: node frontend/tests/products.test.mjs
import assert from "node:assert/strict"; import { readFileSync } from "node:fs";
const P = await import("data:text/javascript;base64," + readFileSync(new URL("../products.js", import.meta.url)).toString("base64"));
const read = f => JSON.parse(readFileSync(new URL("../data/" + f, import.meta.url))), n = s => ({ sugars_g: s, sodium_mg: 400, fibre_g: null, protein_g: 9 });
const o = (code, prices, amount = 500, more = {}) => ({ code, type: "white", brand: "Wonder", name: "White Bread", amount, stores: prices.map((price, i) => ({ name: "S" + i, price })), ...more });
const T = {
  "the three files are joined by barcode"() { const [p, ...rest] = P.merge({ offers: { products: [o("63400138711", [4, 6, 5])] }, labels: { products: [{ code: "63400138711", type: "white", brand: "X", name: "Pain", amount: 1, per_100g: n(3), changed: "2026-01-01" }] }, seen: { products: [{ code: "63400138711", type: "white", brand: "", name: "", amount: null, prices: [{ price: 9 }] }] } });
    assert.equal(rest.length, 0); assert.equal(p.title, "Wonder White Bread"); assert.equal(p.price, 5); assert.equal(p.per100, 1); assert.equal(p.label.sugars_g, 3); assert.equal(p.seen.length, 1); assert.equal(p.amount, 500); },
  "no online price: the newest shelf price; no size: no price for 100 g"() { const [a, b] = P.merge({ offers: { products: [] }, seen: { products: [{ code: "1", type: "x", brand: "", name: "A", amount: 200, prices: [{ price: 3 }, { price: 1 }] }, { code: "2", type: "x", brand: "", name: "B", amount: null, prices: [{ price: 3 }] }] } }); assert.equal(a.per100, 1.5); assert.equal(a.online, false); assert.equal(b.per100, null); assert.equal(b.price, 3); },
  "label only: price unknown, never 0"() { const [p] = P.merge({ offers: { products: [] }, labels: { products: [{ code: "1", type: "x", brand: "", name: "A", amount: 1, per_100g: n(3) }] } }); assert.equal(p.price, null); assert.equal(p.per100, null); assert.equal(P.value(p, "fibre_g"), null); },
  "two stores: halfway"() { assert.equal(P.merge({ offers: { products: [o("1", [4, 5])] } })[0].price, 4.5); },
  "brand is not said twice"() { assert.equal(P.merge({ offers: { products: [o("1", [4], 500, { brand: "Adams", name: "Adams Smooth" })] } })[0].title, "Adams Smooth"); },
  "unknown goes last, both ways"() { const l = P.merge({ offers: { products: [o("1", [1]), o("2", [2]), o("3", [3])] }, labels: { products: [{ code: "1", per_100g: n(5) }, { code: "3", per_100g: n(0) }] } }); assert.deepEqual(P.order(l, "sugars_g").map(p => p.code), ["3", "1", "2"]); assert.deepEqual(P.order(l, "sugars_g", true).map(p => p.code), ["1", "3", "2"]); },
  "low to high leaves out 1 in 10, and needs 5"() { const l = P.merge({ offers: { products: Array.from({ length: 10 }, (_, i) => o(String(i + 1), [i + 1], 100)) } }); assert.deepEqual(P.spread(l, "per100"), { low: 2, high: 9, count: 10 }); assert.equal(P.spread(l.slice(0, 4), "per100"), null); },
  "which is lower"() { assert.equal(P.lower(1, 2), "a"); assert.equal(P.lower(2, 1), "b"); assert.equal(P.lower(100, 104), "same"); assert.equal(P.lower(0, 0), "same"); assert.equal(P.lower(0, .3, .5), "same"); assert.equal(P.lower(null, 1), null); },
  "barcodes get their zeros back"() { assert.equal(P.barcode("63400138711"), "0063400138711"); assert.equal(P.barcode("1234567"), "01234567"); },
  "the real data: every food with types gives products with a title and a known type"() { for (const f of read("release.json").foods) { const d = read(`foods/${f.id}.json`); if (!d.types) continue; const parts = Object.fromEntries(d.product_files.map(k => [k, read(`${k}/${f.id}.json`)])), l = P.merge(parts); if (parts.offers.by_weight) continue;
      assert.ok(l.length > 20, f.id); for (const p of l) { assert.ok(d.types.some(t => t.id === p.type), p.code); assert.ok(p.per100 === null || p.per100 > .05 && p.per100 < 20, `${p.title}: ${p.per100}`); } } },
};
let bad = 0; for (const [name, f] of Object.entries(T)) try { f(); } catch (e) { bad++; console.log("WRONG", name, e.message); }
console.log(`${Object.keys(T).length - bad} of ${Object.keys(T).length} right`); process.exit(bad ? 1 : 0);
