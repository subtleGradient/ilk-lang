// Frame-time benchmark of the 3D viewer, the zoo viewer and /morph in headless Chromium, per nucleon count.
//   bun bench.ts [BASE_URL] [--vs OLD_URL] [--sw] [--dpr 2] [--secs 4] [--only 3d,zoo,morph,page] [--pin] [--json OUT]
// Default draws on the real GPU (ANGLE/Vulkan; on gold run it through GOLD_SLOT_GPU=1 tools/gold-slot). --sw uses
// SwiftShader, the software renderer that check.ts uses. The frame limiter is off, so a frame's duration is the
// time it took, not the display's refresh interval. "frame cost" is CPU plus the wait for the GPU in the frames that drew; "cadence"
// is the rAF interval, which pacing (the renderer never draws faster than 120 Hz unless ?maxfps=) makes meaningless as a capacity.
import { writeFileSync } from "node:fs";
import { launch } from "./cdp";

const args = process.argv.slice(2);
const flag = (name: string, fallback?: string) => { const i = args.indexOf(name); return i < 0 ? fallback : args[i + 1]; };
const BASE = args.find((a) => /^https?:/.test(a)) ?? "http://127.0.0.1:8793/";
const SW = args.includes("--sw");
const DPR = +(flag("--dpr", "1")!);
const SECS = +(flag("--secs", "4")!);
const PIN = args.includes("--pin");   // hold the governor at its best rung (raw cost of full quality); needs the instanced renderer
const withRung = (u: string) => (PIN ? u + (u.includes("?") ? "&" : "?") + "rung=0&maxfps=1000" : u);
const ONLY = (flag("--only", "3d,zoo,morph,page")!).split(",");

// A = 4, 16, 56 are the paper's; 120 and 238 are zoo shapes (120Sn, 238U)
const SIZES: [number, string, string, string, string][] = [
  [4, "4He", "nuc-2-2", "4He", "5He"],
  [16, "16O", "nuc-8-8", "16O", "17O"],
  [56, "56Fe", "nuc-26-30", "56Fe", "57Fe"],
  [120, "120Sn", "nuc-50-70", "120Sn", "121Sn"],
  [238, "238U", "nuc-92-146", "238U", "239U"],
];

export type Sample = { frames: number; fps: number; p50: number; p95: number; max: number; scriptMs: number; cost50: number; cost95: number; cpu50: number; gpu50: number; drawn: number };

const flags = SW ? ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]
  : ["--use-angle=vulkan", "--enable-features=Vulkan", "--ignore-gpu-blocklist"];
const browser = await launch([...flags, "--disable-frame-rate-limit", "--disable-gpu-vsync", "--hide-scrollbars", "--force-gpu-mem-available-mb=2048"]);

async function measure(url: string, w: number, h: number, settle = 1500): Promise<Sample> {
  const tab = await browser.openTab();
  try {
    await tab.send("Page.bringToFront");
    await tab.send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: DPR, mobile: false });
    await tab.send("Performance.enable");
    // Time what a drawn frame costs: the page's own work (CPU) plus the wait for the GPU, which a 1-pixel readback at the end of
    // the rAF callback forces. A frame is "drawn" if a draw call ran in it, so frames the pacing skips do not dilute the numbers.
    // Without the readback the page only measures how fast commands are queued (thousands of fps, meaningless).
    await tab.send("Page.addScriptToEvaluateOnNewDocument", { source: `(() => {
      let gl = null, drew = false; const get = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function (t, ...r) { const c = get.call(this, t, ...r); if (c && /webgl/.test(t)) gl = c; return c; };
      for (const C of [window.WebGL2RenderingContext, window.WebGLRenderingContext]) for (const f of ["drawElements", "drawElementsInstanced", "drawArrays"]) {
        const o = C.prototype[f]; if (o) C.prototype[f] = function (...a) { drew = true; return o.apply(this, a); };
      }
      const raf = window.requestAnimationFrame.bind(window), px = new Uint8Array(4); window.__cost = [];
      window.requestAnimationFrame = (cb) => raf((t) => { drew = false; const a = performance.now(); cb(t); const b = performance.now();
        if (gl) gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); if (drew) window.__cost.push([b - a, performance.now() - b]); });
    })()` });
    await tab.send("Page.navigate", { url });
    await tab.until("document.readyState === 'complete'", "load");
    await Bun.sleep(settle);
    const script = async () => (await tab.send("Performance.getMetrics")).metrics.find((m: any) => m.name === "ScriptDuration")?.value ?? 0;
    const s0 = await script();
    // the costs are collected in every frame (the poster page draws in an iframe inside an iframe)
    const walk = `const all = (fn) => { (function walk(w) { try { fn(w); for (let i = 0; i < w.frames.length; i++) walk(w.frames[i]); } catch {} })(window); };`;
    const expression = `new Promise((done) => { ${walk} const d = []; let last = 0; const t0 = performance.now(); all((w) => { if (w.__cost) w.__cost.length = 0; });
      const f = (t) => { if (last) d.push(t - last); last = t; if (t - t0 < ${SECS * 1000}) requestAnimationFrame(f); else { const cost = []; all((w) => { if (w.__cost) cost.push(...w.__cost); }); done({ d, cost }); } };
      requestAnimationFrame(f); })`;
    const res = await tab.send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
    const d: number[] = res.result.value.d.slice(2).sort((a: number, b: number) => a - b);
    const cost: number[][] = res.result.value.cost;
    const s1 = await script();
    const q = (p: number) => d[Math.min(d.length - 1, Math.floor(p * d.length))];
    const total = d.reduce((a, b) => a + b, 0);
    const sum = cost.map((c) => c[0] + c[1]).sort((a, b) => a - b), qs = (p: number) => sum[Math.min(sum.length - 1, Math.floor(p * sum.length))] ?? NaN;
    const part = (i: number) => cost.map((c) => c[i]).sort((a, b) => a - b)[Math.floor(cost.length / 2)] ?? NaN;
    if (tab.errors.length) console.log("  errors:", tab.errors.slice(0, 3).join(" | "));
    return { frames: d.length, fps: (d.length / total) * 1000, p50: q(0.5), p95: q(0.95), max: d[d.length - 1], scriptMs: ((s1 - s0) * 1000) / Math.max(1, d.length), cost50: qs(0.5), cost95: qs(0.95), cpu50: part(0), gpu50: part(1), drawn: cost.length };
  } finally { await tab.close(); }
}

const rows: any[] = [];
try {
  const probe = await browser.openTab();
  await probe.send("Page.navigate", { url: BASE + "3d" });
  await probe.until("document.readyState === 'complete'", "probe");
  const info = await probe.js(`(() => { const g = document.createElement('canvas').getContext('webgl2'); if (!g) return 'no webgl2'; const e = g.getExtension('WEBGL_debug_renderer_info'); return e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : g.getParameter(g.RENDERER); })()`);
  console.log(`renderer: ${info}  dpr ${DPR}  ${SECS}s per case`);
  await probe.close();
  const VS = flag("--vs");   // a second server (the old code): every case is measured on both, back to back, so drift and other jobs affect both
const line = (s: Sample) => Number.isNaN(s.cost50) ? `top frame cadence p50 ${s.p50.toFixed(1)} ms p95 ${s.p95.toFixed(1)} (${s.fps.toFixed(0)} fps; the viewer is in an iframe)` : `cost p50 ${s.cost50.toFixed(1).padStart(5)} ms p95 ${s.cost95.toFixed(1).padStart(5)} (cpu ${s.cpu50.toFixed(1)} + gpu ${s.gpu50.toFixed(1)})`;
for (const [A, paper, zoo, from, to] of SIZES) {
  const cases: [string, (b: string) => string, number, number][] = [];
  if (ONLY.includes("3d") && A <= 56) cases.push(["3d", (b) => `${b}3d/${paper}/?embed=1`, 1000, 360]);
  if (ONLY.includes("zoo")) cases.push(["zoo", (b) => `${b}3d/zoo/${zoo}/?embed=1`, 1000, 360]);
  if (ONLY.includes("morph")) cases.push(["morph", (b) => `${b}morph?from=${from}&to=${to}`, 1000, 700]);
  if (ONLY.includes("page") && A === 56) cases.push(["page", (b) => `${b}#nuc-26-30`, 1600, 900]);
  for (const [kind, url, w, h] of cases) {
    const settle = kind === "page" ? 4500 : 1500;   // the poster page loads its panel and the viewer after the page
    const s = await measure(kind === "page" ? url(BASE) : withRung(url(BASE)), w, h, settle);
    const old = VS ? await measure(url(VS), w, h, settle) : undefined;
    rows.push({ A, kind, ...s, old });
    console.log(`A=${String(A).padStart(3)} ${kind.padEnd(5)} ${old ? "new " : ""}${line(s)}${old ? `  | old ${line(old)}` : `  = up to ${(1000 / s.cost50).toFixed(0)} fps`}`);
  }
}
} finally { await browser.close(); }
const out = flag("--json");
if (out) writeFileSync(out, JSON.stringify(rows, null, 1));
