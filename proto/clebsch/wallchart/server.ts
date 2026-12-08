// Chart of the Nuclides wall poster, drawn as SVG from our measured table. See README.md.
//   bun server.ts          serve http://127.0.0.1:8793/ and snapshot on change
//   bun server.ts snap     one snapshot of every ink, then exit
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, readdirSync, renameSync, statSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";

const HERE = import.meta.dir;
const ROOT = resolve(HERE, "../../..");
const CSV = join(ROOT, "nuclear/cards/data/measured/nuclides.csv");
const PRINT = join(ROOT, "proto/clebsch/print");
const PLATES = join(PRINT, "plates");
const SNAPS = join(HERE, "snapshots");

const HOST = process.env.HOST ?? "127.0.0.1";
const PORT = Number(process.env.PORT ?? 8793);
const SNAP_MINUTES = Number(process.env.SNAP_MINUTES ?? 3);
const SNAP_PLATES = (process.env.SNAP_PLATES ?? "semf,ws4").split(",").filter(Boolean);
const CHROMIUM = process.env.CHROMIUM ?? "/usr/bin/chromium";
const INKS = ["halflife", "ba", "residual", "split"] as const;
type Ink = (typeof INKS)[number];

// ------------------------------------------------------------------ data

const ELEMENTS = ("Neutron Hydrogen Helium Lithium Beryllium Boron Carbon Nitrogen Oxygen Fluorine Neon Sodium " +
  "Magnesium Aluminium Silicon Phosphorus Sulfur Chlorine Argon Potassium Calcium Scandium Titanium Vanadium " +
  "Chromium Manganese Iron Cobalt Nickel Copper Zinc Gallium Germanium Arsenic Selenium Bromine Krypton Rubidium " +
  "Strontium Yttrium Zirconium Niobium Molybdenum Technetium Ruthenium Rhodium Palladium Silver Cadmium Indium " +
  "Tin Antimony Tellurium Iodine Xenon Caesium Barium Lanthanum Cerium Praseodymium Neodymium Promethium " +
  "Samarium Europium Gadolinium Terbium Dysprosium Holmium Erbium Thulium Ytterbium Lutetium Hafnium Tantalum " +
  "Tungsten Rhenium Osmium Iridium Platinum Gold Mercury Thallium Lead Bismuth Polonium Astatine Radon Francium " +
  "Radium Actinium Thorium Protactinium Uranium Neptunium Plutonium Americium Curium Berkelium Californium " +
  "Einsteinium Fermium Mendelevium Nobelium Lawrencium Rutherfordium Dubnium Seaborgium Bohrium Hassium " +
  "Meitnerium Darmstadtium Roentgenium Copernicium Nihonium Flerovium Moscovium Livermorium Tennessine " +
  "Oganesson").split(" ");

interface Nuclide {
  id: string; z: number; n: number; a: number; sym: string;
  stable: boolean; cls: string; hl: string; abundance: number | null; modes: string[];
  ba: number | null; // measured B/A in keV; AME '#' values are left out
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

const mtimes = (paths: string[]) => paths.map((p) => (existsSync(p) ? `${p}:${statSync(p).mtimeMs}` : `${p}:-`)).join("|");
const memo = new Map<string, { key: string; value: unknown }>();
function cached<T>(name: string, paths: string[], make: () => T): T {
  const key = mtimes(paths), hit = memo.get(name);
  if (hit?.key === key) return hit.value as T;
  const value = make();
  memo.set(name, { key, value });
  return value;
}

function halfLifeText(raw: string): string {
  if (!raw) return "";
  if (raw === "stbl") return "";
  if (raw.startsWith("p-unst")) return "p-unst";
  const m = raw.match(/^([<>~]?)\s*([\d.]+(?:e[+-]?\d+)?)(#?)\s*([A-Za-z]+)/);
  if (!m) return raw.split(" ")[0];
  const [, op, value, est, unit] = m;
  return `${op}${value} ${unit === "us" ? "µs" : unit}${est}`;
}

function nuclides() {
  return cached("nuclides", [CSV], () => {
    const text = readFileSync(CSV, "utf8");
    const list: Nuclide[] = parseCsv(text)
      .filter((r) => r.kind === "ground" && r.existence !== "estimated_only")
      .map((r) => ({
        id: r.card_id, z: +r.Z, n: +r.N, a: +r.A, sym: r.element,
        stable: r.stability_class === "stable", cls: r.stability_class,
        hl: halfLifeText(r.half_life_raw),
        abundance: r.natural_abundance_pct ? +r.natural_abundance_pct : null,
        modes: r.decay_modes.split(" ").filter(Boolean),
        ba: r.binding_energy_per_nucleon_label === "measured" && r.binding_energy_per_nucleon_keV && +r.A >= 2
          ? +r.binding_energy_per_nucleon_keV : null,
      }));
    return { list, sha: createHash("sha256").update(text).digest("hex").slice(0, 12) };
  });
}

// Split membership comes from the judge itself. Only card_id and split name leave Python.
const SPLIT_PY = `
import json, sys
sys.path.insert(0, sys.argv[1])
import judge
print(json.dumps({"judge": judge.identity(), "split": {c["card_id"]: c["split"] for c in judge.load_reference()}}))
`;
function splits(): { judge: string; split: Record<string, string> } {
  const data = join(ROOT, "nuclear/cards/data");
  const inputs = [CSV, join(PRINT, "judge.py"), join(PRINT, "judge-v0.toml"),
    join(ROOT, "nuclear/gap-loop/lockbox.py"), join(ROOT, "nuclear/gap-loop/holdout.py"),
    join(data, "measured/ame-nubase-radii.csv"), join(data, "post2020/post2020_masses.csv"),
    join(data, "post2020/post2020_other.csv")];
  return cached("splits", inputs, () => {
    const p = Bun.spawnSync(["python3", "-B", "-c", SPLIT_PY, PRINT]);
    if (!p.success) throw new Error(`judge split failed: ${p.stderr.toString()}`);
    return JSON.parse(p.stdout.toString());
  });
}

const plateIds = () => readdirSync(PLATES).filter((f) => f.endsWith(".csv")).map((f) => f.slice(0, -4)).sort();

interface Residuals { label: string; axes: string; res: Map<string, number>; inFit: Set<string>; clip: number }
function residuals(id: string): Residuals {
  if (!plateIds().includes(id)) throw new RangeError(`unknown plate '${id}'`);
  const csv = join(PLATES, `${id}.csv`), json = join(PLATES, `${id}.json`);
  return cached(`plate:${id}`, [CSV, csv, json], () => {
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
    const res = new Map<string, number>(), inFit = new Set<string>();
    for (const row of parseCsv(readFileSync(csv, "utf8"))) {
      if (!row.value_keV) continue;
      const hit = targets.get(meta.axes === "A" ? `${+row.A}` : `${+row.Z},${+row.N}`);
      if (!hit) continue;
      res.set(hit.id, +row.value_keV - hit.ba!);
      if (["1", "true", "yes", "y", "t"].includes(row.in_fit.trim().toLowerCase())) inFit.add(hit.id);
    }
    // Colour range from dev cells only, so no held-out value sets a number on the page.
    const side = splits().split;
    const dev = [...res].filter(([k]) => side[k] === "dev").map(([, v]) => Math.abs(v)).sort((a, b) => a - b);
    const p95 = dev.length ? dev[Math.floor(0.95 * (dev.length - 1))] : 1000;
    const mag = 10 ** Math.floor(Math.log10(p95 || 1));
    const clip = [1, 2, 2.5, 5, 10].map((k) => k * mag).find((v) => v >= p95) ?? 10 * mag;
    return { label: meta.label, axes: meta.axes, res, inFit, clip };
  });
}

// ------------------------------------------------------------------ drawing

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const f = (v: number) => +v.toFixed(2);
const rect = (x: number, y: number, w: number, h: number, extra = "") =>
  `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}"${extra}/>`;
const line = (x1: number, y1: number, x2: number, y2: number, extra = 'class="ln"') =>
  `<line x1="${f(x1)}" y1="${f(y1)}" x2="${f(x2)}" y2="${f(y2)}" ${extra}/>`;
const text = (x: number, y: number, s: string, size: number, extra = "") =>
  `<text x="${f(x)}" y="${f(y)}" font-size="${size}"${extra ? " " + extra : ""}>${esc(s)}</text>`;
const MID = 'text-anchor="middle"', END = 'text-anchor="end"', BOLD = 'font-weight="bold"';

function mix(stops: [number, string][], v: number): string {
  if (v <= stops[0][0]) return stops[0][1];
  for (let i = 1; i < stops.length; i++) {
    const [b, cb] = stops[i], [a, ca] = stops[i - 1];
    if (v > b) continue;
    const t = (v - a) / (b - a);
    const ch = (c: string, k: number) => parseInt(c.slice(1 + 2 * k, 3 + 2 * k), 16);
    return "#" + [0, 1, 2].map((k) => Math.round(ch(ca, k) + t * (ch(cb, k) - ch(ca, k))).toString(16).padStart(2, "0")).join("");
  }
  return stops[stops.length - 1][1];
}
const inkOn = (fill: string) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(fill.slice(i, i + 2), 16));
  return 0.299 * r + 0.587 * g + 0.114 * b < 128 ? "#ffffff" : "#000000";
};

const BA_STOPS: [number, string][] = [[1000, "#2b0a52"], [5000, "#3b3f8f"], [7000, "#23788e"], [7600, "#23a283"],
  [8000, "#6cc95a"], [8400, "#d4e12e"], [8800, "#fde725"]];
const divStops = (c: number): [number, string][] => [[-c, "#2166ac"], [-c / 2, "#80b6d9"], [0, "#f7f7f7"], [c / 2, "#f09b7a"], [c, "#b2182b"]];
const HL_SHADES: [string, string, string][] = [
  ["stable", "#555555", "stable"], ["t_ge_1y", "#a6a6a6", "1 year or more"], ["t_1s_1y", "#d4d4d4", "1 s to 1 year"],
  ["t_1ms_1s", "#ececec", "1 ms to 1 s"], ["t_lt_1ms", "#ffffff", "under 1 ms, or unmeasured"],
];
const SPLIT_FILL: [string, string, string][] = [
  ["dev", "#9ecae1", "dev: theories may be fitted on it"], ["holdout", "#fdae6b", "holdout"],
  ["lockbox", "#7a0177", "lockbox"], ["none", "#ffffff", "not in the judge's reference"],
];

const MODE: Record<string, string> = { "B-": "β⁻", "B+": "β⁺", EC: "ε", A: "α", p: "p", n: "n", SF: "sf", "2B-": "2β⁻",
  "2B+": "2β⁺", "2p": "2p", "2n": "2n", IT: "IT", "e+": "e⁺", "B-n": "β⁻n", "B-2n": "β⁻2n", "B+p": "β⁺p", "B+A": "β⁺α" };
const abundanceText = (v: number) => `${v >= 99.99 && v < 100 ? v.toFixed(4) : +v.toPrecision(4)}%`;

type Paint = (x: Nuclide) => string;
function painter(ink: Ink, plate: string): Paint {
  if (ink === "ba") return (x) => (x.ba === null ? "#ffffff" : mix(BA_STOPS, x.ba));
  if (ink === "split") {
    const { split } = splits();
    return (x) => SPLIT_FILL.find(([k]) => k === (split[x.id] ?? "none"))![1];
  }
  if (ink === "residual") {
    const r = residuals(plate), stops = divStops(r.clip);
    return (x) => (r.res.has(x.id) ? mix(stops, r.res.get(x.id)!) : "#ffffff");
  }
  return (x) => (HL_SHADES.find(([k]) => k === x.cls) ?? HL_SHADES[4])[1];
}

const C = 40; // cell side, SVG units

function fit(x: number, y: number, s: string, size: number, color: string, extra = ""): string {
  const wide = s.length * size * 0.56 > C - 3;
  return text(x, y, s, size, `${MID} fill="${color}"${wide ? ` textLength="${C - 3}" lengthAdjust="spacingAndGlyphs"` : ""}${extra ? " " + extra : ""}`);
}

/** One nuclide square with its top-left corner at (x, y). `fill` is the ink colour. */
function cell(x: number, y: number, q: Nuclide, fill: string, ink: Ink): string {
  const color = inkOn(fill), mid = x + C / 2;
  let out = rect(x, y, C, C, ` class="c" fill="${fill}"`);
  // Naturally occurring: a black bar across the top (all inks; membership is not hidden by colour).
  if (q.abundance !== null) out += rect(x + 1, y + 1, C - 2, 4, ` fill="${ink === "halflife" && q.stable ? "#000" : "#222"}"`);
  out += fit(mid, y + 15, `${q.sym}${q.a}`, 11, color, BOLD);
  if (q.stable) {
    if (q.abundance !== null) out += fit(mid, y + 29, abundanceText(q.abundance), 9.5, color);
    return out;
  }
  out += fit(mid, y + 25, q.hl, 9, color);
  const modes = q.modes.slice(0, 2).map((m) => MODE[m] ?? m).join(" ");
  if (q.abundance !== null) out += fit(mid, y + 35.5, abundanceText(q.abundance), 8, color);
  else if (modes) out += fit(mid, y + 35.5, modes, 8.5, color);
  return out;
}

type Pt = [number, number];
function hull(points: Pt[]): Pt[] {
  const p = [...points].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const cross = (o: Pt, a: Pt, b: Pt) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const half = (list: Pt[]) => {
    const h: Pt[] = [];
    for (const q of list) {
      while (h.length > 1 && cross(h[h.length - 2], h[h.length - 1], q) <= 0) h.pop();
      h.push(q);
    }
    h.pop();
    return h;
  };
  return [...half(p), ...half([...p].reverse())];
}
/** [left, right] of a convex polygon at height y, or null. */
function spanAt(poly: Pt[], y: number): [number, number] | null {
  const xs: number[] = [];
  for (let i = 0; i < poly.length; i++) {
    const [x1, y1] = poly[i], [x2, y2] = poly[(i + 1) % poly.length];
    if (y1 !== y2 && y >= Math.min(y1, y2) && y <= Math.max(y1, y2)) xs.push(x1 + ((y - y1) / (y2 - y1)) * (x2 - x1));
  }
  return xs.length ? [Math.min(...xs), Math.max(...xs)] : null;
}

const BANDS: [number, number][] = [[0, 39], [40, 79], [80, 118]];
const LABEL_W = 5.6 * C, PAD = 22, MARGIN = 70, TITLE_H = 250, BAND_GAP = 30;

interface Band { lo: number; hi: number; rows: Map<number, Nuclide[]>; x0: number; yLo: number; poly: Pt[] }

const ASPECT = 1.6; // page width / height

/** Bands step down the page by a stagger chosen so the page comes out close to ASPECT. */
function layout(list: Nuclide[]) {
  let best = place(list, 0);
  for (let stagger = 1; stagger <= 40; stagger++) {
    const next = place(list, stagger);
    if (Math.abs(next.width / next.height - ASPECT) < Math.abs(best.width / best.height - ASPECT)) best = next;
  }
  return best;
}

function place(list: Nuclide[], stagger: number) {
  const top = TITLE_H;
  const zMax = Math.max(...list.map((q) => q.z));
  const ranges = BANDS.map(([lo, hi], i) => [lo, i === BANDS.length - 1 ? Math.max(hi, zMax) : hi] as [number, number]);
  const bands: Band[] = [];
  ranges.forEach(([lo, hi], i) => {
    const rows = new Map<number, Nuclide[]>();
    for (const q of list) if (q.z >= lo && q.z <= hi) rows.set(q.z, [...(rows.get(q.z) ?? []), q]);
    const yLo = top + (hi - lo + i * stagger) * C; // top edge of the lowest row
    const rects: Pt[] = [];
    for (const [z, qs] of rows) {
      const ns = qs.map((q) => q.n), y = yLo - (z - lo) * C;
      const left = Math.min(...ns) * C - LABEL_W, right = (Math.max(...ns) + 1) * C;
      for (const [x, yy] of [[left, y], [right, y], [left, y + C], [right, y + C]] as Pt[])
        for (const dx of [-PAD, PAD]) for (const dy of [-PAD, PAD]) rects.push([x + dx, yy + dy]);
    }
    // room for the N numbers under the lowest cells
    const low = new Map<number, number>();
    for (const qs of rows.values()) for (const q of qs) low.set(q.n, Math.min(low.get(q.n) ?? 999, q.z));
    for (const [n, z] of low) rects.push([(n + 1) * C + PAD / 2, yLo - (z - lo) * C + C + 36]);
    let poly = hull(rects);
    let x0 = MARGIN - Math.min(...poly.map((p) => p[0]));
    // Push right until this band's outline clears every band already placed.
    for (const prev of bands)
      for (let y = Math.min(...poly.map((p) => p[1])); y <= Math.max(...poly.map((p) => p[1])); y += C / 4) {
        const a = spanAt(prev.poly, y), b = spanAt(poly, y);
        if (a && b) x0 = Math.max(x0, a[1] - b[0] + BAND_GAP);
      }
    poly = poly.map(([x, y]) => [x + x0, y]);
    bands.push({ lo, hi, rows, x0, yLo, poly });
  });
  const width = Math.max(...bands.flatMap((b) => b.poly.map((p) => p[0]))) + MARGIN;
  const pageH = Math.max(...bands.flatMap((b) => b.poly.map((p) => p[1]))) + MARGIN;
  return { bands, width: Math.ceil(width), height: Math.ceil(pageH) };
}

const MAGIC = [2, 8, 20, 28, 50, 82, 126];

function drawBand(band: Band, paint: Paint, ink: Ink, fit_: Set<string>): string {
  const { rows, x0, yLo, lo, poly } = band;
  const xOf = (n: number) => x0 + n * C, yOf = (z: number) => yLo - (z - lo) * C;
  let out = `<polygon class="frame" points="${poly.map(([x, y]) => `${f(x)},${f(y)}`).join(" ")}"/>`;
  const low = new Map<number, number>(), have = new Set<string>();
  for (const [z, qs] of rows) {
    const first = Math.min(...qs.map((q) => q.n)), y = yOf(z), x = xOf(first);
    out += text(x - 52, y + C / 2 + 6, ELEMENTS[z] ?? qs[0].sym, 21, `${END} ${BOLD}`);
    out += text(x - 12, y + C / 2 + 6, String(z), 18, END);
    for (const q of qs) {
      out += cell(xOf(q.n), y, q, paint(q), ink);
      if (fit_.has(q.id)) out += `<circle cx="${f(xOf(q.n) + C - 3.8)}" cy="${f(y + C - 3.8)}" r="2" fill="#000"/>`;
      low.set(q.n, Math.min(low.get(q.n) ?? 999, z));
      have.add(`${z},${q.n}`);
    }
  }
  // Heavy rules bracket the magic-number rows and columns.
  let rules = "";
  for (const key of have) {
    const [z, n] = key.split(",").map(Number), x = xOf(n), y = yOf(z);
    if (MAGIC.includes(z)) rules += `M${x} ${y}h${C}M${x} ${y + C}h${C}`;
    if (MAGIC.includes(n)) rules += `M${x} ${y}v${C}M${x + C} ${y}v${C}`;
  }
  out += `<path d="${rules}" stroke="#000" stroke-width="3" stroke-linecap="square" fill="none"/>`;
  // N = 0 is skipped: its number would land on the neutron row's own label.
  for (const [n, z] of low) if (n > 0) out += text(xOf(n) + C / 2, yOf(z) + C + 21, String(n), 15, MID);
  return out;
}

function box(x: number, y: number, w: number, h: number, title: string): string {
  return rect(x, y, w, h, ' class="box"') + text(x + 24, y + 40, title, 26, BOLD) +
    line(x + 24, y + 47, x + 24 + title.length * 15.5, y + 47);
}

function arrow(x1: number, y1: number, x2: number, y2: number, width = 2.5): string {
  return line(x1, y1, x2, y2, `stroke="#000" stroke-width="${width}" marker-end="url(#head)"`);
}

/** Part A: the whole chart in one small plot. */
function overview(x: number, y: number, w: number, h: number, list: Nuclide[], paint: Paint, ink: Ink): string {
  const px = x + 90, py = y + h - 80, nMax = 180, zMax = 125;
  const s = Math.min((w - 120) / nMax, (h - 160) / zMax);
  const X = (n: number) => px + n * s, Y = (z: number) => py - z * s;
  let out = box(x, y, w, h, "PART A:");
  out += text(x + 150, y + 40, "the whole chart, Z against N", 22);
  for (const q of list) {
    const fill = ink === "halflife" ? (q.stable ? "#000" : "#b0b0b0") : paint(q);
    out += rect(X(q.n), Y(q.z + 1), s + 0.3, s + 0.3, ` fill="${fill === "#ffffff" ? "#dddddd" : fill}"`);
  }
  out += line(px, py, px + nMax * s, py) + line(px, py, px, py - zMax * s);
  for (let n = 0; n <= nMax; n += 10) out += line(X(n), py, X(n), py + 7) + text(X(n), py + 26, String(n), 15, MID);
  for (let z = 0; z <= 120; z += 10) out += line(px - 7, Y(z), px, Y(z)) + text(px - 11, Y(z) + 5, String(z), 15, END);
  out += line(X(0), Y(0), X(112), Y(112), 'class="ln" stroke-dasharray="9 6"') + text(X(112) + 6, Y(112) - 4, "N = Z", 19);
  out += text(px + (nMax * s) / 2, py + 56, "NEUTRON NUMBER, N", 18, `${MID} ${BOLD}`);
  out += text(0, 0, "PROTON NUMBER, Z", 18, `${MID} ${BOLD} transform="translate(${f(x + 34)} ${f(py - (zMax * s) / 2)}) rotate(-90)"`);
  if (ink === "halflife") {
    out += rect(X(120), Y(30), 14, 14, ' fill="#000"') + text(X(120) + 22, Y(30) + 13, "stable", 18);
    out += rect(X(120), Y(18), 14, 14, ' fill="#b0b0b0"') + text(X(120) + 22, Y(18) + 13, "radioactive", 18);
  }
  return out;
}

/** Part B: how to read a cell. */
function legend(x: number, y: number, w: number, h: number, ink: Ink, paint: Paint): string {
  let out = box(x, y, w, h, "PART B:") + text(x + 150, y + 40, "how to read a square", 22);
  const find = (id: string) => nuclides().list.find((q) => q.id === id)!;
  const samples: [string, string, string[]][] = [
    ["Stable", "nuc-8-8", ["symbol and mass number A", "natural abundance, atom %"]],
    ["Radioactive", "nuc-6-8", ["symbol and A", "half-life (ground state)", "main decay modes"]],
    ["Natural radioactive", "nuc-19-21", ["bar: found in nature", "half-life", "natural abundance"]],
    ["Estimated (#)", "nuc-8-18", ["# marks a half-life estimated", "from systematics"]],
  ];
  let cy = y + 74;
  for (const [name, id, notes] of samples) {
    const q = find(id);
    if (!q) continue;
    out += text(x + 24, cy + 48, name, 20, BOLD);
    out += `<g transform="translate(${f(x + 250)} ${f(cy)}) scale(2.2)">${cell(0, 0, q, paint(q), ink)}</g>`;
    notes.forEach((s, i) => {
      const ny = cy + (notes.length === 3 ? [30, 56, 78] : [31, 63])[i];
      out += line(x + 342, ny - 6, x + 366, ny - 6) + text(x + 372, ny, s, 18);
    });
    cy += 108;
  }
  return out;
}

/** The key of the current ink, 760×260. */
function inkKey(ink: Ink, plate: string): string {
  const x = 0, w = 760;
  let out = rect(0, 0, w, 260, ' class="box"'), cy = 42;
  const swatch = (sx: number, sy: number, fill: string, label: string) =>
    rect(sx, sy, 28, 28, ` class="c" fill="${fill}"`) + text(sx + 38, sy + 21, label, 19);
  const scale = (stops: [number, string][], ticks: number[], label: (v: number) => string) => {
    const lo = stops[0][0], hi = stops[stops.length - 1][0], bw = w - 100, n = 100;
    let s = "";
    for (let i = 0; i < n; i++)
      s += rect(x + 50 + (i * bw) / n, cy + 16, bw / n + 0.6, 34, ` fill="${mix(stops, lo + ((i + 0.5) / n) * (hi - lo))}"`);
    s += rect(x + 50, cy + 16, bw, 34, ' class="c" fill="none"');
    for (const t of ticks) {
      const tx = x + 50 + ((t - lo) / (hi - lo)) * bw;
      s += line(tx, cy + 50, tx, cy + 58) + text(tx, cy + 78, label(t), 17, MID);
    }
    return s;
  };
  if (ink === "halflife") {
    out += text(x + 24, cy, "SHADE: half-life", 20, BOLD);
    HL_SHADES.forEach(([, fill, label], i) => (out += swatch(x + 24 + (i % 2) * 330, cy + 14 + Math.floor(i / 2) * 38, fill, label)));
  } else if (ink === "ba") {
    out += text(x + 24, cy, "COLOUR: measured binding energy per nucleon, MeV", 20, BOLD);
    out += scale(BA_STOPS, [1000, 3000, 5000, 7000, 8000, 8800], (v) => (v / 1000).toFixed(v % 1000 ? 1 : 0));
    out += swatch(x + 24, cy + 96, "#ffffff", "white: no measured value (AME2020 # left out)");
  } else if (ink === "split") {
    out += text(x + 24, cy, `COLOUR: judge membership (${splits().judge})`, 20, BOLD);
    SPLIT_FILL.forEach(([, fill, label], i) => (out += swatch(x + 24 + (i % 2) * 330, cy + 14 + Math.floor(i / 2) * 38, fill, label)));
    out += text(x + 24, cy + 118, "Membership only. No held-out value is shown.", 18);
  } else {
    const r = residuals(plate), c = r.clip;
    out += text(x + 24, cy, `COLOUR: plate “${plate}” minus measured B/A, keV`, 20, BOLD);
    out += scale(divStops(c), [-c, -c / 2, 0, c / 2, c], (v) => `${v > 0 ? "+" : ""}${v}`);
    out += text(x + 24, cy + 108, "Blue: plate too low. Red: too high. Ends are clipped.", 18);
    out += text(x + 24, cy + 134, `Dot: cell was in the plate's fit. White: not covered.`, 18);
    if (r.axes === "A") out += text(x + 24, cy + 160, "A-axis plate: drawn on the most-bound isobar of each A.", 18);
  }
  return out;
}

/** Part C: where a decay takes a nucleus. */
function decays(x: number, y: number, w: number, h: number): string {
  let out = box(x, y, w, h, "PART C:") + text(x + 150, y + 40, "where each decay goes", 22);
  const s = 78, gx = x + (w - 5 * s) / 2, gy = y + 100;
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) out += rect(gx + i * s, gy + j * s, s, s, ' class="c" fill="none"');
  const at = (dn: number, dz: number): Pt => [gx + (2 + dn + 0.5) * s, gy + (2 - dz + 0.5) * s];
  const [cx, cy] = at(0, 0);
  out += rect(cx - s / 2, cy - s / 2, s, s, ' fill="#555"') + text(cx, cy + 7, "Z, N", 20, `${MID} ${BOLD} fill="#fff"`);
  const go = (dn: number, dz: number, label: string, sub: string) => {
    const [tx, ty] = at(dn, dz), len = Math.hypot(tx - cx, ty - cy), ux = (tx - cx) / len, uy = (ty - cy) / len;
    const start = s * (dn && dz ? 0.68 : 0.5);
    out += arrow(cx + ux * start, cy + uy * start, tx - ux * 24, ty - uy * 24, 3);
    out += text(tx, ty + 2, label, 25, `${MID} ${BOLD}`) + text(tx, ty + 23, sub, 14, MID);
  };
  go(-1, 1, "β⁻", "Z+1, N−1");
  go(1, -1, "β⁺ ε", "Z−1, N+1");
  go(-2, -2, "α", "Z−2, N−2");
  go(0, -1, "p", "Z−1");
  go(-1, 0, "n", "N−1");
  out += arrow(gx - 20, gy + 5 * s + 16, gx - 20, gy + 4 * s) + text(gx - 20, gy + 4 * s - 10, "Z", 20, `${MID} ${BOLD}`);
  out += arrow(gx - 20, gy + 5 * s + 16, gx + s, gy + 5 * s + 16) + text(gx + s + 18, gy + 5 * s + 23, "N", 20, `${MID} ${BOLD}`);
  out += text(x + w / 2 + 40, y + h - 20, "Heavy rules mark magic numbers 2, 8, 20, 28, 50, 82, 126.", 17, MID);
  return out;
}

type Box = [number, number, number, number]; // x, y, width, height

/** Does the rectangle touch the convex polygon? Separating-axis test. */
function hits([x, y, w, h]: Box, poly: Pt[]): boolean {
  const corners: Pt[] = [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
  const axes: Pt[] = [[1, 0], [0, 1], ...poly.map(([x1, y1], i) => {
    const [x2, y2] = poly[(i + 1) % poly.length];
    return [y1 - y2, x2 - x1] as Pt;
  })];
  return axes.every(([ax, ay]) => {
    const a = corners.map(([u, v]) => u * ax + v * ay), b = poly.map(([u, v]) => u * ax + v * ay);
    return Math.max(...a) > Math.min(...b) && Math.max(...b) > Math.min(...a);
  });
}
const asPoly = ([x, y, w, h]: Box): Pt[] => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];

/** The largest scale at which a w×h inset fits clear of `taken` in the anchor's quarter of the page, as near that corner as it can. */
function findSpot(w: number, h: number, anchor: Pt, taken: Pt[][], width: number, height: number, max: number) {
  const m = MARGIN * 0.6, gap = 24;
  for (let scale = max; scale > 0.3; scale -= 0.04) {
    const bw = w * scale, bh = h * scale;
    let best: { x: number; y: number; d: number } | null = null;
    for (let x = m; x <= width - m - bw + 0.1; x += (width - 2 * m - bw) / 120)
      for (let y = m; y <= height - m - bh + 0.1; y += (height - 2 * m - bh) / 90) {
        if ((x + bw / 2 < width / 2) !== (anchor[0] === 0) || (y + bh / 2 < height / 2) !== (anchor[1] === 0)) continue;
        const d = Math.hypot(x + anchor[0] * bw - anchor[0] * width, y + anchor[1] * bh - anchor[1] * height);
        if (best && d >= best.d) continue;
        if (!taken.some((p) => hits([x - gap, y - gap, bw + 2 * gap, bh + 2 * gap], p))) best = { x, y, d };
      }
    if (best) return { ...best, scale, rect: [best.x, best.y, bw, bh] as Box };
  }
  throw new Error(`no room for a ${w}x${h} inset`);
}

function chart(ink: Ink, plate: string): string {
  const { list, sha } = nuclides();
  const paint = painter(ink, plate);
  const { bands, width, height } = layout(list);
  const inFit = ink === "residual" ? residuals(plate).inFit : new Set<string>();
  const subtitle = {
    halflife: "ground states, shaded by half-life",
    ba: "ground states, inked by measured binding energy per nucleon",
    split: "ground states, inked by dev / holdout / lockbox membership",
    residual: ink === "residual" ? `residual ink: ${residuals(plate).label}, minus measurement` : "",
  }[ink];

  let out = `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" font-family="Helvetica, Arial, 'Liberation Sans', sans-serif">
<title>Chart of the Nuclides (${ink}${ink === "residual" ? " " + esc(plate) : ""})</title>
<defs><marker id="head" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z"/></marker></defs>
<style>.c{stroke:#000;stroke-width:.8}.ln{stroke:#000;stroke-width:1.5}.frame{fill:none;stroke:#000;stroke-width:2}.box{fill:#fff;stroke:#000;stroke-width:2}</style>
<rect width="100%" height="100%" fill="#fff"/>`;

  // Title: centred in the free space right of the first band's top.
  const titleX = width * 0.5;
  out += text(titleX, 145, "CHART OF THE NUCLIDES", 128, `${MID} ${BOLD} word-spacing="34" letter-spacing="2"`);
  out += text(titleX, 202, `${subtitle}  ·  ${list.length} nuclides`, 30, MID);

  for (const band of bands) out += drawBand(band, paint, ink, inFit);

  // Axis arrows beside the foot of the first band.
  const b0 = bands[0], ax = MARGIN + 30, ay = b0.yLo + C + 150;
  out += arrow(ax, ay, ax, ay - 170, 3) + text(ax, ay - 184, "Z", 34, `${MID} ${BOLD}`);
  out += arrow(ax, ay, ax + 170, ay, 3) + text(ax + 198, ay + 12, "N", 34, `${MID} ${BOLD}`);

  // Insets go into whatever the diagonal bands leave empty, each as near its poster corner as it fits.
  const taken: Pt[][] = [...bands.map((b) => b.poly), asPoly([titleX - 930, 20, 1860, 200]),
    asPoly([ax - 20, ay - 220, 250, 245])];
  const inset = (w: number, h: number, anchor: Pt, max: number, draw: () => string) => {
    const spot = findSpot(w, h, anchor, taken, width, height, max);
    taken.push(asPoly(spot.rect));
    out += `<g transform="translate(${f(spot.x)} ${f(spot.y)}) scale(${f(spot.scale)})">${draw()}</g>`;
  };
  inset(800, 620, [0, 0], 1.3, () => overview(0, 0, 800, 620, list, paint, ink));
  inset(660, 520, [0, 1], 1.25, () => legend(0, 0, 660, 520, ink, paint));
  inset(760, 260, [1, 0], 1.7, () => inkKey(ink, plate));
  const notes = [
    "Half-lives, decay modes, abundances: NUBASE2020.",
    "Binding energies: AME2020 (measured values only).",
    "Table: nuclear/cards/data/measured/nuclides.csv",
    `sha256 ${sha}…`,
    "Observed ground states only; isomers are not drawn.",
    ink === "residual" || ink === "split" ? `Judge ${splits().judge}` : "Drawn by proto/clebsch/wallchart/server.ts",
  ];
  inset(620, 810, [1, 1], 1.25, () => decays(0, 0, 620, 560) + rect(0, 590, 620, 220, ' class="box"') +
    text(24, 626, "SOURCES", 22, BOLD) + notes.map((s, i) => text(24, 658 + i * 27, s, 19)).join(""));
  return out + "\n</svg>\n";
}

// ------------------------------------------------------------------ snapshots

interface Entry { time: string; ink: Ink; plate?: string; sha256: string; svg: string; png: string | null }
const INDEX = join(SNAPS, "index.json");
const readIndex = (): Entry[] => (existsSync(INDEX) ? JSON.parse(readFileSync(INDEX, "utf8")) : []);

const targets = (): [Ink, string][] => [["halflife", ""], ["ba", ""], ["split", ""],
  ...SNAP_PLATES.filter((p) => plateIds().includes(p)).map((p) => ["residual", p] as [Ink, string])];

function stamp(d = new Date()): string {
  const p = (v: number) => String(v).padStart(2, "0");
  return `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}`;
}

async function screenshot(svgPath: string, pngPath: string, svg: string): Promise<boolean> {
  const [, w, h] = svg.match(/width="(\d+)" height="(\d+)"/)!;
  const proc = Bun.spawn([CHROMIUM, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
    `--window-size=${w},${h}`, `--screenshot=${pngPath}`, `file://${svgPath}`], { stdout: "ignore", stderr: "ignore", timeout: 120_000 });
  return (await proc.exited) === 0 && existsSync(pngPath);
}

let snapping = false;
/** Write a snapshot for each target whose SVG hash differs from its last one (all of them if force). */
async function snapshot(force = false): Promise<void> {
  if (snapping) return;
  snapping = true;
  try {
    mkdirSync(SNAPS, { recursive: true });
    for (const [ink, plate] of targets()) {
      try {
        const svg = chart(ink, plate);
        const sha256 = createHash("sha256").update(svg).digest("hex");
        const last = readIndex().findLast((e) => e.ink === ink && (e.plate ?? "") === plate);
        if (!force && last?.sha256 === sha256 && last.png) continue;
        const base = `${stamp()}-${ink}${plate ? "-" + plate : ""}`;
        const svgPath = join(SNAPS, `${base}.svg`), pngPath = join(SNAPS, `${base}.png`);
        writeFileSync(svgPath, svg);
        const ok = await screenshot(svgPath, pngPath, svg);
        const entry: Entry = { time: new Date().toISOString(), ink, ...(plate && { plate }), sha256, svg: `${base}.svg`, png: ok ? `${base}.png` : null };
        // Re-read: `bun run snap` may run beside the server.
        writeFileSync(INDEX + ".tmp", JSON.stringify([...readIndex(), entry], null, 1) + "\n");
        renameSync(INDEX + ".tmp", INDEX);
        console.log(`snapshot ${svgPath}${ok ? " + png" : " (png FAILED)"}`);
      } catch (e) {
        console.error(`snapshot ${ink} ${plate}: ${e}`);
      }
    }
  } finally {
    snapping = false;
  }
}

// ------------------------------------------------------------------ server

function page(ink: Ink, plate: string): string {
  const q = `ink=${ink}${ink === "residual" ? `&plate=${encodeURIComponent(plate)}` : ""}`;
  const link = (i: Ink, label: string) => `<a href="/?ink=${i}"${i === ink ? ' class="on"' : ""}>${label}</a>`;
  const options = plateIds().map((p) => `<option${p === plate ? " selected" : ""}>${esc(p)}</option>`).join("");
  return `<!doctype html><meta charset="utf-8"><title>Chart of the Nuclides</title>
<style>body{margin:0;background:#ddd;font:14px system-ui}nav{position:sticky;left:0;padding:8px 12px;display:flex;gap:14px;align-items:center}
a{color:#000}a.on{font-weight:bold}img{display:block;width:100%;background:#fff;cursor:zoom-in}img.z{width:auto;max-width:none;cursor:zoom-out}</style>
<nav>${link("halflife", "half-life")}${link("ba", "B/A")}${link("split", "split")}
<label>residual <select onchange="location='/?ink=residual&plate='+this.value"><option value="" ${ink === "residual" ? "" : "selected"} disabled>plate…</option>${options}</select></label>
<a href="/chart.svg?${q}">chart.svg</a><span>click the chart to zoom</span></nav>
<img src="/chart.svg?${q}" alt="Chart of the Nuclides" onclick="const r=this.getBoundingClientRect(),x=(event.clientX-r.left)/r.width,y=(event.clientY-r.top)/r.height;if(this.classList.toggle('z'))scrollTo(x*this.width-innerWidth/2,y*this.height-innerHeight/2)">`;
}

function handle(req: Request): Response {
  const url = new URL(req.url);
  if (url.pathname !== "/" && url.pathname !== "/chart.svg") return new Response("not found\n", { status: 404 });
  const ink = (url.searchParams.get("ink") || "halflife") as Ink;
  if (!INKS.includes(ink)) return new Response(`ink must be one of ${INKS.join(", ")}\n`, { status: 400 });
  const plate = ink === "residual" ? url.searchParams.get("plate") || "semf" : "";
  try {
    if (plate && !plateIds().includes(plate)) throw new RangeError(`unknown plate '${plate}'`);
    if (url.pathname === "/") return new Response(page(ink, plate), { headers: { "content-type": "text/html; charset=utf-8" } });
    return new Response(chart(ink, plate), { headers: { "content-type": "image/svg+xml; charset=utf-8", "cache-control": "no-cache" } });
  } catch (e) {
    if (e instanceof RangeError) return new Response(`${e.message}\n`, { status: 400 });
    console.error(e);
    return new Response("chart failed; see the server log\n", { status: 500 });
  }
}

if (process.argv[2] === "snap") await snapshot(true);
else {
  const server = Bun.serve({ hostname: HOST, port: PORT, fetch: handle });
  console.log(`wallchart on http://${server.hostname}:${server.port}/  (snapshots every ${SNAP_MINUTES} min on change)`);
  await snapshot();
  setInterval(snapshot, SNAP_MINUTES * 60_000);
}
