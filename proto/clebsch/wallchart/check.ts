// Browser check of the interactive page in headless Chromium over the DevTools protocol.
//   bun check.ts [BASE_URL] [SHOT_DIR]     (server must be running; default http://127.0.0.1:8793/)
import { mkdirSync } from "node:fs";
import { join } from "node:path";
import { launch } from "./cdp";
import { hitMap } from "./poster";
import { drawn } from "./data";
import { assemblies } from "./viewer3d";

const BASE = process.argv[2] ?? "http://127.0.0.1:8793/";
const SHOTS = process.argv[3] ?? join(import.meta.dir, "snapshots");
mkdirSync(SHOTS, { recursive: true });
// SwiftShader gives the headless browser a WebGL context for the trefoil viewer.
const browser = await launch(["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--window-size=1600,900", "--force-gpu-mem-available-mb=2048"]);
const { openTab: tab } = browser;
async function openTab() {
  const t = await tab();
  return { ...t, shot: (name: string) => t.shot(join(SHOTS, name)) };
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
  // polled: in software WebGL the spinning 56Fe viewer can hold back the frame that resizes the panel
  const width = "(() => { const r = document.querySelector('#side').getBoundingClientRect(); return { w: r.width * devicePixelRatio, h: r.height * devicePixelRatio }; })()";
  let zoomed = { w: 0, h: 0 };
  for (let i = 0; i < 50 && Math.abs(zoomed.w - before.w) >= 4; i++) { await Bun.sleep(200); zoomed = await d.js(width); }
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
  // phone turned sideways: the panel docks on the right instead of the bottom
  await m.send("Emulation.setDeviceMetricsOverride", { width: 844, height: 390, deviceScaleFactor: 3, mobile: true });
  await Bun.sleep(600);
  const side = await m.js(panel);
  check(side.h > side.vh * 0.9 && side.w <= side.vw * 0.51 && side.w > 150 && Math.abs(side.right - side.vw) < 4,
    `landscape phone docks the panel on the right (${side.w.toFixed(0)}×${side.h.toFixed(0)} of ${side.vw.toFixed(0)}×${side.vh.toFixed(0)})`);
  await m.shot("check-mobile-landscape.png");
  await m.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 3, mobile: true });
  check(m.errors.length === 0, `no script errors on mobile ${m.errors.join(" | ")}`);

  // ---- 3D glyphs on the poster, the spinning viewer on a nuclide page
  await m.close();
  const g = await openTab();
  await g.send("Page.bringToFront");
  const svg = await (await fetch(BASE + "chart-colour.svg")).text();
  const want = drawn().size;
  const images = svg.match(/<image id="g-nuc-/g)?.length ?? 0, uses = new Set(svg.match(/href="#g-nuc-\d+-\d+"/g)).size;
  check(images === want && uses === want, `poster embeds and places ${images}/${uses} of ${want} glyphs`);
  const glyph = await fetch(BASE + "glyphs/nuc-2-2.webp");
  check(glyph.ok && glyph.headers.get("content-type") === "image/webp", "/glyphs/nuc-2-2.webp is served");
  await g.send("Page.navigate", { url: BASE + "nuclide/nuc-6-6/" });
  const inner = "document.querySelector('#viewer')?.contentWindow";
  await g.until(`${inner}?.document.querySelector('#c')?.width > 0`, "the embedded viewer");
  const frame = `${inner}.document.querySelector('#c').toDataURL()`;
  const first = await g.js(frame);
  await Bun.sleep(800);
  check(first !== await g.js(frame), "the 12C viewer spins");
  check(await g.js(`${inner}.document.querySelector('#var').options.length`) > 1, "12C offers its alternative architectures");
  await g.shot("check-nuclide-3d.png");
  check(g.errors.length === 0, `no errors on the nuclide page ${g.errors.join(" | ")}`);

  // ---- the morph animation: it runs, and its ends are exactly the placed trefoils
  const a = await openTab();
  await a.send("Page.bringToFront");
  await a.send("Page.navigate", { url: BASE + "morph?from=4He&to=6Li" });
  await a.until("window.morph?.stats.frames > 5", "the animation");
  const t0 = await a.js("morph.stats.T");
  await Bun.sleep(1000);
  check(await a.js("morph.stats.T") > t0, "/morph plays");
  check(await a.js("morph.at(0).knots.length === 4 && morph.at(morph.total()).knots.length === 6"), "4He -> 6Li goes from 4 trefoils to 6");
  check(await a.js("[0, morph.total()].every((t) => morph.at(t).knots.every((k) => k.env === 0 && k.size === 1))"), "no deformation at either end");
  // every end knot sits on a data trefoil of the same kind, up to the one global turn of the target
  const radii = (list: string) => `JSON.stringify(${list}.map((k) => k.kind + Math.hypot(...k.c).toFixed(3)).sort())`;
  const want6 = await (await fetch(BASE + "morph/data/6Li.json")).json();
  const mean = [0, 1, 2].map((i) => want6.trefoils.reduce((s: number, t: any) => s + t.centre[i], 0) / want6.trefoils.length);
  const expected = JSON.stringify(want6.trefoils.map((t: any) => t.kind + Math.hypot(...t.centre.map((x: number, i: number) => x - mean[i])).toFixed(3)).sort());
  check(await a.js(radii("morph.at(morph.total()).knots")) === expected, "the last frame is 6Li's placement");
  check(a.errors.length === 0, `no errors on /morph ${a.errors.join(" | ")}`);
  await a.send("Page.navigate", { url: BASE + "nuclide/nuc-2-2/" });
  await a.until("[...document.querySelectorAll('nav a')].some((x) => x.textContent.includes('morph'))", "the morph link");
  await a.js("[...document.querySelectorAll('nav a')].find((x) => x.textContent.includes('morph')).click()");
  await a.until("window.morph?.stats.frames > 2 && morph.tour().steps[0].from.id === '4He'", "morph to neighbour");
  check(await a.js("morph.tour().steps[0].to.A !== 0"), "'morph to neighbour' on the 4He page starts a morph");
  // phone: the page fits and a pinch zooms it
  await a.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 3, mobile: true });
  await a.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
  await a.send("Page.navigate", { url: BASE + "morph?tour=alpha" });
  await a.until("window.morph?.stats.frames > 2", "the tour on a phone");
  await a.send("Input.synthesizePinchGesture", { x: 195, y: 400, scaleFactor: 2.5 });
  await Bun.sleep(900);
  check(await a.js("visualViewport.scale > 1.5"), "pinch zooms /morph natively");
  await a.shot("check-morph-phone.png");
  await a.close();

  // ---- without WebGL the viewer shows the captured picture
  const bare = await launch(["--disable-gpu", "--disable-3d-apis"]);
  try {
    const n = await bare.openTab();
    await n.send("Page.navigate", { url: BASE + "3d/12C/?embed=1" });
    await n.until("document.querySelector('#stage img')?.naturalWidth > 0", "the fallback picture");
    check(n.errors.length === 0, `without WebGL the WebP is shown, with no errors ${n.errors.join(" | ")}`);
  } finally { await bare.close(); }
} finally {
  await browser.close();
}
console.log(failures ? `${failures} FAILED` : "all passed");
process.exit(failures ? 1 : 0);
