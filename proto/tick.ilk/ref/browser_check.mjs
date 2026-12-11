// Does a real browser render tick's never-ending page? Opens it in headless Chromium (DevTools protocol, Node's built-in
// WebSocket; no packages) and reads the page twice, a few seconds apart.
//   node browser_check.mjs http://127.0.0.1:PORT/ [chromium] [--clients N]
// Passes when the page is still loading (its HTML never ends), the time shown changes between the two reads, the client
// count shown is N (default 1: this browser alone), and old update scripts are removed (the DOM stays small).
import { spawn } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const url = process.argv[2];
const bin = process.argv[3] && !process.argv[3].startsWith("--") ? process.argv[3] : "chromium";
const ci = process.argv.indexOf("--clients");
const wantClients = ci > 0 ? Number(process.argv[ci + 1]) : 1;
const dir = mkdtempSync(join(tmpdir(), "tick-chromium-"));
const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(bin, ["--headless=new", "--no-sandbox", "--disable-gpu", `--remote-debugging-port=${port}`,
  `--user-data-dir=${dir}`, "--no-first-run", "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function target() {
  for (let i = 0; i < 50; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      const page = list.find((t) => t.type === "page");
      if (page) return page.webSocketDebuggerUrl;
    } catch {}
    await sleep(200);
  }
  throw new Error("chromium did not start");
}

let result = { ok: false };
try {
  const ws = new WebSocket(await target());
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let id = 0;
  const waiting = new Map();
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; waiting.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const read = async () => (await send("Runtime.evaluate", { returnByValue: true, expression:
    `({t: document.getElementById("t")?.textContent, n: document.getElementById("n")?.textContent,
       scripts: document.scripts.length, state: document.readyState, title: document.title})` })).result.result.value;
  await send("Page.enable");
  await send("Page.navigate", { url });
  await sleep(2500);
  const a = await read();
  await sleep(3000);
  const b = await read();
  const why = [];
  if (b.state !== "loading") why.push(`readyState ${b.state}, want loading (the HTML never ends)`);
  if (!a.t || a.t === "-" || a.t === b.t) why.push(`time shown ${JSON.stringify(a.t)} then ${JSON.stringify(b.t)}: not updating`);
  if (b.n !== String(wantClients)) why.push(`clients shown ${JSON.stringify(b.n)}, want ${wantClients}`);
  if (b.scripts > 3) why.push(`${b.scripts} script elements: old updates are not removed`);
  result = { ok: why.length === 0, why, first: a, second: b, chromium: bin };
  ws.close();
} catch (e) {
  result = { ok: false, why: [String(e)] };
} finally {
  chrome.kill("SIGKILL");
  await sleep(300);
  try { rmSync(dir, { recursive: true, force: true }); } catch {}
}
console.log(JSON.stringify(result));
console.log(result.ok ? "browser_check: PASS" : "browser_check: FAIL " + result.why.join("; "));
process.exit(result.ok ? 0 : 1);
