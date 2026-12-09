// HTML: the master canvas page and one page per nuclide. All links are relative, so a static export works.
import { nucleus } from "./morph";
import {
  DEFS, FAMILIES, LEVEL_INK, MID, TIER_NOTE, abundanceText, esc, f, glyph, levelClass, line, painter, rect, text, inkOn, MODE,
} from "./cell";
import { GAMMA_LEVELS, UNKNOWN, drawn, gammas, nuclides, paperPath, platesFor, post2020, shapes, splits, type Line, type Nuclide, type Shape } from "./data";
import { elementName, hitMap } from "./poster";
import { historyName, zooManifest, type Overall } from "./zooData";
import { ART, ellipses, shapeText } from "./cell";
import { HEAVY_A } from "./shape";

// ------------------------------------------------------------------ the canvas (master)

const INK_LABEL: Record<string, string> = {
  colour: "colour (main edition)", halflife: "greyscale", ba: "binding energy B/A", split: "dev / holdout / lockbox",
  confidence: "shape confidence", gamma: "γ fingerprints",
};

/** `charts` maps an ink choice such as "ba" or "residual-semf" to the SVG file beside the page. */
export function canvasPage(charts: string[]): string {
  const map = hitMap();
  const options = charts.map((c) => `<option value="${esc(c)}">${esc(INK_LABEL[c] ?? c.replace("residual-", "residual: "))}</option>`).join("");
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=${map.width}, user-scalable=yes">
<title>Chart of the Nuclides</title>
<script>
// Chrome will not zoom out past 0.1. On a small touch screen the canvas is laid out at ten screen widths so the
// whole poster still fits; it is the same vector drawing, and pinching in goes as far.
var posterWidth = matchMedia("(pointer: coarse)").matches ? Math.min(${map.width}, Math.min(screen.width, screen.height) * 10) : ${map.width};
document.querySelector('meta[name=viewport]').content = "width=" + posterWidth + ", user-scalable=yes, minimum-scale=0.1, maximum-scale=10";
</script>
<style>
html{-webkit-text-size-adjust:none;text-size-adjust:none}
body{margin:0;background:#fff;width:max-content}
#poster{display:block;max-width:none;touch-action:manipulation;cursor:crosshair}
#sel{position:absolute;display:none;box-sizing:border-box;pointer-events:none;border:6px solid #ff00b8;box-shadow:0 0 0 3px #000}
#side{position:fixed;left:0;top:0;transform-origin:0 0;z-index:2;box-sizing:border-box;display:flex;flex-direction:column;
  background:#2b2b2e;color:#eee;font:13px/1.35 system-ui,sans-serif;border:1px solid #111;box-shadow:0 0 18px #0007;visibility:hidden}
#bar{display:flex;gap:8px;align-items:center;padding:6px 8px;height:44px;box-sizing:border-box;flex:none;background:#1d1d20;border-bottom:1px solid #000}
#bar b{white-space:nowrap}
select,button,input{font:13px system-ui;background:#3a3a3f;color:#fff;border:1px solid #555;border-radius:4px;padding:4px 6px;min-width:0}
select{flex:1}input{width:68px}
#detail{flex:1;border:0;width:100%;background:#fff;min-height:0}
#side.closed #detail{display:none}
#spacer{position:absolute;width:1px;height:1px;pointer-events:none}
</style></head><body>
<img id="poster" alt="Chart of the Nuclides wall poster" width="${map.width}" height="${map.height}">
<div id="sel"></div><div id="spacer"></div>
<aside id="side">
  <div id="bar"><b>Nuclides</b><select id="ink" aria-label="ink">${options}</select>
    <form id="find"><input id="q" placeholder="56Fe" aria-label="find a nuclide"></form><button id="fold" aria-label="collapse panel">▾</button></div>
  <iframe id="detail" title="nuclide detail"></iframe>
</aside>
<script type="application/json" id="map">${JSON.stringify(map)}</script>
<script type="application/json" id="names">${JSON.stringify(Object.fromEntries(nuclides().list.map((q) => [`${q.sym}${q.a}`, q.id])))}</script>
<script>
const map = JSON.parse(document.getElementById("map").textContent), names = JSON.parse(document.getElementById("names").textContent);
const $ = (id) => document.getElementById(id);
const poster = $("poster"), side = $("side"), detail = $("detail"), sel = $("sel"), vv = window.visualViewport;
const ids = Object.keys(map.cells);
// bring the hit map into this device's canvas units
const unit = posterWidth / map.width;
map.width *= unit; map.height *= unit; map.side *= unit;
for (const c of Object.values(map.cells)) { c[0] *= unit; c[1] *= unit; }
poster.style.width = map.width + "px"; poster.style.height = map.height + "px";

const ink = new URLSearchParams(location.search);
const chosen = ink.get("ink") === "residual" ? "residual-" + (ink.get("plate") || "semf") : ink.get("ink") || "colour";
$("ink").value = chosen;
poster.src = "chart-" + encodeURIComponent($("ink").value || "colour") + ".svg";
$("ink").onchange = (e) => {
  const v = e.target.value, q = v.startsWith("residual-") ? "?ink=residual&plate=" + v.slice(9) : "?ink=" + v;
  history.replaceState(null, "", q + location.hash);
  poster.src = "chart-" + encodeURIComponent(v) + ".svg";
};

// ---- selection: the URL hash is the single source of truth
let shown = "";
const current = () => decodeURIComponent(location.hash.slice(1));
function select(id) { if (map.cells[id]) { history.replaceState(null, "", location.search + "#" + id); apply(); } }
function apply() {
  const id = current(), at = map.cells[id];
  sel.style.display = at ? "block" : "none";
  const edge = 6 * unit;
  if (at) Object.assign(sel.style, { left: at[0] - edge + "px", top: at[1] - edge + "px", width: map.side + 2 * edge + "px",
    height: map.side + 2 * edge + "px", borderWidth: edge + "px" });
  const want = at ? id : "-";
  if (want !== shown) {
    shown = want;
    detail.contentWindow.location.replace(new URL(at ? "nuclide/" + id + "/index.html" : "help.html", location.href).href);
  }
}
poster.addEventListener("click", (e) => {
  const x = e.offsetX, y = e.offsetY;
  const id = ids.find((k) => { const c = map.cells[k]; return x >= c[0] && x < c[0] + map.side && y >= c[1] && y < c[1] + map.side; });
  if (id) { side.classList.remove("closed"); select(id); place(); }
});
function reveal(id) {
  const at = map.cells[id];
  if (!at) return;
  const sheet = coarse && vv.width < vv.height, clear = sheet ? [0, vv.height * 0.5] : [side.offsetWidth * k, 0];
  // when pinched on a phone only scrollIntoView can move the visual viewport
  if (coarse) sel.scrollIntoView({ block: "center", inline: "center" });
  else window.scrollTo(at[0] + map.side / 2 - (vv.width - clear[0]) / 2, at[1] + map.side / 2 - (vv.height - clear[1]) / 2);
}
$("find").onsubmit = (e) => {
  e.preventDefault();
  const t = $("q").value.replace(/[\\s-]/g, ""), m = t.match(/^(\\d+)([A-Za-z]+)$/);
  const s = m ? m[2] + m[1] : t, hit = Object.keys(names).find((n) => n === s) || Object.keys(names).find((n) => n.toLowerCase() === s.toLowerCase());
  const id = map.cells[t] ? t : names[hit];
  if (id) { side.classList.remove("closed"); select(id); place(); reveal(id); $("q").blur(); }
};
addEventListener("message", (e) => { if (e.origin === location.origin && e.data && map.cells[e.data.nuclide]) { shown = e.data.nuclide; select(e.data.nuclide); } });
addEventListener("hashchange", () => { apply(); reveal(current()); });

// ---- the panel keeps one size on screen: undo pinch zoom (visualViewport) and desktop page zoom (devicePixelRatio)
const coarse = matchMedia("(pointer: coarse)").matches;
const steps = [0.25, 0.33, 0.5, 0.67, 0.75, 0.8, 0.9, 1, 1.1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 5];
// Zoom already set when the page loads is read from the window widths, and believed only if it leaves a screen
// ratio that real screens have (docked developer tools and the like would otherwise pass for zoom).
const screens = [1, 1.25, 1.5, 1.6, 1.667, 1.75, 2, 2.25, 2.5, 2.625, 3];
const guess = steps.find((s) => Math.abs(outerWidth / innerWidth / s - 1) < 0.035 && screens.some((r) => Math.abs(devicePixelRatio / s - r) < 0.03)) || 1;
const baseRatio = devicePixelRatio / (coarse ? 1 : guess);
let k = 1, queued = false;
function place() {
  queued = false;
  const zoom = coarse ? 1 : devicePixelRatio / baseRatio;
  k = 1 / (vv.scale * zoom); // layout pixels per panel pixel
  const closed = side.classList.contains("closed");
  let w, h, x, y;
  // a phone held upright gets a bottom sheet; held sideways (or any wide screen) it docks on the right.
  // vv.width / vv.height is the same at every pinch level, so the shape of the screen decides.
  const sheet = coarse && vv.width < vv.height;
  if (sheet) { // bottom sheet
    w = vv.width / k; h = closed ? 46 : (vv.height / k) * 0.52;
    x = vv.offsetLeft; y = vv.offsetTop + vv.height - h * k;
  } else {      // right-hand dock
    w = Math.min(430, (vv.width / k) * 0.5); h = closed ? 46 : vv.height / k;
    x = vv.offsetLeft + vv.width - w * k; y = vv.offsetTop;
  }
  Object.assign(side.style, { width: w + "px", height: h + "px", transform: "translate(" + x + "px," + y + "px) scale(" + k + ")", visibility: "visible" });
  // desktop only: extra scroll room so the dock never hides the poster's right edge
  if (!sheet) { $("spacer").style.left = map.width + w / zoom - 1 + "px"; $("spacer").style.top = "0px"; }
  $("fold").textContent = closed ? "▴" : "▾";
}
const later = () => { if (!queued) { queued = true; requestAnimationFrame(place); } };
for (const t of [vv, window]) { t.addEventListener("resize", later); t.addEventListener("scroll", later); }
// page zoom can reach devicePixelRatio after the resize it causes (seen in Chromium's emulation), so look again shortly after
let settle = 0;
for (const t of [vv, window]) t.addEventListener("resize", () => { clearTimeout(settle); settle = setTimeout(place, 300); });
$("fold").onclick = () => { side.classList.toggle("closed"); place(); };
if (coarse && !current()) side.classList.add("closed");
place(); apply();
addEventListener("load", () => { place(); if (current()) reveal(current()); });
</script></body></html>
`;
}

export const helpPage = () => `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{font:14px/1.5 system-ui;margin:16px;color:#222}</style>
<h2>Chart of the Nuclides</h2>
<p><b>Click or tap a square</b> to open that nuclide here.</p>
<p>Pan with the scrollbars or by dragging a finger. Zoom with your browser's page zoom or by pinching; this panel keeps its size.</p>
<p>The <b>KEY</b> is at the top right of the poster and <b>Part B</b> (how to read a square) at the bottom left.</p>
<p>The address bar holds your selection (<code>#nuc-26-30</code>), so you can share it.</p>`;

// ------------------------------------------------------------------ one nuclide (detail)

/** `56Fe`, `Fe56`, `Fe-56` or `nuc-26-30`. */
export function resolve(alias: string): Nuclide | undefined {
  const { list, byId } = nuclides();
  if (byId.has(alias)) return byId.get(alias);
  const t = alias.replace(/[\s-]/g, ""), m = t.match(/^(\d+)([A-Za-z]+)$/) ?? t.match(/^([A-Za-z]+)(\d+)$/);
  if (!m) return undefined;
  const [sym, a] = /^\d/.test(m[1]) ? [m[2], +m[1]] : [m[1], +m[2]];
  return list.find((q) => q.sym === sym && q.a === a) ?? list.find((q) => q.sym.toLowerCase() === sym.toLowerCase() && q.a === a);
}

const BADGE: Record<string, string> = { confirmed: "b-ok", estimate: "b-warn", rough: "b-warn" };

/** What is drawn, where it comes from and why it has its tier. */
function why(s: Shape, a: number): string {
  const { states, source, status } = shapes();
  if (!s.knot || !source) {
    return `<p><b>${esc(TIER_NOTE.unknown)}.</b> No solution of the continuum model has been computed for A = ${a}${
      states.size ? ` (only A = ${[...states.keys()].join(", ")} have one)` : ""}, so no shape is drawn.</p>`;
  }
  const k = s.knot;
  return `<p><b>${esc(TIER_NOTE[s.tier])}.</b> A steady vortex knot of the asymmetric-metric-tensor fluid with charge Q = A = ${a}.
The model has no electric charge, so every isobar of A = ${a} carries this same knot: it says nothing about this element as such.</p>
<p>Silver tube: the vortex line where n = −e₃. Copper tube: the vortex line where n = +e₁. Traced from the solved field,
the two link <b>${Math.abs(k.linking).toFixed(2)}</b> times; the lattice Hopf charge is ${k.Q.toFixed(3)}.</p>
<p>Why only "rough": ${esc(k.seeds_holding_charge)} starting fields kept their charge, so it is not restart-confirmed;
the model's binding energies are far from measurement; and the energy used is our modified Lagrangian
(the paper's own T₀₀ energy has held no knot). UNRATIFIED.</p>
<details><summary>provenance</summary><table>${[["run", `proto/clebsch/runs/${source.run}, field row ${k.row}, seed ${k.seed}`],
    ["theory", `${source.theory}: Lagrangian energy, ζ = 0.04, γ = 0`], ["lattice", `${source.N}³, h = ${source.lattice_h}`],
    ["fields sha256", source.fields_sha256], ["energy (Sutcliffe units)", String(k.E_norm)], ["r_rms (model units)", String(k.r_rms)],
    ["scale", "none in femtometres: the circulation scale is unknown"]].map(([n, v]) => `<tr><th>${esc(n)}</th><td>${esc(v)}</td></tr>`).join("")}</table></details>
<p><small>${esc(status)}.</small></p>`;
}

function bigShape(s: Shape): string {
  const body = s.tier === "unknown"
    ? text(0, 17, "?", 48, `${MID} font-weight="bold" fill="#666"`)
    : `<g>${glyph(s)}</g><use href="#${BADGE[s.tier]}" transform="translate(23 21) scale(.5)"/>`;
  return `<svg viewBox="-31 -25 62 50" width="100%" style="max-height:${s.tier === "unknown" ? 140 : 300}px">${DEFS}${body}</svg>`;
}

function spectrum(lines: Line[]): string {
  const W = 400, H = 250, L = 40, B = 34, T = 46;
  const lo = Math.min(20, ...lines.map((l) => l.keV * 0.8)), hi = Math.max(8000, ...lines.map((l) => l.keV * 1.15));
  const X = (keV: number) => L + (Math.log(Math.max(keV, lo) / lo) / Math.log(hi / lo)) * (W - L - 8);
  const Y = (b: number) => H - B - Math.min(1, Math.max(0.03, (Math.log10(Math.max(b, 1e-6)) + 2) / 4)) * (H - B - T);
  let out = line(L, H - B, W - 8, H - B, 'stroke="#000"') + line(L, H - B, L, T, 'stroke="#000"');
  for (const v of [0.01, 0.1, 1, 10, 100]) {
    const y = H - B - ((Math.log10(v) + 2) / 4) * (H - B - T);
    out += line(L - 4, y, L, y, 'stroke="#000"') + text(L - 6, y + 3.5, String(v), 10, 'text-anchor="end"');
  }
  for (const v of [10, 30, 100, 300, 1000, 3000, 10000, 30000]) {
    if (v < lo || v > hi) continue;
    out += line(X(v), H - B, X(v), H - B + 4, 'stroke="#000"') + text(X(v), H - B + 15, v >= 1000 ? `${v / 1000}M` : String(v), 10, MID);
  }
  for (const l of [...lines].sort((a, b) => b.level - a.level)) {
    const color = LEVEL_INK[levelClass(l.level)];
    out += line(X(l.keV), H - B, X(l.keV), Y(l.branch ?? 0), `stroke="${color}" stroke-width="2"${l.branch === null ? ' stroke-dasharray="2 2"' : ""}`);
  }
  // name the strongest lines of the lowest levels, skipping any that would collide
  const used: number[] = [];
  for (const l of [...lines].sort((a, b) => a.level - b.level || (b.branch ?? 0) - (a.branch ?? 0))) {
    const x = X(l.keV);
    if (used.length >= 7 || used.some((u) => Math.abs(u - x) < 13)) continue;
    used.push(x);
    out += text(0, 0, String(+l.keV.toFixed(1)), 9.5, `transform="translate(${f(x + 3)} ${f(Y(l.branch ?? 0) - 3)}) rotate(-55)"`);
  }
  out += text((W + L) / 2, H - 4, "γ energy, keV (log)", 10.5, MID);
  out += text(0, 0, "branching within level", 10.5, `${MID} transform="translate(11 ${(H - B + T) / 2}) rotate(-90)"`);
  return `<svg viewBox="0 0 ${W} ${H}" width="100%" font-family="system-ui,sans-serif">${out}</svg>`;
}

const kev = (v: string, unc = "") => (v === "" ? "—" : `${+v} keV${unc ? ` ± ${+unc}` : ""}`);

/** Our search's progress on one nuclide, and its shape in each pictured round that changed it. */
function history(card: string): string {
  const z = zooManifest()?.cards[card];
  if (!z?.history.length) return "";
  const heavy = z.A >= HEAVY_A, first = z.history[0], mev = (v: number) => v.toFixed(Math.abs(v) < 100 ? 1 : 0);
  let delta = "";
  if (z.e0 !== null) {
    const d = z.energy - z.e0, rms = first[0] === 0 ? ` · rms radius ${first[2].rms.toFixed(2)} → ${z.shape.rms.toFixed(2)} fm` : "";
    delta = `<p class="delta"><b>Δ since round 0 (as of round ${z.round}, the pictured one): ${d > 0 ? "+" : "−"}${mev(Math.abs(d))} MeV</b>${z.e0 ? ` (${(z.energy / z.e0).toFixed(2)} × round 0's)` : ""}${rms}
<br><small>static energy ${mev(z.e0)} → ${mev(z.energy)} MeV${z.d1 === null ? "" : ` · latest round: ${z.d1.toFixed(2)} % lower`} · ${shapeText(z.shape)}, our arrangement, not measured</small></p>`;
  }
  const picture = (round: number, o: Overall) => {
    const img = `<image href="../../glyphs/zoo/history/${historyName(card, round)}" x="${ART.x}" y="${ART.y}" width="${ART.w}" height="${ART.h}"/>`;
    return `<svg viewBox="${ART.x} ${ART.y} ${ART.w} ${ART.h}">${img}${heavy ? ellipses(o, "#000") : ""}</svg>`;
  };
  return `${delta}<h3>Shape history <small>(OURS zoo search${heavy ? "; slices, one scale, solid ellipse longest × shortest, dashed longest × middle" : ""})</small></h3><div class="hist">${z.history.map(([round, energy, o]) =>
    `<figure>${picture(round, o)}<figcaption>r${round}<br>${mev(energy)} MeV</figcaption></figure>`).join("")}</div>`;
}

/** `live` is false in the static export, which has no server to make the zoo's 3D views. */
export function nuclidePage(q: Nuclide, live = true): string {
  const { byId, list } = nuclides();
  const r = q.row, side = splits().split[q.id] as string | undefined;
  const reserved = side === "holdout" || side === "lockbox";
  const secret = (id: string) => ["holdout", "lockbox"].includes(splits().split[id] ?? "");
  const hidden = `<span class="res">reserved (${side})</span>`;
  const shape = shapes().map.get(q.id) ?? UNKNOWN;
  const lines = gammas().get(q.id) ?? [];
  const fill = painter("colour", "")(q);
  const family = q.stable ? "stable" : FAMILIES.find(([k]) => k === q.family)![1];

  const sep = (name: string, key: string, dz: number, dn: number) => {
    const v = r[`${key}_keV`], other = `nuc-${q.z - dz}-${q.n - dn}`;
    // a separation energy is a mass difference: it would give away a reserved neighbour as well as a reserved cell
    const shown = v === "" ? "—" : reserved ? hidden : secret(other) ? '<span class="res">withheld: involves a reserved neighbour</span>' : esc(kev(v, r[`${key}_unc_keV`]));
    return [name, shown];
  };
  const labelNote = (l: string) => (l && l !== "measured" ? " <small>(estimated, not measured)</small>" : "");
  const rows: [string, string][] = [
    ["Half-life", q.stable ? "stable" : esc(q.hl || "not known") + (r.half_life_unc_s && q.hlSeconds ? ` <small>(${q.hlSeconds.toPrecision(4)} s)</small>` : "")],
    ["Decay modes", r.decay_modes_raw ? esc(r.decay_modes_raw.replaceAll(";", "; ").replaceAll("B-", "β⁻").replaceAll("B+", "β⁺").replace(/\bA(?=[=~ ?<>])/g, "α")) : "—"],
    ["Main mode", esc(family)],
    ["Spin and parity", q.jp ? esc(q.jp) : "—"],
    ["Natural abundance", q.abundance === null ? "—" : abundanceText(q.abundance)],
    ["Discovered", esc(r.discovery_year || "—")],
    ["Mass excess", reserved && r.mass_excess_keV ? hidden : esc(kev(r.mass_excess_keV, r.mass_excess_unc_keV)) + labelNote(r.mass_excess_label)],
    ["B/A", reserved && r.binding_energy_per_nucleon_keV ? hidden : esc(kev(r.binding_energy_per_nucleon_keV, r.binding_energy_per_nucleon_unc_keV)) + labelNote(r.binding_energy_per_nucleon_label)],
    sep("S(n)", "s_n", 0, 1) as [string, string], sep("S(p)", "s_p", 1, 0) as [string, string],
    sep("S(2n)", "s_2n", 0, 2) as [string, string], sep("S(2p)", "s_2p", 2, 0) as [string, string],
    ["Post-2020 measurement", post2020().has(q.id) ? "yes" : "no"],
    ["Judge split", side ?? "not in the judge's reference"],
  ];

  const plates = platesFor(q);
  const speaking = plates.filter((p) => p.value !== null);
  let compare: string;
  if (reserved) compare = `<p class="res">This cell is reserved (${side}). The judge scores plates on it, so neither the measurement nor any plate's value for it is shown here. ${speaking.length} of ${plates.length} plates give a value.</p>`;
  else if (!speaking.length) compare = "<p>No plate gives a value for this nuclide.</p>";
  else {
    const m = q.ba;
    compare = `<p>${m === null ? "No measured B/A to compare with." : `Measured B/A: <b>${m.toFixed(1)} keV</b>.`}</p><table><tr><th>plate</th><th>B/A, keV</th><th>− measured</th></tr>${
      speaking.sort((a, b) => (m === null ? 0 : Math.abs(a.value! - m) - Math.abs(b.value! - m))).map((p) =>
        `<tr title="${esc(p.label)}"><td>${esc(p.id)}${p.inFit ? " <small>(in fit)</small>" : ""}</td><td class="n">${p.value!.toFixed(1)}</td><td class="n">${m === null ? "—" : (p.value! - m > 0 ? "+" : "") + (p.value! - m).toFixed(1)}</td></tr>`).join("")}</table>`;
  }
  const continuum = speaking.filter((p) => p.family === "continuum");

  const nav = (dz: number, dn: number, label: string) => {
    const other = byId.get(`nuc-${q.z + dz}-${q.n + dn}`);
    return other ? `<a href="../${other.id}/index.html">${label} ${other.sym}${other.a}</a>` : "";
  };
  const paper = paperPath(q);
  const isotopes = list.filter((x) => x.z === q.z).length;
  const asm = drawn().get(q.id);
  const morphable = nucleus(q.z, q.n)?.id;
  const knot = `${bigShape(shape)}\n${why(shape, q.a)}`;

  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${q.sym}-${q.a} · Chart of the Nuclides</title>
<style>
body{margin:0 auto;max-width:640px;font:14px/1.45 system-ui,sans-serif;color:#1b1b1b;background:#fff}
header{background:${fill};color:${inkOn(fill)};padding:12px 16px}header h1{margin:0;font-size:30px}header sup{font-size:.55em}
main{padding:0 16px 24px}h2{font-size:15px;border-bottom:1px solid #999;margin:20px 0 8px;padding-bottom:2px}
table{border-collapse:collapse;width:100%;font-size:13px}td,th{text-align:left;padding:3px 6px;border-bottom:1px solid #e4e4e4;vertical-align:top;overflow-wrap:anywhere}
.n{text-align:right;font-variant-numeric:tabular-nums}.res{color:#8a2d7d;font-style:italic}small{color:#666}
nav{display:flex;flex-wrap:wrap;gap:12px;padding:8px 16px;background:#f2f2f2;font-size:13px}a{color:#0b57d0}
.hist{display:flex;gap:6px;overflow-x:auto}.hist figure{margin:0;text-align:center;font-size:11px;flex:none}.hist svg{width:112px;background:#c9d6e4;border-radius:4px;display:block}.delta{background:#ffe7c4;padding:6px 8px;border-radius:4px}
.still{display:block;max-width:100%;margin:0 auto;background:#101216}
#viewer{width:100%;height:360px;border:0;border-radius:6px;background:#101216;color-scheme:normal}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f6f6f6;padding:8px;font-size:11px}
</style></head><body>
<header><h1><sup>${q.a}</sup>${esc(q.sym)}</h1><div>${esc(elementName(q.z))} · Z = ${q.z}, N = ${q.n} · one of ${isotopes} observed isotopes · ${esc(family)}</div></header>
<nav><a href="../../index.html#${q.id}" target="_top">on the poster</a>${nav(0, -1, "← N−1")}${nav(0, 1, "N+1 →")}${nav(1, 0, "↑ Z+1")}${nav(-1, 0, "↓ Z−1")}${morphable ? `<a href="../../morph.html?from=${morphable}" target="_top">▶ morph to neighbour</a><a href="../../live/${morphable}" target="_top">▶ simulate</a>` : ""}</nav>
<main>
${asm?.source === "paper" ? `<h2>The nucleus as trefoils, in 3D</h2>
<iframe id="viewer" src="../../3d/${asm.id}/index.html?embed=1" title="${asm.id} as trefoils, rotating"></iframe>
<p><b>⚠ estimate.</b> Nucleons placed by the paper's own code${asm.others ? `; ★ is the default of ${asm.others + 1} architectures` : ""}. Flow colour (OURS): warm tubes are protons, cool ones neutrons (the hue sign is set per kind from the label for now); the full 3D page switches to copper / silver.
Drag to rotate. Not a solution we computed or checked. UNRATIFIED. <a href="../../3d/${asm.id}/index.html" target="_top">full 3D page, with sources and checks</a></p>
${history(q.id)}
${shape.knot ? `<details><summary>vortex knot solved for A = ${q.a} (continuum solution)</summary>${knot}</details>` : ""}`
    : asm ? `<h2>The nucleus as trefoils: OURS zoo search, round ${asm.round}</h2>
${live ? `<iframe id="viewer" src="../../3d/zoo/${q.id}/?embed=1" title="zoo shape, rotating"></iframe>`
    : `<img class="still" src="../../glyphs/zoo/${q.id}.webp" alt="zoo shape">`}
<p><b>⚠ rough.</b> Not the paper's: the paper's code places no trefoils for this nuclide. This is the lowest static energy (Module 02's V)
our search has found so far, and it changes from round to round. Flow colour (OURS): warm tubes are protons, cool ones neutrons (the hue sign is set per kind from the label for now); the full 3D page switches to copper / silver. A lower energy is not a better nucleus. UNRATIFIED.
${live ? `<a href="../../3d/zoo/${q.id}/" target="_top">full 3D page</a> · <a href="../../zoo" target="_top">the poster round by round</a>` : ""}</p>
${history(q.id)}
${shape.knot ? `<details><summary>vortex knot solved for A = ${q.a} (continuum solution)</summary>${knot}</details>` : ""}`
    : `<h2>Vortex knot (continuum solution)</h2>
<p><small>No trefoil arrangement for this nuclide, so its square shows "?".</small></p>
${knot}`}
<h2>γ spectrum</h2>
${lines.length ? `${spectrum(lines)}
<p><small>ENSDF adopted γ transitions from this nuclide's ${GAMMA_LEVELS} lowest excited levels. This is its level scheme, not the radiation emitted by its decay.
Black: levels 1–2; violet: 3–5; orange: 6–8. Dashed: no intensity given.</small></p>
<details><summary>${lines.length} lines</summary><table><tr><th>from level</th><th class="n">keV</th><th class="n">branch</th></tr>${
    [...lines].sort((a, b) => a.level - b.level || a.keV - b.keV).map((l) => `<tr><td>${l.level}</td><td class="n">${l.keV}</td><td class="n">${l.branch ?? "—"}</td></tr>`).join("")}</table></details>`
    : "<p>ENSDF lists no γ transition from its lowest excited levels.</p>"}
<h2>Measured properties</h2>
<table>${rows.map(([k, v]) => `<tr><th>${k}</th><td>${v}</td></tr>`).join("")}</table>
<p><small>NUBASE2020 and AME2020, via nuclear/cards/data/measured/nuclides.csv (sha256 ${nuclides().sha}…).</small></p>
<h2>Plates: predicted B/A against measured</h2>
${compare}
<h2>AMT / continuum provenance</h2>
${reserved ? '<p><small>Values withheld above; provenance only.</small></p>' : ""}
${continuum.length ? continuum.map((p) => `<details><summary>${esc(p.id)}: ${esc(p.label)}</summary><pre>${esc(JSON.stringify(p.provenance, null, 1))}</pre></details>`).join("")
    : "<p>No continuum plate gives a value for this nuclide. The vortex knot above, if any, carries its own provenance.</p>"}
<p><small>The continuum model (asymmetric metric tensor fluid, proto/clebsch) is exploratory and UNRATIFIED.</small></p>
<h2>Paper</h2>
${paper ? `<p><a href="../../paper/${q.id}.txt" target="_blank">read the paper for ${q.sym}-${q.a}</a>${reserved ? ' <span class="res">— it lists measured values, including those reserved here</span>' : ""}</p>`
    : "<p>No paper file for this nuclide in nuclear/papers on this machine (the generated papers are not committed).</p>"}
<p><small>Permalink: nuclide/${q.id}/ · card ${q.id}${q.modes.length ? " · " + esc(q.modes.map((m) => MODE[m] ?? m).join(" ")) : ""}</small></p>
</main>
<script>if (parent !== window) parent.postMessage({ nuclide: ${JSON.stringify(q.id)} }, location.origin);</script>
</body></html>
`;
}
