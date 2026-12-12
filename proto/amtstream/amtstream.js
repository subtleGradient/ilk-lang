// amtstream.js: a fetch-based reader of amtstream/1 runs (proto/amtstream.ilk), for browsers, Bun and Node 18+.
// No dependencies; one ES module. The format is documented in amtstream.py and README.md.
//
//   import { listRuns, openRun } from "./amtstream.js";
//   const { runs } = await listRuns("/stream/");                 // ROOT/runs.json
//   const run = await openRun(`/stream/${runs[0].run}/`);
//   const diag = run.scalars();                                    // { t: Float64Array, step, E: Float64Array, ... }
//   const sl = await run.slice(run.select({ kind: "slice", name: "vort_z" })[0]);  // { data: Float32Array, shape, grid }
//   const pl = await run.polylines(run.select({ kind: "polylines" }).at(-1));      // { verts, offsets, lines, ... }
//   setInterval(() => run.refresh(), 2000);                        // follow a run being written (HTTP Range)

const NONFINITE = { nan: NaN, inf: Infinity, "-inf": -Infinity };
export const num = (v) => (typeof v === "string" ? NONFINITE[v] : v);

const join = (base, rel) => new URL(rel, base.endsWith("/") ? base : base + "/").href;
const absBase = (u) => {
  if (/^[a-z]+:/i.test(u)) return u;
  const loc = globalThis.location?.href;
  return loc ? new URL(u, loc).href : u;
};

async function getJSON(url, f) {
  const r = await f(url, { cache: "no-store" });
  if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`);
  return r.json();
}

// ------------------------------------------------------------------------------------------------- .npy

const DTYPES = {
  f4: Float32Array, f8: Float64Array, f2: Uint16Array, i1: Int8Array, u1: Uint8Array, b1: Uint8Array,
  i2: Int16Array, u2: Uint16Array, i4: Int32Array, u4: Uint32Array, i8: BigInt64Array, u8: BigUint64Array,
};

/** Parse a NumPy .npy file (versions 1-3, little-endian, C order) -> { dtype: "<f4", shape: [..], data: TypedArray }.
 *  float16 comes back as raw Uint16Array bits; decodePart turns it into float32. */
export function parseNpy(buf) {
  const u8 = new Uint8Array(buf);
  if (u8[0] !== 0x93 || String.fromCharCode(...u8.subarray(1, 6)) !== "NUMPY") throw new Error("not a .npy file");
  const major = u8[6];
  const dv = new DataView(buf instanceof ArrayBuffer ? buf : u8.buffer, u8.byteOffset);
  const hlen = major === 1 ? dv.getUint16(8, true) : dv.getUint32(8, true);
  const hstart = major === 1 ? 10 : 12;
  const header = new TextDecoder().decode(u8.subarray(hstart, hstart + hlen));
  const descr = /'descr':\s*'([^']+)'/.exec(header)[1];
  if (/'fortran_order':\s*True/.test(header)) throw new Error("fortran-order .npy is not supported");
  const shape = /'shape':\s*\(([^)]*)\)/.exec(header)[1].split(",").map((s) => s.trim()).filter(Boolean).map(Number);
  if (descr[0] === ">") throw new Error("big-endian .npy is not supported");
  const T = DTYPES[descr.slice(1)];
  if (!T) throw new Error(`dtype ${descr} is not supported`);
  const n = shape.reduce((a, b) => a * b, 1);
  const off = u8.byteOffset + hstart + hlen;               // a multiple of 64 within the file, so aligned
  const data = off % T.BYTES_PER_ELEMENT === 0 ? new T(u8.buffer, off, n) : new T(u8.slice(hstart + hlen).buffer, 0, n);
  return { dtype: descr, shape, data };
}

/** IEEE half bits -> float32 */
export function halfToFloat(bits) {
  const out = new Float32Array(bits.length);
  for (let i = 0; i < bits.length; i++) {
    const h = bits[i], s = h & 0x8000 ? -1 : 1, e = (h >> 10) & 31, m = h & 1023;
    out[i] = e === 0 ? s * m * 2 ** -24 : e === 31 ? (m ? NaN : s * Infinity) : s * (1 + m / 1024) * 2 ** (e - 15);
  }
  return out;
}

/** stored npy + the part's quant metadata -> decoded data (Float32Array for f32/f16/q16; the raw array otherwise).
 *  q16: q * scale + offset in float64, rounded once to float32, per leading component (as amtstream.py). */
export function decodePart(npy, quant) {
  if (!quant) return npy.data;
  if (quant.mode === "f32") return npy.data;
  if (quant.mode === "f16") return halfToFloat(npy.data);
  if (quant.mode === "q16") {
    const k = quant.comp_axes || 0;
    const C = npy.shape.slice(0, k).reduce((a, b) => a * b, 1);
    const per = npy.data.length / C, out = new Float32Array(npy.data.length);
    for (let c = 0; c < C; c++) {
      const s = num(quant.scale[c]), o = num(quant.offset[c]);
      for (let i = c * per, e = i + per; i < e; i++) out[i] = npy.data[i] * s + o;
    }
    return out;
  }
  throw new Error(`unknown quant mode ${quant.mode}`);
}

async function gunzip(buf) {
  const ds = new DecompressionStream("gzip");
  const stream = new Blob([buf]).stream().pipeThrough(ds);
  return new Response(stream).arrayBuffer();
}

async function sha256hex(buf) {
  const d = await crypto.subtle.digest("SHA-256", buf);
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

// ------------------------------------------------------------------------------------------------- runs

/** ROOT/runs.json -> { schema, updated, runs: [{ run, label, series, synthetic, created, host, ... }] } */
export async function listRuns(rootUrl, { fetch: f = globalThis.fetch.bind(globalThis) } = {}) {
  return getJSON(join(absBase(rootUrl), "runs.json"), f);
}

export async function openRun(runUrl, opts = {}) {
  const run = new Run(absBase(runUrl), opts);
  run.meta = await getJSON(join(run.url, "run.json"), run.fetch);
  await run.refresh();
  return run;
}

export class Run {
  constructor(url, { fetch: f = globalThis.fetch.bind(globalThis), verify = false } = {}) {
    this.url = url.endsWith("/") ? url : url + "/";
    this.fetch = f;
    this.verifyChunks = verify;     // check every chunk's sha256 on load
    this.meta = null;
    this.records = [];
    this.problems = [];
    this._off = 0;                  // bytes of records.jsonl consumed (complete lines only)
  }

  /** Read new lines of records.jsonl: with an HTTP Range request when the server honours it, else the whole file.
   *  A torn last line (a writer mid-append) is left for the next refresh. Returns the number of new records. */
  async refresh() {
    const url = join(this.url, "records.jsonl");
    let r = await this.fetch(url, { cache: "no-store", headers: this._off ? { Range: `bytes=${this._off}-` } : {} });
    if (r.status === 416) return 0;
    if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`);
    let buf = new Uint8Array(await r.arrayBuffer());
    let base = this._off;
    if (r.status !== 206 && this._off) base = 0;        // no Range support: we got it all again
    if (base === 0) { this.records = []; this._off = 0; }
    const last = buf.lastIndexOf(10);
    if (last < 0) return 0;
    const text = new TextDecoder().decode(buf.subarray(0, last));
    let n = 0;
    for (const line of text.split("\n")) {
      if (!line.trim()) continue;
      try { this.records.push(JSON.parse(line)); n++; } catch { this.problems.push(`unreadable line at byte ${base}`); }
    }
    this._off = base + last + 1;
    return n;
  }

  get end() { return this.records.findLast((r) => r.kind === "end") ?? null; }

  /** records filtered by kind, name, t0 <= t <= t1, step0 <= step <= step1 */
  select({ kind, name, t0, t1, step0, step1 } = {}) {
    return this.records.filter((r) => (!kind || r.kind === kind) && (!name || r.name === name)
      && (t0 == null || (r.t != null && num(r.t) >= t0)) && (t1 == null || (r.t != null && num(r.t) <= t1))
      && (step0 == null || (r.step != null && r.step >= step0)) && (step1 == null || (r.step != null && r.step <= step1)));
  }

  /** Map "kind/name" -> count */
  names() {
    const m = new Map();
    for (const r of this.records) m.set(`${r.kind}/${r.name}`, (m.get(`${r.kind}/${r.name}`) ?? 0) + 1);
    return m;
  }

  /** Scalar time series: { t, step, <key>: Float64Array, units } (NaN where a row lacks a key) */
  scalars({ name = "diag", keys, t0, t1 } = {}) {
    const rows = this.select({ kind: "scalars", name, t0, t1 });
    keys ??= [...new Set(rows.flatMap((r) => Object.keys(r.values)))].sort();
    const out = { t: Float64Array.from(rows, (r) => (r.t == null ? NaN : num(r.t))), step: Float64Array.from(rows, (r) => r.step ?? NaN), units: rows.at(-1)?.units ?? {} };
    for (const k of keys) out[k] = Float64Array.from(rows, (r) => (k in r.values ? num(r.values[k]) : NaN));
    return out;
  }

  events() { return this.select({ kind: "event" }); }

  /** One part of a record, decoded: { data, shape, dtype, quant, stored } */
  async part(rec, part = "data") {
    const p = rec.parts[part];
    if (!p) throw new Error(`record ${rec.seq} has no part ${part}`);
    const url = join(this.url, p.file);
    const r = await this.fetch(url);
    if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`);
    let buf = await r.arrayBuffer();
    if (buf.byteLength !== p.bytes) throw new Error(`${p.file}: ${buf.byteLength} bytes, expected ${p.bytes}`);
    if (this.verifyChunks && (await sha256hex(buf)) !== p.sha256) throw new Error(`${p.file}: sha256 mismatch`);
    if (p.gz) buf = await gunzip(buf);
    const npy = parseNpy(buf);
    return { data: decodePart(npy, p.quant), shape: npy.shape, dtype: npy.dtype, quant: p.quant ?? null, stored: npy };
  }

  /** field or slice record -> { data: Float32Array (comp axes first, C order), shape, compShape, grid, units, t } */
  async field(rec) {
    const { data, shape, quant } = await this.part(rec, "data");
    return { data, shape, compShape: rec.comp_shape ?? [], grid: rec.grid, units: rec.units, t: num(rec.t), step: rec.step, quant,
             axis: rec.axis, index: rec.index, position: rec.position };
  }
  slice(rec) { return this.field(rec); }

  /** polylines record -> { verts: Float32Array (V*3), offsets, attrs (V*k) | null, attrNames, lineIds, closed,
   *  lines: [{ verts: Float32Array view, attrs: view | null, id }] } */
  async polylines(rec) {
    const get = async (k) => (rec.parts[k] ? (await this.part(rec, k)).data : null);
    const [verts, offsets, attrs, lineIds, closed] = await Promise.all(["verts", "offsets", "attrs", "line_ids", "closed"].map(get));
    const k = rec.attr_names?.length ?? 0;
    const lines = [];
    for (let l = 0; l + 1 < offsets.length; l++) {
      const a = offsets[l], b = offsets[l + 1];
      lines.push({ verts: verts.subarray(3 * a, 3 * b), attrs: attrs ? attrs.subarray(k * a, k * b) : null,
                   id: lineIds ? lineIds[l] : l, closed: closed ? !!closed[l] : null });
    }
    return { verts, offsets, attrs, attrNames: rec.attr_names ?? [], lineIds, closed, lines, t: num(rec.t), step: rec.step };
  }

  /** Mesh vertex rows share the topology of the first record in this epoch. */
  async mesh(rec) {
    const base = this.records.find(r => r.seq === rec.epoch && r.kind === "mesh" && r.name === rec.name);
    if (!base || base.seq > rec.seq || base.n_verts !== rec.n_verts) throw new Error("mesh: missing or incompatible topology");
    const [v, f, a] = await Promise.all([this.part(rec, "verts"), this.part(base, "faces"),
      rec.parts.attrs ? this.part(rec, "attrs") : null]);
    return { verts: v.data, faces: f.data, attrs: a?.data ?? null, attrNames: rec.attr_names,
      epoch: rec.epoch, units: rec.units, t: num(rec.t), step: rec.step };
  }

  /** particles record -> { ids, pos: Float32Array (N*3), attrs (N*k) | null, attrNames } */
  async particles(rec) {
    const [ids, pos] = await Promise.all([this.part(rec, "ids"), this.part(rec, "pos")]);
    const attrs = rec.parts.attrs ? (await this.part(rec, "attrs")).data : null;
    return { ids: ids.data, pos: pos.data, attrs, attrNames: rec.attr_names ?? [], t: num(rec.t), step: rec.step };
  }

  /** hist record -> { counts, edges } */
  async hist(rec) {
    const [c, e] = await Promise.all([this.part(rec, "counts"), this.part(rec, "edges")]);
    return { counts: c.data, edges: e.data, shape: c.shape, units: rec.units, t: num(rec.t) };
  }
}
