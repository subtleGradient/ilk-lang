// browser.mjs: conform in a real browser. Serves proto/flight.ilk over http on 127.0.0.1, opens ref/wasm/browser.html in
// headless Chromium (DevTools protocol over Node's built-in WebSocket; no packages, as tick's browser_check.mjs), and runs
// runConform on a vectors file (vectors.py). Prints the page's JSON result; exits 0 only if every vector matched React's
// bytes on both paths and no piece came short.
//
//   node ref/wasm/browser.mjs VECTORS.json [chromium] [--out FILE]
import {spawn} from 'node:child_process';
import {createServer} from 'node:http';
import {mkdtempSync, readFileSync, rmSync, writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join, normalize, relative, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

const PKG = fileURLToPath(new URL('../../', import.meta.url));
const vectors = resolve(process.argv[2]);
const bin = process.argv[3] && !process.argv[3].startsWith('--') ? process.argv[3] : 'chromium';
const outIdx = process.argv.indexOf('--out');
const TYPES = {'.html': 'text/html', '.mjs': 'text/javascript', '.js': 'text/javascript', '.wasm': 'application/wasm', '.json': 'application/json'};

const server = createServer((req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = path === '/vectors.json' ? vectors : normalize(join(PKG, path));
  if (file !== vectors && relative(PKG, file).startsWith('..')) { res.writeHead(403); return res.end(); }
  try {
    const body = readFileSync(file);
    res.writeHead(200, {'content-type': TYPES[file.slice(file.lastIndexOf('.'))] || 'application/octet-stream'});
    res.end(body);
  } catch { res.writeHead(404); res.end(); }
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const http = server.address().port;
const dir = mkdtempSync(join(tmpdir(), 'flight-chromium-'));
const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(bin, ['--headless=new', '--no-sandbox', '--disable-gpu', `--remote-debugging-port=${port}`,
  `--user-data-dir=${dir}`, '--no-first-run', 'about:blank'], {stdio: 'ignore'});
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function target() {
  for (let i = 0; i < 100; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      const page = list.find((t) => t.type === 'page');
      if (page) return page.webSocketDebuggerUrl;
    } catch {}
    await sleep(200);
  }
  throw new Error('chromium did not start');
}

let result = {ok: false};
try {
  const ws = new WebSocket(await target());
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let id = 0;
  const waiting = new Map();
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; waiting.set(i, r); ws.send(JSON.stringify({id: i, method, params})); });
  const evaluate = async (expression) => (await send('Runtime.evaluate', {expression, awaitPromise: true, returnByValue: true})).result;
  await send('Page.enable');
  await send('Page.navigate', {url: `http://127.0.0.1:${http}/ref/wasm/browser.html`});
  for (let i = 0; i < 100; i++) {
    const r = await evaluate("document.getElementById('o')?.textContent");
    if (r.result?.value === 'ready') break;
    await sleep(100);
  }
  const r = await evaluate("runConform('/vectors.json')");
  if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails).slice(0, 500));
  const v = r.result.value;
  result = {ok: v.arena_equal === v.vectors && v.value_equal === v.vectors && v.short_pieces === 0,
            chromium: (await evaluate('navigator.userAgent')).result.value, ...v};
  ws.close();
} catch (e) {
  result = {ok: false, why: String(e)};
} finally {
  chrome.kill('SIGKILL');
  server.close();
  rmSync(dir, {recursive: true, force: true});
}
console.log(JSON.stringify(result));
if (outIdx > 0) writeFileSync(process.argv[outIdx + 1], JSON.stringify(result, null, 1) + '\n');
process.exit(result.ok ? 0 : 1);
