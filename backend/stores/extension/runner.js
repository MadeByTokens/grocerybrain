// Runs inside a real extension tab (never killed by MV3 service-worker idle timeouts).
const PAUSE_AFTER_LOAD_MS = 5500;
const PAUSE_BETWEEN_TABS_MS = 1800;
const LOAD_TIMEOUT_MS = 22000;
const AUTO_SKIP_STORES = new Set(); // Runs all stores in watchlist.csv; pauses immediately on any block/CAPTCHA.

const $ = (id) => document.getElementById(id);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

let jobs = [];
let captured = {};
let running = false;
let stopRequested = false;
let nextIndex = 0;
let editingIdx = -1;
let selected = new Set(); // indices of rows checked to collect

async function saveWatchlist() {
  await chrome.storage.local.set({ watchlist: jobs });
}

function csvEscape(v) {
  const s = String(v ?? "");
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

async function exportWatchlistCsv() {
  const cols = ["store", "place", "food", "product", "amount", "unit", "size_words", "url"];
  const lines = [cols.join(","), ...jobs.map((j) => cols.map((c) => csvEscape(j[c])).join(","))];
  const dataUrl = "data:text/csv;charset=utf-8," + encodeURIComponent(lines.join("\n") + "\n");
  await chrome.downloads.download({ url: dataUrl, filename: "watchlist.csv", saveAs: false });
  $("status").textContent = `Exported watchlist.csv (${jobs.length} items) to Downloads.`;
}

function openEditor(idx = -1) {
  editingIdx = idx;
  const item = idx >= 0 ? jobs[idx] : { store: "walmart", place: "", food: "", product: "", amount: "", unit: "g", size_words: "", url: "" };
  $("editTitle").textContent = idx >= 0 ? `Edit item #${idx + 1}` : "Add product to watchlist";
  $("fStore").value = item.store || "walmart";
  const defaultPlace = jobs.find((j) => j.store === $("fStore").value && j.place)?.place || "";
  $("fPlace").value = item.place || defaultPlace;
  $("fFood").value = item.food || "";
  $("fProduct").value = item.product || "";
  $("fAmount").value = item.amount || "";
  $("fUnit").value = item.unit || "g";
  $("fSize").value = item.size_words || "";
  $("fUrl").value = item.url || "";
  $("editBox").style.display = "block";
}

function upsertRecord(store, record) {
  if (!store) return;
  const list = captured[store] ? [...captured[store]] : [];
  const idx = list.findIndex((x) => x.url === record.url);
  if (idx >= 0) list[idx] = record;
  else list.push(record);
  captured = { ...captured, [store]: list };
}

function findCaptured(store, url) {
  return (captured[store] || []).find((x) => x.url === url);
}

const STORE_LOCATORS = {
  freshco: "https://www.freshco.com/store-locator",
  sobeys: "https://www.sobeys.com/store-locator",
  loblaws: "https://www.loblaws.ca/en/store-locator",
  nofrills: "https://www.nofrills.ca/en/store-locator",
  metro: "https://www.metro.ca/en/find-a-grocery",
  walmart: "https://www.walmart.ca/en/stores-near-me",
  farmboy: "https://www.farmboy.ca/stores/",
};

function isGood(rec, job) {
  if (!rec || rec.wall || rec.error || !rec.price) return false;
  if (job?.place && rec.place !== job.place) return false;
  return true;
}

async function openStoreLocator(store, targetPlace) {
  const url = STORE_LOCATORS[(store || "").toLowerCase()];
  if (!url) return;
  const tab = await chrome.tabs.create({ url, active: true });
  await waitForTabComplete(tab.id);
  await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    args: [store, targetPlace],
    func: (st, place) => {
      if (document.getElementById("gb-store-helper")) return;
      const bar = document.createElement("div");
      bar.id = "gb-store-helper";
      bar.style.cssText = "position:fixed;top:0;left:0;right:0;z-index:2147483647;background:#fef3c7;color:#111;border-bottom:2px solid #d97706;padding:10px 14px;font:14px/1.4 system-ui,sans-serif;display:flex;align-items:center;justify-content:space-between;gap:12px;box-shadow:0 2px 8px rgba(0,0,0,.15);";
      bar.innerHTML = `<div><strong>Grocery Brain:</strong> Select <strong>${place}</strong> (${st}), confirm the store change, then return to the Runner tab and click <strong>Resume</strong> or <strong>Redo</strong>.</div>` +
        `<button style="padding:5px 10px;border:1px solid #b45309;border-radius:4px;background:#fff;cursor:pointer;font-weight:600">Dismiss</button>`;
      bar.querySelector("button").onclick = () => bar.remove();
      document.body.prepend(bar);
    },
  }).catch(() => {});
}

const WALMART_SEARCHES = [
  ["butter", "salted butter 454g"],
  ["eggs", "large white eggs 12"],
  ["milk", "2% milk 4l"],
  ["bananas", "bananas"],
  ["apples", "gala apples 3 lb"],
  ["potatoes", "russet potatoes 10 lb"],
  ["bread", "white bread 675g"],
  ["spinach", "baby spinach"],
  ["peanut-butter", "kraft smooth peanut butter 1kg"],
  ["pasta", "spaghetti pasta 900g"],
  ["cheese", "medium cheddar 400g"],
];

function renderStoreButtons() {
  const box = $("storeBtns");
  box.innerHTML = "";
  const seen = new Map();
  jobs.forEach((j) => {
    if (j.store && j.place && !seen.has(j.store)) seen.set(j.store, j.place);
  });
  if (!seen.has("walmart")) seen.set("walmart", "your Ottawa Walmart");
  for (const [store, place] of seen.entries()) {
    const btn = document.createElement("button");
    btn.textContent = `Set ${store}: ${place}`;
    btn.onclick = () => openStoreLocator(store, place);
    box.appendChild(btn);
  }
}

function askWalmartChoice(food, query, items) {
  return new Promise((resolve) => {
    const dlg = $("wmDialog");
    $("wmPrompt").textContent = `Walmart "${food}" (searched: ${query}) — pick the item to capture:`;
    const list = $("wmChoices");
    list.innerHTML = "";
    items.forEach((it, idx) => {
      const lbl = document.createElement("label");
      lbl.innerHTML = `<input type="radio" name="wmPick" value="${idx}" ${idx === 0 ? "checked" : ""}> ` +
        `<strong>${it.price || "no price"}</strong> — ${it.title.slice(0, 95)}`;
      list.appendChild(lbl);
    });
    dlg.style.display = "block";
    const done = (val) => {
      dlg.style.display = "none";
      $("wmConfirm").onclick = null;
      $("wmSkip").onclick = null;
      $("wmStop").onclick = null;
      resolve(val);
    };
    $("wmConfirm").onclick = () => {
      const sel = list.querySelector('input[name="wmPick"]:checked');
      done(sel ? { action: "pick", item: items[Number(sel.value)] } : { action: "skip" });
    };
    $("wmSkip").onclick = () => done({ action: "skip" });
    $("wmStop").onclick = () => done({ action: "stop" });
  });
}

async function runWalmartAutoFind() {
  if (running) return;
  running = true;
  $("wmAutoBtn").disabled = true;
  render("Starting Walmart auto-find (11 items)...");

  for (let i = 0; i < WALMART_SEARCHES.length; i++) {
    const [food, query] = WALMART_SEARCHES[i];
    render(`[Walmart ${i + 1}/${WALMART_SEARCHES.length}] Searching "${query}"...`);
    let tab = null;
    let blocked = false;
    try {
      tab = await chrome.tabs.create({ url: `https://www.walmart.ca/en/search?q=${encodeURIComponent(query)}`, active: false });
      await waitForTabComplete(tab.id);
      await sleep(PAUSE_AFTER_LOAD_MS);

      const [{ result }] = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: () => {
          const text = (document.body?.innerText || "").replace(/\s+/g, " ");
          const wall = /captcha|verify you are|are you a (?:human|robot)|robot or human|access denied|press & hold/i.test(text.slice(0, 3000));
          const seen = new Set();
          const items = [];
          for (const a of document.querySelectorAll('a[href*="/ip/"]')) {
            const url = a.href.split("?")[0].split("#")[0];
            if (seen.has(url)) continue;
            const card = a.closest('[data-item-id], [role="group"], section, article, div') || a.parentElement;
            const cardText = (card?.innerText || a.innerText || "").replace(/\s+/g, " ").trim();
            const title = (a.innerText || cardText).replace(/\s+/g, " ").trim();
            if (!title || title.length < 4) continue;
            const pm = cardText.match(/\$\s?\d{1,4}\.\d\d/) || cardText.match(/\$\s?\d{1,4}\s+\d\d/);
            seen.add(url);
            items.push({ url, title, price: pm ? pm[0].replace(/\s+/g, "") : "" });
            if (items.length >= 4) break;
          }
          return { wall, items };
        },
      });

      if (result?.wall) {
        blocked = true;
        await chrome.tabs.update(tab.id, { active: true });
        render(`Paused on Walmart search "${food}": block or CAPTCHA detected. Handle it in the open tab, then click Auto-find again.`);
        break;
      }

      await chrome.tabs.remove(tab.id).catch(() => {});
      tab = null;

      if (!result?.items?.length) {
        render(`[Walmart ${i + 1}/${WALMART_SEARCHES.length}] No results for "${food}", skipping.`);
        continue;
      }

      // Focus the runner tab so the user sees the confirmation dialog immediately
      const selfTab = await chrome.tabs.getCurrent();
      if (selfTab?.id) await chrome.tabs.update(selfTab.id, { active: true });

      const choice = await askWalmartChoice(food, query, result.items);
      if (choice.action === "stop") {
        render("Stopped Walmart auto-find.");
        break;
      }
      if (choice.action === "skip") continue;

      // Capture the confirmed product page
      render(`[Walmart ${i + 1}/${WALMART_SEARCHES.length}] Capturing ${choice.item.title.slice(0, 60)}...`);
      let ptab = await chrome.tabs.create({ url: choice.item.url, active: false });
      await waitForTabComplete(ptab.id);
      await sleep(PAUSE_AFTER_LOAD_MS);
      const [{ result: ext }] = await chrome.scripting.executeScript({ target: { tabId: ptab.id }, files: ["extractor.js"] });
      const rec = ext?.record || { url: choice.item.url, status: 0, error: "empty result", wall: false };
      rec.url = choice.item.url;
      rec.food = food;
      upsertRecord("walmart", rec);
      await chrome.storage.local.set({ captured });
      if (!jobs.some((j) => j.url === rec.url)) {
        jobs.push({
          store: "walmart",
          place: rec.place || "",
          food,
          product: (rec.name || choice.item.title || "").toLowerCase(),
          amount: "",
          unit: "g",
          size_words: "",
          url: rec.url,
        });
        await saveWatchlist();
      }

      if (rec.wall) {
        await chrome.tabs.update(ptab.id, { active: true });
        render(`Paused on Walmart product "${food}": block or CAPTCHA detected. Tab left open for you.`);
        break;
      }
      await chrome.tabs.remove(ptab.id).catch(() => {});
      render(`[Walmart ${i + 1}/${WALMART_SEARCHES.length}] Captured ${food}: ${rec.price ? "$" + rec.price : "no price"} (${rec.place || "no store"})`);
    } catch (e) {
      render(`Walmart "${food}" error: ${e.message || e}`);
    } finally {
      if (tab?.id && !blocked) await chrome.tabs.remove(tab.id).catch(() => {});
    }
    await sleep(PAUSE_BETWEEN_TABS_MS);
  }

  running = false;
  $("wmAutoBtn").disabled = false;
  const wmCount = (captured.walmart || []).length;
  render(`Walmart auto-find finished (${wmCount} Walmart items captured). Click Download JSON to save.`);
}

function renderSelectBar() {
  const bar = $("selectBar");
  bar.innerHTML = "<strong>Select:</strong>";
  const add = (label, fn) => {
    const b = document.createElement("button");
    b.textContent = label;
    b.style.cssText = "padding:4px 8px;font-size:12px;";
    b.disabled = running;
    b.onclick = () => { fn(); render(); };
    bar.appendChild(b);
  };
  add("All", () => { selected = new Set(jobs.map((_, i) => i)); });
  add("None", () => { selected = new Set(); });
  add("Needs check", () => { selected = new Set(jobs.map((_, i) => i).filter((i) => !isGood(findCaptured(jobs[i].store, jobs[i].url), jobs[i]))); });
  for (const st of [...new Set(jobs.map((j) => j.store).filter(Boolean))]) {
    add(st, () => { selected = new Set(jobs.map((_, i) => i).filter((i) => jobs[i].store === st)); });
  }
}

function render(msg) {
  if (msg) $("status").textContent = msg;
  // Prune any out-of-range selected indices
  selected = new Set([...selected].filter((i) => i >= 0 && i < jobs.length));
  renderStoreButtons();
  renderSelectBar();
  const tbody = $("rows");
  tbody.innerHTML = "";
  jobs.forEach((job, idx) => {
    const rec = findCaptured(job.store, job.url);
    let cell = '<span style="color:#777">Waiting</span>';
    let wrongStore = false;
    if (rec) {
      const d = rec.diag || {};
      const http = rec.httpStatus ? `HTTP ${rec.httpStatus}` : (rec.status ? `HTTP ${rec.status}` : "");
      const why = [
        http,
        d.timedOut ? "load timed out" : "",
        d.wallMatch ? `matched "${d.wallMatch}"` : "",
        d.title ? `title="${d.title.slice(0, 45)}"` : "",
        d.hasLd === false ? "no JSON-LD" : "",
        d.hasH1 === false ? "no h1" : "",
      ].filter(Boolean).join(" · ");
      if (rec.wall) cell = `<span class="err">Blocked / CAPTCHA</span><div style="font-size:11px;color:#555">${why}</div>`;
      else if (rec.error) cell = `<span class="err">Error: ${rec.error.slice(0, 60)}</span><div style="font-size:11px;color:#555">${why}</div>`;
      else if (rec.price && job.place && rec.place !== job.place) {
        wrongStore = true;
        cell = `<span class="warn">$${rec.price} — Wrong store</span><div style="font-size:11px;color:#555">Got ${rec.place ? `"${rec.place}"` : "no store"}, need "${job.place}"</div>`;
      } else if (rec.price) cell = `<span class="ok">$${rec.price}</span> (${rec.place || "no store"})`;
      else cell = `<span class="warn">No price found</span><div style="font-size:11px;color:#555">${why}</div>`;
    } else if (running && idx === nextIndex) {
      cell = "<strong>Checking now...</strong>";
    }
    const tr = document.createElement("tr");
    tr.innerHTML = `<td><input type="checkbox" class="rowchk" data-idx="${idx}" ${selected.has(idx) ? "checked" : ""} ${running ? "disabled" : ""}></td>` +
      `<td>${idx + 1}</td><td>${job.store}</td><td>${job.food}</td><td>${cell}</td>` +
      `<td style="white-space:nowrap">` +
      (wrongStore ? `<button class="fixstore" data-idx="${idx}" style="padding:3px 8px;font-size:12px;background:#fef3c7;border-color:#d97706">Fix store</button> ` : "") +
      `<button class="redo" data-idx="${idx}" style="padding:3px 7px;font-size:12px" ${running ? "disabled" : ""}>Redo</button> ` +
      `<button class="edit" data-idx="${idx}" style="padding:3px 7px;font-size:12px" ${running ? "disabled" : ""}>Edit</button> ` +
      `<button class="open" data-idx="${idx}" style="padding:3px 7px;font-size:12px">Open</button> ` +
      `<button class="del" data-idx="${idx}" style="padding:3px 7px;font-size:12px;color:#900" ${running ? "disabled" : ""}>×</button>` +
      `</td>`;
    tbody.appendChild(tr);
  });

  $("chkAll").checked = jobs.length > 0 && selected.size === jobs.length;
  $("chkAll").disabled = running || !jobs.length;
  $("startBtn").disabled = running || selected.size === 0;
  $("pauseBtn").disabled = !running;
  $("startBtn").textContent = `Run Selected (${selected.size})`;
}

function waitForTabComplete(tabId) {
  return new Promise((resolve) => {
    let settled = false;
    const finish = (timedOut) => {
      if (settled) return;
      settled = true;
      chrome.tabs.onUpdated.removeListener(onUpd);
      clearTimeout(timer);
      resolve(timedOut);
    };
    const onUpd = (id, info) => {
      if (id === tabId && info.status === "complete") finish(false);
    };
    chrome.tabs.onUpdated.addListener(onUpd);
    const timer = setTimeout(() => finish(true), LOAD_TIMEOUT_MS);
  });
}

async function checkOne(i) {
  const job = jobs[i];
  nextIndex = i;
  render(`[${i + 1}/${jobs.length}] Opening ${job.store}: ${job.food}...`);
  let tab = null;
  let blocked = false;
  let httpStatus = 0;
  let finalUrl = "";

  const onCompleted = (details) => {
    if (tab && details.tabId === tab.id && details.type === "main_frame") {
      httpStatus = details.statusCode || 0;
      finalUrl = details.url || "";
    }
  };
  chrome.webRequest?.onCompleted.addListener(onCompleted, { urls: ["<all_urls>"], types: ["main_frame"] });

  try {
    tab = await chrome.tabs.create({ url: job.url, active: false });
    const timedOut = await waitForTabComplete(tab.id);
    await sleep(PAUSE_AFTER_LOAD_MS);

    const [{ result }] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      files: ["extractor.js"],
    });

    const rec = result?.record || { url: job.url, status: httpStatus || 0, error: "empty extractor result", wall: false, diag: {} };
    rec.url = job.url;
    rec.httpStatus = httpStatus;
    if (httpStatus) rec.status = httpStatus;
    rec.diag = { ...(rec.diag || {}), timedOut, finalUrl: finalUrl || rec.diag?.finalUrl || "" };
    if ([401, 403, 429, 503].includes(httpStatus)) rec.wall = true;
    upsertRecord(job.store, rec);
    await chrome.storage.local.set({ captured });

    if (rec.wall) {
      blocked = true;
      await chrome.tabs.update(tab.id, { active: true });
      render(`Paused on #${i + 1} ${job.store} (${job.food}): HTTP ${httpStatus || "?"} ${rec.diag.wallMatch || rec.diag.title || "blocked"}. Handle it in the open tab, then click Redo or Resume.`);
    }
  } catch (e) {
    upsertRecord(job.store, { url: job.url, status: httpStatus || 0, httpStatus, error: e.message || String(e), wall: false, diag: { finalUrl } });
    await chrome.storage.local.set({ captured });
  } finally {
    chrome.webRequest?.onCompleted.removeListener(onCompleted);
    if (tab?.id && !blocked) {
      await chrome.tabs.remove(tab.id).catch(() => {});
    }
  }
  return !blocked;
}

async function runSingle(i) {
  if (running) return;
  running = true;
  const ok = await checkOne(i);
  running = false;
  if (ok) render(`Redid #${i + 1} (${jobs[i].store}: ${jobs[i].food}).`);
  else render();
}

async function runLoop() {
  if (running) return;
  const indices = [...selected].filter((i) => i >= 0 && i < jobs.length).sort((a, b) => a - b);
  if (!indices.length) {
    render("Select at least one row to collect.");
    return;
  }
  running = true;
  stopRequested = false;

  for (let k = 0; k < indices.length; k++) {
    const i = indices[k];
    if (stopRequested) {
      running = false;
      render(`Paused before #${i + 1}. Click Run Selected when ready.`);
      return;
    }
    const ok = await checkOne(i);
    if (!ok) {
      running = false;
      render();
      return;
    }
    render(`[${k + 1}/${indices.length}] Done ${jobs[i].store}: ${jobs[i].food}`);
    if (k + 1 < indices.length) await sleep(PAUSE_BETWEEN_TABS_MS);
  }

  running = false;
  await chrome.storage.local.set({
    runner: { running: false, pausedAt: 0, done: indices.length, total: jobs.length, status: `Done: ${indices.length} selected items checked.` },
  });
  render(`Done! Checked ${indices.length} selected item(s). Click Download JSON.`);
}

async function init() {
  const state = await chrome.runtime.sendMessage({ type: "getState" });
  captured = state.captured || {};
  jobs = (state.watchlist || []).filter((j) => j.url && !AUTO_SKIP_STORES.has((j.store || "").toLowerCase()));
  // Default selection: items that still need checking (or all if all are already ok)
  const needs = jobs.map((_, i) => i).filter((i) => !isGood(findCaptured(jobs[i].store, jobs[i].url), jobs[i]));
  selected = new Set(needs.length ? needs : jobs.map((_, i) => i));
  await chrome.storage.local.set({ runner: { running: false, pausedAt: 0, done: 0, total: jobs.length, status: "Ready in runner tab." } });
  const goodCount = jobs.length - needs.length;
  render(goodCount ? `Loaded ${jobs.length} items (${goodCount} already ok). Pick rows and click Run Selected.` : `Loaded ${jobs.length} items. Pick rows and click Run Selected.`);
}

$("wmAutoBtn").addEventListener("click", () => runWalmartAutoFind());
$("startBtn").addEventListener("click", () => runLoop());
$("pauseBtn").addEventListener("click", () => {
  stopRequested = true;
  $("status").textContent = "Pausing after current tab...";
});
$("downloadBtn").addEventListener("click", async () => {
  const r = await chrome.runtime.sendMessage({ type: "download" });
  $("status").textContent = r.message;
});
$("clearBtn").addEventListener("click", async () => {
  if (running) return;
  await chrome.runtime.sendMessage({ type: "clear" });
  captured = {};
  render("Cleared captured items.");
});

$("addBtn").addEventListener("click", () => openEditor(-1));
$("exportCsvBtn").addEventListener("click", () => exportWatchlistCsv());
$("cancelEditBtn").addEventListener("click", () => { $("editBox").style.display = "none"; });
$("fStore").addEventListener("change", () => {
  if (!$("fPlace").value.trim()) {
    const match = jobs.find((j) => j.store === $("fStore").value && j.place);
    if (match) $("fPlace").value = match.place;
  }
});
$("saveItemBtn").addEventListener("click", async () => {
  const row = {
    store: $("fStore").value.trim(),
    place: $("fPlace").value.trim(),
    food: $("fFood").value.trim(),
    product: $("fProduct").value.trim(),
    amount: $("fAmount").value.trim(),
    unit: $("fUnit").value.trim(),
    size_words: $("fSize").value.trim(),
    url: $("fUrl").value.trim(),
  };
  if (!row.store || !row.food || !row.url) {
    $("status").textContent = "Please fill at least Store, Food ID, and Product URL.";
    return;
  }
  if (editingIdx >= 0) jobs[editingIdx] = row;
  else jobs.push(row);
  await saveWatchlist();
  $("editBox").style.display = "none";
  render(editingIdx >= 0 ? `Updated #${editingIdx + 1} (${row.store}: ${row.food}).` : `Added ${row.store}: ${row.food}.`);
});

$("chkAll").addEventListener("change", (e) => {
  selected = e.target.checked ? new Set(jobs.map((_, i) => i)) : new Set();
  render();
});

$("rows").addEventListener("change", (e) => {
  const cb = e.target.closest(".rowchk");
  if (!cb) return;
  const idx = Number(cb.dataset.idx);
  if (cb.checked) selected.add(idx);
  else selected.delete(idx);
  render();
});

$("rows").addEventListener("click", async (e) => {
  const btn = e.target.closest("button");
  if (!btn) return;
  const idx = Number(btn.dataset.idx);
  if (btn.classList.contains("redo")) runSingle(idx);
  else if (btn.classList.contains("edit")) openEditor(idx);
  else if (btn.classList.contains("del") && jobs[idx]) {
    const [removed] = jobs.splice(idx, 1);
    await saveWatchlist();
    render(`Removed ${removed.store}: ${removed.food}.`);
  } else if (btn.classList.contains("fixstore") && jobs[idx]) openStoreLocator(jobs[idx].store, jobs[idx].place);
  else if (btn.classList.contains("open") && jobs[idx]) chrome.tabs.create({ url: jobs[idx].url, active: true });
});

init();
