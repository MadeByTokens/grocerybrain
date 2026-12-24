// Every file the app needs to start must be in the list that sw.js keeps for offline use. Run: node frontend/tests/offline.test.mjs
import { readFileSync, existsSync } from "node:fs";
const at = f => new URL("../" + f, import.meta.url), text = f => readFileSync(at(f), "utf8");
const kept = JSON.parse(text("sw.js").match(/const APP = (\[.*?\]);/s)[1]), need = new Set(["./", "data/release.json"]);
for (const m of text("index.html").matchAll(/(?:src|rel="(?:stylesheet|manifest)" href)="([^"]+)"/g)) need.add(m[1]);
for (const f of [...need].filter(f => f.endsWith(".js"))) follow(f);
function follow(f) { for (const m of text(f).matchAll(/from "\.\/([^"]+)"/g)) if (!need.has(m[1])) { need.add(m[1]); follow(m[1]); } }
const wrong = [...[...need].filter(f => !kept.includes(f)).map(f => "not kept: " + f), ...kept.filter(f => f !== "./" && !existsSync(at(f))).map(f => "does not exist: " + f)];
console.log(wrong.length ? wrong.join("\n") : `offline list is complete: ${need.size} files`); process.exit(wrong.length ? 1 : 0);
