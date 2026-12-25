import { DATA_URL, CONTRACT } from "./config.js";
import * as mine from "./mine.js";
import * as K from "./kitchen.js";
import * as P from "./packs.js";
import * as P2 from "./products.js";

const LANG = "en", MONTHS = "January February March April May June July August September October November December".split(" ");
const SAME = 0.05, OLD_DAYS = 200, LB = 453.59237;       // within 5% counts as "about the same"
const $ = id => document.getElementById(id);
const t = x => x[LANG] ?? Object.values(x)[0];
const money = n => "$" + n.toFixed(2);
const pct = n => Math.round(Math.abs(n) * 100) + "%";
const when = m => `${MONTHS[+m.slice(5) - 1]} ${m.slice(0, 4)}`;
const old = m => (Date.now() - new Date(m + "-01T12:00")) / 864e5 > OLD_DAYS;
const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a.at(-1);

/** Make an element. Text is always added as text, never as HTML. */
function h(tag, props = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) k in e ? (e[k] = v) : e.setAttribute(k, v);
  e.append(...kids.flat().filter(k => k != null && k !== false)); return e;
}
const p = (...k) => h("p", {}, ...k), link = (href, text, cls = "btn") => h("a", { href, className: cls }, text);

let release, region = mine.getText("region");
const files = new Map();
/** Each data file is read once per visit; a failed one is tried again next time. */
function load(path) {
  if (!files.has(path)) { const f = read(path); files.set(path, f); f.catch(() => files.delete(path)); }
  return files.get(path);
}
async function read(path) {
  const v = release ? "?v=" + release.files[path].sha256.slice(0, 10) : "";
  const r = await fetch(DATA_URL + path + v, release ? {} : { cache: "no-cache" });
  if (!r.ok) throw new Error(path); return r.json();
}
const place = id => t(release.regions.find(r => r.id === id).name);
/** The person's region if we have it, otherwise Canada, otherwise nothing. */
const pick = by => by[region] ? [by[region], place(region)] : by.canada ? [by.canada, "Canada"] : [];
const source = id => { const s = release.sources[id]; return h("p", { className: "small" }, "Source: ", link(s.url, s.name, ""), "."); };
const noData = what => h("p", { className: "big" }, `We don't know ${what}.`);

const tile = f => h("li", {}, h("a", { href: "#/food/" + f.id, className: "btn" }, h("span", { ariaHidden: "true" }, f.picture), t(f.name)));
const usual = () => { const k = mine.kitchen(); return release.foods.filter(f => f.has_price && k[f.id] && !k[f.id].skip); };
const plain = x => x.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
function home() {
  const my = usual(), box = h("input", { id: "find", type: "search", autocomplete: "off", placeholder: "For example butter" }), found = h("div", { role: "status" }), rest = h("div", {},
    my.length > 0 && [h("h2", {}, "My usual foods"), h("ul", { className: "list foods" }, my.map(tile))],
    release.groups?.length ? [h("h2", {}, my.length ? "All foods" : "Or choose a group"), h("ul", { className: "list foods" }, release.groups.map(g => h("li", {}, h("a", { href: "#/group/" + g.id, className: "btn" }, h("span", { ariaHidden: "true" }, g.picture), t(g.name)))))] : h("ul", { className: "list foods" }, release.foods.map(tile)));
  box.oninput = () => { const q = plain(box.value.trim()), a = release.foods.filter(f => plain(t(f.name)).includes(q)).concat(release.foods.filter(f => !plain(t(f.name)).includes(q) && f.also && plain(t(f.also)).includes(q))); rest.hidden = !!q;
    found.replaceChildren(...(!q ? [] : a.length ? [h("ul", { className: "list foods" }, a.map(tile))] : [p("We don't have this food yet. Try a shorter word.")])); };
  return ["Know your groceries", h("h1", {}, h("label", { htmlFor: "find", className: "title" }, "Which food?")), box, found, rest,
    h("h2", {}, "At home"),
    h("ul", { className: "list" }, h("li", {}, link("#/list", "🛒 My shopping list")), h("li", {}, link("#/kitchen", "🏠 My kitchen")), h("li", {}, link("#/mine", "📒 Prices I've seen"))),
    h("h2", {}, "More help"),
    h("ul", { className: "list" }, h("li", {}, link("#/packs", "⚖️ Compare two packs")), h("li", {}, link("#/help", "🤝 Help improve prices and labels")), h("li", {}, link("#/watch", "👀 What to watch for")), h("li", {}, link("#/season", "🗓️ What is usually cheaper this month?")), h("li", {}, link("#/till", "🧾 The price was wrong at the till"))),
    p("Prices for: ", h("strong", {}, place(region)), ". ", link("#/region", "Change", ""))];
}
function group(id) {
  const g = release.groups?.find(x => x.id === id); if (!g) return home();
  return [t(g.name), h("h1", {}, t(g.name)), h("ul", { className: "list foods" }, release.foods.filter(f => f.group === id).map(tile))];
}
/** Choose which foods the kitchen check asks about. */
function chooseUsual() {
  const k = mine.kitchen(), groups = release.groups?.length ? release.groups : [{ id: undefined, name: { en: "Foods" } }];
  const pickOne = f => { const b = h("button", { type: "button", onclick: async () => {
      const on = b.getAttribute("aria-pressed") !== "true", d = await load(`foods/${f.id}.json`); if (!mine.keep(f.id, { ...kitchenFood(d), skip: !on })) return b.after(failed());
      if (!on) mine.dontWant(f.id); set(on); } }), set = on => { b.setAttribute("aria-pressed", on); b.replaceChildren(h("span", { ariaHidden: "true" }, on ? "✅" : f.picture), t(f.name)); };
    set(!!k[f.id] && !k[f.id].skip); return h("li", {}, b); };
  return ["What do you usually buy?", h("h1", {}, "What do you usually buy?"), p("Tap the foods you buy often. We only ask about these. You can change it any time."),
    groups.map(g => [h("h2", {}, t(g.name)), h("ul", { className: "list foods" }, release.foods.filter(f => f.has_price && f.group === g.id).map(pickOne))]),
    h("p", { className: "stick" }, h("a", { href: "#/check", className: "btn main" }, "Done: check what I have"))];
}
function regions() {
  return ["Where do you shop?", h("h1", {}, "Where do you shop?"), h("ul", { className: "list" }, release.regions.map(r => h("li", {},
    h("button", { type: "button", onclick: () => { region = r.id; mine.setText("region", r.id); location.hash = "#/"; if (!location.hash.slice(2)) show(); } }, r.id === "canada" ? "All of Canada" : t(r.name)))))];
}
function trend(d) {
  const [m, where] = pick(d.movement); if (!m || m.year_change == null) return null;
  const c = m.year_change, a = `The price of ${t(d.name).toLowerCase()} in ${where} is`;
  return Math.abs(c) < .01 ? `${a} about the same as a year ago.` : `${a} ${pct(c)} ${c > 0 ? "higher" : "lower"} than a year ago.`;
}
const notes = d => { const now = new Date().toISOString().slice(0, 10);
  return d.notes.filter(n => n.from <= now && now <= n.until && (!n.regions.length || n.regions.includes(region)))
    .map(n => h("div", { className: "box" }, p(t(n.text)), h("p", { className: "small" }, "Source: ", link(n.source_url, n.source_name, "")))); };

const day = iso => { const [y, m, d] = iso.split("-"); return `${MONTHS[m - 1]} ${+d}, ${y}`; };
/** The person's saved prices for this food, worked out for the usual pack so they can be compared. Newest first. */
const seen = d => d.pack ? mine.all().filter(e => e.food === d.id && e.unit === d.pack.unit).map(e => ({ ...e, same: e.cost / e.amount * d.pack.amount })) : [];
const seenText = e => `${money(e.same)}${e.kind ? ` (${e.kind})` : ""}${e.store ? " at " + e.store : ""}, ${day(e.date)}`;
/** The lowest price of each kind, so a Honeycrisp is compared with a Honeycrisp. Entries without a kind stay together. */
const lows = a => { const m = new Map(); for (const e of a) { const k = plain(e.kind), x = m.get(k); if (!x || e.same < x.same) m.set(k, e); } return [...m.values()]; };
const lowText = (a, start) => { const l = lows(a); return l.length < 2 ? p(h("strong", {}, start + ": "), seenText(l[0]) + ".") : h("div", {}, p(h("strong", {}, start + ", for each kind:")), h("ul", {}, l.slice(0, 5).map(e => h("li", {}, seenText(e))))); };
/** Some foods come in many kinds, and the official average mixes them. */
const kindsNote = d => d.kinds && h("div", {}, p("This average mixes all kinds.", d.kinds.note && " " + t(d.kinds.note)), d.kinds.note && source(d.kinds.source));
const lowest = a => a.reduce((x, y) => y.same < x.same ? y : x);
function seenBox(d) {
  const a = seen(d); if (!a.length) return null;
  return h("div", { className: "box" }, h("h2", {}, "Prices you saved"), p(`For ${t(d.pack.label)}:`), lows(a).length < 2 && h("ul", {}, a.slice(0, 3).map(e => h("li", {}, seenText(e)))),
    a.length > 1 && lowText(a, "Lowest you saved"), link("#/mine", "See all my prices", ""));
}
const failed = () => h("p", { className: "err", role: "status" }, "This phone did not let us save. You may be in a private window.");
const round = (x, to) => Math.round(x / to) * to;
/** Food sold by weight: signs often show the price for 1 lb in big print, and receipts are in kg. So we show both. g is what the price is for. */
const both = (cost, g) => [`${money(cost / g * LB)} for 1 lb`, `${money(cost / g * 1000)} for 1 kg`];
/** An amount in words. Loose food in kg and lb; the rest in packs, or counted (3 avocados). */
function quantity(a, d) {
  if (d.pack.loose) return a < 950 ? `about ${Math.max(50, round(a, 50))} g (${(a / LB).toFixed(1)} lb)` : `about ${(a / 1000).toFixed(1)} kg (${(a / LB).toFixed(1)} lb)`;
  const n = a / d.pack.amount, q = Math.round(n * 2) / 2;
  if (d.pack.one && d.pack.amount === 1) return n < .4 ? `less than half of ${t(d.pack.label)}` : `about ${q || .5} ${t(q > 1 ? d.pack.many : d.pack.one)}`;
  return n < .4 ? `less than half a pack (${t(d.pack.label)})` : `about ${q || .5} ${q > 1 ? "packs of" : "pack of"} ${t(d.pack.label)}`;
}
/** How much to buy to have enough for this many weeks, or null if we don't know how fast it is used. */
const needed = (f, d, size, w) => { if (!f.rate) return null; const a = f.rate * w - K.now(f, mine.today()).total; if (a < size * .05) return "you probably already have enough";
  if (d.pack.loose) return `you need ${quantity(a, d)} more`; const n = Math.ceil(a / size - .05); return `you need ${n} more ${n === 1 ? "pack" : "packs"} of this size`; };
const weeks = w => { const n = Math.round(w); return w < .9 ? "less than a week" : w > 52 ? "more than a year" : `about ${n} ${n === 1 ? "week" : "weeks"}`; };
const stockText = (n, d) => n.packs < .05 ? "You probably have none left." : `You probably still have ${quantity(n.total, d)}${n.weeks ? `, enough for ${weeks(n.weeks)}` : ""}.`;
const BEST = "https://inspection.canada.ca/en/food-labels/labelling/consumers/date-labels-food";
const LASTS = [["A few days", .5], ["1 week", 1], ["2 weeks", 2], ["3 weeks", 3], ["1 month", 4.35], ["2 months", 8.7], ["3 months", 13], ["6 months", 26]];
const lastsSelect = (id, first) => h("select", { id }, h("option", { value: "" }, first), LASTS.map(([l, w]) => h("option", { value: w }, l)));
const kitchenFood = d => mine.kitchen()[d.id] ?? K.empty(t(d.name), d.pack.unit, d.pack.amount);

/** After comparing: remember the price, or buy it (which also updates the kitchen and the list). */
function saveBox(d, cost, size, count) {
  const amount = size * count, store = h("input", { id: "store", autocomplete: "off", maxLength: 40 }), kind = h("input", { id: "kind", autocomplete: "off", maxLength: 40, placeholder: `For example ${d.kinds ? t(d.kinds.example) : "the brand"}` }), box = h("div", {}), done = (...k) => { box.replaceChildren(...k.filter(Boolean)); box.tabIndex = -1; box.focus(); };
  const savePrice = () => mine.add({ food: d.id, name: t(d.name), cost, amount, unit: d.pack.unit, store: store.value.trim(), kind: kind.value.trim() });
  function buying() {
    const f = kitchenFood(d), loose = !!d.pack.loose, lb = Math.abs(size - LB) < 1, how = h("input", { id: "howmany", inputMode: "decimal", value: loose ? "" : String(count) });
    const unit = loose && h("select", { id: "unit" }, [["kg", 1000], ["lb", LB], ["g", 1]].map(([l, v]) => h("option", { value: v, selected: l === (lb ? "lb" : "kg") }, l)));
    const best = h("input", { id: "best", type: "date" }), lasts = f.rate ? null : lastsSelect("lasts", "I don't know"), say = h("div", { role: "status" }), today = mine.today();
    /** What is being bought: the size of one, and how many. Loose food counts as one piece of any weight. */
    const bought = () => { const n = parseFloat(how.value.trim().replace(",", ".")); if (!/^\d*[.,]?\d+$/.test(how.value.trim()) || !(n > 0)) return null;
      return loose ? n * +unit.value < 50000 ? [n * +unit.value, 1] : null : Number.isInteger(n) && n < 100 ? [size, n] : null; };
    const date = () => K.isDate(best.value) ? best.value : null, w = () => lasts?.value ? +lasts.value : null;
    const preview = () => {
      const b = bought(), x = b && K.plan({ ...f, rate: f.rate ?? (w() && b[0] / w()) }, b[0] * b[1], date(), today), out = [];
      if (x) out.push(p(h("strong", {}, `You would have enough for ${weeks(x.weeks)}.`)));
      if (x?.late) out.push(p(`You would probably finish it around ${day(x.done)}. That is after the best before date. You could buy less, or freeze some if it freezes well.`));
      if (date() && date() < today) out.push(p("That date has already passed. Please check it."));
      if (b && b[1] > 1) out.push(p("Do you have room for it at home?")); say.replaceChildren(...(out.length ? [h("div", { className: "box" }, out)] : []));
    };
    for (const e of [how, unit, best, lasts]) if (e) e.oninput = preview;
    const one = needed(f, d, size, 1), two = needed(f, d, size, 2);
    done(h("h2", {}, `Buying ${t(d.name).toLowerCase()}`),
      f.rate && h("div", {}, p(`You usually use ${quantity(f.rate, d)} in a week.`), h("ul", {}, h("li", {}, `For 1 week: ${one}.`), h("li", {}, `For 2 weeks: ${two}.`))),
      h("label", { htmlFor: "howmany" }, loose ? "How much? Look at the scale or the label." : "How many packs?"), how, loose && h("label", { htmlFor: "unit" }, "In:"), unit,
      h("label", { htmlFor: "best" }, "Best before date on the pack (you can skip this)"), best,
      lasts && h("label", { htmlFor: "lasts" }, loose ? "How long will this amount last at your home?" : "How long does one pack last at your home?"), lasts, say,
      p(h("button", { type: "button", className: "main", onclick: () => {
        const b = bought(); if (!b) return say.replaceChildren(h("p", { className: "err" }, loose ? "Please type the weight, for example 1.2." : "Please type how many packs, for example 1."));
        const g = K.buy(kitchenFood(d), { id: mine.newId(), amount: b[0], count: b[1], best: date(), lasts: w() }, today);
        if (!savePrice() || !mine.keep(d.id, g)) return done(failed()); mine.dontWant(d.id);
        done(p(h("strong", {}, "Added to your kitchen.")), p(stockText(K.now(g, today), d)), h("ul", { className: "list" }, h("li", {}, link("#/list", "🛒 Back to my list")), h("li", {}, link("#/kitchen", "🏠 See my kitchen"))));
      } }, "Add to my kitchen"))); preview();
  }
  box.append(h("h2", {}, "What will you do?"), h("label", { htmlFor: "store" }, "Which store? (you can leave this empty)"), store,
    h("label", { htmlFor: "kind" }, "Which kind? (you can leave this empty)"), kind,
    h("p", {}, h("button", { type: "button", className: "main", onclick: buying }, "🛒 I'm buying it")),
    h("p", {}, h("button", { type: "button", onclick: () => savePrice() ? done(h("div", {}, p(h("strong", {}, "Saved on this phone.")), seenBox(d))) : done(failed()) }, "💾 Just save the price")),
    h("p", { className: "small" }, "It stays on this phone. Anyone using this phone can see it."));
  return box;
}
const details = foods => Promise.all(foods.map(f => load(`foods/${f.id}.json`)));
/** One question per screen. Each answer updates the kitchen and the shopping list together. */
async function check(id) {
  const k = mine.kitchen(), foods = release.foods.filter(f => f.has_price && (k[f.id] && !k[f.id].skip || f.id === id)), i = Math.max(0, foods.findIndex(d => d.id === id));
  if (!foods.length) return chooseUsual();
  const [d] = await details([foods[i]]);
  const f = mine.kitchen()[d.id], name = t(d.name), next = foods[i + 1] ? `#/check/${foods[i + 1].id}` : "#/list", go = () => { location.hash = next; };
  const say = (what, wanted) => () => { const ok = mine.keep(d.id, K.answer(kitchenFood(d), what, mine.today(), mine.newId())) && (wanted ? mine.want(name, d.id) : mine.dontWant(d.id)); ok ? go() : $("main").append(failed()); };
  return [`Do you have ${name.toLowerCase()}?`, h("p", { className: "small" }, `${i + 1} of ${foods.length}`), h("h1", {}, h("span", { ariaHidden: "true" }, release.foods.find(x => x.id === d.id).picture + " "), `Do you have ${name.toLowerCase()}?`),
    f?.asOf && p(stockText(K.now(f, mine.today()), d)),
    h("ul", { className: "list" }, h("li", {}, h("button", { type: "button", onclick: say("enough", false) }, "✅ Yes, enough")), h("li", {}, h("button", { type: "button", onclick: say("little", true) }, "🤏 Only a little: put it on my list")),
      h("li", {}, h("button", { type: "button", onclick: say("none", true) }, "❌ No: put it on my list")), h("li", {}, h("button", { type: "button", onclick: go }, "I'm not sure, skip it")),
      h("li", {}, h("button", { type: "button", onclick: () => { mine.dontWant(d.id); mine.keep(d.id, { ...kitchenFood(d), skip: true }) ? go() : $("main").append(failed()); } }, "We don't usually buy this")))];
}
async function shopping() {
  const a = mine.list(), msg = h("p", { role: "status" }), foods = await details(release.foods.filter(f => f.has_price && a.some(e => e.food === f.id))), box = h("textarea", { id: "more", rows: 2 });
  const redo = async text => { await show(); const m = $("main").querySelector("[role=status]"); if (m) m.textContent = text; };
  return ["My shopping list", h("h1", {}, "My shopping list"), h("p", { className: "noprint" }, h("a", { href: "#/check", className: "btn main" }, "👀 Check what I have at home")), msg,
    a.length ? h("ul", { className: "saved" }, a.map(e => { const d = foods.find(x => x.id === e.food);
      return h("li", {}, h("span", {}, h("strong", {}, e.name), d && [h("br"), link(`#/food/${d.id}/compare`, "Check the price", "noprint")]), h("button", { type: "button", className: "noprint", ariaLabel: `Got it: ${e.name}`, onclick: () => {
        if (d) mine.keep(d.id, K.buy(kitchenFood(d), { id: mine.newId(), amount: d.pack.amount, count: 1 }, mine.today())); mine.got(e.id);
        redo(d ? `${e.name}: added ${t(d.pack.label)} to your kitchen.` : `${e.name}: done.`); } }, "✔ Got it")); })) : p("Your list is empty."),
    h("form", { className: "noprint", onsubmit: ev => { ev.preventDefault(); const names = box.value.split(/[\n,;]+/).map(x => x.replace(/^[\s\-*•\[\]✔]+/, "").trim()).filter(Boolean); if (!names.length) return box.focus();
      const ok = names.every(x => { const m = release.foods.find(f => f.has_price && plain(t(f.name)) === plain(x)); return mine.want(m ? t(m.name) : x, m?.id); }); redo(ok ? `Added ${names.length}.` : "This phone did not let us save."); } },
      h("label", { htmlFor: "more" }, "Add something. You can also paste a whole list."), box, p(h("button", { type: "submit" }, "Add"))),
    a.length > 0 && h("p", { className: "noprint" }, h("button", { type: "button", onclick: () => print() }, "🖨️ Print my list"))];
}
async function myKitchen() {
  const today = mine.today(), k = mine.kitchen(), rows = (await details(usual().filter(f => k[f.id].asOf))).map(d => ({ d, f: k[d.id], n: K.now(k[d.id], today) }));
  const act = (d, f) => { mine.keep(d.id, f) ? show() : $("main").append(failed()); };
  const soon = rows.flatMap(({ d, n }) => n.lots.filter(l => l.best && !l.frozen && K.weeksBetween(today, l.best) <= 2).map(l => ({ d, l }))).sort((a, b) => a.l.best.localeCompare(b.l.best));
  return ["My kitchen", h("h1", {}, "My kitchen"), p("These are guesses, from what you bought and how long it lasts you. The kitchen check puts them right."), h("p", {}, h("a", { href: "#/check", className: "btn main" }, "👀 Check what I have at home")),
    soon.length > 0 && h("div", { className: "box" }, h("h2", {}, "Use first"), h("ul", {}, soon.map(({ d, l }) => h("li", {}, `${t(d.name)}: best before ${day(l.best)}${l.best < today ? " (passed)" : ""}`))),
      h("p", { className: "small" }, "A best before date is about freshness, not safety, and only counts for unopened packs. Food that spoils easily should be stored well and eaten quickly: it can make you sick even if it looks fine. ", link(BEST, "Source: Canadian Food Inspection Agency", ""), ".")),
    rows.length ? rows.map(({ d, f, n }) => { const s = lastsSelect(`l-${d.id}`, f.rate ? `${weeks(d.pack.amount / f.rate)} (our guess now)` : "I don't know"); s.onchange = () => s.value && act(d, { ...K.answer(f, "keep", today), rate: d.pack.amount / +s.value });
      return h("section", {}, h("h2", {}, t(d.name)), p(stockText(n, d)),
        n.lots.some(l => l.best || l.frozen) && h("ul", { className: "saved" }, n.lots.filter(l => l.best || l.frozen).map(l => h("li", {}, h("span", {}, l.frozen ? "In the freezer" : `Best before ${day(l.best)}`), !l.frozen && h("button", { type: "button", ariaLabel: `I froze it: ${t(d.name)}, best before ${day(l.best)}`, onclick: () => act(d, K.freeze(f, l.id, today)) }, "❄️ I froze it")))),
        h("label", { htmlFor: s.id }, `How long does ${t(d.pack.label)} last at your home?`), s, f.rate && h("p", { className: "small" }, `That is ${quantity(f.rate, d)} in a week.`),
        h("p", { className: "row" }, n.packs >= .05 && h("button", { type: "button", onclick: () => { mine.want(t(d.name), d.id); act(d, K.answer(f, "none", today, mine.newId())); } }, "All gone: put it on my list"),
          n.packs < .5 && h("button", { type: "button", onclick: () => act(d, K.answer(f, "enough", today, mine.newId())) }, "I still have some"))); }) : p("Nothing here yet. Start with the kitchen check, or press “I'm buying it” after comparing a price."),
    p(link("#/usual", "Choose the foods I usually buy", "")),
    p(link("#/mine", "Save a copy, or delete everything", ""))];
}
async function myPrices() {
  const a = mine.all(), any = a.length > 0 || mine.list().length > 0 || Object.keys(mine.kitchen()).length > 0, body = [], msg = h("p", { role: "status" }), again = () => show();
  for (const id of [...new Set(a.map(e => e.food))]) {
    const known = release.foods.some(f => f.id === id), d = known && await load(`foods/${id}.json`), rows = a.filter(e => e.food === id), usable = d ? seen(d) : [];
    body.push(h("h2", {}, rows[0].name), usable.length > 0 && p(`For ${t(d.pack.label)}:`), usable.length > 1 && lowText(usable, "Lowest"),
      h("ul", { className: "saved" }, rows.map(e => { const u = usable.find(x => x.id === e.id), what = u ? seenText(u) : `${money(e.cost)}${e.store ? " at " + e.store : ""}, ${day(e.date)}`;
        return h("li", {}, h("span", {}, what), h("button", { type: "button", ariaLabel: `Delete ${rows[0].name}, ${what}`, onclick: () => { mine.remove(e.id); again(); } }, "Delete")); })));
  }
  const file = h("input", { type: "file", id: "file", accept: ".json,application/json", onchange: async () => {
    try { const n = mine.load(await file.files[0].text()); await again(); $("main").querySelector("[role=status]").textContent = n ? `Added ${n} saved ${n === 1 ? "thing" : "things"}.` : "Nothing new in that file."; }
    catch { msg.textContent = "That file is not a copy from Grocery Brain."; } } });
  return ["Prices I've seen", h("h1", {}, "Prices I've seen"), msg, a.length ? body : p("Nothing saved yet. Pick a food, compare a price, then press “Save this price”."),
    h("h2", {}, "Keep them safe"), p("Your prices, kitchen and shopping list are only on this phone. They can disappear if the browser is cleared, or after a week or so without visits on some phones. Save a copy if they matter to you."),
    any && p(h("button", { type: "button", onclick: () => { const u = URL.createObjectURL(new Blob([mine.copy()], { type: "application/json" })); h("a", { href: u, download: "my-grocery-brain.json" }).click(); setTimeout(() => URL.revokeObjectURL(u), 1e4); } }, "Save a copy")),
    h("label", { htmlFor: "file" }, "Bring back a saved copy"), file,
    any && p(h("button", { type: "button", onclick: () => { if (confirm("Delete all your prices, your kitchen and your list? This cannot be undone.")) { mine.clear(); again(); } } }, "Delete everything"))];
}

/** The averages of the past 12 months, as a guide: for most foods it is all we have. Not a measure of price change, that is the index. */
function guide(d, x, where) {
  const a = Object.entries(x.past ?? {}).sort(([m], [n]) => n.localeCompare(m)); if (a.length < 6) return null;       // newest first; too few months say little
  const low = a.reduce((b, c) => c[1] < b[1] ? c : b), high = a.reduce((b, c) => c[1] > b[1] ? c : b), at = ([m, v]) => [h("strong", {}, money(v)), ` (${when(m)})`];
  return h("div", { className: "box" }, h("h2", {}, "Average prices, month by month"), p(`For ${t(d.pack.label)} in ${where}, in the 12 months up to ${when(x.month)}:`),
    p("Lowest: ", ...at(low), ". Highest: ", ...at(high), "."), a.length < 12 && p(`We have only ${a.length} of these 12 months.`),
    h("details", {}, h("summary", {}, "See every month"), table(["Month", "Average"], a.map(([m, v]) => [when(m), money(v)]))),
    h("p", { className: "small" }, "Use this as a guide. The products in the average can change from month to month, so a small change may not be a real price change."), source(x.source));
}

function shelfBox(d) {
  const list = d.shelf?.prices; if (!list?.length) return null;
  const row = s => {
    const label = s.size ? `${s.product} (${s.size})` : s.product;
    const cost = [money(s.price), s.regular ? `reg. ${money(s.regular)}` : "", s.deal || ""].filter(Boolean).join(" · ");
    return [day(s.day), s.store, label, cost];
  };
  const top = list.slice(0, 5), rest = list.slice(5);
  return h("div", { className: "box" }, h("h2", {}, "Shelf prices seen in stores"),
    table(["Date", "Store", "Product", "Price"], top.map(row)),
    rest.length > 0 && h("details", {}, h("summary", {}, `See all ${list.length} shelf prices`), table(["Date", "Store", "Product", "Price"], list.map(row))),
    h("p", { className: "small" }, "Dated shelf prices from store photos (date and store chain only). Stores and cities differ, and prices change. Never mixed with the official average."), source(d.shelf.source));
}

/** This week's best flyer prices, and the average for the same amount. Hidden when the week is over: an old promotion misleads. */
async function flyer(d, x, where) {
  const f = release.files["flyers.json"] && await load("flyers.json").catch(() => null), y = f?.foods[d.id]; if (!y || mine.today() > f.until) return null;
  const same = x && d.pack.unit === y.unit && !old(x.month) && x.average / d.pack.amount * y.amount;
  return h("div", { className: "box" }, h("h2", {}, "In flyers this week"), p("Best flyer price in a typical city: about ", h("strong", {}, `${money(y.typical)} for ${t(y.label)}`), "."),
    same && p(`Average price in ${where} for the same amount: ${money(same)}.`),
    p(`Lowest we know of in Canada: ${money(y.best.price)} at ${y.best.store}, for “${y.best.item}”.`),
    h("p", { className: "small" }, `Promotions found in ${y.cities} of ${y.checked} cities, checked on ${day(f.read)}. Your city can be different, and the product can be another kind. Check the flyers near you.`), source(f.source));
}
async function food(d) {
  const [x, where] = pick(d.price), name = t(d.name), stores = !x && d.types && (await productsOf(d)).files, seen = stores && stores.offers.by_weight?.length && stores;     // no official price: show the stores' prices
  return [name, h("h1", {}, name),
    x ? h("p", { className: "big" }, `${money(x.average)} for ${t(d.pack.label)}, on average, in ${where} in ${when(x.month)}.`) : seen ? weights(d, seen) : noData("the average price of this food"),
    x && d.pack.loose && p(`That is the same as ${both(x.average, d.pack.amount)[0]}.`),
    x && old(x.month) && p("This price is old. Prices may have changed."),
    x && kindsNote(d),
    trend(d) ? p(trend(d)) : x && p("We don't know how much this price changed: there is no official index for this food."), notes(d), seenBox(d),
    h("ul", { className: "list" },
      x && h("li", {}, h("a", { href: `#/food/${d.id}/compare`, className: "btn main" }, "🏷️ Compare with the price I see")),
      d.types && !seen && h("li", {}, h("a", { href: `#/food/${d.id}/types`, className: x ? "btn" : "btn main" }, d.product_files.length > 1 ? "🔎 Choose a type or brand" : "🔎 Compare types")),
      d.nutrition && h("li", {}, link(`#/food/${d.id}/inside`, x ? "🥄 What do I get for my money?" : "🥄 What is in it?")),
      Object.keys(d.movement).length > 0 && h("li", {}, link(`#/food/${d.id}/history`, "📈 Did the price go up?")),
      h("li", {}, away(`https://flipp.com/en-ca/search/${encodeURIComponent(t(d.name).replace(/ *\(.*/, "").toLowerCase())}`, "📰 Look for it in this week's flyers"))), await flyer(d, x, where), shelfBox(d), x && guide(d, x, where)];
}
function compare(d) {
  const [x, where] = pick(d.price), name = t(d.name); if (!x) return [name, noData("the average price")];
  if (old(x.month)) return [name, h("h1", {}, name), p(`Our last average price is from ${when(x.month)}. That is too old to compare.`)];
  const u = d.pack.unit, sizes = [[t(d.pack.label), d.pack.amount]];
  if (u === "g") sizes.push(["1 kg", 1000], ["1 lb", LB], ["100 g", 100]); if (u === "ml") sizes.push(["1 litre", 1000], ["2 litres", 2000]); if (u === "each" && d.pack.amount === 12) sizes.push([`18 ${t(d.pack.many)}`, 18], [`30 ${t(d.pack.many)}`, 30]);
  const loose = !!d.pack.loose, uniq = sizes.filter((s, i) => sizes.findIndex(z => z[1] === s[1]) === i && !(loose && (s[1] === LB || s[1] === 1000))), unit = { g: "grams (g)", ml: "millilitres (ml)", each: d.pack.many ? t(d.pack.many) : "" }[u];
  const price = h("input", { id: "price", inputMode: "decimal", autocomplete: "off", placeholder: "For example 5.99" }), count = h("input", { id: "count", inputMode: "numeric", value: "1" });
  const size = h("select", { id: "size" }, uniq.map(([l, a]) => h("option", { value: a }, l)), h("option", { value: "other" }, "Another size"));
  const other = h("input", { id: "other", inputMode: "decimal", autocomplete: "off" }), otherBox = h("div", { hidden: true }, h("label", { htmlFor: "other" }, `How many ${unit} in one pack?`), other);
  size.onchange = () => { otherBox.hidden = size.value !== "other"; };
  // Food sold by weight: the person must say lb or kg. A pound price read as a kg price would look 55% cheaper.
  let per = null; const sizeBox = h("div", { hidden: loose }, h("label", { htmlFor: "size" }, loose ? "Which amount?" : "The price is for:"), size, otherBox);
  const kinds = loose ? [[LB, "1 lb"], [1000, "1 kg"], ["else", "Another amount"]].map(([v, l]) => h("button", { type: "button", ariaPressed: "false", value: String(v), onclick: e => { per = v; clear(); sizeBox.hidden = v !== "else"; for (const b of kinds) b.ariaPressed = String(b === e.currentTarget); } }, l)) : [];
  const out = h("div", { role: "status" }), keep = h("div", {}), clear = () => { out.replaceChildren(); keep.replaceChildren(); }, read = i => { const s = i.value.trim().replace("$", "").replace(",", "."); return /^\d*\.?\d+$|^\d+\.$/.test(s) ? parseFloat(s) : NaN; };
  const form = h("form", { noValidate: true, oninput: clear, onsubmit: e => {
    e.preventDefault(); keep.replaceChildren(); if (loose && !per) return out.replaceChildren(h("p", { className: "err" }, "Please choose 1 lb or 1 kg."));
    const cost = read(price), one = per && per !== "else" ? per : size.value === "other" ? read(other) : +size.value, many = read(count), amount = one * many;
    if (!(cost > 0) || !(amount > 0)) return out.replaceChildren(h("p", { className: "err" }, !(cost > 0) ? "Please type the price, for example 5.99." : "Please type the size and how many, using numbers only."));
    const same = cost / amount * d.pack.amount, diff = same / x.average - 1, before = seen(d);
    if (diff > 4 || diff < -.8) return out.replaceChildren(h("p", { className: "err" }, "That is very far from the usual price. Please check the price and the size."));
    out.replaceChildren(h("div", { className: "box" },
      h("p", { className: "big" }, Math.abs(diff) <= SAME ? `About the same as the average in ${where} in ${when(x.month)}.` : `${pct(diff)} ${diff > 0 ? "higher" : "lower"} than the average in ${where} in ${when(x.month)}.`),
      loose ? [p(`Your price: ${both(cost, amount).join(", which is the same as ")}.`), p(`The average: ${both(x.average, d.pack.amount).join(", or ")}.`), p("Your receipt may show the price for 1 kg."),
        per === 1000 && diff < -.4 && p(h("strong", {}, "Please check the sign: is this price for 1 lb?")), per === LB && diff > .8 && p(d.kinds?.note && "Is it one of the kinds that cost more? If not, ", h("strong", {}, `${d.kinds?.note ? "please" : "Please"} check the sign: is this price for 1 kg?`))].filter(Boolean)
        : p(`Your price works out to ${money(same)} for ${t(d.pack.label)}. The average was ${money(x.average)}.`),
      mine.kitchen()[d.id]?.asOf && p(stockText(K.now(mine.kitchen()[d.id], mine.today()), d)),
      kindsNote(d), before.length > 0 && lowText(before, `Lowest you saved, for ${t(d.pack.label)}`),
      !loose && amount > d.pack.amount * 1.5 && p("Buying more only saves money if you use it all.")));
    keep.replaceChildren(saveBox(d, cost, one, Number.isInteger(many) ? many : 1)); out.scrollIntoView({ block: "nearest" });
  } }, loose && h("div", { role: "group", ariaLabel: "Is the price for 1 lb or for 1 kg?" }, h("p", { className: "ask" }, "Look at the sign. Is the price for 1 lb or for 1 kg?"), h("div", { className: "two" }, kinds.slice(0, 2)), p(kinds[2])), loose && sizeBox,
    h("label", { htmlFor: "price" }, "What price do you see?"), price, !loose && sizeBox,
    !loose && h("label", { htmlFor: "count" }, "How many for that price? (for “2 for $7”, type 2)"), !loose && count, h("p", {}, h("button", { type: "submit", className: "main" }, "Compare")));
  return [`Compare ${name}`, h("h1", {}, `${name}: compare a price`), form, out, keep, h("p", { className: "small" }, "The average mixes brands, stores and sales. Organic or special kinds often cost more."), source(x.source)];
}
function inside(d) {
  const [x, where] = pick(d.price), n = d.nutrition, name = t(d.name), N = [["protein_g", "Protein", "g"], ["fibre_g", "Fibre", "g"], ["energy_kcal", "Calories", ""], ["sugars_g", "Sugar", "g"], ["saturated_fat_g", "Saturated fat", "g"], ["sodium_mg", "Salt (sodium)", "mg"]];
  const rows = (o, keys) => h("table", {}, h("tbody", {}, N.filter(k => keys.includes(k[0])).map(([k, l, s]) => h("tr", {}, h("th", { scope: "row" }, l), h("td", {}, o[k] == null ? "We don't know" : `${o[k] < 10 ? Math.round(o[k] * 10) / 10 : Math.round(o[k])} ${s}`)))));
  return [`Inside ${name}`, h("h1", {}, name),
    x?.per_dollar && [h("h2", {}, "What you get for $1"), rows(x.per_dollar, ["protein_g", "fibre_g", "energy_kcal"]), h("p", { className: "small" }, `Estimate, at the average price in ${where} in ${when(x.month)}. Peels and bones are not taken out.`)],
    h("h2", {}, "What is in 100 grams"), n ? [rows(n.per_100g, N.map(k => k[0])), h("p", { className: "small" }, `For: ${n.described_as.replace(/\.$/, "")}. Brands differ, so check the label.`), source(n.source)] : noData("what is in it")];
}
function history(d) {
  const [m, where] = pick(d.movement), name = t(d.name); if (!m) return [name, noData("how this price changed")];
  const W = 600, H = 260, a = m.index, lo = Math.min(...a, 100) * .95, hi = Math.max(...a) * 1.03, X = i => 10 + i * (W - 20) / (a.length - 1), Y = v => H - 30 - (v - lo) / (hi - lo) * (H - 50);
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg"), add = (tag, at, text) => { const e = document.createElementNS(svg.namespaceURI, tag); for (const k in at) e.setAttribute(k, at[k]); if (text) e.textContent = text; svg.append(e); };
  const total = a.at(-1) / 100 - 1, said = `Since ${when(m.since)}, the price of ${name.toLowerCase()} in ${where} went ${total >= 0 ? "up" : "down"} ${pct(total)}.`;
  for (const [k, v] of Object.entries({ viewBox: `0 0 ${W} ${H}`, class: "chart", role: "img", "aria-label": said })) svg.setAttribute(k, v);
  add("line", { x1: 10, x2: W - 10, y1: Y(100), y2: Y(100), stroke: "#8a8299", "stroke-dasharray": "6 6" });
  add("polyline", { points: a.map((v, i) => `${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join(" "), fill: "none", stroke: "#226b41", "stroke-width": 5, "stroke-linejoin": "round" });
  add("text", { x: 10, y: H - 6, "font-size": 20, fill: "#2b2140" }, m.since.slice(0, 4)); add("text", { x: W - 10, y: H - 6, "font-size": 20, "text-anchor": "end", fill: "#2b2140" }, m.month.slice(0, 4));
  const s = pick(d.season);
  return [`${name}: price history`, h("h1", {}, name), h("p", { className: "big" }, said), trend(d) && p(trend(d)), svg, h("p", { className: "small" }, `The dotted line is the price level in ${when(m.since)}.`),
    s[0] && p(`In ${s[1]}, the price is usually lowest around ${MONTHS[s[0].cheapest_month - 1]} and highest around ${MONTHS[s[0].dearest_month - 1]}.`), source(m.source)];
}
async function season() {
  const month = new Date().getMonth(), get = async id => (await load(`regions/${id}.json`)); let r = await get(region), where = place(region), rows = r.usually_cheaper[month + 1];
  if (!Object.values(r.usually_cheaper).some(a => a.length)) { r = await get("canada"); where = "Canada"; rows = r.usually_cheaper[month + 1]; }
  return [`Usually cheaper in ${MONTHS[month]}`, h("h1", {}, `Usually cheaper in ${MONTHS[month]}`),
    rows.length ? [p(`In ${where}, these foods usually cost less in ${MONTHS[month]} than in the rest of the year.`), h("table", {}, h("tbody", {}, rows.map(x => h("tr", {}, h("th", { scope: "row" }, t(x.name)), h("td", {}, `about ${pct(x.below)} less`)))))] : p("No food has a clear pattern this month."),
    p("This comes from past years. This year can be different, so check the price."), source(r.source)];
}
/** Types and brands of one food. Each source has its own file; a missing one only means we know less. */
const NUTRIENT = { sugars_g: ["Sugar", "g"], sodium_mg: ["Salt (sodium)", "mg"], fibre_g: ["Fibre", "g"], protein_g: ["Protein", "g"], per100: ["Price", ""] };
const OFF = "https://world.openfoodfacts.org", OPEN = "https://prices.openfoodfacts.org", TYPED = { sugars_g: 1, sodium_mg: 40, fibre_g: 1, protein_g: 1 };      // differences too small to matter, for 100 g
const amountOf = (v, key) => v == null ? "We don't know" : key === "per100" ? money(v) : `${v < 10 ? Math.round(v * 10) / 10 : Math.round(v)} ${NUTRIENT[key][1]}`;
const sizeOf = p => p.amount ? p.amount >= 1000 ? `${Math.round(p.amount / 10) / 100}\u00a0kg` : `${Math.round(p.amount)}\u00a0g` : "";
const away = (href, text, cls) => h("a", { href, className: `${cls ?? "btn"} item`, target: "_blank", rel: "noopener" }, text, " ", h("span", { className: "small" }, "Opens another website"));
const table = (head, rows, cls = "") => h("table", { className: cls }, head && h("thead", {}, h("tr", {}, head.map(x => h("th", { scope: "col" }, x)))), h("tbody", {}, rows.map(([a, ...b]) => h("tr", {}, h("th", { scope: "row" }, a), b.map(x => h("td", {}, x))))));
async function productsOf(d) {
  const parts = await Promise.all(d.product_files.map(async k => [k, await load(`${k}/${d.id}.json`).catch(e => { if (k === "offers") throw e; })]));
  const files = Object.fromEntries(parts); return { files, all: P2.merge(files) };
}
const typeName = (d, id) => { const x = d.types.find(x => x.id === id); return x ? t(x.name) : "All types"; };
const online = f => `Usual online prices from ${day(f.offers.from)} to ${day(f.offers.until)}, mostly around Toronto. Your store can be different.`;
/** Why these numbers need people, and where to add them. */
const helpBox = p => h("div", { className: "box" }, h("h2", {}, "🤝 Help keep this right"),
  (p.leftOut || p.unsure || !p.label) && h("p", {}, h("strong", {}, p.leftOut ? "One number on this label looked wrong, so we left it out. Can you check it?" : p.unsure ? "They have this product, but its label numbers are missing or look wrong. Can you check them?" : "We found no label for this product. You could be the first to add it.")),
  h("p", {}, "We depend on Open Food Facts. It is free, and made by people like you. What you add there helps everyone, and comes back here when we update."),
  h("ul", { className: "list" }, h("li", {}, away(`${OPEN}/prices/add/single?code=${P2.barcode(p.code)}`, "💲 Add the price you saw")),
    h("li", {}, p.label || p.unsure ? away(`${OFF}/product/${P2.barcode(p.code)}`, "🏷️ See or fix the label") : away(`${OFF}/cgi/product.pl`, "🏷️ Add the missing label"))),
  !p.label && !p.unsure && h("p", {}, "They will ask for the barcode: ", h("strong", {}, P2.barcode(p.code)), "."), h("p", { className: "small" }, link("#/help", "What to know before you add something", "")));
/** The official average, in the same unit as the prices beside it. On every type, brand and product page of a food; "price" is this product's, for the same amount. */
function average(d, { all = [], price, grams = 100 } = {}) {
  const [x, where] = pick(d.price), unit = grams === 1000 ? "1 kg" : `${grams} g`;
  if (!x) { const m = P2.middleOnline(all); return h("div", { className: "box" }, p("Statistics Canada has no average price for this food", Object.keys(d.price).length > 0 && ` in ${place(region)}`, "."), m && p(`The middle online price of the ${m.count} products we have is ${money(m.price)} for 100 g.`)); }
  const same = x.average / d.pack.amount * grams, is = !old(x.month) && P2.lower(price, same);
  return h("div", { className: "box" }, p(`Average in ${where}: `, h("strong", {}, `${money(same)} for ${unit}`), d.pack.amount !== grams && `, worked out from ${money(x.average)} for ${t(d.pack.label)}`, "."),
    is && p(is === "same" ? "This product costs about the same as this average." : `This product costs ${is === "a" ? "less" : "more"} than this average.`),
    old(x.month) && p("This average is old. Prices may have changed."),
    h("p", { className: "small" }, `${when(x.month)}. Pack size, brand and type can change the price.`), source(x.source));
}
/** Usual price for 1 kg of each type, for food without barcodes. Packs only: one column. */
function weights(d, files) {
  const w = files.offers.by_weight, get = (id, how) => { const x = w.find(x => x.type === id && x.how === how); return x ? money(x.per_kg) : "We don't know"; }, best = id => Math.min(...w.filter(x => x.type === id).map(x => x.per_kg));
  const packs = w.every(x => x.how === "pack"), hows = packs ? ["pack"] : ["loose", "bag"];
  return [average(d, { grams: 1000 }), p("Price for 1 kg, lowest first."), table(["Type", ...(packs ? ["For 1 kg"] : ["Loose", "In a bag"])], [...d.types].sort((a, b) => best(a.id) - best(b.id)).map(x => [t(x.name), ...hows.map(how => get(x.id, how))]), packs ? "" : "three"),
    h("p", { className: "small" }, online(files), " Middle price of at least 3 stores."), d.types.length > 1 && p("We don't know how the nutrition differs between types."), source(files.offers.source)];
}
function types(d) {
  const name = t(d.name); return productsOf(d).then(({ files, all }) => {
    if (files.offers.by_weight) return [`Types of ${name.toLowerCase()}`, h("h1", {}, `Types of ${name.toLowerCase()}`), weights(d, files)];
    return [`Types of ${name.toLowerCase()}`, h("h1", {}, `${name}: which type?`), average(d, { all }), h("ul", { className: "list" }, d.types.map(x => [x, all.filter(p => p.type === x.id).length]).sort(([a, n], [b, m]) => (a.id === "other") - (b.id === "other") || m - n).map(([x, n]) => h("li", {}, link(`#/food/${d.id}/type/${x.id}`, `${t(x.name)} (${n})`))), h("li", {}, link(`#/food/${d.id}/type/all`, `All types (${all.length})`))),
      h("p", { className: "small" }, "We sort products by the words in their name. The ingredients on the pack tell you more."), missing(d)]; });
}
const missing = d => h("p", {}, "Your product is not here? ", link("#/packs", "Type its label yourself", ""), ", or ", link("#/help", "help add it", ""), ".");
/** The list of products, to open one or to choose the second one to compare. */
function browse(d, all, start, go) {
  const ORDERS = [["per100", 0, "Lowest price for 100 g"], ["sugars_g", 0, "Least sugar"], ["sodium_mg", 0, "Least salt (sodium)"], ["fibre_g", 1, "Most fibre"], ["protein_g", 1, "Most protein"]]; let shown = 10;
  const type = h("select", { id: "type" }, h("option", { value: "all" }, "All types"), d.types.map(x => h("option", { value: x.id }, t(x.name)))), sort = h("select", { id: "sort" }, ORDERS.map(([, , l], i) => h("option", { value: i }, l))), find = h("input", { id: "brand", type: "search", autocomplete: "off", placeholder: "For example a brand" });
  const out = h("ul", { className: "list" }), said = h("p", { role: "status" }), more = h("button", { type: "button", onclick: () => { const at = shown; shown += 20; draw(); out.children[at]?.querySelector("a").focus(); } }, "Show more"); type.value = start;
  const draw = () => {
    const [key, most] = ORDERS[sort.value], words = plain(find.value).split(/\s+/).filter(Boolean), a = P2.order(all.filter(p => (type.value === "all" || p.type === type.value) && words.every(w => plain(p.title).includes(w))), key, most);
    said.textContent = a.length ? `${a.length} ${a.length === 1 ? "product" : "products"}.` : "We don't have this one."; more.hidden = a.length <= shown;
    out.replaceChildren(...a.slice(0, shown).map(p => h("li", {}, h("a", { href: go(p), className: "btn item" }, h("span", {}, p.title, sizeOf(p) && `, ${sizeOf(p)}`), h("span", { className: "small" }, p.per100 ? `${money(p.per100)} for 100 g` : "Price: we don't know", key !== "per100" && `. ${NUTRIENT[key][0]}: ${amountOf(P2.value(p, key), key).replace("We", "we")}`)))));
  };
  type.onchange = sort.onchange = find.oninput = () => { shown = 10; draw(); }; draw();
  return [h("label", { htmlFor: "brand" }, "Find a product"), find, h("label", { htmlFor: "type" }, "Type"), type, h("label", { htmlFor: "sort" }, "Show first"), sort, said, out, p(more), missing(d)];
}
async function type(d, id) {
  const { files, all } = await productsOf(d), of = all.filter(p => id === "all" || p.type === id), name = `${t(d.name)}: ${typeName(d, id).toLowerCase()}`;
  const rows = ["per100", ...P2.NUTRIENTS].map(k => [k, P2.spread(of, k)]).filter(([, s]) => s).map(([k, s]) => [NUTRIENT[k][0], `${amountOf(s.low, k)} to ${amountOf(s.high, k)}`]);
  return [name, h("h1", {}, name), average(d, { all }), rows.length > 0 && [h("h2", {}, "What most of them have in 100 g"), table(null, rows), h("p", { className: "small" }, "The lowest and highest 1 in 10 are left out.")],
    h("h2", {}, "Choose a product"), browse(d, all, id, p => `#/food/${d.id}/product/${p.code}`), h("p", { className: "small" }, online(files)), files.offers && source(files.offers.source), files.labels && source(files.labels.source)];
}
async function product(d, code) {
  const { files, all } = await productsOf(d), x = all.find(p => p.code === code); if (!x) return gone(d);
  const cost = x.stores.map(s => s.price), lo = Math.min(...cost), hi = Math.max(...cost), size = sizeOf(x);
  return [x.title, h("h1", {}, x.title), p(`${t(d.name)}, ${typeName(d, x.type).toLowerCase()}${size && `. Size: ${size}`}.`),
    h("ul", { className: "list" }, h("li", {}, link(`#/food/${d.id}/pick/${code}`, "⚖️ Compare with another product", "btn main")), h("li", {}, link(`#/packs/${d.id}/${code}`, "✍️ Compare with a pack I have here"))),
    h("h2", {}, "Price"), x.online ? [h("p", { className: "big" }, lo === hi ? money(lo) : `${money(lo)} to ${money(hi)}`, size && ` for ${size}`), x.per100 && p(`About ${money(x.per100)} for 100 g.`), x.stores.length > 1 && table(null, x.stores.map(s => [s.name, money(s.price)])), h("p", { className: "small" }, x.stores.length === 1 && `Seen at ${x.stores[0].name}. `, online(files)), source(files.offers.source)] : p("We don't have an online price for this product."), average(d, { all, price: x.per100 }),
    h("h2", {}, "Prices people saw on the shelf"), x.seen.length ? [h("ul", {}, x.seen.map(s => h("li", {}, h("strong", {}, money(s.price)), `${s.sale ? " on sale" : ""}${s.store ? ` at ${s.store}` : ""}${s.city ? `, ${s.city}` : ""}, ${day(s.day)}`))), source(files.seen.source)] : p("Nobody has added one in Canada yet."),
    h("h2", {}, "On the label, in 100 g"), x.label ? [table(null, [...P2.NUTRIENTS, "saturated_fat_g", "energy_kcal"].map(k => k === "saturated_fat_g" ? ["Saturated fat", x.label[k] == null ? "We don't know" : `${x.label[k]} g`] : k === "energy_kcal" ? ["Calories", x.label[k] ?? "We don't know"] : [NUTRIENT[k][0], amountOf(x.label[k], k)])),
      p(h("strong", {}, "Check the label."), ` People typed these numbers in${x.changed ? `, last changed ${day(x.changed)}` : ""}. The product may have changed.`), source(files.labels.source)] : p("We don't have numbers we can trust from this label yet."),
    helpBox(x), h("p", { className: "small" }, `Barcode: ${P2.barcode(code)}. Check that it is the same as on your pack.`)];
}
const gone = d => ["Not found", h("h1", {}, "We don't have this product any more"), link(`#/food/${d.id}/types`, "Choose another one")];
async function pickSecond(d, code) {
  const { files, all } = await productsOf(d), x = all.find(p => p.code === code); if (!x) return gone(d);
  return ["Choose the second product", h("h1", {}, "Choose the second product"), p("You are comparing it with: ", h("strong", {}, x.title), "."), average(d, { all }), browse(d, all.filter(p => p !== x), x.type, y => `#/food/${d.id}/two/${code}/${y.code}`), h("p", { className: "small" }, online(files))];
}
/** Two sets of numbers for 100 g, side by side, then the same in words. Never says which is better. */
function sideBySide(a, b, keys = ["per100", ...P2.NUTRIENTS]) {
  const words = { per100: "costs less", sugars_g: "has less sugar", sodium_mg: "has less salt", fibre_g: "has less fibre", protein_g: "has less protein" }, says = { a: [], b: [], same: [] };
  for (const k of keys) { const w = P2.lower(P2.value(a, k), P2.value(b, k), TYPED[k]); if (!w) continue; if (w === "same") says.same.push(NUTRIENT[k][0].toLowerCase()); else if (k === "fibre_g" || k === "protein_g") says[w === "a" ? "b" : "a"].push(words[k].replace("less", "more")); else says[w].push(words[k]); }
  return [table(["In 100 g", a.title, b.title], keys.map(k => [NUTRIENT[k][0], amountOf(P2.value(a, k), k), amountOf(P2.value(b, k), k)]), "three"),
    h("div", { className: "box" }, p("For the same 100 g:"), [["a", a], ["b", b]].map(([k, x]) => says[k].length > 0 && p(h("strong", {}, x.title), ` ${list(says[k])}.`)), says.same.length > 0 && p(`About the same: ${list(says.same)}.`), !says.a.length && !says.b.length && !says.same.length && p("We don't know enough to compare these two."))];
}
async function two(d, first, second) {
  const { files, all } = await productsOf(d), [a, b] = [first, second].map(c => all.find(p => p.code === c)); if (!a || !b) return gone(d);
  const need = [a, b].filter(x => !x.label);
  return ["Two products side by side", h("h1", {}, "Side by side"), sideBySide(a, b), average(d, { all }),
    h("p", {}, "Sizes: ", h("strong", {}, a.title), ` ${sizeOf(a) || "not known"}, `, h("strong", {}, b.title), ` ${sizeOf(b) || "not known"}.`), p(h("strong", {}, "Check the label."), " People typed these numbers in, and products change."),
    need.length > 0 && p(`We don't have the label of ${list(need.map(x => x.title))}. `, link("#/help", "You can help add it", ""), "."),
    h("ul", { className: "list" }, [a, b].map(x => h("li", {}, link(`#/food/${d.id}/product/${x.code}`, `See ${x.title}`))), h("li", {}, link(`#/food/${d.id}/pick/${first}`, "Change the second product"))),
    h("p", { className: "small" }, online(files), [a, b].some(x => !x.online && x.price) && " When there is no online price, we use the newest price a person saw on a shelf."), source(files.offers.source), files.labels && source(files.labels.source)];
}
function help() {
  return ["Help improve prices and labels", h("h1", {}, "Help improve prices and labels"),
    h("p", { className: "big" }, "We depend on Open Food Facts."), p("It is a free, not-for-profit project. People all over the world type in what labels say, and the prices they see. Every label shown here comes from them."),
    p("In Canada, very few people add prices so far. A few photos from you make a real difference, for everyone who shops where you shop."),
    h("h2", {}, "Add a price"), h("ol", {}, h("li", {}, "Take a photo of the price tag in the store, or of your receipt."), h("li", {}, "Open their price page and sign in. The account is free."), h("li", {}, "Add the photo, the store and the price.")), p(away(`${OPEN}/prices/add`, "💲 Add a price", "btn main")),
    h("h2", {}, "Add or fix a label"), p("Take photos of the front, the nutrition table and the ingredients. Their free phone app can also scan the barcode."), p(away(`${OFF}/open-food-facts-mobile-app`, "📱 Get their phone app")),
    h("h2", {}, "Before you add something"), h("ul", {}, h("li", {}, "What you add there is public: the photo, the store, the date and the username you choose."), h("li", {}, "Hide your name, card and loyalty numbers on receipts."), h("li", {}, "This happens on their website, not here. We never see your account.")),
    h("h2", {}, "When will I see it here?"), p("The next time we update our data. It is not instant."), source("seen")];
}
/** Two packs of any product, from what the person types. Nothing is saved, and no data of ours is needed. */
const NET = "https://inspection.canada.ca/en/food-labels/labelling/industry/net-quantity";
async function packs(food, code) {
  const d = release.foods.some(f => f.id === food) && code ? await load(`foods/${food}.json`) : null, all = d?.types ? (await productsOf(d)).all : [], from = all.find(p => p.code === code);
  const side = (n, name) => {
    const id = x => x + n, num = (x, eg) => h("input", { id: id(x), inputMode: "decimal", autocomplete: "off", placeholder: `For example ${eg}` });
    const price = num("price", "9.99"), count = h("input", { id: id("count"), inputMode: "numeric", autocomplete: "off", value: "1" }), amount = num("amount", "750"), more = num("more", "100");
    const unit = h("select", { id: id("unit") }, [["g", "grams (g)"], ["kg", "kilograms (kg)"], ["lb", "pounds (lb)"], ["ml", "millilitres (ml)"], ["L", "litres (L)"]].map(([v, l]) => h("option", { value: v }, l)));
    const extra = h("select", { id: id("extra") }, [["no", "No, only the food"], ["known", "Yes, I see how much"], ["unknown", "Yes, but not how much"]].map(([v, l]) => h("option", { value: v }, l)));
    const small = () => P.UNITS[unit.value][0], moreLabel = h("label", { htmlFor: id("more") }), moreBox = h("div", { hidden: true }, moreLabel, more);
    const sync = () => { moreBox.hidden = extra.value !== "known"; moreLabel.textContent = `How much is the sauce or other extra, in ${small() === "g" ? "grams (g)" : "millilitres (ml)"}?`; }; unit.onchange = extra.onchange = sync; sync();
    const facts = [["serving", "Serving size, in grams (g) or millilitres (ml)", "71"], ["sugars_g", "Sugars, in grams (g)", "3"], ["sodium_mg", "Sodium (salt), in milligrams (mg)", "290"], ["fibre_g", "Fibre, in grams (g)", "2"], ["protein_g", "Protein, in grams (g)", "7"]].map(([k, l, eg]) => { const i = num(k, eg); return { k, i, view: [h("label", { htmlFor: id(k) }, l), i] }; });
    const factsBox = h("details", {}, h("summary", {}, "Add sugar, salt, fibre and protein"), p("Copy them from the nutrition table. Leave empty what you don't see."), facts.flatMap(f => f.view));
    const fill = (i, v) => { if (v != null) i.value = String(Math.round(v * 100) / 100); };
    if (n === "A" && from) { fill(price, from.price); fill(amount, from.amount); if (from.label) { fill(facts[0].i, 100); facts.slice(1).forEach(f => fill(f.i, from.label[f.k])); } } if (from) factsBox.open = true;
    const errors = { serving: "please type the serving size, so we can compare the same amount.", fact: "please use numbers only for sugar, salt, fibre and protein.", "too much": "the numbers from the label are more than the serving. Please check.", price: "please type the price, for example 9.99.", count: "please type how many packs you get for that price, for example 1.", amount: "please type the amount on the label, using numbers only.", extra: "please type how much is sauce or other extra, using numbers only.", "too much extra": "the sauce or other extra can't be as much as the whole pack. Please check." };
    return { name, view: h("fieldset", {}, h("legend", {}, name), h("label", { htmlFor: id("price") }, "What price do you see?"), price, h("label", { htmlFor: id("count") }, "How many packs for that price? (for “3 for $5”, type 3)"), count, h("label", { htmlFor: id("amount") }, "Amount on the label of one pack"), amount,
        h("label", { htmlFor: id("unit") }, "The amount is in:"), unit, h("label", { htmlFor: id("extra") }, "Does that amount include something else, like sauce?"), extra, moreBox, factsBox),
      get() { const r = P.pack({ cost: P.number(price.value), count: P.number(count.value), amount: P.number(amount.value, unit.value), unit: unit.value, extra: extra.value, extraAmount: P.number(more.value, small()) }); const l = P.label(Object.fromEntries(facts.map(f => [f.k, f.i.value.trim() ? P.number(f.i.value) : null]))); if (!r.error && l?.error) r.error = l.error; return { ...r, label: l, title: name, extra: extra.value, name, error: r.error && `${name}: ${errors[r.error]}` }; } };
  };
  const sides = [side("A", from ? from.title : "Pack A"), side("B", from ? "My pack" : "Pack B")], out = h("div", { role: "status" });
  const form = h("form", { noValidate: true, oninput: () => out.replaceChildren(), onsubmit: e => {
    e.preventDefault(); const [a, b] = sides.map(s => s.get()), v = !a.error && !b.error && P.versus(a, b), wrong = a.error ?? b.error ?? (v.kinds && "One pack is in grams and the other in millilitres, so we can't compare them.");
    if (wrong) return out.replaceChildren(h("p", { className: "err" }, wrong));
    const per = "100\u00a0" + a.kind, high = v.less === "a" ? b : a, low = v.less === "a" ? a : b, far = Math.max(a.per100, b.per100) / Math.min(a.per100, b.per100) > 5;
    out.replaceChildren(h("div", { className: "box" },
      h("p", { className: "big" }, v.unknown ? "We can't tell which one costs less for the food you want." : v.same ? `Both cost about the same for ${per} of the food.` : `${low.name} costs less for ${per} of the food.`),
      h("div", { className: "two" }, [a, b].map(x => h("div", {}, h("h2", {}, x.name), h("p", { className: "big" }, x.per100 < .01 ? "less than $0.01" : money(x.per100)), p(x.atLeast ? `for ${per} of everything in the pack` : `for ${per} of the food`),
        x.atLeast && p(h("strong", {}, "We don't know how much is sauce or other extra."), " So the food alone costs more than this.")))),
      v.less && !far && p(`${high.name} costs ${v.atLeast ? "at least " : ""}${pct(v.by)} more for ${per} of the food.`),
      (a.extra === "known" || b.extra === "known") && !a.atLeast && !b.atLeast && p("We count only the food, not the sauce or other extra."),
      p("Price is not everything. Check the ingredients too."),
      far && h("p", { className: "err" }, "These two are very far apart. Please check the prices and amounts.")), ...(a.label || b.label ? sideBySide(a, b, P2.NUTRIENTS) : [])); out.scrollIntoView({ block: "nearest" });
  } }, sides.map(s => s.view), h("p", {}, h("button", { type: "submit", className: "main" }, "Compare")));
  return ["Compare two packs", h("h1", {}, "Compare two packs"), from ? p("We filled in the first pack. Type what you see on yours. If the price is different in your store, change it.") : p("Works for any product. Look at the price and the amount on each pack."), p("If a label gives two amounts, such as food and sauce, type only the amount of the food you want."), from && average(d, { all }), form, out,
    h("p", { className: "small" }, "The rules let some labels give one amount for food and sauce together. Source: ", link(NET, "Canadian Food Inspection Agency", ""), ". Checked December 2026."),
    h("p", { className: "small" }, "What you type here is not saved.")];
}
/** Short tips. Each says what to do and has a source we read: docs/WATCH_OUT.md. No brands, and no guesses about why. */
function watch() {
  const CFIA = "https://inspection.canada.ca/en/food-labels/labelling/industry/", tip = (title, action, why, url, name) => h("section", {}, h("h3", {}, title), p(h("strong", {}, action)), p(why), h("p", { className: "small" }, "Source: ", link(url, name, ""), "."));
  return ["What to watch for", h("h1", {}, "What to watch for"),
    h("h2", {}, "Size and price"), h("div", { className: "box" }, h("p", { className: "big" }, "Don't trust the size of the box."), p("A big box can hold less than you think. Compare the price for 100 g."), p(link("#/packs", "⚖️ Compare two packs"))),
    tip("Pounds or kilograms?", "The big number may be the price for 1 lb. Look for the small “kg” price too.", "Fruit, vegetables and meat are often sold by weight. A kilogram is about 2.2 pounds, so the kg price is always a bigger number. It is the same price. Receipts are often in kg.", "https://ised-isde.canada.ca/site/measurement-canada/en/buying-and-selling-measured-goods/units-measurement-used-display-price-food-sold-bulk", "Measurement Canada"),
    h("h2", {}, "What is inside"), p("The price can't show you these. Read the label."),
    tip("The recipe can change", "Read the ingredients again, even on food you know.", "The ingredients list starts with what there is most of. When a recipe changes, the list must change too, but the company does not have to tell you in any other way.", "https://www.cbc.ca/lite/story/1.7021544", "CBC News"),
    tip("“Made with real fruit”", "Look for the fruit in the ingredients list.", "These words mean there is some real fruit. They do not say how much. It can also be a powder or a concentrate.", CFIA + "composition-and-quality", "Canadian Food Inspection Agency"),
    tip("“Multigrain” and “whole wheat”", "If you want whole grain, look for the words “whole grain”.", "Multigrain only means more than one grain. Whole wheat flour in Canada may have some of the grain removed. It is still a nutritious choice, with more fibre than white bread.", "https://www.canada.ca/en/health-canada/services/canada-food-guide/resources/healthy-eating-recommendations/eat-a-variety/whole-grain/get-facts.html", "Health Canada"),
    tip("Meat with added water", "Look for words like “water added” or “meat protein” near the name.", "Some meat has water added. You pay for that water too, so a low price per kg may not be as low as it looks.", CFIA + "meat-and-poultry-products", "Canadian Food Inspection Agency"),
    h("p", { className: "small" }, "Checked December 2026.")];
}
function till() {
  const qc = region === "quebec", max = qc ? "$15" : "$10";
  return ["Wrong price at the till", h("h1", {}, "The price was wrong at the till"),
    h("p", { className: "noprint" }, h("strong", {}, "Is it food sold by weight? Check first: "), "the sign may show the price for 1 lb, and the receipt the price for 1 kg. $4.54 for 1 lb and $10 for 1 kg are the same price."), p(`For ${qc ? "Quebec" : "stores outside Quebec that joined the Scanner Price Accuracy Code"}.`),
    h("div", { className: "box" }, h("p", { className: "big" }, "Show this to the cashier:"), p("“This item scanned higher than the price on the shelf."),
      p(qc ? "Please use the Price Accuracy Policy." : "Does this store follow the Scanner Price Accuracy Code? If so, please use it."),
      p(`If the right price is ${max} or less, the item is free. If it is more, I pay the right price minus ${max}.”`)),
    h("h2", {}, "Good to know"),
    p(qc ? "This is a rule in Quebec for stores that scan prices. If you buy several of the same item, only one is free or discounted. Some things are not covered, such as clothes and items without a barcode." : "The Code is voluntary, so not every store follows it. Some items are not covered, such as items with their own price sticker."),
    p("If the cashier says no, ask politely for the manager. Keep your receipt."),
    h("p", { className: "small" }, "Source: ", qc ? link("https://www.opc.gouv.qc.ca/en/consumer/topic/price-discount/store/higher-price/price-accuracy-policy", "Office de la protection du consommateur", "") : link("https://competition-bureau.canada.ca/en/node/131", "Competition Bureau Canada", ""), ". Checked December 2026. This is not legal advice."),
    h("p", { className: "noprint" }, h("button", { type: "button", onclick: () => print() }, "🖨️ Print this card"))];
}
function about() {
  return ["Where the numbers come from", h("h1", {}, "Where the numbers come from"), p(`This data was put together on ${release.release}.`),
    Object.values(release.sources).map(s => [h("h2", {}, s.name), p(s.data_until && `Goes up to ${when(s.data_until)}. `, link(s.url, "See the source", ""), `. ${s.licence}. ${s.credit}`)]),
    h("h2", {}, "Your privacy"), p("What you type is never sent to us. Your province, and the prices, kitchen and list you choose to save, are kept only on your phone. ", link("#/mine", "See or delete them", ""), ".")];
}

let turn = 0;
async function show() {
  const mine = ++turn, [page, id, sub, x, y] = location.hash.replace(/^#\//, "").split("/"); let view;
  speechSynthesis?.cancel();
  try {
    if (!release) { const r = await load("release.json"); if (r.contract !== CONTRACT) throw new Error("contract"); release ??= r; }
    if (!release.regions.some(r => r.id === region)) region = null;
    if (!region || page === "region") view = regions();
    else if (page === "food" && release.foods.some(f => f.id === id)) { const d = await load(`foods/${id}.json`); view = await ({ compare, inside, history, ...(d.types && { types, type, product, pick: pickSecond, two }) }[sub] ?? food)(d, x, y); }
    else view = await ({ group, usual: chooseUsual, packs, watch, season, till, about, check, mine: myPrices, kitchen: myKitchen, list: shopping, help }[page] ?? home)(id, sub);
  } catch (e) {
    console.error(e); view = ["Something went wrong", h("h1", {}, "We can't show this right now"), p("Check your signal, then try again."), h("button", { type: "button", className: "main", onclick: show }, "Try again")];
  }
  if (mine !== turn) return;                              // the person already moved on
  const [title, ...body] = view, flat = body.flat(3).filter(Boolean);
  document.title = title + " | Grocery Brain"; $("main").replaceChildren(...flat); $("back").hidden = !page; scrollTo(0, 0); if (page) $("main").focus({ preventScroll: true });
}
$("back").onclick = () => { const a = location.hash.split("/"); if ((a[1] === "check" && a[2]) || a[1] === "help" || (a[1] === "packs" && a[3]) || ["type", "product", "pick", "two"].includes(a[3])) return window.history.back(); location.hash = a.length > 3 ? a.slice(0, 3).join("/") : "#/"; };
if ("speechSynthesis" in window) { $("read").hidden = false; $("read").onclick = () => {
  if (speechSynthesis.speaking) return speechSynthesis.cancel();
  const s = new SpeechSynthesisUtterance($("main").innerText.replace(/\p{Extended_Pictographic}\uFE0F?/gu, "")); s.lang = "en-CA"; s.rate = .9; speechSynthesis.speak(s); }; }
addEventListener("hashchange", show); show();
if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js");
