// Local Manifest V3 service worker for Grocery Brain Price Capture.
// Supports (1) 1-click capture of open tabs and (2) slow 1-tab-at-a-time watchlist runner (no AI).
const PAUSE_AFTER_LOAD_MS = 6000;
const PAUSE_BETWEEN_TABS_MS = 2000;
const AUTO_SKIP_STORES = new Set(); // Runs all stores in watchlist.csv; pauses immediately on any block/CAPTCHA.

let stopRequested = false;

async function loadBundledWatchlist() {
  try {
    const res = await fetch(chrome.runtime.getURL("watchlist.csv"));
    const text = await res.text();
    const lines = text.trim().split(/\r?\n/).filter(Boolean);
    if (lines.length < 2) return [];
    const headers = lines[0].split(",").map((s) => s.trim());
    return lines.slice(1).map((line) => {
      const cols = [];
      let cur = "", inQ = false;
      for (let i = 0; i < line.length; i++) {
        const c = line[i];
        if (c === '"') inQ = !inQ;
        else if (c === "," && !inQ) { cols.push(cur); cur = ""; }
        else cur += c;
      }
      cols.push(cur);
      const obj = {};
      headers.forEach((h, i) => { obj[h] = (cols[i] || "").trim(); });
      return obj;
    });
  } catch {
    return [];
  }
}

async function getState() {
  const s = await chrome.storage.local.get(["captured", "watchlist", "runner"]);
  let watchlist = s.watchlist || [];
  if (!watchlist.length) {
    watchlist = await loadBundledWatchlist();
    if (watchlist.length) await chrome.storage.local.set({ watchlist });
  }
  return {
    captured: s.captured || {},
    watchlist,
    runner: s.runner || { running: false, pausedAt: 0, done: 0, total: 0, status: "Ready — click Run Ottawa Watchlist." },
  };
}

async function setState(patch) {
  await chrome.storage.local.set(patch);
}

function upsertRecord(captured, store, record) {
  if (!store) return captured;
  const list = captured[store] ? [...captured[store]] : [];
  const idx = list.findIndex((x) => x.url === record.url);
  if (idx >= 0) list[idx] = record;
  else list.push(record);
  return { ...captured, [store]: list };
}

async function extractFromTab(tabId, expectedUrl) {
  const [{ result }] = await chrome.scripting.executeScript({
    target: { tabId },
    files: ["extractor.js"],
  });
  if (!result || !result.store) return null;
  if (expectedUrl) result.record.url = expectedUrl;
  return result;
}

async function captureActiveTab() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab?.id) return { ok: false, message: "No active tab." };
  try {
    const res = await extractFromTab(tab.id);
    if (!res) return { ok: false, message: "Not a supported store page." };
    const { captured } = await getState();
    const next = upsertRecord(captured, res.store, res.record);
    await setState({ captured: next });
    const p = res.record.price ? `$${res.record.price}` : "no price";
    const warn = res.record.wall ? " (BLOCKED/WALL)" : "";
    return { ok: true, message: `Captured ${res.store}: ${p} — ${res.record.name || res.record.url}${warn}` };
  } catch (e) {
    return { ok: false, message: `Could not read this tab: ${e.message}` };
  }
}

async function captureAllStoreTabs() {
  const tabs = await chrome.tabs.query({ currentWindow: true });
  let { captured } = await getState();
  let count = 0;
  for (const tab of tabs) {
    if (!tab.id || !tab.url || !tab.url.startsWith("https://")) continue;
    try {
      const res = await extractFromTab(tab.id);
      if (res) {
        captured = upsertRecord(captured, res.store, res.record);
        count++;
      }
    } catch {
      // Skip tabs outside host_permissions
    }
  }
  await setState({ captured });
  return { ok: true, message: count ? `Captured ${count} open store tab(s).` : "No supported store tabs found." };
}

function waitForTabComplete(tabId, timeoutMs = 35000) {
  return new Promise((resolve) => {
    let done = false;
    const finish = () => {
      if (done) return;
      done = true;
      chrome.tabs.onUpdated.removeListener(onUpd);
      clearTimeout(timer);
      resolve();
    };
    const onUpd = (id, info) => {
      if (id === tabId && info.status === "complete") finish();
    };
    chrome.tabs.onUpdated.addListener(onUpd);
    const timer = setTimeout(finish, timeoutMs);
  });
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function runWatchlist(startIndex = 0) {
  const state = await getState();
  if (state.runner.running) return { ok: false, message: "Already running." };
  const jobs = state.watchlist.filter((j) => j.url && !AUTO_SKIP_STORES.has((j.store || "").toLowerCase()));
  const skipped = state.watchlist.length - jobs.length;
  if (!jobs.length) {
    return { ok: false, message: "No runnable items in watchlist." };
  }

  stopRequested = false;
  let captured = state.captured;
  const from = Math.max(0, Math.min(startIndex, jobs.length - 1));
  await setState({
    runner: {
      running: true,
      pausedAt: from,
      done: from,
      total: jobs.length,
      status: skipped ? `Running ${jobs.length} items (skipped ${skipped} capture-only)...` : `Running ${jobs.length} items...`,
    },
  });

  for (let i = from; i < jobs.length; i++) {
    if (stopRequested) {
      await setState({ runner: { running: false, pausedAt: i, done: i, total: jobs.length, status: `Paused at ${i}/${jobs.length}. Click Resume to continue.` } });
      return { ok: true, message: "Paused." };
    }
    const job = jobs[i];
    await setState({
      runner: { running: true, pausedAt: i, done: i, total: jobs.length, status: `[${i + 1}/${jobs.length}] ${job.store}: ${job.food || job.url}` },
    });

    const tab = await chrome.tabs.create({ url: job.url, active: false });
    await waitForTabComplete(tab.id);
    await sleep(PAUSE_AFTER_LOAD_MS);

    let res = null;
    try {
      res = await extractFromTab(tab.id, job.url);
    } catch (e) {
      res = { store: job.store, record: { url: job.url, status: 0, error: e.message, wall: false } };
    }

    if (res) {
      captured = upsertRecord(captured, job.store || res.store, res.record);
      await setState({ captured });
      if (res.record.wall) {
        // Leave the tab open and focus it so the owner sees the block/CAPTCHA immediately.
        await chrome.tabs.update(tab.id, { active: true });
        await setState({
          runner: {
            running: false,
            pausedAt: i,
            done: i,
            total: jobs.length,
            status: `Paused on ${job.store} (${job.food || "item"}): block or CAPTCHA shown. Handle it in the open tab, then click Resume.`,
          },
        });
        return { ok: false, message: "Paused on block/CAPTCHA." };
      }
    }

    await chrome.tabs.remove(tab.id).catch(() => {});
    if (i + 1 < jobs.length) await sleep(PAUSE_BETWEEN_TABS_MS);
  }

  await setState({
    runner: { running: false, pausedAt: 0, done: jobs.length, total: jobs.length, status: `Done: visited ${jobs.length} items. Click Download JSON.` },
  });
  return { ok: true, message: "Finished watchlist." };
}

async function downloadJson() {
  const { captured } = await getState();
  const total = Object.values(captured).reduce((n, l) => n + l.length, 0);
  if (!total) return { ok: false, message: "Nothing captured yet." };
  const today = new Date().toISOString().slice(0, 10);
  const filename = `read-${today}-ext.json`;
  const dataUrl = "data:application/json;charset=utf-8," + encodeURIComponent(JSON.stringify(captured, null, 1));
  await chrome.downloads.download({ url: dataUrl, filename, saveAs: false });
  return { ok: true, message: `Downloaded ${filename} (${total} items).` };
}

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  (async () => {
    if (msg.type === "getState") sendResponse(await getState());
    else if (msg.type === "captureActive") sendResponse(await captureActiveTab());
    else if (msg.type === "captureAll") sendResponse(await captureAllStoreTabs());
    else if (msg.type === "setWatchlist") {
      await setState({ watchlist: msg.rows || [] });
      sendResponse({ ok: true, message: `Loaded ${msg.rows?.length || 0} watchlist rows.` });
    } else if (msg.type === "runWatchlist") {
      runWatchlist(msg.startIndex || 0);
      sendResponse({ ok: true, message: "Watchlist runner started." });
    } else if (msg.type === "stopWatchlist") {
      stopRequested = true;
      sendResponse({ ok: true, message: "Pausing after current tab..." });
    } else if (msg.type === "download") sendResponse(await downloadJson());
    else if (msg.type === "clear") {
      await setState({ captured: {}, runner: { running: false, pausedAt: 0, done: 0, total: 0, status: "Cleared." } });
      sendResponse({ ok: true, message: "Cleared captured items." });
    }
  })();
  return true;
});
