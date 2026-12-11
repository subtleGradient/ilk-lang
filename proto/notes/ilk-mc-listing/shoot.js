// Headless Chromium run of the viewer over file:// (no server, no flags that change file access), with screenshots.
//   node proto/notes/ilk-mc-listing/shoot.js OUTDIR     (on tosh: tools/ilk-remote tosh --fetch OUTDIR -- node …)
// The browser's proxy points at a dead port, so nothing can reach the CDN: the checkout case must work offline, and
// the copied-folder case must degrade to static HTML. Talks the DevTools protocol over node's built-in WebSocket.
'use strict';
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path');

const out = path.resolve(process.argv[2] || 'shots');
fs.mkdirSync(out, { recursive: true });
const root = path.resolve(__dirname, '../../..');
const sample = path.join(root, 'proto/mayaz.ilk/impl/aarch64/bias.ilk.a64.htm');
const copyDir = fs.mkdtempSync(path.join(os.tmpdir(), 'mc-copy-'));
fs.copyFileSync(sample, path.join(copyDir, 'bias.ilk.a64.htm'));
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'mc-prof-'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const chrome = spawn(process.env.CHROMIUM || 'chromium', ['--headless=new', '--remote-debugging-port=9333', '--user-data-dir=' + profile,
    '--proxy-server=http://127.0.0.1:9', '--no-first-run', '--disable-gpu', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
  let ver;
  for (let i = 0; i < 50 && !ver; i++) { try { ver = await (await fetch('http://127.0.0.1:9333/json/version')).json(); } catch (e) { await sleep(200); } }
  const tab = (await (await fetch('http://127.0.0.1:9333/json')).json()).find((t) => t.type === 'page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise((r) => (ws.onopen = r));
  let id = 0; const pend = new Map(); const logs = [];
  ws.onmessage = (m) => {
    const d = JSON.parse(m.data);
    if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); }
    else if (d.method === 'Runtime.consoleAPICalled') logs.push(d.params.args.map((a) => a.value).join(' '));
    else if (d.method === 'Runtime.exceptionThrown') logs.push('EXC ' + d.params.exceptionDetails.text + ' ' + (d.params.exceptionDetails.exception || {}).description);
  };
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails)); return r.result.result.value; };
  const shot = async (name, clip) => { const r = await send('Page.captureScreenshot', { format: 'png', ...(clip ? { clip: { ...clip, scale: 1 } } : {}) }); fs.writeFileSync(path.join(out, name), Buffer.from(r.result.data, 'base64')); };
  const nav = async (url) => { await send('Page.navigate', { url }); await sleep(1500); };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 900, height: 480, deviceScaleFactor: 1, mobile: false });
  const report = {};
  const probe = `(() => { const m = document.querySelector('ilk-mc'); return { enhanced: m.hasAttribute('enhanced'), rows: m.querySelectorAll('.ln').length,
     scripts: [...document.scripts].map((s) => s.src.replace(/^.*\\/\\/[^/]*/, '')), defined: !!customElements.get('ilk-mc') }; })()`;

  // 1. checkout, offline: the relative script resolves, the enhanced view appears
  await nav('file://' + sample);
  report.checkout = await ev(probe);
  await shot('1-enhanced.png');
  // 2. hover on a word: offset, hex, Arm's encoding id and fields
  const pt = await ev(`(() => { const r = document.querySelectorAll('.ln')[0].getBoundingClientRect(); return { x: r.left + 80, y: r.top + r.height / 2 }; })()`);
  await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: pt.x, y: pt.y }); await sleep(200);
  report.tip = await ev(`document.querySelector('.ilk-tip').textContent`);
  await shot('2-hover.png');
  // 3. click a branch: jump to its label; show the gutter
  await ev(`document.querySelector('.lnk').scrollIntoView({block:'center'})`); await sleep(500);
  const lk = await ev(`(() => { const r = document.querySelector('.lnk').getBoundingClientRect(); return { x: r.left + 4, y: r.top + 6, t: document.querySelector('.lnk').textContent }; })()`);
  report.clicked = lk.t;
  await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: lk.x, y: lk.y, button: 'left', clickCount: 1 });
  await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: lk.x, y: lk.y, button: 'left', clickCount: 1 }); await sleep(250);
  report.flash = await ev(`!!document.querySelector('.flash')`);
  await sleep(1400);
  await ev(`document.querySelector('.bar button').click()`);         // gutter
  report.gutter = await ev(`[...document.querySelectorAll('.ln')].slice(0,3).map((r) => r.textContent.replace(/\\s+/g,' ')).join(' | ')`);
  await ev(`document.querySelector('ilk-mc').scrollIntoView()`); await sleep(300);
  await shot('3-gutter.png');
  await ev(`document.querySelectorAll('.ln')[2].dispatchEvent(new MouseEvent('mousemove', { bubbles: true, clientX: 200, clientY: 60 }))`);
  report.aliasTip = await ev(`document.querySelector('.ilk-tip').textContent`);
  // every listing in the checkout: each word is read, and none is drawn as an error
  report.listings = {};
  for (const f of execFileSync('find', [path.join(root, 'proto'), '-name', '*.ilk.a64.htm', '-not', '-path', '*/build/*']).toString().trim().split('\n').sort()) {
    await nav('file://' + f);
    report.listings[path.relative(root, f)] = await ev(`document.querySelectorAll('.ln').length + ' words, ' + document.querySelectorAll('.c-err').length + ' errors'`);
  }
  // 4. copied folder, no ilk/ next to it, CDN unreachable: static HTML, no enhancement, text still there
  await nav('file://' + path.join(copyDir, 'bias.ilk.a64.htm'));
  report.copied = await ev(probe);
  report.copiedTextLines = await ev(`document.querySelector('ilk-mc').textContent.split('\\n').length`);
  await shot('4-copied-static.png');
  report.console = logs.slice(0, 10);
  fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(report, null, 1));
  console.log(JSON.stringify(report, null, 1));
  ws.close(); chrome.kill();
  fs.rmSync(copyDir, { recursive: true }); fs.rmSync(profile, { recursive: true, force: true });
})().catch((e) => { console.error(e); process.exit(1); });
