// The browser evidence run (README: tests). Opened by test.ts in a real browser, or by hand:
//   http://localhost:PORT/mayaz.ilk/web/test.html[?engines=wasm,wasm-simd128][&quick=1]
// Writes a report object to window.mayazReport and, when served by test.ts, POSTs it to /__report.
import { load, loadInWorker, features, MayazError } from "./src/mayaz.js";

export const TOL = { logits: { abs: 1e-4, rel: 0 }, probs: { abs: 2e-4 } };
const q = new URLSearchParams(location.search);
const ENGINES = (q.get("engines") ?? "wasm,wasm-simd128").split(",");
const QUICK = q.has("quick");
const out = document.getElementById("log");
const log = (s) => { out.textContent += s + "\n"; console.log(s); };

const getJSON = async (u) => (await fetch(u)).json();
const items = (await (await fetch("../../golden/items.jsonl")).text()).trim().split("\n").map((l) => JSON.parse(l));
const text = await getJSON("fixtures/text.json");
const eq = (a, b) => a.length === b.length && a.every((x, i) => x === b[i]);
const argmax = (a) => a.reduce((m, x, i) => (x > a[m] ? i : m), 0);
const median = (a) => [...a].sort((x, y) => x - y)[a.length >> 1];

function compare(z, ref, tol) {
  let maxerr = 0, worst = -Infinity;
  ref.forEach((r, i) => {
    const e = Math.abs(z[i] - r);
    maxerr = Math.max(maxerr, e);
    worst = Math.max(worst, e - (tol.abs + (tol.rel ?? 0) * Math.abs(r)));
  });
  return { maxerr, ok: worst <= 0 && z.every(Number.isFinite), flip: argmax(Array.from(z)) !== argmax(ref) };
}

function sameRow(a, b) {
  return ["input_ids", "position_ids", "segment_ids", "opt_start", "opt_end"].every((k) => eq(a[k], b[k])) &&
    a.q_start === b.q_start && a.q_end === b.q_end;
}

const checks = [];
function check(name, cases, fails, extra = {}) {
  const c = { name, cases, fails: fails.slice(0, 5), nfails: fails.length, pass: fails.length === 0, ...extra };
  checks.push(c);
  log(`${c.pass ? "PASS" : "FAIL"}  ${name}: ${cases} cases${extra.maxerr != null ? ` · max |d| ${extra.maxerr.toExponential(2)}` : ""}` +
    `${extra.flips != null ? ` · argmax flips ${extra.flips}` : ""}${fails.length ? ` · ${fails.length} failures: ${fails.slice(0, 2).join("; ")}` : ""}`);
}

function goldenRun(m, label, runs, poison) {
  let maxerr = 0, flips = 0;
  const fails = [];
  for (const [prev, it] of runs) {
    if (prev) m.logits(prev);
    if (poison) m.poison();
    const r = compare(m.logits(it), it.logits, TOL.logits);
    maxerr = Math.max(maxerr, r.maxerr);
    flips += r.flip;
    if (!r.ok || r.flip) fails.push(`${prev?.id ?? "-"} then ${it.id}: ${r.maxerr.toExponential(2)}${r.flip ? " (flip)" : ""}`);
  }
  check(label, runs.length, fails, { maxerr, flips, tol: TOL.logits });
}

const report = { started: new Date().toISOString(), tolerances: TOL, quick: QUICK, engines: {}, checks };
try {
  const ua = navigator.userAgentData;
  report.browser = {
    userAgent: navigator.userAgent, hardwareConcurrency: navigator.hardwareConcurrency,
    deviceMemory: navigator.deviceMemory ?? null, crossOriginIsolated, isSecureContext, features: features(),
    uaData: ua ? await ua.getHighEntropyValues(["platform", "platformVersion", "architecture", "bitness", "model", "fullVersionList"]) : null,
  };
  for (const engine of ENGINES) {
    log(`== engine ${engine}`);
    const m = await load({ engine });
    report.engines[engine] = { info: m.info };
    log(`loaded: actual ${m.info.engine.actual}, wasm ${m.info.build.wasm.sha256?.slice(0, 16)}, ` +
      `weights verified ${m.info.assets.weights.verified}, ${m.info.timings.loadMs.toFixed(0)} ms`);
    const P = (s) => `${engine}: ${s}`;
    check(P("engine is the one requested"), 1, m.info.engine.actual === engine ? [] : [`got ${m.info.engine.actual}`]);
    check(P("assets and wasm match the manifest and build.json"), 4,
      ["weights", "tokenizer", "temperatures"].filter((k) => !m.info.assets[k].verified).concat(m.info.build.wasm.verified ? [] : ["wasm"]));
    // tokenizer and renderer parity with the Python reference (exact ids)
    const tf = text.tokenize.filter((c) => !eq(m.tokenize(c.text), c.ids)).map((c) => JSON.stringify(c.text.slice(0, 30)));
    check(P("tokenizer parity (fixtures/text.json)"), text.tokenize.length, tf);
    const rf = items.filter((it) => !sameRow(m.render(it.item), it)).map((it) => it.id);
    check(P("render parity (golden items: ids, positions, segments, spans)"), items.length, rf);
    // the primitive against onnxruntime fp32 logits, as spec.ilk's decide evidence
    goldenRun(m, P("golden"), items.map((it) => [null, it]), false);
    goldenRun(m, P("golden-poisoned"), items.map((it) => [null, it]), true);
    if (!QUICK) goldenRun(m, P("pairs"), items.flatMap((a) => items.filter((b) => b !== a).map((b) => [a, b])), false);
    // calibrated probabilities on the golden rows
    {
      let maxerr = 0;
      const fails = [];
      for (const it of items) {
        const z = Array.from(m.logits(it));
        const t = it.temperature;
        const mx = Math.max(...z.map((x) => x / t));
        const e = z.map((x) => Math.exp(x / t - mx));
        const s = e.reduce((a, b) => a + b, 0);
        const c = compare(e.map((x) => x / s), it.probs, TOL.probs);
        maxerr = Math.max(maxerr, c.maxerr);
        if (!c.ok) fails.push(`${it.id}: ${c.maxerr.toExponential(2)}`);
      }
      check(P("golden probabilities at the calibrated temperature"), items.length, fails, { maxerr, tol: TOL.probs });
    }
    // text decisions end to end: render, logits per pass, tournament, probabilities
    {
      let maxL = 0, maxP = 0;
      const fails = [];
      for (const d of text.decide) {
        for (const row of d.rows) {
          const c = compare(m.logits(row), row.logits, TOL.logits);
          maxL = Math.max(maxL, c.maxerr);
          if (!c.ok || c.flip) fails.push(`${d.question.slice(0, 20)} logits ${c.maxerr.toExponential(2)}`);
        }
        const r = m.decide(d.type, d.state, d.question, d.options);
        const c = compare(Object.values(r.probabilities), d.probabilities, TOL.probs);
        maxP = Math.max(maxP, c.maxerr);
        if (!c.ok || r.choice !== d.choice) fails.push(`${d.question.slice(0, 20)}: probs ${c.maxerr.toExponential(2)}, choice ${r.choice} vs ${d.choice}`);
        if (r.passes !== d.rows.length) fails.push(`${d.question.slice(0, 20)}: ${r.passes} passes, reference ${d.rows.length}`);
      }
      check(P("text decisions (render + logits + tournament + probabilities)"), text.decide.length, fails,
        { maxerr: maxP, maxLogit: maxL, tol: TOL });
    }
    // rendered rows of the text decisions, token for token
    {
      const { optionText } = await import("./src/render.js");
      const fails = [];
      for (const d of text.decide) for (const row of d.rows) {
        const by = Object.fromEntries(d.options.map(([k, desc]) => [k, { key: k, text: optionText(d.type, k, desc) }]));
        const r = m.render({ type: d.type, state: d.state, question: d.question, options: row.keys.map((k) => by[k]) });
        if (!sameRow(r, row)) fails.push(d.question.slice(0, 30));
      }
      check(P("text render parity (every pass of every text decision)"), text.decide.reduce((a, d) => a + d.rows.length, 0), fails);
    }
    // warm latency, median of 9, the spec's budget items (measurements, not checks)
    const lat = {};
    for (const id of ["synthetic/004", "synthetic/012", "synthetic/020"]) {
      const it = items.find((x) => x.id === id);
      if (!it) continue;
      m.logits(it);
      const ts = [];
      for (let i = 0; i < 9; i++) { const t = performance.now(); m.logits(it); ts.push(performance.now() - t); }
      lat[`${id} (${it.n} tokens)`] = +median(ts).toFixed(2);
    }
    report.engines[engine].warmMs = lat;
    log(`warm ms: ${JSON.stringify(lat)}`);
    // reuse and release
    m.close();
    let closedErr = null;
    try { m.decide("noul", "x", "y?", ["true", "false"]); } catch (e) { closedErr = e.code; }
    check(P("close releases the handle; later calls fail with 'closed'"), 1, closedErr === "closed" ? [] : [`got ${closedErr}`]);
  }
  // failures that must be clear
  const expectErr = async (name, opts, code) => {
    let got = null, msg = "";
    try { (await load(opts)).close(); } catch (e) { got = e instanceof MayazError ? e.code : e.message; msg = e.message; }
    check(name, 1, got === code ? [] : [`got ${got}`], { message: msg });
  };
  await expectErr("missing weights fail with asset-missing", { assets: { weights: "../../golden/nope.f32" } }, "asset-missing");
  await expectErr("wrong temperatures fail with asset-mismatch", { assets: { temperatures: new TextEncoder().encode("{}") } }, "asset-mismatch");
  await expectErr("an unavailable engine fails with engine-unavailable", { engine: "webgpu" }, "engine-unavailable");
  {
    const m = await load({ engine: "webgpu", fallback: true });
    const fb = m.info.engine;
    check("requested webgpu with fallback: runs on wasm and reports why", 1,
      fb.actual.startsWith("wasm") && fb.fallback.some((f) => f.engine === "webgpu") ? [] : [JSON.stringify(fb)],
      { engineInfo: fb });
    const d = text.decide[0];
    const a = m.decide(d.type, d.state, d.question, d.options);
    m.close();
    // the worker: same result, page thread free
    const w = await loadInWorker({ engine: fb.actual });
    const b = await w.decide(d.type, d.state, d.question, d.options);
    await w.close();
    check("worker gives the same decision as the page thread", 1,
      JSON.stringify(a.probabilities) === JSON.stringify(b.probabilities) ? [] : ["probabilities differ"]);
  }
} catch (e) {
  check("run completed", 1, [`${e.name}: ${e.message}`]);
  console.error(e);
}
report.finished = new Date().toISOString();
report.pass = checks.every((c) => c.pass);
log(`\n${report.pass ? "ALL PASS" : "FAILED"}: ${checks.filter((c) => c.pass).length}/${checks.length} checks`);
window.mayazReport = report;
fetch("/__report", { method: "POST", body: JSON.stringify(report) }).catch(() => {});
