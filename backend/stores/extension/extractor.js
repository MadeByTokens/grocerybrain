// Injected into a single product tab to read only visible price, store location, stock text, and product title.
// Never copies photos, descriptions, or reviews. Never bypasses blocks or CAPTCHAs.
(() => {
  const host = location.hostname.toLowerCase();
  const store =
    host.includes("freshco.") ? "freshco" :
    host.includes("sobeys.") ? "sobeys" :
    host.includes("loblaws.") ? "loblaws" :
    host.includes("nofrills.") ? "nofrills" :
    host.includes("metro.") ? "metro" :
    host.includes("walmart.") ? "walmart" :
    host.includes("farmboy.") ? "farmboy" : "";

  const text = (document.body?.innerText || "").replace(/\s+/g, " ");
  const h1 = document.querySelector("h1")?.innerText.trim() || "";
  const title = document.title || "";
  const wallMatch =
    text.slice(0, 3000).match(/captcha|verify you are|are you a (?:human|robot)|access denied|unusual traffic|robot or human/i) ||
    title.match(/access denied|403 forbidden|service unavailable|just a moment/i);
  const wall = Boolean(wallMatch);

  const allLd = [...document.querySelectorAll('script[type="application/ld+json"]')].flatMap((s) => {
    try {
      const j = JSON.parse(s.textContent);
      return Array.isArray(j) ? j : (j && Array.isArray(j["@graph"]) ? j["@graph"] : [j]);
    } catch {
      return [];
    }
  });
  const prod = allLd.find((j) => j && j["@type"] === "Product");
  const offer = prod ? [prod.offers].flat().find(Boolean) : null;

  const anchor = text.search(/Product Description|Change Store|Currently in stock at/i);
  const at = h1 ? text.lastIndexOf(h1, anchor >= 0 ? anchor : text.length) : -1;
  let shown = at >= 0
    ? text.slice(at + h1.length, at + h1.length + 360).trim()
    : text.slice(0, 360).trim();

  // Store location patterns across supported Canadian grocery sites
  const placeMatch =
    text.match(/(?:In-stock at|Available at|at) ([^$]{3,70}?) Change Store/) ||
    text.match(/Currently in stock at ([^$]{3,70}?)(?:\s+PRODUCT|\s+Add|\s+Check|\s+Change|$)/i) ||
    text.match(/Pickup at ([^$]{3,60}?)(?:\s+Pickup|\s+Delivery)/i) ||
    text.match(/(Metro [A-Za-z0-9 '&.-]{2,45}?)\s+Change store/i) ||
    text.match(/(?:Pickup at|at|Store)\s+(Ottawa[^|,\n$]{2,50}|Walmart[^|,\n$]{2,50})/i);

  // Price extraction: JSON-LD -> itemprop/data-testid price element -> visible text (including split $6 97)
  let price = offer?.price ?? offer?.lowPrice ?? offer?.priceSpecification?.price ?? null;
  const priceEl = document.querySelector('[itemprop="price"], [data-testid="price-wrap"], [data-automation="buybox-price"]');
  const priceElText = priceEl ? (priceEl.getAttribute("content") || priceEl.innerText || "").replace(/\s+/g, "") : "";
  if (price === null || price === "") {
    const pm =
      priceElText.match(/\$?(\d{1,4}\.\d\d)/) ||
      shown.match(/\$\s?(\d{1,4}\.\d\d)/) ||
      shown.match(/\$\s?(\d{1,4})\s+(\d\d)\b/) ||
      text.slice(0, 2500).match(/\$\s?(\d{1,4}\.\d\d)/);
    if (pm) price = pm[2] ? `${pm[1]}.${pm[2]}` : pm[1];
  }
  if (priceElText && !shown.includes("$")) shown = `${priceElText} ${shown}`.slice(0, 360);

  return {
    store,
    record: {
      url: location.href.split("?")[0].split("#")[0],
      status: wall ? 403 : 200,
      name: prod?.name ?? h1,
      price,
      sku: prod?.sku ?? "",
      currency: offer?.priceCurrency ?? "CAD",
      place: placeMatch ? placeMatch[1].trim() : "",
      shown,
      wall,
      diag: {
        finalUrl: location.href,
        title,
        wallMatch: wallMatch ? wallMatch[0] : "",
        hasLd: Boolean(prod),
        hasH1: Boolean(h1),
        head: text.slice(0, 160),
      },
    },
  };
})();
