// The poster: three diagonal bands, the insets that fit around them, and the hit map of the squares.
import {
  BA_STOPS, BOLD, DEFS, END, FAMILIES, G_MAX, G_MIN, GREYS, HL_BINS, LEVEL_INK, MID, RESERVED, SPLIT_FILL, STABLE_FILL,
  TIER_FILL, TIER_NOTE, cell, ellipses, progressBar, cellData, divStops, esc, f, gammaX, glyphDefs, hull, line, mix, painter, rect, shapeMark, strip, text, unknownMark,
  type Ink, type Paint,
} from "./cell";
import { FIELD, HEAVY_A } from "./shape";
import { GAMMA_LEVELS, TIERS, drawn, gammas, nuclides, residuals, splits, type Nuclide } from "./data";
import { zooManifest, type Banner } from "./zooData";

export const SCALE = 2; // natural CSS pixels per layout unit: a square is 80 px wide
const C = 40; // square side, layout units

type Pt = [number, number];
/** [left, right] of a convex polygon at height y, or null. */
function spanAt(poly: Pt[], y: number): [number, number] | null {
  const xs: number[] = [];
  for (let i = 0; i < poly.length; i++) {
    const [x1, y1] = poly[i], [x2, y2] = poly[(i + 1) % poly.length];
    if (y1 !== y2 && y >= Math.min(y1, y2) && y <= Math.max(y1, y2)) xs.push(x1 + ((y - y1) / (y2 - y1)) * (x2 - x1));
  }
  return xs.length ? [Math.min(...xs), Math.max(...xs)] : null;
}

// ------------------------------------------------------------------ layout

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
export const elementName = (z: number) => ELEMENTS[z] ?? `Z=${z}`;

const BANDS: [number, number][] = [[0, 39], [40, 79], [80, 118]];
const LABEL_W = 5.6 * C, PAD = 22, MARGIN = 70, TITLE_H = 250, BAND_GAP = 30;
const ASPECT = 1.6; // page width / height

interface Band { lo: number; hi: number; rows: Map<number, Nuclide[]>; x0: number; yLo: number; poly: Pt[] }
interface Layout { bands: Band[]; width: number; height: number }

function place(list: Nuclide[], stagger: number): Layout {
  const zMax = Math.max(...list.map((q) => q.z));
  const bands: Band[] = [];
  BANDS.forEach(([lo, top], i) => {
    const hi = i === BANDS.length - 1 ? Math.max(top, zMax) : top;
    const rows = new Map<number, Nuclide[]>();
    for (const q of list) if (q.z >= lo && q.z <= hi) rows.set(q.z, [...(rows.get(q.z) ?? []), q]);
    const yLo = TITLE_H + (hi - lo + i * stagger) * C; // top edge of the lowest row
    const rects: Pt[] = [];
    for (const [z, qs] of rows) {
      const ns = qs.map((q) => q.n), y = yLo - (z - lo) * C;
      const left = Math.min(...ns) * C - LABEL_W, right = (Math.max(...ns) + 1) * C;
      for (const [x, yy] of [[left, y], [right, y], [left, y + C], [right, y + C]] as Pt[])
        for (const dx of [-PAD, PAD]) for (const dy of [-PAD, PAD]) rects.push([x + dx, yy + dy]);
    }
    // room for the N numbers under the lowest squares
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
  const width = Math.ceil(Math.max(...bands.flatMap((b) => b.poly.map((p) => p[0]))) + MARGIN);
  const height = Math.ceil(Math.max(...bands.flatMap((b) => b.poly.map((p) => p[1]))) + MARGIN);
  return { bands, width, height };
}

let laid: { sha: string; layout: Layout } | null = null;
/** Bands step down the page by a stagger chosen so the page comes out close to ASPECT. */
export function layout(): Layout {
  const { list, sha } = nuclides();
  if (laid?.sha === sha) return laid.layout;
  let best = place(list, 0);
  for (let stagger = 1; stagger <= 40; stagger++) {
    const next = place(list, stagger);
    if (Math.abs(next.width / next.height - ASPECT) < Math.abs(best.width / best.height - ASPECT)) best = next;
  }
  laid = { sha, layout: best };
  return best;
}

/** Where every square is, in natural pixels: for the interactive canvas. */
export function hitMap() {
  const { bands, width, height } = layout();
  const cells: Record<string, [number, number]> = {};
  for (const b of bands)
    for (const [z, qs] of b.rows)
      for (const q of qs) cells[q.id] = [f((b.x0 + q.n * C) * SCALE), f((b.yLo - (z - b.lo) * C) * SCALE)];
  return { width: width * SCALE, height: height * SCALE, side: C * SCALE, cells };
}

// ------------------------------------------------------------------ bands

export const MAGIC = [8, 20, 28, 50, 82, 126];
export const DRIP_P = "#e8710a", DRIP_N = "#7b2fbf";

function drawBand(band: Band, paint: Paint, ink: Ink, inFit: Set<string>): string {
  const { rows, x0, yLo, lo, poly } = band;
  const xOf = (n: number) => x0 + n * C, yOf = (z: number) => yLo - (z - lo) * C;
  let out = `<polygon class="frame" points="${poly.map(([x, y]) => `${f(x)},${f(y)}`).join(" ")}"/>`;
  const low = new Map<number, number>(), here = new Map<string, Nuclide>();
  for (const [z, qs] of rows) {
    const first = Math.min(...qs.map((q) => q.n)), y = yOf(z), x = xOf(first);
    out += text(x - 52, y + C / 2 + 6, elementName(z), 21, `${END} ${BOLD}`);
    out += text(x - 12, y + C / 2 + 6, String(z), 18, END);
    for (const q of qs) {
      out += `<g transform="translate(${f(xOf(q.n))} ${f(y)}) scale(${C / 100})">${cell(q, cellData(q, paint, inFit), ink)}</g>`;
      low.set(q.n, Math.min(low.get(q.n) ?? 999, z));
      here.set(`${z},${q.n}`, q);
    }
  }
  // Magic numbers: a double rule bracketing the row or column. Drip lines: where a bound square meets an unbound one.
  let magic = "", dripP = "", dripN = "";
  for (const q of here.values()) {
    const x = xOf(q.n), y = yOf(q.z);
    if (MAGIC.includes(q.z)) magic += `M${x} ${y}h${C}M${x} ${y + C}h${C}`;
    if (MAGIC.includes(q.n)) magic += `M${x} ${y}v${C}M${x + C} ${y}v${C}`;
    const sides: [number, number, string][] = [[0, 1, `M${x + C} ${y}v${C}`], [0, -1, `M${x} ${y}v${C}`],
      [1, 0, `M${x} ${y}h${C}`], [-1, 0, `M${x} ${y + C}h${C}`]];
    for (const [dz, dn, d] of sides) {
      const other = here.get(`${q.z + dz},${q.n + dn}`);
      if (!other) continue;
      if (q.pUnbound && !other.pUnbound) dripP += d;
      if (q.nUnbound && !other.nUnbound) dripN += d;
    }
  }
  const rule = (d: string, color: string, w: number, extra = "") =>
    d ? `<path d="${d}" stroke="${color}" stroke-width="${w}" fill="none" stroke-linecap="square"${extra}/>` : "";
  out += rule(magic, "#000", 4.6) + rule(magic, "#fff", 1.4);
  out += rule(dripP, DRIP_P, 3.6) + rule(dripN, DRIP_N, 3.6);
  // N = 0 is skipped: its number would land on the neutron row's own label.
  for (const [n, z] of low) if (n > 0) out += text(xOf(n) + C / 2, yOf(z) + C + 21, String(n), 15, MID);
  return out;
}

// ------------------------------------------------------------------ panels

function box(w: number, h: number, title: string, note = ""): string {
  return rect(0, 0, w, h, ' class="box"') + text(24, 40, title, 28, BOLD) + line(24, 48, 24 + title.length * 17, 48) +
    (note ? text(24 + title.length * 17 + 26, 40, note, 22) : "");
}

const arrow = (x1: number, y1: number, x2: number, y2: number, width = 2.5) =>
  line(x1, y1, x2, y2, `stroke="#000" stroke-width="${width}" marker-end="url(#head)"`);

/** Part A: the whole chart in one small plot. */
function overview(w: number, h: number, list: Nuclide[], paint: Paint, ink: Ink): string {
  const px = 90, py = h - 80, nMax = 180, zMax = 125;
  const s = Math.min((w - 120) / nMax, (h - 140) / zMax);
  const X = (n: number) => px + n * s, Y = (z: number) => py - z * s;
  let out = box(w, h, "PART A:", "the whole chart, Z against N");
  for (const q of list) {
    const fill = paint(q);
    // too small to hatch here: reserved squares are a flat grey
    out += rect(X(q.n), Y(q.z + 1), s + 0.3, s + 0.3, ` fill="${fill === RESERVED ? "#9a9a9a" : fill === "#ffffff" ? "#dddddd" : fill}"`);
  }
  out += line(px, py, px + nMax * s, py) + line(px, py, px, py - zMax * s);
  for (let n = 0; n <= nMax; n += 10) out += line(X(n), py, X(n), py + 7) + text(X(n), py + 26, String(n), 15, MID);
  for (let z = 0; z <= 120; z += 10) out += line(px - 7, Y(z), px, Y(z)) + text(px - 11, Y(z) + 5, String(z), 15, END);
  out += line(X(0), Y(0), X(112), Y(112), 'class="ln" stroke-dasharray="9 6"') + text(X(112) + 6, Y(112) - 4, "N = Z", 19);
  out += text(px + (nMax * s) / 2, py + 56, "NEUTRON NUMBER, N", 18, `${MID} ${BOLD}`);
  out += text(0, 0, "PROTON NUMBER, Z", 18, `${MID} ${BOLD} transform="translate(34 ${f(py - (zMax * s) / 2)}) rotate(-90)"`);
  if (ink === "colour") out += text(X(100), Y(22), "colours as in the KEY", 18);
  return out;
}

/** Part B: one square, enlarged, with every part named. */
function anatomy(ink: Ink, paint: Paint): string {
  const w = 720, h = 560, k = 3.9, ox = 28, oy = 92;
  let out = box(w, h, "PART B:", "how to read a square");
  const q = nuclides().byId.get("nuc-3-3") ?? nuclides().list[0]; // 6Li: natural, with an assembly
  const real = cellData(q, paint);
  out += `<g transform="translate(${ox} ${oy}) scale(${k})">${cell(q, { ...real, fresh: true }, ink)}</g>`;
  const g = ink === "gamma";
  const notes: [number, number, string, string][] = [
    [2.8, 100, "White top bar", "found in nature"],
    [10, 7, "Pink corner", "measured since 2020 (illustration here)"],
    [g ? 18 : 13, g ? 78 : 68, "Symbol and mass number A", ""],
    [g ? 32 : 25, g ? 76 : 80, "Half-life or abundance", "# = estimated from systematics"],
    [g ? 43 : 25, g ? 76 : 65, "Main decays, or “stable”", ""],
    [g ? 56 : 80, g ? 52 : 14, "Spin and parity Jπ", g ? "" : "(left of the picture)"],
    g ? [75, 94, "γ fingerprint", "own lowest levels"] : [52, 70, "Nucleus as trefoils", "3D capture; see KEY"],
    ...(g ? [] : [[75, 95, "Confidence badge", "see KEY"], [91, 96, "γ fingerprint", "own lowest levels, see KEY"]] as [number, number, string, string][]),
  ];
  notes.forEach(([cy, cx, title, sub], i) => {
    const ty = 100 + i * 54, tx = 456;
    // the pink corner is on the far side, so its leader runs along the top edge
    const from: Pt = title === "Pink corner" ? [ox + 8 * k, oy + 6 * k] : [ox + cx * k, oy + cy * k];
    out += `<path d="M${f(from[0])} ${f(from[1])}L${tx - 24} ${ty - 6}H${tx - 8}" fill="none" stroke="#000" stroke-width="1.4"/><circle cx="${f(from[0])}" cy="${f(from[1])}" r="3.2"/>`;
    out += text(tx, ty, title, 19, BOLD) + (sub ? text(tx, ty + 21, sub, 15) : "");
  });
  out += text(24, h - 22, `Shown: ${q.sym}${q.a}.`, 17);
  return out;
}

/** The key: every colour, shape and mark on the page. */
function key(ink: Ink, plate: string): string {
  const w = 1640, h = 760;
  let out = box(w, h, "KEY", "what every colour, shape and mark means");
  const head = (x: number, s: string) => text(x, 96, s, 22, BOLD);
  const swatch = (x: number, y: number, fill: string, s: string, size = 18) =>
    rect(x, y, 30, 30, ` class="c" fill="${fill}"`) + text(x + 42, y + 22, s, size);
  const scale = (stops: [number, string][], ticks: number[], label: (v: number) => string) => {
    const lo = stops[0][0], hi = stops[stops.length - 1][0], bw = 540, n = 100;
    let s = "";
    for (let i = 0; i < n; i++) s += rect(40 + (i * bw) / n, 120, bw / n + 0.6, 40, ` fill="${mix(stops, lo + ((i + 0.5) / n) * (hi - lo))}"`);
    s += rect(40, 120, bw, 40, ' class="c" fill="none"');
    for (const t of ticks) {
      const tx = 40 + ((t - lo) / (hi - lo)) * bw;
      s += line(tx, 160, tx, 169) + text(tx, 192, label(t), 18, MID);
    }
    return s;
  };

  // Column 1: the colour of a square, which is what the ink changes.
  if (ink === "colour" || ink === "gamma") {
    out += head(24, ink === "gamma" ? "COLOUR (pale here): main decay" : "COLOUR: main decay mode × half-life");
    HL_BINS.forEach((s, i) => (out += text(228 + i * 82, 126, s, 13.5, MID)));
    FAMILIES.forEach(([, name, shades], r) => {
      const y = 138 + r * 52;
      out += text(180, y + 28, name, 18, END);
      shades.forEach((fill, i) => (out += rect(188 + i * 82, y, 80, 44, ` class="c" fill="${fill}"`)));
    });
    out += rect(188, 138 + 8 * 52, 80, 44, ` class="c" fill="${STABLE_FILL}"`) + text(180, 166 + 8 * 52, "stable", 18, END);
    out += text(282, 166 + 8 * 52, "black: no decay observed", 16);
    out += text(24, 640, "Deeper colour = longer half-life. The main mode is the", 16) +
      text(24, 662, "largest primary branch; delayed emission does not count.", 16);
  } else if (ink === "halflife") {
    out += head(24, "SHADE: half-life");
    out += swatch(40, 130, "#4a4a4a", "stable");
    HL_BINS.forEach((s, i) => (out += swatch(40, 176 + i * 46, GREYS[i], s)));
  } else if (ink === "ba") {
    out += head(24, "COLOUR: measured B/A, MeV");
    out += scale(BA_STOPS, [1000, 3000, 5000, 7000, 8000, 8800], (v) => (v / 1000).toFixed(v % 1000 ? 1 : 0));
    out += swatch(40, 220, "#ffffff", "no measured value (AME2020 # left out)");
    out += swatch(40, 268, RESERVED, "hatched: reserved (holdout or lockbox)");
    out += text(40, 340, "Only dev cells are coloured.", 18) + text(40, 366, splits().judge, 16);
  } else if (ink === "split") {
    out += head(24, "COLOUR: judge membership");
    SPLIT_FILL.forEach(([, fill, s], i) => (out += swatch(40, 130 + i * 46, fill, s)));
    out += text(40, 340, "Membership only. No held-out value is shown.", 18) + text(40, 366, splits().judge, 16);
  } else if (ink === "confidence") {
    out += head(24, "COLOUR: confidence in the shape");
    const map = drawn();
    const count = (t: string) => nuclides().list.filter((q) => (map.get(q.id)?.tier ?? "unknown") === t).length;
    TIERS.forEach((t, i) => (out += swatch(40, 130 + i * 46, TIER_FILL[t], `${TIER_NOTE[t]}: ${count(t)} nuclides`)));
  } else {
    const r = residuals(plate), c = r.clip;
    out += head(24, `COLOUR: “${plate.slice(0, 22)}” − measured B/A, keV`);
    out += scale(divStops(c), [-c, -c / 2, 0, c / 2, c], (v) => `${v > 0 ? "+" : ""}${v}`);
    out += swatch(40, 214, RESERVED, "hatched: reserved (holdout or lockbox)");
    ["Blue: plate too low. Red: too high.", "Ends are clipped.", "Black dot: square was in the plate's fit.", "White: not covered.", "Only dev cells are coloured.",
      ...(r.axes === "A" ? ["A-axis plate: drawn on the most-bound", "isobar of each A."] : [])]
      .forEach((s, i) => (out += text(40, 276 + i * 28, s, 18)));
  }

  // Column 2: shapes and confidence.
  const x2 = 640;
  out += line(x2 - 24, 70, x2 - 24, h - 20) + head(x2, "SHAPE: the nucleus as trefoils");
  const map = drawn(), zoo = zooManifest();
  const count = (t: string) => nuclides().list.filter((q) => (map.get(q.id)?.tier ?? "unknown") === t).length;
  // a piece of a square, enlarged: the picture area and its badge
  const demo = (y: number, inner: string) => rect(x2, y, 150, 92, ' class="c" fill="#c9d6e4"') + inner;
  const picture = (y: number, card: string, tier: "estimate" | "rough") =>
    `<g transform="translate(${x2 + 5} ${y - 34}) scale(1.4)">${shapeMark(card, tier, "#000")}</g>`;
  const words = (y: number, lines: string[]) =>
    lines.forEach((s, i) => (out += text(x2 + 164, y + 22 + i * 23, s, i ? 15.5 : 18, i ? "" : BOLD)));
  const zooCard = [...map].find(([card, d]) => d.source === "zoo" && card === "nuc-26-32") ?? [...map].find(([, d]) => d.source === "zoo");
  out += demo(110, picture(110, "nuc-2-2", "estimate"));
  words(110, [`sharp + ⚠: the paper (${count("estimate")})`, "its code's ★ placement;", "an estimate, not solved", "or checked by us"]);
  out += demo(212, zooCard ? picture(212, zooCard[0], "rough") : "");
  words(212, [`soft + ⚠: ours, rough (${count("rough")})`, zoo ? `OURS zoo search, round ${zoo.banner.round}` : "OURS zoo search",
    "lowest static energy found", "so far; a cell's r is its round"]);
  out += demo(314, unknownMark(x2 + 75, 352, "#000"));
  words(314, [`?: unknown (${count("unknown")})`, "no shape at all"]);
  const tube = (y: number, body: string) =>
    `<path d="M${x2 + 2} ${y}q12 -14 30 0" fill="none" stroke="#0b1020" stroke-width="11" stroke-linecap="round"/>` +
    `<path d="M${x2 + 2} ${y}q12 -14 30 0" fill="none" stroke="${body}" stroke-width="8" stroke-linecap="round"/>`;
  out += tube(436, "#db8c4d") + text(x2 + 44, 438, "copper: a proton, one (2,3) trefoil", 17);
  out += tube(464, "#8fa8cc") + text(x2 + 44, 466, "silver: a neutron, one (2,3) trefoil", 17);
  [
    "Each picture is the 3D model: the paper's curve, at",
    "the nucleon positions and frames of the source.",
    "Fitted to the square, not to scale, tubes 1.5× thick;",
    `except our A ≥ ${HEAVY_A} shapes, sliced: see PART D.`,
    "The zoo is our search on Module 02's static energy.",
    "A lower energy is not a better nucleus. Neither source",
    "solves the fluid equations. UNRATIFIED.",
  ].forEach((s, i) => (out += text(x2, 504 + i * 24, s, 16.5)));
  out += text(x2, 686, "Vortex knots we solved (A = 1–6) are on the", 15);
  out += text(x2, 706, "nuclide pages; they are not drawn here.", 15);
  out += text(x2, 736, "data/assemblies.json (22b2b43) · data/zoo/best.json", 14);

  // Column 3: the γ strip and the marks.
  const x3 = 1140;
  out += line(x3 - 24, 70, x3 - 24, h - 20) + head(x3, "γ FINGERPRINT (bottom strip)");
  out += strip(gammas().get("nuc-28-32"), x3, 112, 470, 62);
  for (const keV of [G_MIN, 100, 300, 1000, 3000, G_MAX]) {
    const tx = x3 + 2 + gammaX(keV) * 466;
    out += line(tx, 174, tx, 181) + text(tx, 197, keV >= 1000 ? `${keV / 1000} MeV` : `${keV} keV`, 13, MID);
  }
  out += text(x3, 222, "Example: Ni60. One tick per γ ray from the nuclide's own", 15.5);
  out += text(x3, 243, `${GAMMA_LEVELS} lowest excited levels (ENSDF). x: energy, log scale.`, 15.5);
  out += text(x3, 264, "Height: log branching within its level, 0.01 – 100.", 15.5);
  ["from levels 1–2", "levels 3–5", "levels 6–8"].forEach((s, i) => {
    const lx = x3 + i * 160;
    out += rect(lx, 276, 5, 22, ` fill="${LEVEL_INK[i]}"`) + text(lx + 14, 293, s, 16);
  });
  out += head(x3, "").replace('y="96"', 'y="338"') + text(x3, 338, "MARKS", 22, BOLD);
  const mark = (i: number, icon: string, s: string) => `<g transform="translate(${x3} ${356 + i * 48})">${icon}${text(54, 23, s, 17)}</g>`;
  const sq = (inner: string, fill = "#92c5ee") => rect(0, 0, 34, 34, ` class="c" fill="${fill}"`) + inner;
  out += mark(0, sq(rect(0, 0, 34, 5, ' fill="#fff" stroke="#000"')), "occurs naturally");
  out += mark(1, sq('<path d="M0 0H14L0 14Z" fill="#ff00b8" stroke="#fff"/>'), "has a post-2020 measurement");
  out += mark(2, sq(`<path d="M0 0V34M34 0V34" stroke="#000" stroke-width="5"/><path d="M0 0V34M34 0V34" stroke="#fff" stroke-width="1.4"/>`), `magic number: ${MAGIC.join(", ")}`);
  out += mark(3, sq(`<path d="M34 0V34" stroke="${DRIP_P}" stroke-width="5"/>`), "proton drip line: Sp or S2p < 0 beyond");
  out += mark(4, sq(`<path d="M0 0V34" stroke="${DRIP_N}" stroke-width="5"/>`), "neutron drip line: Sn or S2n < 0 beyond");
  out += mark(5, sq(text(17, 23, "#", 20, `${MID} ${BOLD}`)), "# half-life estimated; (Jπ) tentative");
  out += mark(6, sq(text(17, 22, "?", 24, `${MID} ${BOLD}`), "#ffffff"), "white: this ink has no value here");
  out += mark(7, sq('<circle cx="28" cy="6" r="4" fill="#000" stroke="#fff"/>'), "residual ink: used in the plate's fit");
  return out;
}

/** Part C: where a decay takes a nucleus, and where the numbers come from. */
function decays(ink: Ink): string {
  const w = 620;
  let out = box(w, 560, "PART C:", "where each decay goes");
  const s = 78, gx = (w - 5 * s) / 2, gy = 100;
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) out += rect(gx + i * s, gy + j * s, s, s, ' class="c" fill="none"');
  const at = (dn: number, dz: number): Pt => [gx + (2 + dn + 0.5) * s, gy + (2 - dz + 0.5) * s];
  const [cx, cy] = at(0, 0);
  out += rect(cx - s / 2, cy - s / 2, s, s, ' fill="#555"') + text(cx, cy + 7, "Z, N", 20, `${MID} ${BOLD} fill="#fff"`);
  const go = (dn: number, dz: number, label: string, sub: string, family: string) => {
    const [tx, ty] = at(dn, dz), len = Math.hypot(tx - cx, ty - cy), ux = (tx - cx) / len, uy = (ty - cy) / len;
    const start = s * (dn && dz ? 0.68 : 0.5);
    if (ink === "colour") out += rect(tx - s / 2 + 1, ty - s / 2 + 1, s - 2, s - 2, ` fill="${FAMILIES.find(([k]) => k === family)![2][1]}"`);
    out += arrow(cx + ux * start, cy + uy * start, tx - ux * 24, ty - uy * 24, 3);
    out += text(tx, ty + 2, label, 25, `${MID} ${BOLD}`) + text(tx, ty + 23, sub, 14, MID);
  };
  go(-1, 1, "β⁻", "Z+1, N−1", "bm");
  go(1, -1, "β⁺ ε", "Z−1, N+1", "bp");
  go(-2, -2, "α", "Z−2, N−2", "alpha");
  go(0, -1, "p", "Z−1", "p");
  go(-1, 0, "n", "N−1", "n");
  out += arrow(gx - 20, gy + 5 * s + 16, gx - 20, gy + 4 * s) + text(gx - 20, gy + 4 * s - 10, "Z", 20, `${MID} ${BOLD}`);
  out += arrow(gx - 20, gy + 5 * s + 16, gx + s, gy + 5 * s + 16) + text(gx + s + 18, gy + 5 * s + 23, "N", 20, `${MID} ${BOLD}`);
  const notes = [
    "Half-lives, decays, abundances, Jπ: NUBASE2020.",
    "Masses, B/A, separation energies: AME2020.",
    "γ rays: ENSDF adopted transitions (IAEA LiveChart).",
    `Table nuclides.csv sha256 ${nuclides().sha}…`,
    "Observed ground states only; isomers are not drawn.",
    ink === "residual" || ink === "split" ? `Judge ${splits().judge}` : "Drawn by proto/clebsch/wallchart",
  ];
  return out + rect(0, 590, w, 220, ' class="box"') + text(24, 626, "SOURCES", 22, BOLD) +
    notes.map((n, i) => text(24, 658 + i * 27, n, 19)).join("");
}

// ------------------------------------------------------------------ inset placement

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

const spots = new Map<string, { x: number; y: number; scale: number; rect: Box }>();
/** The largest scale at which a w×h inset fits clear of `taken` in the anchor's quarter of the page, as near that corner as it can. */
function findSpot(w: number, h: number, anchor: Pt, taken: Pt[][], width: number, height: number, max: number) {
  const id = JSON.stringify([w, h, anchor, taken, width, height, max]);
  const known = spots.get(id);
  if (known) return known;
  const m = MARGIN * 0.6, gap = 24;
  for (let scale = max; scale > 0.25; scale -= 0.04) {
    const bw = w * scale, bh = h * scale;
    let best: { x: number; y: number; d: number } | null = null;
    for (let x = m; x <= width - m - bw + 0.1; x += (width - 2 * m - bw) / 120)
      for (let y = m; y <= height - m - bh + 0.1; y += (height - 2 * m - bh) / 90) {
        if ((x + bw / 2 < width / 2) !== (anchor[0] === 0) || (y + bh / 2 < height / 2) !== (anchor[1] === 0)) continue;
        const d = Math.hypot(x + anchor[0] * bw - anchor[0] * width, y + anchor[1] * bh - anchor[1] * height);
        if (best && d >= best.d) continue;
        if (!taken.some((p) => hits([x - gap, y - gap, bw + 2 * gap, bh + 2 * gap], p))) best = { x, y, d };
      }
    if (best) {
      const spot = { x: best.x, y: best.y, scale, rect: [best.x, best.y, bw, bh] as Box };
      spots.set(id, spot);
      return spot;
    }
  }
  throw new Error(`no room for a ${w}x${h} inset`);
}

// ------------------------------------------------------------------ the page

const signed = (pct: number | null) => (pct === null ? "—" : `${pct >= 0 ? "−" : "+"}${Math.abs(pct).toFixed(Math.abs(pct) < 1 ? 2 : 1)}%`);
/** Part D: how a heavy zoo square is drawn, with the most prolate/oblate examples on hand. */
function heavyKey(paint: Paint): string {
  const w = 900, h = 760, map = drawn(), list = nuclides().list;
  const heavy = list.flatMap((q) => { const d = map.get(q.id); return d?.heavy ? [{ q, d, o: d.heavy }] : []; });
  if (!heavy.length) return "";
  let out = box(w, h, "PART D:", `our shapes with A ≥ ${HEAVY_A}`);
  // a strongly deformed but not extreme one, so that the two ellipses can be told apart
  const byBeta = [...heavy].sort((a, b) => a.o.beta - b.o.beta), demo = byBeta[Math.floor(0.97 * (byBeta.length - 1))];
  const k = 3.6, ox = 24, oy = 70;
  out += `<g transform="translate(${ox} ${oy}) scale(${k})">${cell(demo.q, cellData(demo.q, paint), "colour")}</g>`;
  out += text(ox, oy + 100 * k + 28, `Shown: ${demo.q.sym}${demo.q.a}.`, 18);
  const x = 412;
  const para = (y: number, head: string, lines: string[]) => {
    out += text(x, y, head, 19, BOLD) + lines.map((s, i) => text(x, y + 23 + i * 22, s, 16.5)).join("");
  };
  para(92, "A slice, not the outside", [`Only nucleons within ${FIELD.slab / 2} fm of the middle plane,`, `tubes ${FIELD.tube}× the paper's radius.`]);
  para(176, "Colour", ["Copper: proton. Silver: neutron.", "Dark near the centre, light further out."]);
  para(260, "One scale for all of them", [`The picture area is ${FIELD.w} fm wide in every square,`, "so size compares between nuclides and rounds."]);
  para(344, "Turned to its own axes", ["Longest axis across, shortest up,", "seen along the middle one."]);
  para(428, "Ellipses: true axis ratios", ["Solid: longest × shortest. Dashed: longest × middle.", "Same size as a uniform body with the same",
    "second moments (nucleon curves as the mass)."]);
  para(532, "β₂ and γ", ["β₂: how far from a sphere. γ: 0° prolate (cigar),", "60° oblate (disc), about 30° triaxial.", "γ is left out below β₂ = 0.03."]);

  // the four kinds, drawn at one size, under the enlarged square
  const examples: [string, [number, number, number]][] = [["sphere", [6, 6, 6]], ["prolate 0°", [8, 5.2, 5.2]], ["oblate 60°", [7, 7, 4.4]], ["triaxial 30°", [7.6, 6, 4.6]]];
  examples.forEach(([name, axes], i) => {
    const cx = 66 + i * 90;
    out += ellipses({ axes, beta: 0, gamma: 0, rms: 0 }, "#000", cx, 526, 4.6) + text(cx, 586, name, 15, MID);
  });

  const mid = [...heavy].map((e) => e.o.beta).sort((a, b) => a - b);
  out += text(24, 636, `Most are nearly round: half of the ${heavy.length.toLocaleString("en-US")} have β₂ below ${mid[Math.floor(mid.length / 2)].toFixed(2)},`, 18) +
    text(24, 660, `one in ten above ${mid[Math.floor(mid.length * 0.9)].toFixed(2)}. These are our arrangements, not measured deformations.`, 18);
  out += progressBar(5, 28, 682, 56) + text(46, 694, "Bar (every zoo square): how much lower this nuclide's energy got in the latest round.", 17);
  out += text(46, 716, "Log scale: empty ≤ 0.1 %, half about 1.7 %, full ≥ 30 %. A longer bar is still moving.", 17);
  out += text(46, 738, "Neither ellipses nor bar compare with experiment. UNRATIFIED.", 17);
  return out;
}

/** Where the zoo search stands (as pictured). */
function banner(b: Banner): string {
  const lines = b.round === 0 ? ["round 0: random starting shapes, squeezed to contact", `${b.n_nuclides.toLocaleString("en-US")} nuclides`]
    : [`round ${b.round} · ${b.improved.toLocaleString("en-US")} nuclides improved`,
       `total energy ${signed(b.pct_vs_prev)} on the previous round (more bound)`, b.pct_vs_round0 === null ? "" : `now ${(1 + b.pct_vs_round0 / 100).toFixed(2)} × round 0's total`];
  return rect(0, 0, 640, 170, ' fill="#ffcf8a" stroke="#000" stroke-width="2"') + text(24, 42, "OURS zoo search", 32, BOLD) +
    lines.map((s, i) => text(24, 80 + i * 32, s, 24)).join("");
}

export function chart(ink: Ink, plate: string): string {
  const { list } = nuclides();
  const paint = painter(ink, plate);
  const { bands, width, height } = layout();
  const inFit = ink === "residual" ? residuals(plate).inFit : new Set<string>();
  const subtitle: Record<Ink, string> = {
    colour: "ground states: decay mode and half-life, the nucleus as trefoils (the paper\'s, else our search\'s), γ fingerprint",
    halflife: "greyscale edition, shaded by half-life",
    ba: "inked by measured binding energy per nucleon",
    split: "inked by dev / holdout / lockbox membership",
    confidence: "inked by confidence in the drawn shape",
    gamma: "γ fingerprints enlarged",
    residual: ink === "residual" ? `residual ink: ${residuals(plate).label}, minus measurement` : "",
  };

  let out = `<svg xmlns="http://www.w3.org/2000/svg" width="${width * SCALE}" height="${height * SCALE}" viewBox="0 0 ${width} ${height}" font-family="Helvetica, Arial, 'Liberation Sans', sans-serif">
<title>Chart of the Nuclides (${ink}${ink === "residual" ? " " + esc(plate) : ""})</title>
${DEFS}
<style>.c{stroke:#000;stroke-width:.8}.ln{stroke:#000;stroke-width:1.5}.frame{fill:none;stroke:#000;stroke-width:2}.box{fill:#fff;stroke:#000;stroke-width:2}</style>
<rect width="100%" height="100%" fill="#fff"/>`;

  const titleX = width * 0.5;
  out += text(titleX, 145, "CHART OF THE NUCLIDES", 128, `${MID} ${BOLD} word-spacing="34" letter-spacing="2"`);
  out += text(titleX, 202, `${subtitle[ink]}  ·  ${list.length} nuclides`, 30, MID);

  for (const band of bands) out += drawBand(band, paint, ink, inFit);

  // Axis arrows beside the foot of the first band.
  const b0 = bands[0], ax = MARGIN + 30, ay = b0.yLo + C + 150;
  out += arrow(ax, ay, ax, ay - 170, 3) + text(ax, ay - 184, "Z", 34, `${MID} ${BOLD}`);
  out += arrow(ax, ay, ax + 170, ay, 3) + text(ax + 198, ay + 12, "N", 34, `${MID} ${BOLD}`);

  // Insets go into whatever the diagonal bands leave empty, each as near its poster corner as it fits.
  const taken: Pt[][] = [...bands.map((b) => b.poly), asPoly([titleX - 930, 20, 1860, 200]), asPoly([ax - 20, ay - 220, 250, 245])];
  const inset = (w: number, h: number, anchor: Pt, max: number, draw: () => string) => {
    const spot = findSpot(w, h, anchor, taken, width, height, max);
    taken.push(asPoly(spot.rect));
    out += `<g transform="translate(${f(spot.x)} ${f(spot.y)}) scale(${f(spot.scale)})">${draw()}</g>`;
  };
  inset(800, 620, [0, 0], 1.3, () => overview(800, 620, list, paint, ink));
  inset(1640, 760, [1, 0], 1.3, () => key(ink, plate));
  const zoo = zooManifest();
  if (zoo) inset(640, 170, [0, 0], 1.3, () => banner(zoo.banner));
  if (zoo && ink !== "gamma") inset(900, 760, [0, 1], 1.5, () => heavyKey(paint));
  inset(720, 560, [0, 1], 1.5, () => anatomy(ink, paint));
  inset(620, 810, [1, 1], 1.25, () => decays(ink));
  return out + glyphDefs(out) + "\n</svg>\n";
}
