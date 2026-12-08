// One nuclide square and every mark on it. A square is drawn in its own 100×100 space.
import { gammas, post2020, residuals, shapes, splits, UNKNOWN, type Family, type Line, type Nuclide, type Shape, type Tier } from "./data";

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
    const { map } = shapes();
    return (q) => TIER_FILL[(map.get(q.id) ?? UNKNOWN).tier];
  }
  return (q) => (q.stable ? "#3a3a3a" : mix([[0, "#ffffff"], [1, mode(q)]], 0.45)); // gamma
}

// ------------------------------------------------------------------ shape glyphs

export const DEFS = `<defs>
<marker id="head" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z"/></marker>
<radialGradient id="sph" cx="0.36" cy="0.32" r="0.72" fx="0.32" fy="0.28"><stop offset="0" stop-color="#ffffff"/><stop offset="0.45" stop-color="#cfd6df"/><stop offset="1" stop-color="#49536a"/></radialGradient>
<radialGradient id="sph2" cx="0.36" cy="0.32" r="0.72" fx="0.32" fy="0.28"><stop offset="0" stop-color="#fff7ee"/><stop offset="0.45" stop-color="#e8b48c"/><stop offset="1" stop-color="#7a3d22"/></radialGradient>
<pattern id="reserved" patternUnits="userSpaceOnUse" width="9" height="9" patternTransform="rotate(45)"><rect width="9" height="9" fill="#dcdcdc"/><rect width="3" height="9" fill="#b4b4b4"/></pattern>
<filter id="blur" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2.2"/></filter>
<g id="b-ok"><circle r="9" fill="#1f9d46" stroke="#fff" stroke-width="1.6"/><path d="M-4.6 0.4L-1.4 3.8L4.8 -3.4" fill="none" stroke="#fff" stroke-width="2.6"/></g>
<g id="b-warn"><path d="M0 -10L10.5 8.5L-10.5 8.5Z" fill="#ffd21f" stroke="#000" stroke-width="1.4" stroke-linejoin="round"/><path d="M0 -4V2.4" stroke="#000" stroke-width="2.4"/><circle cy="5.6" r="1.4"/></g>
</defs>`;

// Fixed view of every shape: turned 30° about the vertical, then tipped 34° toward the reader.
const YAW = (30 * Math.PI) / 180, PITCH = (34 * Math.PI) / 180;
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

const path = (pts: Pt[], close = true) => `M${pts.map(([x, y]) => `${f(x)} ${f(y)}`).join("L")}${close ? "Z" : ""}`;
const fitTo = (pts: Pt[], radius: number) => radius / Math.max(...pts.map(([x, y]) => Math.hypot(x, y)), 1e-9);

/** A point of the deformed surface; z is the symmetry axis, as in the catalogue's frame. */
function surface(s: Shape, theta: number, phi: number): [number, number, number] {
  const c = Math.cos(theta);
  const y20 = 0.6308 * 0.5 * (3 * c * c - 1);
  const y22 = 0.5463 * Math.sin(theta) ** 2 * Math.cos(2 * phi);
  const y30 = 0.7464 * 0.5 * (5 * c ** 3 - 3 * c);
  const y40 = 0.1058 * (35 * c ** 4 - 30 * c * c + 3);
  // The catalogue puts z on the distinct axis: the short one when γ > 30°, which is β₂ negated with γ → 60° − γ.
  const oblate = s.gammaDeg! > 30;
  const g = ((oblate ? 60 - s.gammaDeg! : s.gammaDeg!) * Math.PI) / 180, b2 = oblate ? -s.beta2! : s.beta2!;
  const r = 1 + b2 * (Math.cos(g) * y20 + Math.sin(g) * y22) + s.beta3! * y30 + s.beta4! * y40;
  return [r * Math.sin(theta) * Math.cos(phi), r * Math.sin(theta) * Math.sin(phi), r * c];
}

const glyphCache = new Map<Shape, string>();
/** The shape centred on (0, 0) and fitted into a circle of radius 20. */
export function glyph(s: Shape): string {
  let out = glyphCache.get(s);
  if (out !== undefined) return out;
  const R = 20;
  if (s.centres) {
    const mean = ["x", "y", "z"].map((k) => s.centres!.reduce((a, c) => a + (c as any)[k], 0) / s.centres!.length);
    const balls = s.centres.map((c) => ({ p: project(c.x - mean[0], c.y - mean[1], c.z - mean[2]), r: c.r }));
    const scale = R / Math.max(...balls.map((b) => Math.hypot(b.p[0], b.p[1]) + b.r), 1e-9);
    out = balls.sort((a, b) => a.p[2] - b.p[2]).map((b) =>
      `<circle cx="${f(b.p[0] * scale)}" cy="${f(b.p[1] * scale)}" r="${f(b.r * scale)}" fill="url(#sph)" stroke="#1b2233" stroke-width=".6"/>`).join("");
  } else if (s.beta2 !== undefined) {
    const pts: Pt[] = [];
    for (let i = 0; i <= 24; i++)
      for (let j = 0; j < 36; j++) {
        const [u, v] = project(...surface(s, (i * Math.PI) / 24, (j * Math.PI) / 18));
        pts.push([u, v]);
      }
    const scale = fitTo(pts, R);
    // the front half of the equator, so the body reads as solid
    const arc: Pt[] = [];
    for (let j = 0; j <= 72; j++) {
      const [u, v, depth] = project(...surface(s, Math.PI / 2, (j * Math.PI) / 36));
      if (depth >= 0) arc.push([u * scale, v * scale]);
    }
    arc.sort((a, b) => a[0] - b[0]);
    out = `<path d="${path(hull(pts).map(([x, y]) => [x * scale, y * scale]))}" fill="url(#sph)" stroke="#1b2233" stroke-width=".9"/>` +
      `<path d="${path(arc, false)}" fill="none" stroke="#2b3448" stroke-width=".8" opacity=".75"/>`;
  } else if (s.sphere) {
    out = `<circle r="${R * 0.85}" fill="url(#sph)" stroke="#1b2233" stroke-width=".9"/>`;
  } else if (s.points) {
    const dots = s.points.map(([x, y, z]) => project(x, y, z)).sort((a, b) => a[2] - b[2]);
    const scale = R / Math.max(...dots.map((d) => Math.hypot(d[0], d[1])), 1e-9);
    out = dots.map((d) => `<circle cx="${f(d[0] * scale)}" cy="${f(d[1] * scale)}" r="1.7" fill="url(#sph2)"/>`).join("");
  } else out = "";
  glyphCache.set(s, out);
  return out;
}

/** Glyph and confidence badge, glyph centred at (x, y). */
export function shapeMark(s: Shape, x: number, y: number, color: string): string {
  if (s.tier === "unknown") return text(x, y + 14, "?", 40, `${MID} ${BOLD} fill="${color}" fill-opacity=".72"`);
  const body = `<g transform="translate(${x} ${y})"${s.tier === "rough" ? ' filter="url(#blur)"' : ""}>${glyph(s)}</g>`;
  // nucleons the model lists but does not place in space
  const u = s.unplaced, signed = (v: number, what: string) => (v ? `${v > 0 ? "+" : "−"}${Math.abs(v)}${what}` : "");
  const extra = u ? [signed(u.z, "p"), signed(u.n, "n")].filter(Boolean) : [];
  return body + extra.map((t, i) => text(x + 34, y - 9.5 + i * 8, t, 8, `${MID} fill="${color}"`)).join("") + `<use href="#${s.tier === "confirmed" ? "b-ok" : "b-warn"}" x="${x + 32}" y="${y + 6}"/>`;
}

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

export interface CellData { fill: string; shape: Shape; lines?: Line[]; fresh: boolean; inFit: boolean }
export function cellData(q: Nuclide, paint: Paint, inFit?: Set<string>): CellData {
  return { fill: paint(q), shape: shapes().map.get(q.id) ?? UNKNOWN, lines: gammas().get(q.id), fresh: post2020().has(q.id), inFit: !!inFit?.has(q.id) };
}

/** The 100×100 square. */
export function cell(q: Nuclide, d: CellData, ink: Ink): string {
  const color = inkOn(d.fill);
  let out = rect(0, 0, 100, 100, ` fill="${d.fill}" stroke="#000" stroke-width="1.6"`);
  if (q.abundance !== null) out += rect(0, 0, 100, 5.5, ' fill="#fff" stroke="#000" stroke-width="1.4"');
  if (d.fresh) out += `<path d="M0 0H21L0 21Z" fill="#ff00b8" stroke="#fff" stroke-width="1.5"/>`;
  out += label(52, 23, `${q.sym}${q.a}`, 18, color, 82, `${MID} ${BOLD}`);
  const abundance = q.abundance === null ? "" : abundanceText(q.abundance);
  out += label(50, 35.5, q.stable ? abundance : q.hl, 12, color, 92);
  const modes = q.modes.slice(0, 2).map((m) => MODE[m] ?? m).join(" ");
  const third = q.stable ? "stable" : [abundance, modes].filter(Boolean).join("  ");
  out += label(50, 46, third, 10, color, 92);
  if (ink === "gamma") {
    out += strip(d.lines, 4, 51, 92, 45);
    if (q.jp) out += label(50, 59, q.jp, 8, "#000", 60);
  } else {
    if (q.jp) out += label(5.5, 66, q.jp, 10.5, color, 25, "");
    out += shapeMark(d.shape, 51, 64, color);
    out += strip(d.lines, 4, 85, 92, 12);
  }
  if (d.inFit) out += `<circle cx="92" cy="12" r="4.5" fill="#000" stroke="#fff" stroke-width="1.4"/>`;
  return out;
}
