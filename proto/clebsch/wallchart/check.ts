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
  // the canvas is not preserved between frames (that is slow), so the viewer reports its own state
  const v3 = `${inner}.viewer3d`;
  await g.until(`${v3}?.gfx.stats.frames > 3`, "the viewer to draw");
  const yaw0 = await g.js(`${v3}.yaw`);
  await Bun.sleep(800);
  check(await g.js(`${v3}.yaw`) !== yaw0, "the 12C viewer spins");
  check(await g.js(`${v3}.gfx.stats.draws === 1 && ${v3}.gfx.count === 12`), "its 12 trefoils are one instanced draw call");
  check(await g.js(`${v3}.gfx.colourMode === "flow"`), "flow colour is the default");
  const pick = (mode: string) => g.js(`(() => { const s = document.querySelector('#viewer').contentWindow.document.querySelector('#colour'); s.value = '${mode}'; s.dispatchEvent(new Event('change')); })()`);
  await pick("kind");
  check(await g.js(`${v3}.gfx.colourMode === "kind"`), "the colour switch gives copper / silver");
  await pick("flow");
  // a viewer that is scrolled out of sight stops drawing, and starts again when it comes back
  await g.js("window.scrollTo(0, document.documentElement.scrollHeight)");
  await Bun.sleep(600);
  check(await g.js("document.querySelector('#viewer').getBoundingClientRect().bottom < 0"), "the page can be scrolled past the viewer");
  const parked = await g.js(`${v3}.gfx.stats.frames`);
  await Bun.sleep(700);
  check(await g.js(`${v3}.gfx.stats.frames`) - parked <= 1, "an off-screen viewer draws no frames");
  await g.js("window.scrollTo(0, 0)");
  await Bun.sleep(700);
  check(await g.js(`${v3}.gfx.stats.frames`) - parked > 5, "it draws again when it is back in view");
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

  // ---- /3d: the two single nucleons, drawn by the same renderer
  const one = await openTab();
  await one.send("Page.bringToFront");
  await one.send("Page.navigate", { url: BASE + "3d" });
  await one.until("window.viewer3d?.gfx.stats.frames > 3", "the single-nucleon viewer");
  check(await one.js("viewer3d.gfx.count === 2 && viewer3d.gfx.colourMode === 'flow'"), "/3d draws the proton and the neutron with the shared renderer, in flow colour");
  check(one.errors.length === 0, `no errors on /3d ${one.errors.join(" | ")}`);
  await one.shot("check-3d-single.png");
  await one.close();

  // ---- HDR: forced on, the rgba16float pipeline must draw (extended range itself only shows on an HDR display)
  const h = await openTab();
  await h.send("Page.bringToFront");
  await h.send("Page.navigate", { url: BASE + "3d/4He/?embed=1&hdr=force" });
  await h.until("window.viewer3d?.gfx.stats.frames > 3", "the forced-HDR viewer");
  check(await h.js("viewer3d.gfx.hdr.active === true && viewer3d.gfx.hdr.headroom > 1"), `forced HDR draws in rgba16float (${await h.js("viewer3d.gfx.hdr.how")})`);
  check(h.errors.length === 0, `no errors with forced HDR ${h.errors.join(" | ")}`);
  await h.send("Page.navigate", { url: BASE + "3d/4He/?embed=1" });
  await h.until("window.viewer3d?.gfx.stats.frames > 3", "the viewer");
  check(await h.js("viewer3d.gfx.hdr.active === false"), "HDR stays off on a display that is not HDR (SDR clamp)");
  await h.close();

  // ---- frame rate per nucleon count. This browser draws with software (SwiftShader), the weakest machine there is,
  // so the limits are loose and relative: never below a steady 12 fps (the governor's floor), and a heavy nucleus may
  // not cost more than FACTOR times a light one. Before the instanced renderer SwiftShader gave 3.2 fps for 238 trefoils.
  async function rate(url: string, w: number, h: number) {
    const t = await openTab();
    await t.send("Page.bringToFront");
    await t.send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
    await t.send("Page.navigate", { url });
    await t.until("(window.viewer3d || window.morph)?.gfx.stats.frames > 3", "the viewer to draw");
    await Bun.sleep(4000); // let the governor settle on a rung
    const res = await t.send("Runtime.evaluate", { returnByValue: true, awaitPromise: true, expression: `new Promise((done) => { const d = []; let last = 0, t0 = performance.now();
      const f = (t) => { if (last) d.push(t - last); last = t; if (t - t0 < 4000) requestAnimationFrame(f); else done(d); }; requestAnimationFrame(f); })` });
    const d: number[] = res.result.value.slice(2).sort((a: number, b: number) => a - b);
    const level = await t.js("(window.viewer3d || window.morph).loop.stats.level"), px = await t.js("(window.viewer3d || window.morph).gfx.stats.w");
    await t.close();
    const q = (p: number) => d[Math.min(d.length - 1, Math.floor(p * d.length))];
    return { fps: d.length / (d.reduce((a, b) => a + b, 0) / 1000), p50: q(0.5), p95: q(0.95), level, px };
  }
  const fmt = (r: Awaited<ReturnType<typeof rate>>) => `${r.fps.toFixed(1)} fps, p50 ${r.p50.toFixed(0)} ms, p95 ${r.p95.toFixed(0)} ms, rung ${r.level}, ${r.px} px wide`;
  const sizes: [string, string, string, string, string][] = [["4", "3d/4He", "3d/zoo/nuc-2-2", "4He", "5He"], ["56", "3d/56Fe", "3d/zoo/nuc-26-30", "56Fe", "57Fe"], ["238", "", "3d/zoo/nuc-92-146", "238U", "239U"]];
  const base: Record<string, number> = {};
  for (const [A, paper, zoo, from, to] of sizes) {
    for (const [kind, url, w, hh] of [["viewer", `${BASE}${paper || zoo}/?embed=1`, 1000, 360], ["morph", `${BASE}morph?from=${from}&to=${to}`, 1000, 600]] as const) {
      const r = await rate(url, w, hh);
      console.log(`     A=${A} ${kind}: ${fmt(r)}`);
      if (A === "4") base[kind] = r.p50;
      check(r.p95 <= 1000 / 12 + 30, `A = ${A} ${kind}: no frame slower than a steady 12 fps (p95 ${r.p95.toFixed(0)} ms)`);
      if (A !== "4") check(r.p50 <= Math.max(base[kind] * 4, 1000 / 24 + 10), `A = ${A} ${kind}: ${A} trefoils cost at most 4x the light nucleus, or a steady 24 fps (p50 ${r.p50.toFixed(0)} ms vs ${base[kind].toFixed(0)} ms)`);
    }
  }

  // ---- /live: the real-time simulation. This browser has no WebGPU adapter, so it runs the CPU fallback
  const lv = await openTab();
  await lv.send("Page.bringToFront");
  await lv.send("Page.navigate", { url: BASE + "live/4He?noise=0&kstr=3" });
  await lv.until("window.live?.ready && live.relaxing() === 0 && live.stats.steps > 10", "/live to relax and run");
  check(await lv.js("live.stats.engine") === "CPU", `/live/4He runs the CPU fallback without WebGPU (${await lv.js("live.stats.reason")})`);
  check(await lv.js("live.sys().A === 4 && live.stats.model === 'spec'"), "/live/4He has 4 trefoils and runs the SPEC.md model");
  const w = (js: string) => lv.js(`(() => { const ks = live.knots(); return ${js}; })()`);
  const rest = await w("Math.max(...ks.map((k) => Math.hypot(...k.w)))");
  check(rest < 0.01, `after the relaxation, with no noise, nothing turns visibly (largest |w| ${rest.toExponential(1)} c/fm)`);
  const t1 = await lv.js("live.stats.simTime");
  // a click on a trefoil, with a real mouse event at the knot's place on screen
  await lv.js("live.camera(0.5, -0.95)");
  await Bun.sleep(200);
  const [cx, cy] = await lv.js("live.screenOf(0)");
  for (const type of ["mousePressed", "mouseReleased"]) await lv.send("Input.dispatchMouseEvent", { type, x: cx, y: cy, button: "left", clickCount: 1 });
  await lv.until("live.stats.kicks >= 1", "the click to kick");
  check(true, "a mouse click on a trefoil kicks it");
  await Bun.sleep(2500);
  check(await lv.js("live.stats.simTime") > t1, "the simulation advances");
  const wn = await w("live.sys().pairs.filter(([i, j]) => i === 0 || j === 0).map(([i, j]) => Math.hypot(...ks[i === 0 ? j : i].w))");
  check(wn.length > 0 && wn.every((x: number) => x > Math.max(4 * rest, 3e-3)), `the kick changes the neighbours' angular velocity (${wn.map((x: number) => x.toFixed(4)).join(", ")} c/fm, from at most ${rest.toExponential(1)})`);
  // an orbit drag must not kick
  const kicks = await lv.js("live.stats.kicks");
  await lv.send("Input.dispatchMouseEvent", { type: "mousePressed", x: cx, y: cy, button: "left", clickCount: 1 });
  await lv.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: cx + 60, y: cy + 10, button: "left" });
  await lv.send("Input.dispatchMouseEvent", { type: "mouseReleased", x: cx + 60, y: cy + 10, button: "left", clickCount: 1 });
  await Bun.sleep(200);
  check(await lv.js("live.stats.kicks") === kicks, "dragging to orbit does not kick");
  // noise makes everything move
  await lv.js("document.querySelector('#reset').click()");
  await lv.js("document.querySelector('#noise').value = 1");
  await Bun.sleep(1500);
  check(await w("ks.every((k) => Math.hypot(...k.w) > 1e-4)"), "the noise slider jiggles every trefoil");
  await lv.shot("check-live-4He.png");
  check(lv.errors.length === 0, `no errors on /live (CPU) ${lv.errors.join(" | ")}`);
  // the placeholder model, a larger nucleus, and the 404
  await lv.send("Page.navigate", { url: BASE + "live/12C?model=placeholder" });
  await lv.until("window.live?.ready && live.stats.steps > 20", "12C placeholder");
  check(await lv.js("live.sys().A === 12 && live.stats.model === 'placeholder'"), "/live/12C?model=placeholder runs the placeholder model");
  check((await fetch(BASE + "live/NoSuchNuclide")).status === 404, "/live/<unknown> is a 404");
  check((await (await fetch(BASE + "live/he4")).text()).includes("window.LIVE"), "/live/he4 is accepted too");
  // phone: a tap kicks, and the browser's own pinch zoom still works
  await lv.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
  await lv.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
  await lv.send("Page.navigate", { url: BASE + "live/4He?noise=0" });
  await lv.until("window.live?.ready && live.relaxing() === 0 && live.stats.steps > 10", "/live on a phone");
  await lv.js("live.camera(0.5, -0.95)");
  await Bun.sleep(300);
  const [tx, ty] = await lv.js("live.screenOf(1).map((v) => v)");
  const pt = (type: string) => lv.send("Input.dispatchTouchEvent", { type, touchPoints: type === "touchEnd" ? [] : [{ x: tx, y: ty }] });
  await pt("touchStart"); await Bun.sleep(50); await pt("touchEnd");
  await lv.until("live.stats.kicks >= 1", "the tap to kick");
  check(true, "a tap on a trefoil kicks it on a phone");
  await lv.send("Input.synthesizePinchGesture", { x: 195, y: 400, scaleFactor: 2.5 });
  await Bun.sleep(900);
  check(await lv.js("visualViewport.scale > 1.5"), "pinch zooms /live natively");
  await lv.shot("check-live-phone.png");
  check(lv.errors.length === 0, `no errors on /live (phone) ${lv.errors.join(" | ")}`);
  await lv.close();
  // the links to the simulation
  const has = async (path: string, needle: string) => (await (await fetch(BASE + path)).text()).includes(needle);
  check(await has("nuclide/nuc-6-6/", 'href="../../live/12C"'), "the nuclide page links to /live/12C");
  check(await has("3d/12C/", 'href="/live/12C"'), "the 3D page of 12C links to its simulation");
  check(await has("3d", 'href="/live/4He"'), "/3d links to a simulation");

  // ---- /live on the GPU, where this machine has WebGPU (software Vulkan or a real GPU); skipped, not failed, where it has none
  const gbrowser = await launch(["--use-angle=vulkan", "--enable-features=Vulkan", "--enable-unsafe-webgpu", "--ignore-gpu-blocklist", "--window-size=1000,700"]);
  try {
    const gt = await gbrowser.openTab();
    await gt.send("Page.bringToFront");
    await gt.send("Page.navigate", { url: BASE + "live/12C?replicas=64&noise=0.5" });
    await gt.until("window.live?.ready", "/live with WebGPU flags");
    if (await gt.js("live.stats.engine") !== "WebGPU") console.log(`skip /live GPU checks: no WebGPU here (${await gt.js("live.stats.reason")})`);
    else {
      await gt.until("live.relaxing() === 0 && live.stats.steps > 50", "the GPU simulation");
      check(await gt.js("live.stats.replicas") === 64, "/live runs 64 copies on the GPU");
      await Bun.sleep(2000);
      check(await gt.js("live.stats.ensembleSd") > 0, `the copies differ with noise (lockstep spread ${(await gt.js("live.stats.ensembleSd")).toFixed(3)})`);
      for (const model of ["spec", "placeholder"]) {
        const r = await gt.send("Runtime.evaluate", { expression: `live.selfTest(100, 0.3, '${model}')`, awaitPromise: true, returnByValue: true }).then((x: any) => x.result.value);
        check(r.gpu && r.maxDiff < 2e-3 * r.scale, `the GPU and CPU steps agree for ${model} (max difference ${r.maxDiff?.toExponential(1)} of ${r.scale?.toFixed(1)} after 100 steps)`);
      }
      // start-up: the main thread never waits for physics (no long task over 50 ms), with and without a cached relaxed placement
      const probe = `window.__long = []; new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__long.push([Math.round(e.startTime), Math.round(e.duration)]); }).observe({ type: "longtask", buffered: true });`;
      for (const [what, query] of [["on the GPU, relaxing in the worker", "live/12C?cache=0"], ["on the CPU fallback, relaxing in the worker", "live/4He?cpu=1&cache=0"], ["with the default start", "live/4He"]]) {
        const st = await gbrowser.openTab();
        await st.send("Page.addScriptToEvaluateOnNewDocument", { source: probe });
        await st.send("Page.navigate", { url: BASE + query });
        await st.until("window.live?.ready", `/live start-up ${what}`);
        let bar = false;
        for (let i = 0; i < 150 && !(await st.js("live.relaxing() === 0 && live.stats.steps > 20")); i++) { if (await st.js("document.getElementById('relaxbar').style.display === 'block'")) bar = true; await Bun.sleep(100); }
        await Bun.sleep(1500);
        const long = await st.js("window.__long");
        check(await st.js("live.relaxing() === 0 && live.stats.steps > 20"), `start-up ${what}: the simulation runs`);
        if (query.includes("cache=0")) check(bar && (await st.js("live.stats.startLabel")).includes("relaxed in your browser"), `start-up ${what}: shows a progress bar, then says it relaxed here`);
        check(long.every((x: number[]) => x[1] <= 50), `start-up ${what}: no long task over 50 ms on the main thread (${long.length ? long.map((x: number[]) => x[1] + " ms").join(", ") : "none"})`);
        check(st.errors.length === 0, `start-up ${what}: no errors ${st.errors.join(" | ")}`);
        await st.close();
      }
      const cached = (await fetch(BASE + "live/relaxed/nuc-2-1.json")).ok;
      if (cached) {
        const st = await gbrowser.openTab();
        await st.send("Page.navigate", { url: BASE + "live/3He" });
        await st.until("window.live?.ready && live.relaxing() === 0", "3He from the cache");
        check((await st.js("live.stats.startLabel")).includes("relaxed by us"), "a cached relaxed placement is used and labelled (3He)");
        await st.close();
      } else console.log("skip the cached-start check: data/live-relaxed has no 3He");
      await gt.js("live.kick(0)");
      await gt.until("live.stats.kicks >= 1", "a kick on the GPU");
      await Bun.sleep(800);
      await gt.shot(join(SHOTS, "check-live-gpu.png"));
    }
    check(gt.errors.length === 0, `no errors on /live (GPU) ${gt.errors.join(" | ")}`);
  } finally { await gbrowser.close(); }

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
