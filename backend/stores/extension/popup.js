const $ = (id) => document.getElementById(id);
let currentPausedAt = 0;

function parseCsv(text) {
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
}

async function send(msg) {
  return chrome.runtime.sendMessage(msg);
}

async function refresh(overrideMsg) {
  const state = await send({ type: "getState" });
  const parts = Object.entries(state.captured).map(([s, l]) => `${s}: ${l.length}`);
  const total = Object.values(state.captured).reduce((n, l) => n + l.length, 0);
  const stores = [...new Set(state.watchlist.map((r) => r.store))];
  $("counts").innerHTML = `<strong>Captured:</strong> ${total} item${total === 1 ? "" : "s"}` + (parts.length ? ` (${parts.join(", ")})` : "");
  $("wlInfo").innerHTML = `<strong>Ottawa watchlist:</strong> ${state.watchlist.length} items (${stores.join(", ")})`;

  currentPausedAt = state.runner.pausedAt || 0;
  const canResume = !state.runner.running && currentPausedAt > 0 && currentPausedAt < state.watchlist.length;
  $("runWl").textContent = `Open Runner (${state.watchlist.length} items)`;
  $("runWl").disabled = !state.watchlist.length;
  $("stopWl").disabled = !state.runner.running;
  $("status").textContent = overrideMsg || state.runner.status || "Ready.";
}

$("runWl").addEventListener("click", async () => {
  await chrome.tabs.create({ url: chrome.runtime.getURL("runner.html"), active: true });
  window.close();
});

$("stopWl").addEventListener("click", async () => {
  const r = await send({ type: "stopWatchlist" });
  refresh(r.message);
});

$("capActive").addEventListener("click", async () => {
  const r = await send({ type: "captureActive" });
  refresh(r.message);
});

$("capAll").addEventListener("click", async () => {
  const r = await send({ type: "captureAll" });
  refresh(r.message);
});

$("csvFile").addEventListener("change", async (e) => {
  const file = e.target.files?.[0];
  if (!file) return;
  const rows = parseCsv(await file.text());
  const r = await send({ type: "setWatchlist", rows });
  refresh(r.message);
});

$("download").addEventListener("click", async () => {
  const r = await send({ type: "download" });
  refresh(r.message);
});

$("clear").addEventListener("click", async () => {
  const r = await send({ type: "clear" });
  refresh(r.message);
});

refresh();
setInterval(() => refresh(), 1500);
