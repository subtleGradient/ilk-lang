// Shared parts of the demos: the model in a worker, a status panel (progress, engine, fallback, errors), and
// probability tables. User text only ever reaches the page through textContent.
import { loadInWorker, KNOWN } from "./src/mayaz.js";

export const el = (tag, props = {}, ...kids) => {
  const e = Object.assign(document.createElement(tag), props);
  for (const k of kids) e.append(k);
  return e;
};
const mb = (n) => `${(n / 1e6).toFixed(1)} MB`;
const params = new URLSearchParams(location.search);
// ?selftest=1: demos.ts drives the page and collects what it shows; ?weights=URL overrides the weights asset;
// ?engine=NAME preselects an engine (validate.ts); the panel is globalThis.mayazPanel, for drivers and the console
export const SELFTEST = params.has("selftest");
export const report = (r) => fetch("/__report", { method: "POST", body: JSON.stringify(r) }).catch(() => {});

// panel: a container element. onChange(model | null) is called whenever the model is (re)loaded or lost.
export function modelPanel(panel, onChange) {
  const select = el("select", { id: "engine" });
  for (const e of ["auto", ...KNOWN]) select.append(el("option", { value: e, textContent: e }));
  if (KNOWN.includes(params.get("engine"))) select.value = params.get("engine");
  const progress = el("progress", { max: 1, value: 0 });
  const line = el("div", { textContent: "Loading the model…" });
  const err = el("div", { className: "err", role: "alert" });
  panel.className = "status";
  panel.setAttribute("aria-live", "polite");
  panel.append(el("div", { className: "row" },
    el("div", {}, el("label", { htmlFor: "engine", textContent: "Engine" }), select)), progress, line, err);
  let model = null;
  async function start() {
    select.disabled = true;
    err.textContent = "";
    if (model) { onChange(null); await model.close(); model = null; }
    progress.hidden = false;
    progress.removeAttribute("value");
    line.textContent = "Loading the model…";
    try {
      const t0 = performance.now();
      model = await loadInWorker({ engine: select.value, fallback: true,
        ...(params.get("weights") ? { assets: { weights: params.get("weights") } } : {}), onProgress: ({ stage, loaded, total }) => {
        if (total) { progress.max = total; progress.value = loaded; }
        line.textContent = stage === "open" ? `Packing weights in the engine… ${mb(loaded)} of ${mb(total)}`
          : `Fetching ${stage}… ${mb(loaded)}${total ? ` of ${mb(total)}` : ""}`;
      } });
      progress.hidden = true;
      const ready = `Ready in ${((performance.now() - t0) / 1000).toFixed(1)} s`;
      const show = () => {
        const i = model.info, gpu = i.build.adapter;
        const fb = i.engine.fallback.map((f) => `${f.engine}: ${f.reason}`).join("; ");
        line.textContent = `${ready} · engine ${i.engine.actual}` +
          (gpu ? ` on ${gpu.description || gpu.vendor || "an unnamed adapter"}${gpu.fallbackAdapter ? " (software adapter: CPU work)" : ""}` +
            `, self-check ${i.build.selfCheck?.pass ? "passed" : "not run"}` : "") +
          ` (requested ${i.engine.requested})${fb ? ` · skipped ${fb}` : ""} · ${i.model}, weights ` +
          `${i.assets.weights.verified ? "verified" : "UNVERIFIED"} (sha256 ${i.assets.weights.sha256?.slice(0, 12) ?? "n/a"}…)` +
          (i.memory.wasmBytes ? ` · ${mb(i.memory.wasmBytes)} Wasm memory` : ` · ${mb(i.memory.gpuBytes)} GPU buffers`);
      };
      show();
      // a GPU lost mid-session moves the model to Wasm (fallback is on): the panel follows the next decision
      const decide = model.decide;
      model.decide = async (...a) => { const r = await decide(...a); if (r.engine !== line.dataset.engine) { line.dataset.engine = r.engine; show(); } return r; };
      line.dataset.engine = model.info.engine.actual;
      onChange(model);
    } catch (e) {
      progress.hidden = true;
      line.textContent = "The model is not loaded.";
      err.textContent = `${e.code ?? "error"}: ${e.message}`;
      onChange(null, e);
    } finally {
      select.disabled = false;
    }
  }
  select.addEventListener("change", start);
  start();
  const api = { get model() { return model; }, showError: (e) => { err.textContent = `${e.code ?? "error"}: ${e.message}`; } };
  globalThis.mayazPanel = api;
  return api;
}

export function probTable(probabilities, labels = {}) {
  const t = el("table", { className: "probs" });
  t.append(el("caption", { className: "note", textContent: "Probabilities, highest first" }));
  const head = el("tr", {}, el("th", { scope: "col", textContent: "Option" }), el("th", { scope: "col", textContent: "p", className: "num" }),
    el("th", { scope: "col", className: "barcell", textContent: "" }));
  t.append(el("thead", {}, head));
  const body = el("tbody");
  for (const [k, p] of Object.entries(probabilities).sort((a, b) => b[1] - a[1])) {
    const bar = el("div", { className: "bar" });
    bar.style.width = `${(p * 100).toFixed(1)}%`;
    bar.setAttribute("aria-hidden", "true");
    body.append(el("tr", {}, el("td", { textContent: labels[k] ?? k }), el("td", { className: "num", textContent: p.toFixed(3) }),
      el("td", { className: "barcell" }, bar)));
  }
  t.append(body);
  return t;
}

// uncertainty in words: confidence, the gap to the runner-up, normalised entropy
export function uncertainty(r) {
  return `confidence ${(r.confidence * 100).toFixed(0)}% · margin over the runner-up ${(r.margin * 100).toFixed(0)} points` +
    ` · normalised entropy ${r.entropy.toFixed(2)} (0 = certain, 1 = uniform) · ${r.tokens} tokens, ${r.passes} pass` +
    `${r.passes > 1 ? "es" : ""}, ${r.ms.toFixed(0)} ms on ${r.engine}`;
}
