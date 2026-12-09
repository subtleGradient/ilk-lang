// Start-up of /live as the main thread sees it: long tasks (> 50 ms), frame times, and the time until the placement is
// relaxed, for a few nuclides, on the GPU engine and on the CPU fallback. Needs a running server.
//   GOLD_SLOT_GPU=1 ../../../tools/gold-slot bun live-startup.ts [BASE_URL] [NUCLIDES, comma separated] [QUERY]
import { launch } from "./cdp";

const BASE = process.argv[2] ?? "http://127.0.0.1:8793/";
const NUCS = (process.argv[3] ?? "4He,12C,16O,56Fe").split(",");
const QUERY = process.argv[4] ?? "";
const THROTTLE = Number(process.env.THROTTLE ?? 1); // CPU slowdown of the page, to stand in for a weaker machine
const WATCH = 7000; // ms of start-up that are measured
const probe = `(() => {
  window.__t0 = performance.now(); window.__long = []; window.__frames = []; let last = performance.now();
  new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__long.push([Math.round(e.startTime), Math.round(e.duration)]); }).observe({ type: "longtask", buffered: true });
  const f = (t) => { window.__frames.push(t - last); last = t; requestAnimationFrame(f); }; requestAnimationFrame(f);
})()`;
const modes: [string, string[]][] = [["GPU", ["--use-angle=vulkan", "--enable-features=Vulkan", "--enable-unsafe-webgpu", "--ignore-gpu-blocklist", "--window-size=900,700"]],
  ["CPU", ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--window-size=900,700"]]];
const pct = (a: number[], p: number) => { const s = [...a].sort((x, y) => x - y); return s[Math.min(s.length - 1, Math.floor(s.length * p))] ?? 0; };
for (const [name, flags] of modes) {
  const b = await launch(flags);
  for (const nuc of NUCS) {
    const t = await b.openTab();
    await t.send("Emulation.setDeviceMetricsOverride", { width: 900, height: 700, deviceScaleFactor: 1, mobile: false });
    if (THROTTLE > 1) await t.send("Emulation.setCPUThrottlingRate", { rate: THROTTLE });
    await t.send("Page.addScriptToEvaluateOnNewDocument", { source: probe });
    const w0 = Date.now();
    await t.send("Page.navigate", { url: `${BASE}live/${nuc}${QUERY}` });
    let relaxedAt = -1, firstFrame = -1;
    while (Date.now() - w0 < WATCH) {
      await Bun.sleep(50);
      if (firstFrame < 0 && (await t.js("(window.__frames || []).length > 3 && !!document.querySelector('#c')?.width"))) firstFrame = Date.now() - w0;
      if (relaxedAt < 0 && (await t.js("window.live?.ready === true && live.relaxing() === 0 && live.stats.steps > 5"))) relaxedAt = Date.now() - w0;
    }
    const r = JSON.parse(await t.js("JSON.stringify({ long: window.__long, frames: window.__frames.slice(3), engine: window.live?.stats.engine, model: window.live?.stats.model, A: window.live?.sys().A })"));
    const lt = r.long.map((x: number[]) => x[1]), fr: number[] = r.frames;
    console.log(`${name}${THROTTLE > 1 ? " x" + THROTTLE + " slower" : ""} ${nuc} (A=${r.A}, ${r.engine}, ${r.model}): relaxed at ${relaxedAt < 0 ? ">" + WATCH : relaxedAt} ms; long tasks ${lt.length} (max ${Math.max(0, ...lt)} ms, total ${lt.reduce((s: number, x: number) => s + x, 0)} ms); frames ${fr.length}: p50 ${pct(fr, 0.5).toFixed(0)} ms, p95 ${pct(fr, 0.95).toFixed(0)} ms, max ${Math.max(0, ...fr).toFixed(0)} ms${t.errors.length ? "  ERRORS " + t.errors.slice(0, 2).join("|") : ""}`);
    await t.close();
  }
  await b.close();
}
