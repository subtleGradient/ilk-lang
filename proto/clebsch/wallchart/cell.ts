// One nuclide square and every mark on it. A square is drawn in its own 100×100 space.
import { FIELD, fieldScale } from "./shape";
import type { Overall } from "./zooData";
import { drawn, gammas, glyphImages, post2020, residuals, splits, type Assembly, type Family, type Line, type Nuclide, type Shape, type Tier } from "./data";

export const INKS = ["colour", "halflife", "ba", "residual", "split", "confidence", "gamma"] as const;
export type Ink = (typeof INKS)[number];

export const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
export const f = (v: number) => +v.toFixed(2);
export const rect = (x: number, y: number, w: number, h: number, extra = "") =>
  `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}"${extra}/>`;
export const line = (x1: number, y1: number, x2: number, y2: number, extra = 'class="ln"') =>
  `<line x1="${f(x1)}" y1="${f(y1)}" x2="${f(x2)}" y2="${f(y2)}" ${extra}/>`;
export const text = (x: number, y: number, s: string, size: number, extra = "") =>
  `<text x="${f(x)}" y="${f(y)}" font-size="${size}"${extra ? " " + extra : ""}>${esc(s)}</text>`;
export const MID = 'text-anchor="middle"', END = 'text-anchor="end"', BOLD = 'font-weight="bold"';

// ------------------------------------------------------------------ colour

export function mix(stops: [number, string][], v: number): string {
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
/** The fill of a holdout or lockbox square in the inks that show values: neutral, and the same whatever it holds. */
export const RESERVED = "url(#reserved)";
export const inkOn = (fill: string) => {
  if (fill === RESERVED) return "#000000";
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(fill.slice(i, i + 2), 16));
  return 0.299 * r + 0.587 * g + 0.114 * b < 135 ? "#ffffff" : "#000000";
};

// Decay-mode families, each from short-lived (pale) to long-lived (deep).
export const FAMILIES: [Family, string, string[]][] = [
  ["bm", "β⁻", ["#e6f2fc", "#c0ddf6", "#92c5ee", "#58a0e2", "#1d68bb"]],
  ["bp", "β⁺ / EC", ["#fde8ec", "#fac7d1", "#f49cad", "#e5677f", "#b82a4a"]],
  ["alpha", "α", ["#fffbe3", "#fff3ab", "#ffe766", "#fbd01a", "#d5a300"]],
  ["sf", "spontaneous fission", ["#e6f6e4", "#c2e9be", "#93d78d", "#55ba55", "#22822f"]],
  ["p", "proton emission", ["#ffefdf", "#ffd7ac", "#ffb76e", "#f68c2a", "#c45f00"]],
  ["n", "neutron emission", ["#f2eafb", "#ddcaf3", "#c3a3e7", "#9f72d2", "#6c3ca8"]],
  ["other", "cluster / isomeric", ["#e0f5f3", "#b3e7e2", "#7fd3cc", "#3cb3ac", "#117a75"]],
  ["unknown", "mode not known", ["#ffffff", "#efefef", "#dddddd", "#c6c6c6", "#a8a8a8"]],
];
export const STABLE_FILL = "#1c1c1c";
export const HL_BINS = ["< 1 ms or ?", "1 ms – 1 s", "1 s – 1 h", "1 h – 1 y", "≥ 1 y"];
export function hlBin(q: Nuclide): number {
  const s = q.hlSeconds;
  if (s === null) return q.cls === "t_ge_1y" ? 4 : 0;
  return s < 1e-3 ? 0 : s < 1 ? 1 : s < 3600 ? 2 : s < 3.156e7 ? 3 : 4;
}
export const GREYS = ["#ffffff", "#ececec", "#d6d6d6", "#bdbdbd", "#a2a2a2"];

export const BA_STOPS: [number, string][] = [[1000, "#2b0a52"], [5000, "#3b3f8f"], [7000, "#23788e"], [7600, "#23a283"],
  [8000, "#6cc95a"], [8400, "#d4e12e"], [8800, "#fde725"]];
export const divStops = (c: number): [number, string][] => [[-c, "#2166ac"], [-c / 2, "#80b6d9"], [0, "#f7f7f7"], [c / 2, "#f09b7a"], [c, "#b2182b"]];
export const SPLIT_FILL: [string, string, string][] = [
  ["dev", "#9ecae1", "dev: theories may be fitted on it"], ["holdout", "#fdae6b", "holdout"],
  ["lockbox", "#a8509f", "lockbox"], ["none", "#ffffff", "not in the judge's reference"],
];
export const TIER_FILL: Record<Tier, string> = { confirmed: "#5fbf72", estimate: "#f7d94c", rough: "#f19a4b", unknown: "#e6e6e6" };
export const TIER_NOTE: Record<Tier, string> = {
  confirmed: "confirmed shape", estimate: "estimated shape", rough: "rough guess (drawn blurred)", unknown: "shape unknown",
};

export type Paint = (q: Nuclide) => string;
export function painter(ink: Ink, plate: string): Paint {
  const mode: Paint = (q) => (q.stable ? STABLE_FILL : FAMILIES.find(([k]) => k === q.family)![2][hlBin(q)]);
  if (ink === "colour") return mode;
  if (ink === "halflife") return (q) => (q.stable ? "#4a4a4a" : GREYS[hlBin(q)]);
  if (ink === "ba" || ink === "residual") {
    // Custody: a value is coloured only for a cell the judge calls dev. Anything else with a value is hatched.
    const { split } = splits();
    const value = ink === "ba" ? (q: Nuclide) => q.ba : (q: Nuclide) => residuals(plate).res.get(q.id) ?? null;
    const stops = ink === "ba" ? BA_STOPS : divStops(residuals(plate).clip);
    return (q) => {
      const side = split[q.id];
      if (side === "holdout" || side === "lockbox" || (side !== "dev" && ink === "ba" && q.ba !== null)) return RESERVED;
      const v = side === "dev" ? value(q) : null;
      return v === null ? "#ffffff" : mix(stops, v);
    };
  }
  if (ink === "split") {
    const { split } = splits();
    return (q) => SPLIT_FILL.find(([k]) => k === (split[q.id] ?? "none"))![1];
  }
  if (ink === "confidence") {
    const map = drawn();
    return (q) => TIER_FILL[map.get(q.id)?.tier ?? "unknown"];
  }
  return (q) => (q.stable ? "#3a3a3a" : mix([[0, "#ffffff"], [1, mode(q)]], 0.45)); // gamma
}

// ------------------------------------------------------------------ vortex knots (nuclide pages only)

export const DEFS = `<defs>
<marker id="head" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z"/></marker>
<pattern id="reserved" patternUnits="userSpaceOnUse" width="9" height="9" patternTransform="rotate(45)"><rect width="9" height="9" fill="#dcdcdc"/><rect width="3" height="9" fill="#b4b4b4"/></pattern>
<filter id="blur" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="0.55"/></filter>
<g id="b-ok"><circle r="9" fill="#1f9d46" stroke="#fff" stroke-width="1.6"/><path d="M-4.6 0.4L-1.4 3.8L4.8 -3.4" fill="none" stroke="#fff" stroke-width="2.6"/></g>
<g id="b-warn"><path d="M0 -10L10.5 8.5L-10.5 8.5Z" fill="#ffd21f" stroke="#000" stroke-width="1.4" stroke-linejoin="round"/><path d="M0 -4V2.4" stroke="#000" stroke-width="2.4"/><circle cy="5.6" r="1.4"/></g>
</defs>`;

// Fixed view of every shape: turned 30° about the vertical, then tipped 50° toward the reader.
const YAW = (30 * Math.PI) / 180, PITCH = (50 * Math.PI) / 180;
/** Model (x, y, z) with z up → screen (right, down) and depth toward the reader. */
function project(x: number, y: number, z: number): [number, number, number] {
  const u = x * Math.cos(YAW) - y * Math.sin(YAW), v = x * Math.sin(YAW) + y * Math.cos(YAW);
  return [u, -(z * Math.cos(PITCH) - v * Math.sin(PITCH)), v * Math.cos(PITCH) + z * Math.sin(PITCH)];
}

type Pt = [number, number];
export function hull(points: Pt[]): Pt[] {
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

const TUBES = { core: { r: 2.5, edge: "#101a2e", body: "#8fa6c9", shine: "#eef4ff" },
  link: { r: 1.5, edge: "#3b1b08", body: "#d98a4e", shine: "#ffe3c8" } };

const glyphCache = new Map<Shape, string>();
/**
 * Two vortex lines of the solution as shaded tubes, centred on (0, 0) in a circle of radius 20. Short pieces are
 * painted from back to front, so one line passes correctly over or under the other.
 */
export function glyph(s: Shape): string {
  let out = glyphCache.get(s);
  if (out !== undefined) return out;
  const R = 20;
  const pieces: { d: number; pts: Pt[]; kind: keyof typeof TUBES }[] = [];
  const all = [...s.knot!.core, ...s.knot!.link].flat().map(([x, y, z]) => project(x, y, z));
  const scale = (R - 1.5) / Math.max(...all.map((p) => Math.hypot(p[0], p[1])), 1e-9);
  for (const kind of ["core", "link"] as const)
    for (const loop of s.knot![kind]) {
      const p = loop.map(([x, y, z]) => project(x, y, z));
      for (let i = 0; i < p.length; i += 2) {
        const run = [0, 1, 2, 3].map((k) => p[(i + k) % p.length]); // overlaps the next piece, which hides the joint
        pieces.push({ d: run[1][2], pts: run.map(([u, v]) => [u * scale, v * scale] as Pt), kind });
      }
    }
  pieces.sort((a, b) => a.d - b.d);
  out = pieces.map(({ pts, kind }) => {
    const t = TUBES[kind], d = `M${pts.map(([x, y]) => `${f(x)} ${f(y)}`).join("L")}`;
    const stroke = (color: string, width: number, cap = "round", shift = 0) =>
      `<path d="${d}" stroke="${color}" stroke-width="${f(width)}" stroke-linecap="${cap}"${shift ? ` transform="translate(${f(-shift)} ${f(-shift)})"` : ""}/>`;
    // the outline stops square at the piece's ends, so it never stripes the neighbouring piece
    return stroke(t.edge, 2 * t.r + 0.9, "butt") + stroke(t.body, 2 * t.r - 0.2) + stroke(t.shine, t.r * 0.55, "round", t.r * 0.38);
  }).join("");
  out = `<g fill="none" stroke-linejoin="round">${out}</g>`;
  glyphCache.set(s, out);
  return out;
}

// ------------------------------------------------------------------ the captured 3D picture

/** The box of a square that holds the picture (its own aspect is kept). */
export const ART = { x: 11, y: 29, w: 78, h: 55.5 };

/**
 * Each picture once, to be placed with <use>. They are inlined as data: URIs because the poster is shown as an
 * <img>, and an SVG image may not fetch other files.
 */
export function glyphDefs(used: string): string {
  const cards = new Set([...used.matchAll(/href="#g-(nuc-\d+-\d+)"/g)].map((m) => m[1])), images = glyphImages();
  return `<defs>${[...cards].map((card) =>
    `<image id="g-${card}" width="${ART.w}" height="${ART.h}" preserveAspectRatio="xMidYMid meet" href="${images.get(card)}"/>`).join("")}</defs>`;
}

/** Picture (or "…" while it is not yet captured) and confidence badge, in square coordinates. */
export function shapeMark(card: string, tier: Tier, color: string): string {
  const mid = ART.y + ART.h / 2;
  const picture = glyphImages().has(card) ? `<use href="#g-${card}" x="${ART.x}" y="${ART.y}"/>`
    : text(50, mid + 6, "…", 30, `${MID} ${BOLD} fill="${color}"`);
  return picture + `<use href="#${tier === "confirmed" ? "b-ok" : "b-warn"}" transform="translate(91.5 78) scale(.68)"/>`;
}

/**
 * The overall shape of a heavy zoo nucleus over its slice, to the same scale: solid ellipse = longest × shortest
 * semi-axis (what the view shows), dashed = longest × middle. True ratios; no exaggeration.
 */
export function ellipses(o: Overall, color: string, cx = ART.x + ART.w / 2, cy = ART.y + ART.h / 2, perFm = ART.w / FIELD.w): string {
  const k = fieldScale(o.axes) * perFm, [L, M, S] = o.axes;
  const ring = (ry: number, extra: string) => `<ellipse cx="${f(cx)}" cy="${f(cy)}" rx="${f(L * k)}" ry="${f(ry * k)}" fill="none" stroke="${color}"${extra}/>`;
  return ring(S, ' stroke-width=".8"') + ring(M, ' stroke-width=".55" stroke-dasharray="2.2 1.8"');
}
export const shapeText = (o: Overall) => `β₂ ${o.beta.toFixed(2).replace(/^0/, "")}${o.beta < 0.03 ? "" : ` γ ${Math.round(o.gamma)}°`}`;

/** Bar for how much lower this nuclide's energy got in the latest round: log scale, 0.1 % (empty) to 30 % (full). */
export const barHeight = (pct: number) => Math.max(0, Math.min(1, Math.log10(Math.max(pct, 1e-9) / 0.1) / Math.log10(300)));
export function progressBar(pct: number, x = 93.5, y = 41, h = 28): string {
  const fill = barHeight(pct) * h;
  return rect(x, y, 3.8, h, ' fill="#fff" stroke="#000" stroke-width=".6"') + (fill ? rect(x, y + h - fill, 3.8, fill, ' fill="#000"') : "");
}

export const unknownMark = (x: number, y: number, color: string) =>
  text(x, y + 14, "?", 40, `${MID} ${BOLD} fill="${color}" fill-opacity=".72"`);

// ------------------------------------------------------------------ gamma strip

export const G_MIN = 20, G_MAX = 8000; // keV, log axis
export const gammaX = (keV: number) => Math.min(1, Math.max(0, Math.log(keV / G_MIN) / Math.log(G_MAX / G_MIN)));
const LEVEL_INK = ["#000000", "#6b3fd1", "#c9701c"]; // levels 1–2, 3–5, 6–8
export const levelClass = (level: number) => (level <= 2 ? 0 : level <= 5 ? 1 : 2);
export { LEVEL_INK };

/** White strip with one tick per γ line: x = log energy, height = log branching within its level. */
export function strip(lines: Line[] | undefined, x: number, y: number, w: number, h: number): string {
  let out = rect(x, y, w, h, ' fill="#fff" stroke="#000" stroke-width=".5"');
  if (!lines?.length) return out + line(x + 4, y + h / 2, x + w - 4, y + h / 2, 'stroke="#bbb" stroke-width="1" stroke-dasharray="2 4"');
  const d = ["", "", ""];
  for (const l of lines) {
    const height = l.branch === null ? 0.18 : Math.min(1, Math.max(0.18, (Math.log10(Math.max(l.branch, 1e-6)) + 2) / 4));
    d[levelClass(l.level)] += `M${f(x + 2 + gammaX(l.keV) * (w - 4))} ${f(y + h - 0.8)}v${f(-height * (h - 1.8))}`;
  }
  // low levels last, so they stay on top
  for (let i = 2; i >= 0; i--) if (d[i]) out += `<path d="${d[i]}" stroke="${LEVEL_INK[i]}" stroke-width="1.5" fill="none"/>`;
  return out;
}

// ------------------------------------------------------------------ the square

export const MODE: Record<string, string> = { "B-": "β⁻", "B+": "β⁺", EC: "ε", A: "α", p: "p", n: "n", SF: "sf", "2B-": "2β⁻",
  "2B+": "2β⁺", "2p": "2p", "2n": "2n", IT: "IT", "e+": "e⁺", "B-n": "β⁻n", "B-2n": "β⁻2n", "B+p": "β⁺p", "B+A": "β⁺α", "EC+B+": "εβ⁺" };
export const abundanceText = (v: number) => `${v >= 99.99 && v < 100 ? v.toFixed(4) : +v.toPrecision(4)}%`;

function label(x: number, y: number, s: string, size: number, color: string, max: number, extra = MID): string {
  const squeeze = s.length * size * 0.56 > max ? ` textLength="${max}" lengthAdjust="spacingAndGlyphs"` : "";
  return text(x, y, s, size, `fill="${color}" ${extra}${squeeze}`);
}

export interface CellData { fill: string; asm?: Assembly; lines?: Line[]; fresh: boolean; inFit: boolean }
export function cellData(q: Nuclide, paint: Paint, inFit?: Set<string>): CellData {
  return { fill: paint(q), asm: drawn().get(q.id), lines: gammas().get(q.id), fresh: post2020().has(q.id), inFit: !!inFit?.has(q.id) };
}

/** The 100×100 square. One with a 3D picture sets its text tighter to give the picture the room. */
export function cell(q: Nuclide, d: CellData, ink: Ink): string {
  const color = inkOn(d.fill), art = ink === "gamma" ? undefined : d.asm;
  let out = rect(0, 0, 100, 100, ` fill="${d.fill}" stroke="#000" stroke-width="1.6"`);
  if (q.abundance !== null) out += rect(0, 0, 100, 5.5, ' fill="#fff" stroke="#000" stroke-width="1.4"');
  if (d.fresh) out += `<path d="M0 0H21L0 21Z" fill="#ff00b8" stroke="#fff" stroke-width="1.5"/>`;
  out += label(52, art ? 18 : 23, `${q.sym}${q.a}`, art ? 15 : 18, color, 82, `${MID} ${BOLD}`);
  const abundance = q.abundance === null ? "" : abundanceText(q.abundance);
  const modes = q.modes.slice(0, 2).map((m) => MODE[m] ?? m).join(" ");
  const second = q.stable ? abundance : q.hl;
  const third = q.stable ? "stable" : [abundance, modes].filter(Boolean).join("  ");
  if (art) out += label(50, 28, [second, third].filter(Boolean).join("  "), 9.5, color, 92);
  else out += label(50, 35.5, second, 12, color, 92) + label(50, 46, third, 10, color, 92);
  if (ink === "gamma") {
    out += strip(d.lines, 4, 51, 92, 45);
    if (q.jp) out += label(50, 59, q.jp, 8, "#000", 60);
  } else {
    out += art ? shapeMark(q.id, art.tier, color) : unknownMark(51, 64, color);
    if (art?.source === "zoo") {
      out += text(97, 36, `OURS zoo r${art.round}`, 6.5, `${END} fill="${color}"`);
      if (art.heavy) out += ellipses(art.heavy, color) + text(3, 36, shapeText(art.heavy), 6.5, `fill="${color}"`);
      if (art.d1 != null) out += progressBar(art.d1);
    }
    if (q.jp) out += art ? label(5, 82.5, q.jp, 8.5, color, 17, "") : label(5.5, 66, q.jp, 10.5, color, 25, "");
    out += strip(d.lines, 4, 85, 92, 12);
  }
  if (d.inFit) out += `<circle cx="92" cy="12" r="4.5" fill="#000" stroke="#fff" stroke-width="1.4"/>`;
  return out;
}
