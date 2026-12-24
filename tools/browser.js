// A page in headless Chromium, driven from Node the way a hand would: no packages, only the DevTools protocol over Node's own WebSocket.
//
//   const { open, find } = require('<repo>/tools/browser.js');
//   const b = await open({ size: [1360, 900] });       // or {size: [390, 844, 2], touch: true} for a phone
//   await b.go('file:///…/index.html');                // waits for the load and two frames after it
//   await b.press('.btn'); await b.drag('.grip', 60, 0); await b.key('Enter', 'a'); await b.type('0.3');
//   await b.ev('document.title'); await b.shot('/tmp/x.png'); b.errors; await b.close();
//
// It has no network: its proxy is a dead port, so a page that needs the internet shows it. A place is a CSS selector or [x, y]; for a
// selector it is the element's middle, scrolled into view when it is outside the window or something covers it. `errors` holds every
// exception and console.error. find() gives the browser's path, or null, which is a test's reason to skip. With ENGINE=webkit or ENGINE=firefox in
// the environment another browser engine does the same (engines.js).
'use strict';
const { spawn, spawnSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const KEYS = { Enter: 13, Escape: 27, Tab: 9, ' ': 32, Home: 36, End: 35, ArrowLeft: 37, ArrowUp: 38, ArrowRight: 39, ArrowDown: 40 };

const find = () => process.env.ENGINE || [process.env.CHROMIUM, 'chromium', 'google-chrome-stable', 'google-chrome', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find((x) => x && spawnSync(x, ['--version'], { stdio: 'ignore' }).status === 0) || null;

/** Start Chromium: how to send it a command, load a page and end it, and what the page complained about. */
async function chromium(gpu) {
  const bin = find(); if (!bin) throw new Error('no Chromium here; set $CHROMIUM');
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'browser-'));
  const chrome = spawn(bin, ['--headless=new', '--remote-debugging-port=0', '--user-data-dir=' + profile, '--proxy-server=http://127.0.0.1:9', '--no-first-run', '--use-angle=' + gpu, '--enable-unsafe-swiftshader', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
  const where = path.join(profile, 'DevToolsActivePort');        // Chromium picks a free port and writes it here
  for (let i = 0; i < 100 && !(fs.existsSync(where) && fs.readFileSync(where, 'utf8').includes('\n')); i++) await sleep(100);
  const port = fs.readFileSync(where, 'utf8').split('\n')[0], tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl), waiting = new Map(), errors = []; let id = 0, loaded = () => {};
  await new Promise((yes, no) => { ws.onopen = yes; ws.onerror = no; });
  ws.onmessage = (m) => {
    const d = JSON.parse(m.data), q = d.params;
    if (d.id) { waiting.get(d.id)(d); waiting.delete(d.id); } else if (d.method === 'Page.loadEventFired') loaded();
    else if (d.method === 'Runtime.exceptionThrown') errors.push((q.exceptionDetails.exception || {}).description || q.exceptionDetails.text);
    else if (d.method === 'Runtime.consoleAPICalled' && q.type === 'error') errors.push(q.args.map((a) => a.value ?? a.description).join(' '));
  };
  const send = (method, params = {}) => new Promise((r) => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  await send('Page.enable'); await send('Runtime.enable');
  return { errors, send, load: (url) => new Promise((r) => { loaded = r; send('Page.navigate', { url }); }), async quit() { ws.close(); chrome.kill('SIGKILL'); await sleep(200); fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5 }); } };
}

async function open({ size = [1280, 800], touch = false, gpu = 'swiftshader' } = {}) {
  const { errors, send, load, quit } = await (process.env.ENGINE ? require('./engines.js')(process.env.ENGINE, size, touch) : chromium(gpu));
  const ev = async (expression) => { const { result, exceptionDetails: bad } = (await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true, userGesture: true })).result; if (bad) throw new Error(`${expression.slice(0, 80)}: ${(bad.exception || {}).description || bad.text}`); return result.value; };
  const frames = () => ev('new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r())))');
  const spot = async (p) => {
    if (Array.isArray(p)) return p;
    const look = (scroll) => ev(`(() => { const e = document.querySelector(${JSON.stringify(p)}); if (!e) return null; const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, hidden = !e.contains(document.elementFromPoint(x, y)); if (hidden && ${scroll}) e.scrollIntoView({ block: 'center', inline: 'center', behavior: 'instant' }); return [x, y, hidden]; })()`);
    let at = await look(true); if (!at) throw new Error('nothing on the page matches ' + p);
    for (let i = 0, was; i < 60 && String(at) !== was; i++) { was = String(at); await frames(); at = await look(false) || at; }      // a page that is still gliding to a place: a hand waits for that
    return at.slice(0, 2);
  };
  const mouse = (type, [x, y], buttons = 0) => send('Input.dispatchMouseEvent', { type, x, y, buttons, ...(type === 'mouseMoved' ? (buttons ? { button: 'left' } : {}) : { button: 'left', clickCount: 1 }) });    // a held move names its button, as a real one does; without it Chromium lets the captured pointer go
  const finger = (type, at) => send('Input.dispatchTouchEvent', { type, touchPoints: at ? [{ x: at[0], y: at[1] }] : [] });
  const [down, move, up] = touch ? [(q) => finger('touchStart', q), (q) => finger('touchMove', q), () => finger('touchEnd')] : [async (q) => { await mouse('mouseMoved', q); await mouse('mousePressed', q, 1); }, (q) => mouse('mouseMoved', q, 1), (q) => mouse('mouseReleased', q)];
  const b = {
    errors, ev, frames, send,
    move: async (q) => { await move(q); await frames(); },           // while something is held
    async size(w, h, dpr = 1) { await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: dpr, mobile: touch }); },
    async media(features) { await send('Emulation.setEmulatedMedia', { features: Object.entries(features).map(([name, value]) => ({ name, value })) }); },
    async go(url) { await load('about:blank'); await Promise.race([load(url), sleep(15000)]); await frames(); },
    async point(p) { const [x, y] = await spot(p); await mouse('mouseMoved', [x - 4, y]); await mouse('mouseMoved', [x, y]); await frames(); },     // two moves, as a hand arrives
    async press(p) { const q = await spot(p); await down(q); await up(q); await frames(); },
    /** Hold p and move by dx, dy. `held`: stay down, and let go later with b.drop(). */
    async drag(p, dx, dy = 0, { steps = 8, held = false } = {}) { const [x, y] = await spot(p); await down([x, y]); for (let i = 1; i <= steps; i++) { await move([x + dx * i / steps, y + dy * i / steps]); await frames(); } b.at = [x + dx, y + dy]; if (!held) await b.drop(); },
    async drop() { await up(b.at); await frames(); },
    async key(...names) { for (const key of names) { const o = { key, code: key, windowsVirtualKeyCode: KEYS[key], ...(key === 'Enter' ? { text: '\r' } : key.length === 1 ? { text: key } : {}) }; await send('Input.dispatchKeyEvent', { type: 'keyDown', ...o }); await send('Input.dispatchKeyEvent', { type: 'keyUp', ...o }); } await frames(); },
    async type(text) { await send('Input.insertText', { text }); await frames(); },
    /** A photograph: of the window, or with {full: true} of the whole page. */
    async shot(file, { full = false, clip } = {}) { let c = clip && { x: clip[0], y: clip[1], width: clip[2], height: clip[3], scale: 1 }; if (full) { const m = (await send('Page.getLayoutMetrics')).result.cssContentSize; c = { x: 0, y: 0, width: m.width, height: m.height, scale: 1 }; } const r = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: full, ...(c ? { clip: c } : {}) }); fs.mkdirSync(path.dirname(file), { recursive: true }); fs.writeFileSync(file, Buffer.from(r.result.data, 'base64')); },
    close: quit,
  };
  await b.size(...size); if (touch) await send('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 1 });
  return b;
}
module.exports = { open, find };
