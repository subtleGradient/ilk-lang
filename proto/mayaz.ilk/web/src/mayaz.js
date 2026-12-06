// Mayaz in the browser: the package's C99 tier compiled to WebAssembly, the ported renderer and tokenizer, and the
// calibrated softmax and tournament. Contract: ../README.md. Everything runs in the page (or its worker); the only
// network traffic is fetching the assets named by the manifest.
//
//   import { load } from "./mayaz.js";                     // in this thread
//   import { loadInWorker } from "./mayaz.js";             // in a module worker: same methods, page stays responsive
//   const m = await load({ engine: "auto", onProgress: (p) => ... });
//   m.info                                                 // engine requested/actual/fallback, build and asset identity
//   await m.decide("choice", state, question, [["billing", "charges, refunds"], ["technical"]])
//   await m.logits(row)                                    // a rendered row (golden/items.jsonl shape) -> Float32Array
//   m.close()
// decide, logits and poison return promises on every engine (webgpu reads its results back asynchronously).
import { TextEncoder, optionText, renderItem } from "./render.js";

export const VERSION = "mayaz-web 1";
const MAXL = 1536, MAXK = 64, NV = 50368, MAXP = 512;
export const DIRECT_MAX = 64;
// "auto" tries these in order; an engine joins this list only with browser evidence of its own (README: evidence).
// webgpu leads: where a real (not software) adapter passes the load-time self-check. On gold it matched wasm-simd128
// at 23 tokens and was 2.4x faster at 71 and 10x at 565 (evidence/2026-12-06-gold-chromium-wasm+wasm-simd128+webgpu.json).
export const AUTO = ["webgpu", "wasm-simd128", "wasm"];
export const KNOWN = ["wasm-simd128", "wasm", "webgpu"];
const SIMD_PROBE = new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0, 1, 5, 1, 96, 0, 1, 123, 3, 2, 1, 0, 10, 10, 1, 8, 0, 65,
  0, 253, 15, 253, 98, 11]);

export class MayazError extends Error {
  // code: asset-missing · asset-mismatch · engine-unavailable · bad-input · refused · closed · out-of-memory ·
  //       device-lost (webgpu, no fallback allowed) · engine-failed (the GPU reported an error during a decision)
  constructor(code, message, detail) {
    super(message);
    this.name = "MayazError";
    this.code = code;
    this.detail = detail;
  }
}

// ---- probabilities (ports of mayaz/runtime.py and mayaz/model/tournament.py)
export function softmax(z, t = 1) {
  let m = -Infinity;
  for (const x of z) m = Math.max(m, x / t);
  const e = Array.from(z, (x) => Math.exp(x / t - m));
  const s = e.reduce((a, b) => a + b, 0);
  return e.map((x) => x / s);
}

export function bucket(k) {
  if (k < 2) throw new MayazError("bad-input", `need at least 2 options, got ${k}`);
  return k === 2 ? "2" : k <= 5 ? "3-5" : k <= 20 ? "6-20" : "21+";
}

export function temperatureFor(temps, qtype, k) {
  const b = bucket(k);
  return temps.by_key[`${qtype}|${b}`] ?? temps.by_bucket[b] ?? temps.global;
}

// score(keys) -> probabilities (or a promise of them); the tournament is async either way
export async function tournament(keys, score, directMax = DIRECT_MAX, chunk = 32, keep = 4, eps = 1e-3) {
  const k = keys.length;
  if (k <= directMax) return await score(keys);
  const n = Math.ceil(k / chunk);
  const first = new Float64Array(k);
  const finalists = [];
  for (let j = 0; j < n; j++) {
    const idx = [];
    for (let i = j; i < k; i += n) idx.push(i);
    const p = await score(idx.map((i) => keys[i]));
    idx.forEach((i, t) => { first[i] = p[t] / n; });
    const order = [...p.keys()].sort((a, b) => p[b] - p[a] || a - b);  // stable descending, as numpy's argsort
    finalists.push(...order.slice(0, keep).map((t) => idx[t]));
  }
  finalists.sort((a, b) => a - b);
  const pf = await tournament(finalists.map((i) => keys[i]), score, directMax, chunk, keep, eps);
  const fin = new Set(finalists);
  let mass = 0, nRest = 0;
  for (let i = 0; i < k; i++) if (!fin.has(i)) { mass += first[i]; nRest++; }
  const out = new Array(k);
  for (let i = 0; i < k; i++) if (!fin.has(i)) out[i] = mass > 0 ? (eps * first[i]) / mass : eps / nRest;
  finalists.forEach((i, t) => { out[i] = (1 - eps) * pf[t]; });
  return out;
}

// ---- assets
const now = () => (globalThis.performance ? performance.now() : Date.now());

async function hex(buf) {
  if (!globalThis.crypto?.subtle) return null;              // not a secure context: identity unverified, said so
  const d = new Uint8Array(await crypto.subtle.digest("SHA-256", buf));
  return Array.from(d, (b) => b.toString(16).padStart(2, "0")).join("");
}

async function fetchBytes(url, what, onProgress) {
  let r;
  try {
    r = await fetch(url);
  } catch (e) {
    throw new MayazError("asset-missing", `${what}: cannot fetch ${url} (${e.message})`, { url });
  }
  if (!r.ok) throw new MayazError("asset-missing", `${what}: ${url} answered HTTP ${r.status}`, { url, status: r.status });
  const total = Number(r.headers.get("content-length")) || 0;
  if (!r.body || !onProgress) return new Uint8Array(await r.arrayBuffer());
  const reader = r.body.getReader();
  let buf = new Uint8Array(total || 1 << 20), n = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    if (n + value.length > buf.length) { const b = new Uint8Array(Math.max(buf.length * 2, n + value.length)); b.set(buf.subarray(0, n)); buf = b; }
    buf.set(value, n);
    n += value.length;
    onProgress({ stage: what, loaded: n, total });
  }
  return n === buf.length ? buf : buf.slice(0, n);
}

// an asset is a URL (resolved against the manifest), an ArrayBuffer/typed array, or (JSON assets) a parsed object
async function asset(spec, entry, base, what, onProgress) {
  const src = spec ?? entry?.url;
  if (src == null) throw new MayazError("asset-missing", `${what}: no URL or data given and none in the manifest`);
  const t0 = now();
  let bytes = null, obj = null, url = null;
  if (typeof src === "string" || src instanceof URL) {
    url = new URL(src, base).href;
    bytes = await fetchBytes(url, what, onProgress);
  } else if (src instanceof ArrayBuffer || ArrayBuffer.isView(src)) {
    bytes = src instanceof ArrayBuffer ? new Uint8Array(src) : new Uint8Array(src.buffer, src.byteOffset, src.byteLength);
  } else obj = src;
  const fetchMs = now() - t0;
  const id = { url: url ?? (obj ? "(object)" : "(bytes)"), bytes: bytes?.length ?? null, fetchMs, sha256: null,
    expected: entry?.sha256 ?? null, verified: false, license: entry?.license ?? null, source: entry?.source ?? null };
  if (bytes) {
    const t1 = now();
    id.sha256 = await hex(bytes);
    id.hashMs = now() - t1;
    if (id.expected && id.sha256 && id.sha256 !== id.expected)
      throw new MayazError("asset-mismatch", `${what}: sha256 ${id.sha256.slice(0, 12)}… is not the manifest's ` +
        `${id.expected.slice(0, 12)}… (${id.url})`, id);
    id.verified = Boolean(id.expected && id.sha256);
  }
  return { bytes, obj, id };
}

const json = (a) => a.obj ?? JSON.parse(new globalThis.TextDecoder().decode(a.bytes));

// ---- engines
export function features() {
  return {
    wasm: typeof WebAssembly === "object",
    simd128: typeof WebAssembly === "object" && WebAssembly.validate(SIMD_PROBE),
    threads: typeof SharedArrayBuffer === "function" && globalThis.crossOriginIsolated === true,
    webgpu: Boolean(globalThis.navigator?.gpu),
  };
}

function unavailable(engine, build, f) {
  if (!KNOWN.includes(engine)) return `unknown engine ${engine}`;
  if (engine === "webgpu") return f.webgpu ? (build.engines?.webgpu ? null : "webgpu is not in dist/build.json")
    : "navigator.gpu is absent (no WebGPU in this browser or context)";
  if (!f.wasm) return "WebAssembly is not available";
  if (!build.engines?.[engine]) return `${engine} is not in dist/build.json`;
  if (engine === "wasm-simd128" && !f.simd128) return "this browser does not validate wasm simd128";
  return null;
}

class WasmEngine {
  static async create(name, url, weights, onProgress) {
    let source = null;                                       // the weights, while mayaz_open reads them
    let memory = null;
    const imports = { env: {
      mayaz_web_read(off, dst, n) {
        const k = Math.max(0, Math.min(n, source.length - off));
        new Uint8Array(memory.buffer, dst, k).set(source.subarray(off, off + k));
        if (onProgress && (off + k) % (1 << 22) < k) onProgress({ stage: "open", loaded: off + k, total: source.length });
        return k;
      } } };
    const t0 = now();
    const r = await fetch(url);
    if (!r.ok) throw new MayazError("asset-missing", `engine ${name}: ${url} answered HTTP ${r.status}`, { url });
    const bin = new Uint8Array(await r.arrayBuffer());
    const sha256 = await hex(bin);
    const { instance } = await WebAssembly.instantiate(bin, imports);
    const x = instance.exports;
    memory = x.memory;
    x._initialize?.();
    const compileMs = now() - t0;
    source = weights;
    const t1 = now();
    const m = x.mayaz_open(0);
    source = null;
    if (!m) throw new MayazError("out-of-memory", `engine ${name}: mayaz_open failed (weights of the wrong size, or memory)`);
    const e = new WasmEngine(name, x, m);
    e.sha256 = sha256;
    e.timings = { compileMs, openMs: now() - t1 };
    return e;
  }

  constructor(name, x, m) {
    this.name = name;
    this.x = x;
    this.m = m;
    this.io = x.malloc(4 * (3 * MAXL + 3 * MAXK));           // ids, pos, seg, os, oe, z: allocated once, reused
    if (!this.io) throw new MayazError("out-of-memory", `engine ${name}: no room for the call buffers`);
  }

  async logits(ids, pos, seg, qs, qe, os, oe) {
    if (!this.x) throw new MayazError("closed", "this model is closed");
    const L = ids.length, K = os.length, b = this.io;
    const i32 = new Int32Array(this.x.memory.buffer);
    const at = [b, b + 4 * MAXL, b + 8 * MAXL, b + 12 * MAXL, b + 12 * MAXL + 4 * MAXK, b + 12 * MAXL + 8 * MAXK];
    [ids, pos, seg, os, oe].forEach((a, j) => i32.set(a, at[j] >> 2));
    const r = this.x.ilk_decide(this.m, at[0], at[1], at[2], at[3], at[4], at[5], L, qs, qe, K);
    if (r) throw new MayazError("refused", `decide refused the row (code ${r})`, { code: r });
    return new Float32Array(this.x.memory.buffer, at[5], K).slice();
  }

  async poison() { this.x.mayaz_poison(this.m); }

  close() {
    if (this.m) { this.x.free(this.io); this.x.mayaz_close(this.m); }
    this.m = 0;
    this.x = null;                                           // the instance and its memory go with the last reference
  }
}

// ---- the model
const DEFAULT_MANIFEST = new URL("../assets.json", import.meta.url).href;

// the build identity of a source file the page has imported (the webgpu engine's WGSL lives in src/webgpu.js)
async function sourceIdentity(url, entry) {
  const r = await fetch(url);
  if (!r.ok) throw new MayazError("asset-missing", `engine source ${url} answered HTTP ${r.status}`, { url });
  const sha256 = await hex(new Uint8Array(await r.arrayBuffer()));
  return { file: entry.file, sha256, verified: Boolean(sha256 && sha256 === entry.sha256) };
}

export async function load(opts = {}) {
  const { engine = "auto", assets = {}, onProgress = null, fallback = false, webgpu = {} } = opts;
  const manifestUrl = new URL(opts.manifest ?? DEFAULT_MANIFEST, globalThis.location?.href).href;
  const t0 = now();
  const mf = json(await asset(manifestUrl, null, manifestUrl, "manifest"));
  const buildUrl = new URL(mf.engines, manifestUrl).href;
  const build = json(await asset(buildUrl, null, buildUrl, "build"));
  const f = features();
  const tried = [];
  // candidates in order: the one asked for, then (auto or fallback) the AUTO list. WebGPU is probed for a usable
  // adapter before any weights are fetched; a failure to build its device or pipelines later also falls through.
  const order = engine === "auto" ? AUTO : fallback ? [engine, ...AUTO.filter((e) => e !== engine)] : [engine];
  const mayFall = engine === "auto" || fallback;
  let gpuMod = null;
  const usable = async (e) => {
    let why = unavailable(e, build, f);
    if (!why && e === "webgpu") {
      gpuMod ??= await import("./webgpu.js");
      const pr = await gpuMod.probe(webgpu);
      if (pr.adapter) return pr;
      why = pr.reason;
    }
    if (why) tried.push({ engine: e, reason: why });
    return why ? null : {};
  };
  let i = 0, probed = null;
  for (; i < order.length; i++) if ((probed = await usable(order[i]))) break;
  if (i === order.length) {
    if (!mayFall)
      throw new MayazError("engine-unavailable", `engine ${engine}: ${tried[0]?.reason}`, { tried, features: f });
    throw new MayazError("engine-unavailable", "no usable engine", { tried, features: f });
  }
  const [tokA, tempA] = await Promise.all([
    asset(assets.tokenizer, mf.assets.tokenizer, manifestUrl, "tokenizer", onProgress),
    asset(assets.temperatures, mf.assets.temperatures, manifestUrl, "temperatures", onProgress)]);
  const getWeights = async () => {
    const w = await asset(assets.weights, mf.assets.weights, manifestUrl, "weights", onProgress);
    if (w.bytes.length !== mf.assets.weights.bytes)
      throw new MayazError("asset-mismatch", `weights: ${w.bytes.length} bytes, the model needs ${mf.assets.weights.bytes}`, w.id);
    return w;
  };
  const w = await getWeights();
  const make = async (name, bytes, pr) => {
    const entry = build.engines[name];
    const url = new URL(entry.file, buildUrl).href;
    if (name === "webgpu") {
      const e = await gpuMod.WebGPUEngine.create(bytes, { onProgress, probed: pr });
      const src = await sourceIdentity(url, entry);
      const id = e.identity;
      const kernels = {};
      for (const [k, code] of Object.entries(id.kernels)) kernels[k] = await hex(new globalThis.TextEncoder().encode(code));
      e.build = { engine: name, kernels: { language: "WGSL", file: entry.file, sha256: src.sha256, verified: src.verified,
        wgsl: kernels, gemmVariants: id.gemmVariants }, adapter: id.adapter, selfCheck: e.selfCheck, ported: entry.ported,
        work: { gpu: "the whole forward pass: embed .. bilinear head, one compute pass per decision",
          cpu: "tokenizer, renderer, calibrated softmax and tournament (JS); weight packing once at load (JS)" } };
      return e;
    }
    const e = await WasmEngine.create(name, url, bytes, onProgress);
    if (e.sha256 && e.sha256 !== entry.sha256)
      throw new MayazError("asset-mismatch", `engine ${name}: the .wasm is not the one dist/build.json describes`);
    e.build = { compiler: build.compiler, tier: build.tier, cflags: [...build.cflags, ...entry.flags],
      wasm: { file: entry.file, sha256: e.sha256, verified: e.sha256 === entry.sha256 }, sources: build.sources,
      work: { cpu: "everything: the c99 tier as Wasm, tokenizer, renderer, softmax and tournament" } };
    return e;
  };
  let e, actual = order[i];
  for (;;) {
    try {
      e = await make(actual, w.bytes, probed);
      break;
    } catch (err) {
      // only webgpu can fail here for reasons of the device; a wasm failure is the page's problem, not a fallback
      if (actual !== "webgpu" || !mayFall || !(err instanceof MayazError) || !["engine-unavailable", "out-of-memory"].includes(err.code)) throw err;
      tried.push({ engine: actual, reason: err.message });
      for (i++; i < order.length; i++) if ((probed = await usable(order[i]))) break;
      if (i === order.length) throw new MayazError("engine-unavailable", "no usable engine", { tried, features: f });
      actual = order[i];
    }
  }
  const tok = new TextEncoder(json(tokA));
  const info = {
    version: VERSION, model: mf.model, license: mf.license,
    engine: { requested: engine, actual, fallback: tried, features: f },
    build: e.build,
    assets: { weights: w.id, tokenizer: tokA.id, temperatures: tempA.id },
    memory: e.x ? { wasmBytes: e.x.memory.buffer.byteLength } : { gpuBytes: e.gpuBytes },
    timings: { ...e.timings, loadMs: now() - t0 },
  };
  // a GPU lost after loading: with auto or fallback, the model moves to the first usable Wasm engine and says so
  const recover = mayFall && actual === "webgpu" ? async (reason) => {
    const t1 = now();
    const next = AUTO.filter((x) => x !== "webgpu");
    let j = 0;
    for (; j < next.length; j++) if (!unavailable(next[j], build, f)) break;
    if (j === next.length) throw new MayazError("device-lost", `${reason}; no other engine to fall back to`);
    const e2 = await make(next[j], (await getWeights()).bytes);
    info.engine.fallback.push({ engine: "webgpu", reason: `after loading: ${reason}` });
    info.engine.actual = next[j];
    info.build = e2.build;
    info.memory = { wasmBytes: e2.x.memory.buffer.byteLength };
    info.timings.recoverMs = now() - t1;
    return e2;
  } : null;
  return new Model(e, tok, json(tempA), info, recover);
}

function checkOptions(qtype, options) {
  if (!["choice", "noul", "score"].includes(qtype)) throw new MayazError("bad-input", `type must be choice, noul or score, not ${qtype}`);
  if (!Array.isArray(options) || options.length < 2) throw new MayazError("bad-input", "give at least two options");
  const opts = options.map((o) => (Array.isArray(o) ? o : typeof o === "string" ? [o] : [o?.key, o?.description]));
  const keys = new Set();
  for (const [k, d] of opts) {
    if (typeof k !== "string" || !k.trim()) throw new MayazError("bad-input", "option keys must be nonempty strings");
    if (keys.has(k)) throw new MayazError("bad-input", `duplicate option key ${k}`);
    if (d != null && typeof d !== "string") throw new MayazError("bad-input", `option ${k}: description must be a string`);
    if (qtype === "noul" && !d && !["true", "false"].includes(k))
      throw new MayazError("bad-input", `noul option ${k} needs a description (only true and false have defaults)`);
    keys.add(k);
  }
  return opts;
}

export class Model {
  constructor(engine, tok, temps, info, recover = null) {
    this.e = engine;
    this.recover = recover;
    this.tok = tok;
    this.temps = temps;
    this.info = info;
  }

  get closed() { return !this.e; }

  live() {
    if (!this.e) throw new MayazError("closed", "this model is closed");
    return this.e;
  }

  tokenize(text) { this.live(); return Array.from(this.tok.ids(String(text))); }

  // item: {type, state, question, options: [{key, text}]} -> a row in golden/items.jsonl's shape
  render(item) {
    this.live();
    const r = renderItem(item, this.tok);
    return { input_ids: r.inputIds, position_ids: r.positionIds, segment_ids: r.segmentIds, q_start: r.qStart,
      q_end: r.qEnd, opt_start: r.optStart, opt_end: r.optEnd };
  }

  async logits(row) {
    const e = this.live();
    const { input_ids: ids, position_ids: pos, segment_ids: seg, opt_start: os, opt_end: oe } = row;
    const L = ids?.length ?? 0, K = os?.length ?? 0;
    if (!(L >= 1 && L <= MAXL && pos.length === L && seg.length === L && K >= 1 && K <= MAXK && oe.length === K))
      throw new MayazError("bad-input", `row shape: L=${L} (1..${MAXL}), K=${K} (1..${MAXK}), lengths must agree`);
    for (let i = 0; i < L; i++)
      if (!(ids[i] >= 0 && ids[i] < NV && pos[i] >= 0 && pos[i] < MAXP && Number.isInteger(seg[i])))
        throw new MayazError("bad-input", `row: token ${i} out of range`);
    try {
      return await e.logits(ids, pos, seg, row.q_start, row.q_end, os, oe);
    } catch (err) {
      if (err?.code !== "device-lost" || !this.recover || this.e !== e) throw err;
      const recover = this.recover;
      this.recover = null;
      e.close();
      this.e = await recover(err.message);                   // visible in info.engine (actual, fallback)
      return this.logits(row);
    }
  }

  poison() { return this.live().poison(); }

  // the evidence hook for device loss (webgpu only): destroys the GPU device under the loaded model
  async loseDevice() {
    const e = this.live();
    if (!e.loseDevice) throw new MayazError("bad-input", `engine ${e.name} has no device to lose`);
    await e.loseDevice();
  }

  // the last decision's split on webgpu: dispatches, encode ms, submit-to-readback ms (null on wasm)
  get lastRun() { return this.e?.last ?? null; }

  // options: [[key, description?] | key | {key, description}] -> {choice, probabilities, confidence, ...}
  async decide(qtype, state, question, options) {
    this.live();
    const t0 = now();
    const opts = checkOptions(qtype, options);
    if (typeof question !== "string" || !question.trim()) throw new MayazError("bad-input", "the question must be nonempty text");
    const items = opts.map(([key, d]) => ({ key, text: optionText(qtype, key, d ?? null) }));
    const by = Object.fromEntries(items.map((o) => [o.key, o]));
    const keys = items.map((o) => o.key);
    let tokens = 0, passes = 0;
    const score = async (sub) => {
      const row = this.render({ type: qtype, state: state ?? "", question, options: sub.map((k) => by[k]) });
      tokens += row.input_ids.length;
      passes++;
      const z = await this.logits(row);
      return softmax(Array.from(z, Number), temperatureFor(this.temps, qtype, z.length));
    };
    const p = await tournament(keys, score);
    let i = 0;
    for (let j = 1; j < p.length; j++) if (p[j] > p[i]) i = j;
    const sorted = [...p].sort((a, b) => b - a);
    const entropy = -p.reduce((a, x) => a + (x > 0 ? x * Math.log(x) : 0), 0) / Math.log(p.length);
    return { choice: keys[i], probabilities: Object.fromEntries(keys.map((k, j) => [k, p[j]])), confidence: p[i],
      margin: sorted[0] - sorted[1], entropy, tokens, passes, ms: now() - t0, engine: this.e.name };
  }

  close() {
    if (this.e) this.e.close();
    this.e = null;
  }
}

// ---- the same model in a module worker: the same async methods, the page never blocks on loading or inference
export async function loadInWorker(opts = {}) {
  const { onProgress, ...rest } = opts;
  const w = new Worker(new URL("./worker.js", import.meta.url), { type: "module" });
  let seq = 0;
  const pending = new Map();
  let info = null;
  w.onmessage = ({ data }) => {
    if (data.progress) return onProgress?.(data.progress);
    if (data.info && info) Object.assign(info, data.info);
    const p = pending.get(data.id);
    pending.delete(data.id);
    if (data.error) {
      const e = new MayazError(data.error.code ?? "worker", data.error.message, data.error.detail);
      p.reject(e);
    } else p.resolve(data.result);
  };
  w.onerror = (ev) => { for (const p of pending.values()) p.reject(new MayazError("worker", ev.message ?? "worker failed")); pending.clear(); };
  const call = (method, ...args) => new Promise((resolve, reject) => {
    const id = ++seq;
    pending.set(id, { resolve, reject });
    w.postMessage({ id, method, args });
  });
  info = await call("load", { ...rest, manifest: new URL(rest.manifest ?? DEFAULT_MANIFEST, location.href).href,
    progress: Boolean(onProgress) });
  let closed = false;
  return {
    info,
    get closed() { return closed; },
    decide: (...a) => call("decide", ...a),
    logits: (row) => call("logits", row),
    render: (item) => call("render", item),
    tokenize: (text) => call("tokenize", text),
    poison: () => call("poison"),
    loseDevice: () => call("loseDevice"),
    lastRun: () => call("lastRun"),
    async close() { if (!closed) { closed = true; await call("close"); w.terminate(); } },
  };
}
