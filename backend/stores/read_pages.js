// Playwright helper: opens saved product pages one at a time, slowly, and saves one short record per page into FILE (never the whole page). The agent gets a summary only.
// Works for sites that publish the price as schema.org data. Use: python3 backend/scripts/save_prices.py --plan STORE writes a ready copy. See backend/skills/collect-store-prices/SKILL.md
// JOBS: {store: [url, ...]}. Different stores may run side by side; inside a store, always one page at a time.
async (page) => {
  const JOBS = __JOBS__, FILE = __FILE__, PAUSE = 5000, context = page.context();
  const one = async ([store, urls]) => {
    const tab = await context.newPage(), out = [];
    for (const url of urls) {
      const r = await tab.goto(url, { timeout: 40000, waitUntil: "domcontentloaded" }).catch(e => null), status = r ? r.status() : 0;
      await tab.waitForSelector("h1", { timeout: 8000 }).catch(() => {});
      await tab.waitForTimeout(PAUSE);
      const x = await tab.evaluate(() => {
        const text = document.body.innerText.replace(/\s+/g, " "), h1 = document.querySelector("h1")?.innerText.trim() ?? "";
        const all = [...document.querySelectorAll('script[type="application/ld+json"]')].flatMap(s => { try { return [JSON.parse(s.textContent)].flat(); } catch { return []; } });
        const p = all.find(j => j["@type"] === "Product"), o = [p?.offers].flat()[0], at = text.lastIndexOf(h1, text.search(/Product Description|Change Store|Currently in stock at/i) >>> 0);
        const placeMatch = text.match(/(?:In-stock at|Available at|at) ([^$]{3,70}?) Change Store/) || text.match(/Currently in stock at ([^$]{3,70}?)(?:\s+PRODUCT|\s+Add|\s+Check|\s+Change|$)/i);
        return { name: p?.name ?? h1, price: o?.price ?? null, sku: p?.sku ?? "", currency: o?.priceCurrency ?? "", place: (placeMatch ?? [])[1]?.trim() ?? "", shown: h1 ? text.slice(at + h1.length, at + h1.length + 300).trim() : text.slice(0, 300),
          wall: /captcha|verify you are|are you a (human|robot)|access denied|unusual traffic/i.test(text.slice(0, 3000)) };
      }).catch(e => ({ error: String(e).slice(0, 100) }));
      out.push({ url, status, ...x });
      if (x.wall || [401, 403, 429].includes(status)) { out.push({ stopped: "the store does not want this visit: stop, and tell the owner" }); break; }
    }
    await tab.close(); return [store, out];
  };
  const all = Object.fromEntries(await Promise.all(Object.entries(JOBS).map(one)));
  const [file] = await Promise.all([page.waitForEvent("download"), page.evaluate(s => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([s])); a.download = "read.json"; document.body.append(a); a.click(); a.remove(); }, JSON.stringify(all, null, 1))]);
  await file.saveAs(FILE);
  return { saved: FILE, stores: Object.fromEntries(Object.entries(all).map(([s, l]) => [s, { read: l.filter(x => x.price).length, places: [...new Set(l.map(x => x.place).filter(Boolean))], trouble: l.filter(x => !x.price).map(x => x.stopped ?? `${x.url}: ${x.status}`) }])) };
}
