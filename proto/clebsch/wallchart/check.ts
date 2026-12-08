// Browser check of the interactive page in headless Chromium over the DevTools protocol.
//   bun check.ts [BASE_URL] [SHOT_DIR]     (server must be running; default http://127.0.0.1:8793/)
import { mkdirSync, mkdtempSync, readFileSync, existsSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { hitMap } from "./poster";

const BASE = process.argv[2] ?? "http://127.0.0.1:8793/";
const SHOTS = process.argv[3] ?? join(import.meta.dir, "snapshots");
mkdirSync(SHOTS, { recursive: true });
const profile = mkdtempSync(join(tmpdir(), "wallchart-"));
const chrome = Bun.spawn([process.env.CHROMIUM ?? "/usr/bin/chromium", "--headless=new", "--disable-gpu", "--remote-debugging-port=0",
  `--user-data-dir=${profile}`, "--window-size=1600,900", "--force-gpu-mem-available-mb=2048", "about:blank"], { stdout: "ignore", stderr: "ignore" });

const portFile = join(profile, "DevToolsActivePort");
while (!existsSync(portFile)) await Bun.sleep(100);
const port = readFileSync(portFile, "utf8").split("\n")[0];

async function openTab() {
  const target = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: "PUT" })).json();
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((ok) => (ws.onopen = ok));
  let id = 0;
  const waiting = new Map<number, (v: any) => void>(), errors: string[] = [];
  ws.onmessage = (m) => {
    const d = JSON.parse(String(m.data));
    if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description ?? d.params.exceptionDetails.text);
    if (d.id) waiting.get(d.id)?.(d);
  };
  const send = (method: string, params: object = {}) => new Promise<any>((ok, fail) => {
    waiting.set(++id, (d) => (d.error ? fail(new Error(`${method}: ${d.error.message}`)) : ok(d.result)));
    ws.send(JSON.stringify({ id, method, params }));
  });
  await send("Runtime.enable");
  await send("Page.enable");
  const js = async (expression: string) => (await send("Runtime.evaluate", { expression, returnByValue: true })).result.value;
  const until = async (expression: string, what: string) => {
    for (let i = 0; i < 150; i++) { if (await js(expression)) return; await Bun.sleep(100); }
    throw new Error(`timed out waiting for ${what}`);
  };
  const shot = async (name: string) => {
    await Bun.sleep(1500); // let the big SVG finish rastering
    const { data } = await send("Page.captureScreenshot", { format: "png" });
    await Bun.write(join(SHOTS, name), Buffer.from(data, "base64"));
    console.log(`  shot ${join(SHOTS, name)}`);
  };
  const close = async () => { await fetch(`http://127.0.0.1:${port}/json/close/${target.id}`); ws.close(); };
  return { send, js, until, shot, close, errors };
}

let failures = 0;
const check = (ok: boolean, what: string) => { console.log(`${ok ? "ok  " : "FAIL"} ${what}`); if (!ok) failures++; };
const map = hitMap(), half = map.side / 2;
const loaded = "document.querySelector('#poster')?.complete && document.querySelector('#poster').naturalWidth > 0";
const title = "document.querySelector('#detail').contentDocument?.title";
// size of the panel on the physical screen, in device-independent pixels
const panel = "(() => { const r = document.querySelector('#side').getBoundingClientRect(), v = visualViewport; return { w: r.width * v.scale, h: r.height * v.scale, right: (r.right - v.offsetLeft) * v.scale, bottom: (r.bottom - v.offsetTop) * v.scale, vw: v.width * v.scale, vh: v.height * v.scale, scale: v.scale }; })()";

try {
  // ---- desktop: click a square, follow the hash and the iframe
  const d = await openTab();
  await d.send("Page.bringToFront");
  await d.send("Page.navigate", { url: BASE });
  await d.until(loaded, "poster");
  const fe = map.cells["nuc-26-30"];
  await d.js(`window.scrollTo(${fe[0] - 500}, ${fe[1] - 400})`);
  const [x, y] = await d.js(`[${fe[0] + half} - scrollX, ${fe[1] + half} - scrollY]`);
  for (const type of ["mousePressed", "mouseReleased"]) await d.send("Input.dispatchMouseEvent", { type, x, y, button: "left", clickCount: 1 });
  await d.until(`${title}?.startsWith('Fe-56')`, "Fe-56 in the iframe");
  check(await d.js("location.hash") === "#nuc-26-30", "click on 56Fe sets #nuc-26-30");
  check(true, "iframe shows the 56Fe page");
  check(await d.js("document.querySelector('#sel').style.display") === "block", "selected square is outlined");
  await d.shot("check-desktop-selected.png");
  const before = await d.js(panel);
  // 200% page zoom of the same window: half the CSS pixels, twice the ratio
  await d.send("Emulation.setDeviceMetricsOverride", { width: 800, height: 450, deviceScaleFactor: 2, mobile: false });
  await Bun.sleep(500);
  const zoomed = await d.js("(() => { const r = document.querySelector('#side').getBoundingClientRect(); return { w: r.width * devicePixelRatio, h: r.height * devicePixelRatio }; })()");
  check(Math.abs(zoomed.w - before.w) < 4, `panel keeps its width under 200% page zoom (${before.w.toFixed(0)} → ${zoomed.w.toFixed(0)} screen px)`);
  check(d.errors.length === 0, `no script errors on desktop ${d.errors.join(" | ")}`);

  // ---- permalinks
  const p = await openTab();
  await p.send("Page.bringToFront");
  await p.send("Page.navigate", { url: BASE + "#nuc-82-126" });
  await p.until(`${loaded} && ${title}?.startsWith('Pb-208')`, "Pb-208 from the hash");
  check(await p.js("scrollX > 0 && scrollY > 0"), "#nuc-82-126 opens the page, scrolls to 208Pb and loads its detail");
  // follow a neighbour link inside the iframe: the canvas selection follows
  await p.js("[...document.querySelector('#detail').contentDocument.querySelectorAll('nav a')].find(a => a.textContent.startsWith('N+1')).click()");
  await p.until("location.hash === '#nuc-82-127'", "hash to follow the iframe");
  check(true, "a neighbour link in the panel moves the selection (#nuc-82-127)");
  await p.send("Page.navigate", { url: BASE + "nuclide/12C" });
  await p.until("document.title.startsWith('C-12')", "standalone page");
  check(await p.js("location.pathname.endsWith('/nuclide/nuc-6-6/')"), "/nuclide/12C redirects to the standalone page of nuc-6-6");
  await p.shot("check-permalink.png");

  // ---- mobile: touch, pinch, bottom sheet
  await d.close();
  await p.close();
  const m = await openTab();
  await m.send("Page.bringToFront");
  await m.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 3, mobile: true });
  await m.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
  await m.send("Page.navigate", { url: BASE });
  await m.until(loaded, "poster on mobile");
  await Bun.sleep(800);
  const fitted = await m.js(panel);
  const page = await m.js("({ view: visualViewport.width, poster: document.querySelector('#poster').getBoundingClientRect().width })");
  check(page.view >= page.poster - 2, `mobile opens zoomed out to the whole poster (scale ${fitted.scale.toFixed(3)}, ${page.view.toFixed(0)} px view of a ${page.poster.toFixed(0)} px poster)`);
  await m.shot("check-mobile-fit.png");
  // pinch about 56Fe, in this device's canvas units
  const unit = page.poster / map.width;
  const pinchAt = { x: (fe[0] + half) * unit * fitted.scale, y: (fe[1] + half) * unit * fitted.scale, scaleFactor: 10 };
  await m.send("Input.synthesizePinchGesture", pinchAt);
  await Bun.sleep(900);
  const pinched = await m.js(panel);
  check(pinched.scale > fitted.scale * 4, `pinch zooms the canvas natively (scale ${fitted.scale.toFixed(3)} → ${pinched.scale.toFixed(3)})`);
  check(Math.abs(pinched.w - fitted.w) < 4 && Math.abs(pinched.w - 390) < 4, `sheet keeps the screen width under pinch (${fitted.w.toFixed(0)} → ${pinched.w.toFixed(0)})`);
  check(Math.abs(pinched.bottom - pinched.vh) < 4, `sheet stays on the bottom edge (${pinched.bottom.toFixed(0)} of ${pinched.vh.toFixed(0)})`);
  // then drag with a finger (native panning) until 56Fe is in view
  const finger = (type: string, x = 0, y = 0) => m.send("Input.dispatchTouchEvent", { type, touchPoints: type === "touchEnd" ? [] : [{ x, y }] });
  for (let i = 0; i < 14; i++) {
    const at = await m.js("({ x: visualViewport.pageLeft, y: visualViewport.pageTop, s: visualViewport.scale })");
    const clamp = (v: number) => Math.max(-250, Math.min(250, v));
    const dx = clamp((fe[0] * unit - at.x) * at.s - 150), dy = clamp((fe[1] * unit - at.y) * at.s - 150);
    if (Math.abs(dx) < 60 && Math.abs(dy) < 60) break;
    await finger("touchStart", 195 + dx / 2, 250 + dy / 2);
    for (let k = 1; k <= 10; k++) { await finger("touchMove", 195 + dx / 2 - (dx * k) / 10, 250 + dy / 2 - (dy * k) / 10); await Bun.sleep(16); }
    await Bun.sleep(150); // hold still before lifting, so there is no fling
    await finger("touchEnd");
    await Bun.sleep(250);
  }
  await Bun.sleep(600);
  const panned = await m.js(panel);
  check(Math.abs(panned.w - 390) < 4 && Math.abs(panned.bottom - panned.vh) < 4, "sheet stays put while the canvas is dragged");
  // tap a square that is on screen above the sheet
  const view = await m.js("({ l: visualViewport.pageLeft, t: visualViewport.pageTop, w: visualViewport.width, h: visualViewport.height, s: visualViewport.scale })");
  const target = Object.entries(map.cells).map(([id, c]) => [id, [c[0] * unit, c[1] * unit]] as const).find(([, c]) => c[0] > view.l + view.w * 0.2 && c[0] < view.l + view.w * 0.7 && c[1] > view.t + view.h * 0.1 && c[1] < view.t + view.h * 0.35);
  if (!target) { check(false, `a square is on screen after the pinch ${JSON.stringify(view)}`); await m.shot("check-mobile-debug.png"); }
  else {
    const [id, c] = target;
    const tx = (c[0] + half * unit - view.l) * view.s, ty = (c[1] + half * unit - view.t) * view.s;
    await finger("touchStart", tx, ty);
    await Bun.sleep(60);
    await finger("touchEnd");
    await m.until(`location.hash === '#${id}' && ${title}?.length > 0`, "tap to select");
    await Bun.sleep(500);
    const open = await m.js(panel);
    check(open.h > open.vh * 0.4 && Math.abs(open.w - 390) < 4, `tap on ${id} opens the sheet (${open.w.toFixed(0)}×${open.h.toFixed(0)} of ${open.vw.toFixed(0)}×${open.vh.toFixed(0)})`);
    await m.shot("check-mobile-selected.png");
  }
  check(m.errors.length === 0, `no script errors on mobile ${m.errors.join(" | ")}`);
} finally {
  chrome.kill();
  await chrome.exited;
  rmSync(profile, { recursive: true, force: true });
}
console.log(failures ? `${failures} FAILED` : "all passed");
process.exit(failures ? 1 : 0);
