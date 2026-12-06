#!/usr/bin/env bun
// Validate the demos end to end in a real browser, driven over the Chrome DevTools Protocol (no extra packages):
// every engine the page offers, on the same inputs and weights, with the GPU flags on and off; missing weights;
// a GPU lost mid-session; repeated decisions; a 390 px phone viewport and a desktop one; keyboard-only operation.
// Writes evidence/<date>-<host>-demos.json and prints a results matrix. Demo runs are validation, not the evidence
// of test.ts, and never enter proto/ledger.json.
//
//   bun proto/mayaz.ilk/web/validate.ts [--browser chromium] [--ssh HOST] [--quick] [--no-save]
//
// --ssh HOST runs the browser on HOST (it must have the browser; nothing is installed), with the page served from
// here through an SSH reverse tunnel, so it is still a localhost (secure) origin there.
import { mkdtempSync, rmSync, writeFileSync, mkdirSync, readFileSync, existsSync } from "node:fs";
import { tmpdir, hostname, platform, arch, release, cpus, loadavg } from "node:os";
import { join } from "node:path";
import { serve } from "./serve.ts";

const args = process.argv.slice(2);
const opt = (k: string) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : undefined; };
const browser = opt("--browser") ?? process.env.MAYAZ_BROWSER ?? "chromium";
const sshHost = opt("--ssh");
const quick = args.includes("--quick");
const GPU_FLAGS = ["--enable-unsafe-webgpu", "--enable-features=Vulkan", "--use-angle=vulkan", "--enable-webgpu-developer-features"];
const text = JSON.parse(readFileSync(join(import.meta.dir, "fixtures/text.json"), "utf8"));
const server = serve(0);
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));
const sh = (cmd: string[]) => Bun.spawnSync(cmd).stdout.toString().trim();
const remote = (c: string) => (sshHost ? sh(["ssh", sshHost, c]) : sh(["sh", "-c", c]));

// ---- a minimal CDP client
class CDP {
  ws!: WebSocket; id = 0; pending = new Map<number, any>();
  static async open(url: string) {
    const c = new CDP();
    c.ws = new WebSocket(url);
    await new Promise((ok, bad) => { c.ws.onopen = ok; c.ws.onerror = bad; });
    c.ws.onmessage = (ev) => {
      const m = JSON.parse(String(ev.data));
      const p = m.id && c.pending.get(m.id);
      if (p) { c.pending.delete(m.id); m.error ? p.bad(new Error(`${m.error.message} ${m.error.data ?? ""}`)) : p.ok(m.result); }
    };
    return c;
  }
  send(method: string, params: any = {}, sessionId?: string): Promise<any> {
    const id = ++this.id;
    this.ws.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
    return new Promise((ok, bad) => this.pending.set(id, { ok, bad }));
  }
}

async function launch(flags: string[]) {
  const port = 9300 + Math.floor(Math.random() * 500);
  const tag = `mayaz-validate-${process.pid}-${port}`;
  const bflags = ["--headless=new", "--no-first-run", "--no-default-browser-check", "--disable-extensions",
    `--remote-debugging-port=${port}`, ...flags, "about:blank"];
  let proc, profile = "";
  if (sshHost) {
    const cmd = `P=$(mktemp -d /tmp/${tag}.XXXX); exec ${browser} --user-data-dir=$P ${bflags.join(" ")}`;
    proc = Bun.spawn(["ssh", "-o", "ExitOnForwardFailure=yes", "-R", `${server.port}:127.0.0.1:${server.port}`,
      "-L", `${port}:127.0.0.1:${port}`, sshHost, cmd], { stdout: "ignore", stderr: "ignore" });
  } else {
    profile = mkdtempSync(join(tmpdir(), "mayaz-validate-"));
    proc = Bun.spawn([browser, `--user-data-dir=${profile}`, ...bflags], { stdout: "ignore", stderr: "ignore" });
  }
  let ver: any;
  for (let i = 0; i < 100 && !ver; i++) {
    await sleep(200);
    try { ver = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch {}
  }
  if (!ver) throw new Error("the browser's DevTools endpoint did not come up");
  const cdp = await CDP.open(ver.webSocketDebuggerUrl);
  return {
    cdp, version: ver.Browser,
    async close() {
      try { await cdp.send("Browser.close"); } catch {}
      proc.kill();
      await proc.exited;
      if (sshHost) sh(["ssh", sshHost, `pkill -f ${tag}; rm -rf /tmp/${tag}.*`]);
      else rmSync(profile, { recursive: true, force: true });
    },
  };
}

async function page(cdp: CDP, url: string, width: number, height: number) {
  const { targetId } = await cdp.send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await cdp.send("Target.attachToTarget", { targetId, flatten: true });
  const s = (m: string, p: any = {}) => cdp.send(m, p, sessionId);
  await s("Runtime.enable");
  await s("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: width < 600 });
  await s("Page.navigate", { url });
  const ev = async (expression: string) => {
    const r = await s("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description ?? r.exceptionDetails.text);
    return r.result.value;
  };
  const key = async (k: string, code: string, vk: number, shift = false) => {
    const m = shift ? 8 : 0;
    await s("Input.dispatchKeyEvent", { type: "keyDown", key: k, code, windowsVirtualKeyCode: vk, modifiers: m, ...(k === "Enter" ? { text: "\r" } : {}) });
    await s("Input.dispatchKeyEvent", { type: "keyUp", key: k, code, windowsVirtualKeyCode: vk, modifiers: m });
  };
  const until = async (expression: string, ms = 240_000) => {
    const t0 = Date.now();
    for (;;) {
      const v = await ev(expression).catch(() => null);
      if (v) return v;
      if (Date.now() - t0 > ms) throw new Error(`timeout waiting for ${expression.slice(0, 80)}`);
      await sleep(200);
    }
  };
  return { ev, key, until, close: () => cdp.send("Target.closeTarget", { targetId }) };
}

const READY = `(() => { const s = document.querySelector(".status"); const e = s?.querySelector(".err")?.textContent;
  return e ? { error: e, status: s.textContent } : /Ready in/.test(s?.textContent ?? "") ? { status: s.textContent } : null; })()`;
const INFO = `(() => { const i = mayazPanel.model.info; return { engine: i.engine, adapter: i.build.adapter ?? null,
  selfCheck: i.build.selfCheck ?? null, code: i.build.wasm ?? { file: i.build.kernels.file, sha256: i.build.kernels.sha256, verified: i.build.kernels.verified },
  timings: i.timings, memory: i.memory, weights: i.assets.weights.sha256 }; })()`;
const noOverflow = `document.documentElement.scrollWidth <= innerWidth`;

// one demo page on one engine request: load, correctness on the fixtures through the page's own model, repeated
// decisions, keyboard, layout. Returns a row of the matrix.
async function scenario(b: any, name: string, demo: string, engine: string, width: number, extra = "") {
  const url = `http://127.0.0.1:${server.port}/mayaz.ilk/web/${demo}?engine=${engine}${extra}`;
  const p = await page(b.cdp, url, width, 844);
  const row: any = { name, demo, requested: engine, width, url: url.replace(/:\d+\//, ":PORT/") };
  const t0 = Date.now();
  try {
    const ready = await p.until(READY);
    row.readyS = (Date.now() - t0) / 1000;
    row.status = ready.status;
    if (ready.error) { row.error = ready.error; return row; }
    Object.assign(row, await p.ev(INFO));
    // correctness: the fixture decisions through the demo's loaded model (its worker), against onnxruntime
    const ds = quick ? text.decide.slice(0, 2) : text.decide;
    const got = await p.ev(`(async () => { const out = []; for (const d of ${JSON.stringify(ds)})
      out.push(await mayazPanel.model.decide(d.type, d.state, d.question, d.options)); return out; })()`);
    let maxP = 0, wrong = 0;
    got.forEach((r: any, i: number) => {
      Object.values(r.probabilities).forEach((pp: any, j) => { maxP = Math.max(maxP, Math.abs(pp - ds[i].probabilities[j])); });
      if (r.choice !== ds[i].choice) wrong++;
    });
    row.correct = { decisions: ds.length, maxAbsProb: maxP, wrongChoice: wrong, pass: maxP <= 2e-4 && wrong === 0, engines: [...new Set(got.map((r: any) => r.engine))] };
    row.probabilities = got.map((r: any) => r.probabilities);
    // repeated decisions on the loaded model, as the page makes them (worker round trip included)
    const d = text.decide[0];
    const ms = await p.ev(`(async () => { const t = []; for (let i = 0; i < ${quick ? 3 : 7}; i++) {
      const s = performance.now(); await mayazPanel.model.decide(${JSON.stringify(d.type)}, ${JSON.stringify(d.state)},
      ${JSON.stringify(d.question)}, ${JSON.stringify(d.options)}); t.push(performance.now() - s); } return t; })()`);
    row.warm = { item: d.question.slice(0, 40), passes: d.rows.length, firstMs: +ms[0].toFixed(1),
      medianMs: +[...ms].sort((a: number, b: number) => a - b)[ms.length >> 1].toFixed(1) };
    // keyboard: Tab from the top until the submit button has focus, then Enter, and the result appears
    await p.ev(`document.activeElement?.blur(); window.scrollTo(0, 0); document.body.focus()`);
    const order: string[] = [];
    for (let i = 0; i < 20; i++) {
      await p.key("Tab", "Tab", 9);
      const a = await p.ev(`(() => { const a = document.activeElement; return a.id || a.tagName.toLowerCase(); })()`);
      order.push(a);
      if (a === "go") break;
    }
    await p.ev(demo === "decide.html" ? `document.getElementById("result").textContent = ""` : `document.getElementById("progress").textContent = ""`);
    if (order.at(-1) === "go") await p.key("Enter", "Enter", 13);
    const after = await p.until(demo === "decide.html" ? `document.querySelector("#result h2")?.textContent` :
      `/Routed \\d+ ticket/.test(document.getElementById("progress").textContent) && document.getElementById("progress").textContent`, 120_000).catch(() => null);
    row.keyboard = { tabOrder: order, reachedSubmit: order.at(-1) === "go", enterRan: Boolean(after), result: after };
    const visible = await p.ev(`(() => { const r = document.activeElement.getBoundingClientRect(); return r.width > 0 && r.height > 0; })()`);
    row.keyboard.focusVisible = visible;
    row.layout = { noHorizontalOverflow: await p.ev(noOverflow), scrollWidth: await p.ev("document.documentElement.scrollWidth") };
  } catch (e: any) {
    row.error = row.error ?? `driver: ${e.message}`;
  } finally {
    await p.close().catch(() => {});
  }
  return row;
}

async function lossScenario(b: any, demo: string) {
  const url = `http://127.0.0.1:${server.port}/mayaz.ilk/web/${demo}?engine=webgpu`;
  const p = await page(b.cdp, url, 1280, 844);
  const row: any = { name: "GPU lost mid-session (fallback on)", demo, requested: "webgpu", width: 1280 };
  try {
    const r = await p.until(READY);
    if (r.error) { row.error = r.error; return row; }
    const d = text.decide[0];
    const call = `mayazPanel.model.decide(${JSON.stringify(d.type)}, ${JSON.stringify(d.state)}, ${JSON.stringify(d.question)}, ${JSON.stringify(d.options)})`;
    const a = await p.ev(`${call}.then((r) => r.engine)`);
    await p.ev(`mayazPanel.model.loseDevice()`);
    const after = await p.ev(`${call}.then((r) => ({ engine: r.engine, choice: r.choice, probabilities: r.probabilities }))`);
    const status = await p.ev(`document.querySelector(".status").textContent`);
    const maxP = Math.max(...Object.values(after.probabilities).map((x: any, j) => Math.abs(x - d.probabilities[j])));
    Object.assign(row, { before: a, after: after.engine, statusAfter: status, correctAfter: maxP <= 2e-4 && after.choice === d.choice,
      pass: a === "webgpu" && after.engine.startsWith("wasm") && /lost/.test(status) && maxP <= 2e-4 });
  } catch (e: any) { row.error = `driver: ${e.message}`; }
  finally { await p.close().catch(() => {}); }
  return row;
}

// ---- the matrix
const host = sshHost ? remote("hostname") : hostname();
const hostInfo = sshHost
  ? { hostname: host, os: remote("uname -srm"), gpu: remote("nvidia-smi -L 2>/dev/null || true"), model: remote("cat /proc/device-tree/model 2>/dev/null | tr -d '\\0'") }
  : { hostname: host, os: `${platform()} ${release()} ${arch()}`, cpu: cpus()[0]?.model, cores: cpus().length,
      model: existsSync("/proc/device-tree/model") ? readFileSync("/proc/device-tree/model", "utf8").replace(/\0/g, "") : "" };
const out: any = { started: new Date().toISOString(), host: hostInfo, runner: { browser, ssh: sshHost ?? null, quick, loadavgStart: loadavg() }, configs: [] };
const configs = [
  { label: "GPU flags", flags: GPU_FLAGS },
  { label: "no flags (browser defaults)", flags: [] },
];
out.pass = true;
for (const c of configs) {
  const b = await launch(c.flags);
  const cfg: any = { label: c.label, flags: c.flags, browser: b.version, rows: [] };
  out.configs.push(cfg);
  console.log(`\n== ${b.version} · ${c.label}${sshHost ? ` · on ${sshHost}` : ""}`);
  const runs: [string, string, string, number, string?][] = [
    ["decide, auto, phone", "decide.html", "auto", 390],
    ["decide, wasm, phone", "decide.html", "wasm", 390],
    ["decide, wasm-simd128, desktop", "decide.html", "wasm-simd128", 1280],
    ["decide, webgpu, desktop", "decide.html", "webgpu", 1280],
    ["triage, auto, phone", "triage.html", "auto", 390],
    ["triage, webgpu, desktop", "triage.html", "webgpu", 1280],
    ["decide, missing weights", "decide.html", "auto", 390, "&weights=../../golden/missing.f32"],
  ];
  for (const [name, demo, engine, width, extra] of runs) {
    const row = await scenario(b, name, demo, engine, width, extra ?? "");
    // pass: the expected error shown with its URL, or a correct, keyboard-operable, non-overflowing page
    row.pass = extra?.includes("missing")
      ? Boolean(row.error?.startsWith("asset-missing") && row.status?.includes("missing.f32"))
      : Boolean(!row.error && row.correct?.pass && row.keyboard?.reachedSubmit && row.keyboard?.enterRan && row.keyboard?.focusVisible &&
          row.layout?.noHorizontalOverflow && (row.requested === "auto" || row.engine.actual === row.requested || row.engine.fallback.length));
    cfg.rows.push(row);
    const adapter = row.adapter ? ` [${row.adapter.description || row.adapter.vendor}${row.adapter.fallbackAdapter ? ", software" : ""}]` : "";
    console.log(`${row.pass ? "PASS" : "FAIL"} ${name.padEnd(30)} → ${row.engine?.actual ?? "-"}${adapter} ` +
      (row.error ? `error shown: ${row.error.slice(0, 160)}` :
        `ready ${row.readyS?.toFixed(1)} s · correct ${row.correct?.pass} (max |dp| ${row.correct?.maxAbsProb.toExponential(1)}) · ` +
        `warm ${row.warm?.medianMs} ms · keyboard ${row.keyboard?.reachedSubmit && row.keyboard?.enterRan} · no overflow ${row.layout?.noHorizontalOverflow}` +
        (row.engine?.fallback?.length ? ` · skipped ${row.engine.fallback.map((f: any) => `${f.engine}: ${f.reason}`).join("; ").slice(0, 140)}` : "")));
  }
  const gpuRow = cfg.rows.find((r: any) => r.requested === "webgpu" && r.engine?.actual === "webgpu");
  if (gpuRow) {
    const row = await lossScenario(b, "decide.html");
    cfg.rows.push(row);
    console.log(`${row.pass ? "PASS" : "FAIL"} ${row.name.padEnd(30)} → ${row.before ?? "-"} then ${row.after ?? "-"} · pass ${row.pass}${row.error ? ` ERROR ${row.error}` : ""}`);
  }
  // the same inputs and weights on every engine that ran: largest probability difference between engines
  const done = cfg.rows.filter((r: any) => r.probabilities && r.demo === "decide.html");
  let cross = 0;
  for (const a of done) for (const b2 of done) a.probabilities.forEach((pa: any, i: number) =>
    Object.keys(pa).forEach((k) => { cross = Math.max(cross, Math.abs(pa[k] - (b2.probabilities[i]?.[k] ?? pa[k]))); }));
  cfg.crossEngineMaxAbsProb = cross;
  cfg.enginesCompared = [...new Set(done.map((r: any) => r.engine.actual))];
  console.log(`cross-engine (same inputs, same weights): ${cfg.enginesCompared.join(", ")} · max |dp| ${cross.toExponential(2)}`);
  for (const r of cfg.rows) { delete r.probabilities; out.pass &&= r.pass; }
  await b.close();
}
server.stop(true);
out.finished = new Date().toISOString();
out.runner.loadavgEnd = loadavg();
if (!args.includes("--no-save")) {
  const dir = join(import.meta.dir, "evidence");
  mkdirSync(dir, { recursive: true });
  const name = `${out.started.slice(0, 10)}-${host}-${browser.split("/").pop()}-demos${quick ? "-quick" : ""}.json`;
  writeFileSync(join(dir, name), JSON.stringify(out, null, 1) + "\n");
  console.log(`\nsaved proto/mayaz.ilk/web/evidence/${name}`);
}
console.log(out.pass ? "ALL PASS" : "FAILED");
process.exit(out.pass ? 0 : 1);
