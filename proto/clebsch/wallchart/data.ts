// Everything the poster reads, cached by file mtime. See README.md for the choices made here.
import { createHash } from "node:crypto";
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { join, resolve } from "node:path";
import { GLYPHS, MANIFEST } from "./glyphs";
import { ZOO_GLYPHS, ZOO_MANIFEST, zooManifest, type Overall } from "./zooData";
import { HEAVY_A } from "./shape";
import { ASSEMBLIES, assemblies } from "./viewer3d";

export const HERE = import.meta.dir;
const ROOT = resolve(HERE, "../../..");
const CARDS = join(ROOT, "nuclear/cards/data");
const CSV = join(CARDS, "measured/nuclides.csv");
const GAMMAS = join(CARDS, "ensdf/gammas.csv.gz");
const POST2020 = [join(CARDS, "post2020/post2020_masses.csv"), join(CARDS, "post2020/post2020_other.csv")];
const PRINT = join(ROOT, "proto/clebsch/print");
const PLATES = join(PRINT, "plates");
export const KNOTS = process.env.KNOTS ?? join(HERE, "data/knots.json");

const mtimes = (paths: string[]) => paths.map((p) => (existsSync(p) ? `${p}:${statSync(p).mtimeMs}` : `${p}:-`)).join("|");
const memo = new Map<string, { key: string; value: unknown }>();
function cached<T>(name: string, paths: string[], make: () => T): T {
  const key = mtimes(paths), hit = memo.get(name);
  if (hit?.key === key) return hit.value as T;
  const value = make();
  memo.set(name, { key, value });
  return value;
}

function parseCsv(text: string): Record<string, string>[] {
  const rows: string[][] = [];
  let row: string[] = [], field = "", quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c !== '"') field += c;
      else if (text[i + 1] === '"') { field += '"'; i++; }
      else quoted = false;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
    else if (c !== "\r") field += c;
  }
  if (field || row.length) { row.push(field); rows.push(row); }
  const head = rows.shift()!;
  return rows.map((r) => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ""])));
}

// ------------------------------------------------------------------ nuclides

export type Family = "stable" | "bm" | "bp" | "alpha" | "sf" | "p" | "n" | "other" | "unknown";

export interface Nuclide {
  id: string; z: number; n: number; a: number; sym: string; jp: string;
  stable: boolean; cls: string; hl: string; hlSeconds: number | null; abundance: number | null;
  modes: string[]; family: Family;
  row: Record<string, string>; // the whole table row, for the nuclide pages
  ba: number | null; // measured B/A in keV; AME '#' values are left out
  pUnbound: boolean; nUnbound: boolean; // a one- or two-nucleon separation energy is negative
}

// Primary decays only. Delayed emission (B-n, B+p, ...) follows a beta decay and never sets the colour.
const FAMILY: Record<string, Family> = {
  "B-": "bm", "2B-": "bm", "B+": "bp", EC: "bp", "e+": "bp", "2B+": "bp", "EC+B+": "bp",
  A: "alpha", SF: "sf", p: "p", "2p": "p", "3p": "p", n: "n", "2n": "n", "3n": "n", IT: "other",
};
const familyOfMode = (m: string): Family | null => FAMILY[m] ?? (/^\d+[A-Z][a-z]/.test(m) ? "other" : null);

/** Family of the primary mode with the largest listed branch; the first listed one if none has a number. */
function dominant(raw: string): Family {
  let best: Family | null = null, bestValue = -1;
  for (const part of raw.split(";")) {
    const m = part.trim().match(/^([A-Za-z0-9+\-]+)\s*(?:[=~<>]\s*([\d.eE+\-]+))?/);
    if (!m || m[1] === "IS") continue;
    const family = familyOfMode(m[1]);
    if (!family) continue;
    const value = m[2] ? parseFloat(m[2]) || 0 : 0;
    if (value > bestValue) { best = family; bestValue = value; }
  }
  return best ?? "unknown";
}

function halfLifeText(raw: string): string {
  if (!raw || raw === "stbl") return "";
  if (raw.startsWith("p-unst")) return "p-unst";
  const m = raw.match(/^([<>~]?)\s*([\d.]+(?:e[+-]?\d+)?)(#?)\s*([A-Za-z]+)/);
  if (!m) return raw.split(" ")[0];
  const [, op, value, est, unit] = m;
  return `${op}${value} ${unit === "us" ? "µs" : unit}${est}`;
}

const negative = (...v: string[]) => v.some((s) => s !== "" && +s < 0);

export function nuclides() {
  return cached("nuclides", [CSV], () => {
    const text = readFileSync(CSV, "utf8");
    const list: Nuclide[] = parseCsv(text)
      .filter((r) => r.kind === "ground" && r.existence !== "estimated_only")
      .map((r) => {
        const stable = r.stability_class === "stable";
        return {
          id: r.card_id, z: +r.Z, n: +r.N, a: +r.A, sym: r.element, jp: r.spin_parity,
          stable, cls: r.stability_class, row: r,
          hl: halfLifeText(r.half_life_raw), hlSeconds: r.half_life_s ? +r.half_life_s : null,
          abundance: r.natural_abundance_pct ? +r.natural_abundance_pct : null,
          modes: r.decay_modes.split(" ").filter(Boolean),
          family: stable ? "stable" as Family : dominant(r.decay_modes_raw),
          ba: r.binding_energy_per_nucleon_label === "measured" && r.binding_energy_per_nucleon_keV && +r.A >= 2
            ? +r.binding_energy_per_nucleon_keV : null,
          pUnbound: negative(r.s_p_keV, r.s_2p_keV), nUnbound: negative(r.s_n_keV, r.s_2n_keV),
        };
      });
    return { list, byId: new Map(list.map((q) => [q.id, q])), sha: createHash("sha256").update(text).digest("hex").slice(0, 12) };
  });
}

export function post2020(): Set<string> {
  return cached("post2020", POST2020, () => {
    const ids = new Set<string>();
    for (const p of POST2020) if (existsSync(p)) for (const r of parseCsv(readFileSync(p, "utf8"))) ids.add(r.card_id);
    return ids;
  });
}

// ------------------------------------------------------------------ gamma fingerprints

export interface Line { keV: number; branch: number | null; level: number }
export const GAMMA_LEVELS = 8;

/** γ transitions that de-excite the 8 lowest excited levels of each nuclide (ENSDF adopted gammas). */
export function gammas(): Map<string, Line[]> {
  return cached("gammas", [GAMMAS], () => {
    const out = new Map<string, Line[]>();
    if (!existsSync(GAMMAS)) return out;
    const text = new TextDecoder().decode(Bun.gunzipSync(readFileSync(GAMMAS)));
    const rows = text.split("\n"); // the file holds no quoted fields
    const head = rows[0].split(",");
    const [id, level, energy, intensity] = ["gs_card_id", "start_level_idx", "energy_keV", "relative_intensity"].map((h) => head.indexOf(h));
    for (let i = 1; i < rows.length; i++) {
      const r = rows[i].split(",");
      const lv = +r[level];
      if (!(lv >= 1 && lv <= GAMMA_LEVELS) || !r[energy]) continue;
      let list = out.get(r[id]);
      if (!list) out.set(r[id], (list = []));
      list.push({ keV: +r[energy], branch: r[intensity] ? +r[intensity] : null, level: lv });
    }
    // ENSDF often gives no intensity for a level's only γ; it is the whole branch.
    for (const list of out.values()) {
      const count = new Map<number, number>();
      for (const l of list) count.set(l.level, (count.get(l.level) ?? 0) + 1);
      for (const l of list) if (l.branch === null && count.get(l.level) === 1) l.branch = 100;
    }
    return out;
  });
}

// ------------------------------------------------------------------ shapes: continuum vortex knots only

// The only shapes drawn are vortex lines of solutions of the asymmetric-metric-tensor (Clebsch) fluid, from
// data/knots.json (build_knots.py). No quantum-mechanical, cluster or deformed-body picture is drawn.
export const TIERS = ["confirmed", "estimate", "rough", "unknown"] as const;
export type Tier = (typeof TIERS)[number];
export type Loop = [number, number, number][];
export interface Knot {
  core: Loop[]; link: Loop[]; linking: number; Q: number; E_norm: number; r_rms: number; radius_units: number;
  row: number; seed: number; seeds_holding_charge: string;
}
export interface Shape { tier: Tier; a?: number; knot?: Knot }
export const UNKNOWN: Shape = { tier: "unknown" };
export interface KnotSource { run: string; theory: string; lattice_h: number; N: number; fields_sha256: string }

/** Keyed by card_id. The model has a charge Q = A and no electric charge, so isobars share one knot. */
export function shapes(): { map: Map<string, Shape>; states: Map<number, Shape>; source?: KnotSource; status: string } {
  return cached("knots", [KNOTS, CSV], () => {
    const map = new Map<string, Shape>(), states = new Map<number, Shape>();
    const none = (status: string) => ({ map: new Map<string, Shape>(), states: new Map<number, Shape>(), status });
    if (!existsSync(KNOTS)) return none("no knot file: every shape is unknown");
    try {
      const text = readFileSync(KNOTS, "utf8");
      const doc = JSON.parse(text);
      if (doc.schema !== "knots-v1") throw new Error(`unknown schema ${doc.schema}`);
      // Every solution so far is "rough": unverified against measurement, one seed, binding energies far off.
      for (const [a, knot] of Object.entries<Knot>(doc.states)) states.set(+a, { tier: "rough", a: +a, knot });
      for (const q of nuclides().list) { const s = states.get(q.a); if (s) map.set(q.id, s); }
      return { map, states, source: doc.source as KnotSource, status: `knots.json sha256 ${createHash("sha256").update(text).digest("hex").slice(0, 12)}…, run ${doc.source.run}` };
    } catch (e) {
      console.error(`knots.json unreadable: ${e}`);
      return none("knots.json unreadable: every shape is unknown");
    }
  });
}

// ------------------------------------------------------------------ the drawn shapes: trefoils

// First the paper's placements (data/assemblies.json): its own proposal, which we have neither solved nor checked,
// so "estimate" (the file carries no tier), never "confirmed". Elsewhere the zoo search's shape (OURS), "rough".
export interface Assembly {
  tier: Tier; source: "paper" | "zoo"; id: string; others: number; round: number;
  heavy?: Overall; d1?: number | null; // zoo only: shape of an A ≥ 40 nucleus, and the latest round's change
}

/** Keyed by card_id. */
export function drawn(): Map<string, Assembly> {
  return cached("drawn", [ASSEMBLIES, ZOO_MANIFEST], () => {
    const out = new Map<string, Assembly>();
    for (const [card, z] of Object.entries(zooManifest()?.cards ?? {}))
      out.set(card, { tier: "rough", source: "zoo", id: card, others: 0, round: z.round, heavy: z.A >= HEAVY_A ? z.shape : undefined, d1: z.d1 });
    for (const e of assemblies()?.nuclides ?? [])
      out.set(`nuc-${e.Z}-${e.N}`, { tier: "estimate", source: "paper", id: e.id, others: e.variants.length - 1, round: 0 });
    return out;
  });
}

/** The captured pictures (glyphs.ts) as data: URIs, keyed by card_id. */
export function glyphImages(): Map<string, string> {
  return cached("glyphs", [MANIFEST, ASSEMBLIES, ZOO_MANIFEST], () => {
    const out = new Map<string, string>();
    for (const [card, d] of drawn()) {
      const p = d.source === "paper" ? join(GLYPHS, `${card}.webp`) : join(ZOO_GLYPHS, `${card}-thumb.webp`);
      if (existsSync(p)) out.set(card, `data:image/webp;base64,${readFileSync(p).toString("base64")}`);
    }
    return out;
  });
}

/** Changes whenever any file a chart is drawn from changes. */
export function inputsKey(plate = "", zoo = true): string {
  return mtimes([GAMMAS, KNOTS, ASSEMBLIES, MANIFEST, ...(zoo ? [ZOO_MANIFEST] : []), ...SPLIT_INPUTS,
    ...(plate ? [join(PLATES, `${plate}.csv`), join(PLATES, `${plate}.json`)] : [])]);
}

export interface PlateValue { id: string; label: string; family: string; axes: string; value: number | null; inFit: boolean; provenance: unknown }
/** What every plate says about one nuclide (A-axis plates speak only for the most-bound isobar of their A). */
export function platesFor(q: Nuclide): PlateValue[] {
  return plateIds().map((id) => {
    const csv = join(PLATES, `${id}.csv`), json = join(PLATES, `${id}.json`);
    const plate = cached(`values:${id}`, [csv, json], () => {
      const meta = JSON.parse(readFileSync(json, "utf8"));
      const rows = new Map<string, Record<string, string>>();
      for (const r of parseCsv(readFileSync(csv, "utf8")))
        if (r.value_keV) rows.set(meta.axes === "A" ? `${+r.A}` : `${+r.Z},${+r.N}`, r);
      return { meta, rows };
    });
    let hit: Record<string, string> | undefined;
    if (plate.meta.axes !== "A") hit = plate.rows.get(`${q.z},${q.n}`);
    else {
      const isobars = nuclides().list.filter((x) => x.a === q.a && x.ba !== null).sort((a, b) => b.ba! - a.ba! || a.z - b.z);
      if (isobars[0]?.id === q.id) hit = plate.rows.get(`${q.a}`);
    }
    return {
      id, label: plate.meta.label, family: plate.meta.family, axes: plate.meta.axes,
      value: hit ? +hit.value_keV : null, inFit: !!hit && ["1", "true", "yes", "y", "t"].includes(hit.in_fit.trim().toLowerCase()),
      provenance: plate.meta.provenance,
    };
  });
}

export function paperPath(q: Nuclide): string | null {
  const names = [`nuc-${q.z}-${q.n}.md`, ...(q.id === "nuc-6-5" ? ["c11.md"] : [])];
  return names.map((n) => join(ROOT, "nuclear/papers", n)).find((p) => existsSync(p)) ?? null;
}

// ------------------------------------------------------------------ judge splits and plates

// Split membership comes from the judge itself. Only card_id and split name leave Python.
const SPLIT_PY = `
import json, sys
sys.path.insert(0, sys.argv[1])
import judge
print(json.dumps({"judge": judge.identity(), "split": {c["card_id"]: c["split"] for c in judge.load_reference()}}))
`;
const SPLIT_INPUTS = [CSV, join(PRINT, "judge.py"), join(PRINT, "judge-v0.toml"),
  join(ROOT, "nuclear/gap-loop/lockbox.py"), join(ROOT, "nuclear/gap-loop/holdout.py"),
  join(CARDS, "measured/ame-nubase-radii.csv"), ...POST2020];
export function splits(): { judge: string; split: Record<string, string> } {
  return cached("splits", SPLIT_INPUTS, () => {
    const p = Bun.spawnSync(["python3", "-B", "-c", SPLIT_PY, PRINT]);
    if (!p.success) throw new Error(`judge split failed: ${p.stderr.toString()}`);
    return JSON.parse(p.stdout.toString());
  });
}

export const plateIds = () => readdirSync(PLATES).filter((f) => f.endsWith(".csv")).map((f) => f.slice(0, -4)).sort();

export interface Residuals { label: string; axes: string; res: Map<string, number>; inFit: Set<string>; clip: number }
export function residuals(id: string): Residuals {
  if (!plateIds().includes(id)) throw new RangeError(`unknown plate '${id}'`);
  const csv = join(PLATES, `${id}.csv`), json = join(PLATES, `${id}.json`);
  return cached(`plate:${id}`, [csv, json, ...SPLIT_INPUTS], () => {
    const meta = JSON.parse(readFileSync(json, "utf8"));
    const ref = nuclides().list.filter((x) => x.ba !== null);
    // An A-axis plate is compared with the most-bound measured isobar, as judge.py does.
    let targets = new Map<string, Nuclide>(ref.map((x) => [`${x.z},${x.n}`, x]));
    if (meta.axes === "A") {
      targets = new Map();
      for (const x of ref) {
        const best = targets.get(`${x.a}`);
        if (!best || x.ba! > best.ba! || (x.ba === best.ba && x.z < best.z)) targets.set(`${x.a}`, x);
      }
    }
    // Custody: only dev cells get a residual, so nothing downstream can draw or summarise a reserved one.
    const side = splits().split;
    const res = new Map<string, number>(), inFit = new Set<string>();
    for (const row of parseCsv(readFileSync(csv, "utf8"))) {
      if (!row.value_keV) continue;
      const hit = targets.get(meta.axes === "A" ? `${+row.A}` : `${+row.Z},${+row.N}`);
      if (!hit || side[hit.id] !== "dev") continue;
      res.set(hit.id, +row.value_keV - hit.ba!);
      if (["1", "true", "yes", "y", "t"].includes(row.in_fit.trim().toLowerCase())) inFit.add(hit.id);
    }
    const dev = [...res.values()].map(Math.abs).sort((a, b) => a - b);
    const p95 = dev.length ? dev[Math.floor(0.95 * (dev.length - 1))] : 1000;
    const mag = 10 ** Math.floor(Math.log10(p95 || 1));
    const clip = [1, 2, 2.5, 5, 10].map((k) => k * mag).find((v) => v >= p95) ?? 10 * mag;
    return { label: meta.label, axes: meta.axes, res, inFit, clip };
  });
}
