// /3d.html: the paper's proton and neutron trefoils in real 3D (plain WebGL, no libraries).
//
// Curve: eq:exact_closed_trefoil in repos/asymmetric-tensor/Cavitation Mechanics/Cavitation Mechanics.tex,
// r(φ) = (R0 + a cos 3φ) ρ(2φ) + b sin(3φ) d111, with R0 = 3√2/5, a = 2√2/5, b = 2/3 (neutron), 1/3 (proton).
// Only the centre line comes from the paper. The tube's thickness is a viewing choice with its own slider.
//
// /3d/<nuclide>/: a nucleus as several trefoils, from data/assemblies.json (build_assemblies.py), which records
// where the paper's own code (Modules 01, 02, 05) puts each nucleon. Same curve in the unit-contact form
// (R0 = 3/5, a = 2/5, b = √2/6 or √2/3), scaled to the paper's arc lengths L_p, L_n in fm.
import { readFileSync, statSync } from "node:fs";
import { join } from "node:path";

export const ASSEMBLIES = join(import.meta.dir, "data", "assemblies.json");
/** The shared instanced renderer (see its header): served at /trefoilgl.js, inlined into the pages the captures load from disk. */
export const TREFOILGL = join(import.meta.dir, "trefoilgl.client.js");
type Assemblies = { nuclides: { id: string; label: string; Z: number; N: number; A: number; variants: { key: string; label: string; default?: boolean; trefoils: unknown[] }[] }[]; [k: string]: unknown };
let cache: { mtime: number; data: Assemblies } | undefined;
export function assemblies(): Assemblies | undefined {
  try {
    const mtime = statSync(ASSEMBLIES).mtimeMs;
    if (cache?.mtime !== mtime) cache = { mtime, data: JSON.parse(readFileSync(ASSEMBLIES, "utf8")) };
    return cache.data;
  } catch { return undefined; }
}
/** the assembly id ("4He") for a nuclide, if the paper places its trefoils */
export function assemblyFor(z: number, n: number): string | undefined {
  return assemblies()?.nuclides.find((e) => e.Z === z && e.N === n)?.id;
}
/** "4He", "he4", "He-4", "4he" -> "4He" */
export function assemblyId(alias: string): string | undefined {
  const m = alias.match(/^(\d+)-?([A-Za-z]+)$/) ?? alias.match(/^([A-Za-z]+)-?(\d+)$/);
  if (!m) return undefined;
  const want = (/\d/.test(m[1]) ? m[1] + m[2] : m[2] + m[1]).toLowerCase();
  return assemblies()?.nuclides.find((e) => e.id.toLowerCase() === want)?.id;
}
const nucLinks = (prefix: string) => (assemblies()?.nuclides ?? []).map((e) => `<a href="${prefix}${e.id}/">${sup(e.id)}</a>`).join(" ");
const sup = (id: string) => id.replace(/^(\d+)/, "<sup>$1</sup>");
const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);

export function assemblyPage(id: string, inline = false): string {
  const all = assemblies()!;
  const nuc = all.nuclides.find((e) => e.id === id)!;
  const { nuclides, ...meta } = all;
  return viewerPage(id, { ...nuc, fallback: `../../glyphs/nuc-${nuc.Z}-${nuc.N}-768.webp` }, meta, nuclides.map((e) => [e.id, e.variants.length]), inline ? "inline" : "../../");
}

/** One zoo shape (our search, not the paper) in the same viewer, at /3d/zoo/<card>/. */
export function zooPage(card: string, shape: { Z: number; N: number; round: number; energy: number; how: string; trefoils: unknown[] }, curve: unknown): string {
  const nuc = {
    id: card, Z: shape.Z, N: shape.N, fallback: `../../../glyphs/zoo/${card}.webp`,
    zoo: `OURS zoo search, round ${shape.round}: ${shape.energy.toFixed(1)} MeV static energy (${shape.how}). Rough, UNRATIFIED; not the paper's placement.`,
    variants: [{ key: "zoo", label: `OURS zoo search, round ${shape.round}`, trefoils: shape.trefoils }],
  };
  return viewerPage(card, nuc, { curve }, [], "../../../");
}

/** The page the zoo captures run in: no nucleus of its own; glyphs.ts hands it one shape after another. */
export const batchPage = (curve: unknown) => viewerPage("batch", { id: "batch", Z: 0, N: 0, fallback: "", zoo: " ", variants: [{ key: "zoo", label: "", trefoils: [] }] }, { curve }, [], "inline");

function viewerPage(id: string, nuc: object, meta: object, list: unknown[], lib: string): string {
  const library = lib === "inline" ? `<script>${readFileSync(TREFOILGL, "utf8")}</script>` : `<script src="${lib}trefoilgl.js"></script>`;
  const payload = JSON.stringify({ nuc, meta, list }).replace(/</g, "\\u003c");
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(id)} as trefoils · Chart of the Nuclides</title>
<style>
html,body{margin:0;height:100%;background:#101216;color:#e8e8ea;font:14px/1.4 system-ui,sans-serif}
body{display:flex;flex-direction:column}header{padding:8px 14px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}
header h1{font-size:20px;margin:0}a{color:#8ab4ff}select,button{font:inherit;background:#2c3038;color:#fff;border:1px solid #555;border-radius:4px;padding:3px 8px}
#stage{position:relative;flex:1;min-height:240px}canvas{width:100%;height:100%;display:block;touch-action:none;cursor:grab}
#legend{position:absolute;left:10px;top:8px;font-size:12px;color:#bbb;pointer-events:none}
.sw{display:inline-block;width:10px;height:10px;border-radius:2px;margin:0 4px 0 8px;vertical-align:-1px}
#cap{max-height:38vh;overflow:auto;padding:6px 14px 12px;font-size:12.5px;color:#c9c9cc;border-top:1px solid #333}
#cap h2{font-size:13px;margin:10px 0 2px;color:#fff}#cap ul{margin:2px 0;padding-left:20px}#cap li{margin:1px 0}
.ours{color:#ffcf8a}.q{color:#9fd3ff}.nav{font-size:12px;color:#aaa}
/* ?embed=1: the nuclide page's viewer. Only the picker and the spin box; vertical drags still scroll the page. */
.embed header{padding:4px 8px;gap:8px;font-size:12px}.embed header>:not(#var):not(.keep){display:none}.embed #var{flex:1;min-width:0}
.embed #cap{display:none}.embed #stage{min-height:0}.embed canvas{touch-action:pan-y}.embed #legend{left:8px;top:4px}
#stage img{width:100%;height:100%;object-fit:contain}
.zoo header>:not(#var):not(.keep):not(span):not(h1):not(label){display:none}.zoo #nuc,.zoo header label:has(#medium){display:none}
</style></head><body>
<header><h1>${sup(esc(id))}</h1><select id="nuc" aria-label="nuclide"></select><select id="var" aria-label="architecture"></select>
<span>drag to rotate, wheel or slider to zoom</span>
<label class="keep">spin <input type="checkbox" id="spin"></label>
<label class="keep" title="flow (OURS, dynamics/SPEC.md section 8): hue = sign of the vorticity along the spin axis, lightness = surface speed, stripes that run with the flow. copper / silver: proton / neutron">colour <select id="colour"><option value="flow">flow (OURS)</option><option value="kind">copper / silver</option></select></label>
<label title="tube radius as a multiple of the paper's r_t = ħc/(√3 M)">tube × <input type="range" id="tube" min="0.5" max="3" step="0.1" value="1"></label>
<label>zoom <input type="range" id="zoom" min="0.5" max="3" step="0.05" value="1"></label>
<label title="tex l.738: inside a nucleus the proton is squeezed onto the neutron's b. The code uses the free proton's b."><input type="checkbox" id="medium"> proton b = √2/3 (tex l.738)</label>
<a href="../">single nucleons</a> <a id="morph" href="../../morph.html?from=${esc(id)}">▶ morph to neighbour</a></header>
<div id="stage"><canvas id="c"></canvas><div id="legend"><span id="key"></span><span id="count"></span></div></div>
<div id="cap"></div>
${library}
<script>
const { nuc, meta, list } = ${payload};
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" })[c]);
for (const [id, n] of list) $("nuc").add(new Option(id + (n > 1 ? " (" + n + ")" : ""), id, false, id === nuc.id));
$("nuc").onchange = () => (location.href = "../" + $("nuc").value + "/");
const params = new URLSearchParams(location.search);
const embed = params.get("embed") === "1", capture = params.get("capture") === "1";
if (embed) document.body.classList.add("embed");
if (nuc.zoo) document.body.classList.add("zoo");
let v = nuc.variants.find((x) => x.key === params.get("v")) || nuc.variants[0];
for (const x of nuc.variants) $("var").add(new Option((x.default ? "★ " : "") + x.label, x.key, false, x === v));
$("var").onchange = () => { v = nuc.variants.find((x) => x.key === $("var").value); history.replaceState(null, "", "?v=" + v.key + (embed ? "&embed=1" : "")); rebuild(); caption(); };
$("medium").checked = params.get("medium") === "1";

const R0 = meta.curve.R0_u, A = meta.curve.a_u;
const unit = (p) => { const n = Math.hypot(...p); return p.map((x) => x / n); };
const add = (a, b, s = 1) => a.map((x, i) => x + s * b[i]);
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
function ell(b) { let s = 0; const n = 4000; for (let i = 0; i < n; i++) { const f = 2 * Math.PI * i / n, r = R0 + A * Math.cos(3 * f); s += Math.hypot(-3 * A * Math.sin(3 * f), 2 * r, 3 * b * Math.cos(3 * f)); } return s * 2 * Math.PI / n; }
function geometry(t) {
  const med = t.kind === "p" && $("medium").checked, b = med ? meta.curve.b_u.n : t.b_u, lam = med ? t.L_fm / ell(b) : t.scale_fm;
  return (f) => {
    const r = R0 + A * Math.cos(3 * f), l = [lam * r * Math.sin(2 * f), -lam * r * Math.cos(2 * f), lam * b * Math.sin(3 * f)];
    return t.centre.map((c, i) => c + t.frame[i][0] * l[0] + t.frame[i][1] * l[1] + t.frame[i][2] * l[2]);
  };
}
const canvas = $("c");
let rebuild = () => {};
// the shared renderer; none when WebGL2 is off, and then the captured picture stands in
const gfx = typeof TrefoilGL === "undefined" ? null : TrefoilGL.create(canvas, { preserve: capture, hdr: capture ? "off" : params.get("hdr") || "auto", colour: capture ? "kind" : params.get("colour") || "flow", iconic: !capture });
function noWebGL() {
  // the captured picture of the default architecture stands in
  const img = new Image();
  img.src = nuc.fallback;
  img.alt = nuc.id + " as trefoils (still picture)";
  img.onerror = () => ($("stage").textContent = "This browser has WebGL turned off, so the 3D view cannot be drawn.");
  $("stage").replaceChildren(img);
  $("var").disabled = $("spin").disabled = true;
}
function caption() {
  if (nuc.zoo) { $("cap").textContent = nuc.zoo; return; }
  const li = (xs, cls = "") => "<ul>" + xs.map((x) => "<li" + (cls ? ' class="' + cls + '"' : "") + ">" + esc(x) + "</li>").join("") + "</ul>";
  const s = v.source, c = v.checks, e = v.energy ? Object.entries(v.energy).map(([k, x]) => k + " = " + (+x).toFixed(3)).join(", ") : "";
  $("cap").innerHTML =
    "<h2>This architecture: " + esc(v.label) + "</h2>" +
    "<p>Placed by " + esc(s.module) + ", " + esc(s.function) + " (" + esc(s.lines) + "), " + esc(s.upstream) +
    (v.tex.length ? "; paper " + esc(meta.paper.split("/").pop()) + " " + esc(v.tex.join("; ")) : "") + (e ? ". " + esc(e) : "") + "." +
    " Checks at τ = 0: every frame a proper rotation; " + c.linked_pairs + " of " + c.pairs + " pairs linked; " +
    c.pairs_closer_than_contact + " pairs closer than tube contact (min gap / (r_i + r_j) = " + c.min_gap_over_rsum_tau0 + "); spin-axis angles " +
    esc(c.spin_axis_angles_deg.join("°, ")) + "°" +
    (c.deuteron_spin_vs_core_axis_deg !== undefined ? "; deuteron spin to core–d axis " + c.deuteron_spin_vs_core_axis_deg + "° (T-bridge: 90°, tex l.977)" : "") + ".</p>" +
    "<h2>From the paper and its code</h2>" + li(meta.specified) +
    "<h2 class=ours>Ours (not from the paper)</h2>" + li([...v.ours, ...meta.ours], "ours") +
    ($("medium").checked ? li(["Proton drawn with b_u = √2/3 and its own L_p (tex l.738), not the code's √2/6."], "ours") : "") +
    "<h2 class=q>Questions for Binyamin</h2>" + li([...v.questions, ...meta.questions], "q") +
    "<p class=nav>Nuclei: " + list.map(([id]) => '<a href="../' + id + '/">' + id + "</a>").join(" ") +
    ' · <a href="../../nuclide/' + nuc.id + '/">nuclide page</a> · UNRATIFIED: this draws what the paper\\'s code proposes; it is not a solution we computed or checked.</p>';
}
function viewer() {
// The drawing is the shared instanced renderer (trefoilgl.client.js): one mesh, one draw call, the knots as instance data.
const rot = new Float32Array(9), IDENT = new Float32Array([1, 0, 0, 0, 1, 0, 0, 0, 1]);
let yaw = 0.5, pitch = -0.95, S = 1, loop = null;
gfx.setStyle("viewer");
const quat = TrefoilGL.quatOf;
const poke = () => (loop ? loop.invalidate() : draw({ res: 1, lod: 1 }));
function legend() {
  $("key").innerHTML = gfx.colourMode === "flow"
    ? '<span class="sw" style="background:#ff7519"></span>vorticity along the spin<span class="sw" style="background:#1fa0ff"></span>against it · hue sign set per kind (σ = +1 proton, −1 neutron, taken from the label, not derived from the flow) · lightness = surface speed · stripes run with the flow · small knots are iconic (one colour by kind, an outline), mid-size ones show 3 chevrons, fine stripes only when large · colouring OURS, SPEC §8 draft 1, unratified · '
    : '<span class="sw" style="background:#db8c4d"></span>proton<span class="sw" style="background:#8fa8cc"></span>neutron · ';
}
function build() {
  const curves = v.trefoils.map((t) => [t, geometry(t)]);
  let rmax = 0;
  for (const [t, c] of curves) for (let i = 0; i < (window.coarse ? 24 : 64); i++) rmax = Math.max(rmax, Math.hypot(...c(2 * Math.PI * i / 64)) + t.r_t_fm);
  S = 1.6 / Math.max(rmax, 1e-9);
  const k = +$("tube").value, med = $("medium").checked;
  gfx.reserve(v.trefoils.length);
  let rad = 0;
  v.trefoils.forEach((t, i) => {
    const m = t.kind === "p" && med, b = m ? meta.curve.b_u.n : t.b_u, lam = m ? t.L_fm / ell(b) : t.scale_fm;
    gfx.pack(i, { c: [t.centre[0] * S, t.centre[1] * S, t.centre[2] * S], q: quat(t.frame), lam: lam * S, b, rad: t.r_t_fm * k * S, kind: t.kind === "n" ? 1 : 0, speed: 0, spin: 1 });
    rad += t.r_t_fm * k * S;
  });
  gfx.count = v.trefoils.length; gfx.avgRad = rad / Math.max(1, gfx.count);
  const z = v.trefoils.filter((t) => t.kind === "p").length;
  $("count").textContent = z + " p + " + (v.trefoils.length - z) + " n · " + (2 * rmax).toFixed(2) + " fm across" + (embed ? " · tubes ×1.5" : "") + (gfx.hdr.active ? " · HDR" : "");
  legend();
}
function draw(q, exact) {
  const [w, h] = exact ? [gfx.width, gfx.height] : gfx.fit(q.res);
  gfx.lod = exact ? (window.coarse ? 0.5 : 1) : q.lod;
  const fit = Math.min(w, h) / 2 / 1.85 * +$("zoom").value;
  gfx.begin(capture ? [0, 0, 0, 0] : [0.063, 0.071, 0.086, 1]);
  gfx.draw({ R: gfx.rotation(yaw, pitch, rot), scale: [fit / (w / 2), fit / (h / 2)], time: performance.now() / 1000, pxPerUnit: fit, zInv: 1 });
  gfx.end();
}
rebuild = () => { build(); poke(); };
let from = null;
canvas.onpointerdown = (e) => { from = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); };
canvas.onpointerup = canvas.onpointercancel = () => (from = null);
canvas.onpointermove = (e) => { if (!from) return; yaw += (e.clientX - from[0]) * 0.01; pitch += (e.clientY - from[1]) * 0.01; from = [e.clientX, e.clientY]; poke(); };
if (!embed) canvas.addEventListener("wheel", (e) => { e.preventDefault(); const z = $("zoom"); z.value = +z.value * Math.exp(-e.deltaY * 0.001); poke(); }, { passive: false });
$("tube").oninput = () => { build(); poke(); };
$("medium").onchange = () => { build(); caption(); poke(); };
$("zoom").oninput = poke;
$("spin").onchange = poke;
$("colour").value = gfx.colourMode;
$("colour").onchange = () => { gfx.setColourMode($("colour").value); history.replaceState(null, "", location.search.replace(/[?&]colour=[a-z]*/, "") + (location.search ? "&" : "?") + "colour=" + gfx.colourMode); legend(); poke(); };
gfx.onrestore = () => { gfx.dirty = true; poke(); };
if (v.trefoils.length) build();
if (embed) { $("spin").checked = true; $("tube").value = 1.5; build(); }
if (!capture) {
  // draws only while the canvas is on screen and something moves (spin, or the flow stripes), at the display's rate
  loop = TrefoilGL.loop({ canvas, animating: () => $("spin").checked || (gfx.colourMode === "flow" && gfx.motion > 0), frame(dt, q) { if ($("spin").checked) yaw += dt * 0.72; draw(q); } });
  window.viewer3d = { gfx, loop, get yaw() { return yaw; } };
}
if (capture) window.glyph = (opts) => {
  [yaw, pitch] = [opts.yaw, opts.pitch];
  $("zoom").value = 0.9; $("tube").value = opts.tube;
  document.body.style.background = "transparent";
  Object.assign(canvas.style, { width: opts.render / devicePixelRatio + "px", height: opts.render / devicePixelRatio + "px" });
  gfx.size(opts.render, opts.render);
  build(); draw(null, true);
  return crop(canvas, opts);
};
// A heavy zoo nucleus: a slice through the middle, seen flat along the middle principal axis (longest axis
// across, shortest up), on a field of fixed size in fm. Colour: copper proton, silver neutron; dark near the
// centre, light at the surface.
if (capture) window.sliceOf = (trefoils, opts) => {
  window.coarse = true;
  const P = opts.view, turn = (x) => P.map((row) => dot(row, x));
  const w = opts.px, h = Math.round(opts.px * opts.field.h / opts.field.w);
  gfx.size(w, h);
  const SS = 1 / opts.field.w, k = opts.k;
  gfx.reserve(trefoils.length);
  let n = 0, rad = 0;
  for (const t of trefoils) {
    const centre = turn(add(t.centre, opts.mean, -1));
    if (Math.abs(centre[2]) > opts.field.slab / 2) continue;
    const cols = [0, 1, 2].map((j) => turn([t.frame[0][j], t.frame[1][j], t.frame[2][j]]));
    const frame = [0, 1, 2].map((i) => cols.map((c) => c[i]));
    gfx.pack(n++, { c: [centre[0] * SS, centre[1] * SS, centre[2] * SS], q: quat(frame), lam: t.scale_fm * SS, b: t.b_u, rad: t.r_t_fm * opts.field.tube * SS, kind: t.kind === "n" ? 1 : 0,
      shade: 0.35 + 0.9 * Math.min(1, Math.hypot(...centre) / opts.radius) });
    rad += t.r_t_fm * opts.field.tube * SS;
  }
  gfx.count = n; gfx.avgRad = rad / Math.max(1, n); gfx.lod = 0.55;
  gfx.begin([0, 0, 0, 0]);
  gfx.draw({ R: IDENT, scale: [2 * k, 2 * k * opts.field.w / opts.field.h], flat: true, pxPerUnit: k * w, zInv: 1 });
  gfx.end();
  // shrink the whole field (no cropping: the scale is the point), ringed dark and blurred like the other zoo pictures
  const sheet = (a, b) => Object.assign(document.createElement("canvas"), { width: a, height: b });
  const small = sheet(opts.out, Math.round(opts.out * h / w)), s = small.getContext("2d");
  s.imageSmoothingQuality = "high"; s.drawImage(canvas, 0, 0, small.width, small.height);
  const dark = sheet(small.width, small.height), d = dark.getContext("2d");
  d.drawImage(small, 0, 0); d.globalCompositeOperation = "source-in"; d.fillStyle = "#0b1020"; d.fillRect(0, 0, small.width, small.height);
  const done = sheet(small.width, small.height), o = done.getContext("2d");
  o.filter = "blur(" + opts.blur + "px)";
  for (const [x, y] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) o.drawImage(dark, 0.7 * x, 0.7 * y);
  o.drawImage(small, 0, 0);
  return done.toDataURL("image/webp", opts.quality);
};
// the zoo: one page draws shape after shape
if (capture) window.glyphOf = (trefoils, opts) => {
  window.coarse = true;
  v = { key: "zoo", trefoils };
  return window.glyph(opts);
};
}
// Offscreen capture (glyphs.ts): crop to the drawn pixels, shrink, ring with a thin dark edge so that the tubes
// read on pale and black squares alike, and encode as WebP with alpha.
function crop(source, opts) {
  const sheet = (w, h) => Object.assign(document.createElement("canvas"), { width: w, height: h });
  const full = sheet(source.width, source.height), g = full.getContext("2d", { willReadFrequently: true });
  g.drawImage(source, 0, 0);
  const a = g.getImageData(0, 0, full.width, full.height).data;
  let x0 = full.width, y0 = full.height, x1 = -1, y1 = -1;
  for (let y = 0; y < full.height; y++) for (let x = 0; x < full.width; x++) if (a[4 * (y * full.width + x) + 3] > 8) {
    x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
  }
  if (x1 < 0) throw new Error("nothing was drawn");
  return opts.sizes.map((size) => {
    const edge = Math.max(1, Math.round(size / 170)), w = x1 - x0 + 1, h = y1 - y0 + 1;
    const k = (size - 2 * edge) / Math.max(w, h), cw = Math.ceil(w * k) + 2 * edge, ch = Math.ceil(h * k) + 2 * edge;
    // halve in steps: a single large reduction aliases the thin tubes
    let src = sheet(w, h);
    src.getContext("2d").drawImage(full, x0, y0, w, h, 0, 0, w, h);
    while (src.width * 0.5 > w * k) { const half = sheet(Math.ceil(src.width / 2), Math.ceil(src.height / 2)); half.getContext("2d").drawImage(src, 0, 0, half.width, half.height); src = half; }
    const small = sheet(cw, ch), s = small.getContext("2d");
    s.imageSmoothingQuality = "high"; s.drawImage(src, edge, edge, w * k, h * k);
    const dark = sheet(cw, ch), d = dark.getContext("2d");
    d.drawImage(small, 0, 0); d.globalCompositeOperation = "source-in"; d.fillStyle = "#0b1020"; d.fillRect(0, 0, cw, ch);
    const out = sheet(cw, ch), o = out.getContext("2d");
    for (let i = 0; i < 12; i++) o.drawImage(dark, edge * Math.cos(i * Math.PI / 6), edge * Math.sin(i * Math.PI / 6));
    o.drawImage(small, 0, 0);
    const blur = opts.blur?.[size];
    if (!blur) return out.toDataURL("image/webp", opts.quality);
    // the blur is baked in: thousands of SVG blur filters would stall the poster
    const soft = sheet(cw + 4, ch + 4), f = soft.getContext("2d");
    f.filter = "blur(" + blur + "px)"; f.drawImage(out, 2, 2);
    return soft.toDataURL("image/webp", opts.softQuality);
  });
}
caption();
if (gfx) viewer(); else noWebGL();
</script></body></html>
`;
}

export const trefoilPage = () => `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Proton and neutron trefoils in 3D</title>
<style>
html,body{margin:0;height:100%;background:#101216;color:#e8e8ea;font:14px/1.4 system-ui,sans-serif}
body{display:flex;flex-direction:column}header,footer{padding:8px 14px}footer{font-size:12px;color:#aaa}a{color:#8ab4ff}
header{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}
button{font:inherit;background:#2c3038;color:#fff;border:1px solid #555;border-radius:4px;padding:4px 10px}
#stage{position:relative;flex:1;min-height:0}canvas{width:100%;height:100%;display:block;touch-action:none;cursor:grab}
.name{position:absolute;bottom:8px;width:50%;text-align:center;pointer-events:none}
</style></head><body>
<header><b>The paper's (2,3) trefoils</b><span>drag to rotate, wheel or slider to zoom</span>
<button data-view="axis">down the spin axis</button><button data-view="side">side</button><button data-view="angle">angled</button>
<label>spin <input type="checkbox" id="spin"></label>
<label title="flow (OURS, dynamics/SPEC.md section 8): hue = sign of the vorticity along the spin axis, lightness = surface speed, stripes that run with the flow. copper / silver: proton / neutron">colour <select id="colour"><option value="flow">flow (OURS)</option><option value="kind">copper / silver</option></select></label>
<label>tube <input type="range" id="tube" min="0.04" max="0.32" step="0.01" value="0.16"></label>
<label>zoom <input type="range" id="zoom" min="0.5" max="2.5" step="0.05" value="1"></label></header>
<div id="stage"><canvas id="c"></canvas><div class="name" style="left:0">neutron · b = 2/3</div><div class="name" style="left:50%">proton · b = 1/3</div></div>
<footer>Centre line: eq. “exact_closed_trefoil” of the asymmetric-tensor repository (Cavitation Mechanics), with its R₀, a and b.
Colour: flow (OURS, dynamics/SPEC.md section 8, unratified) is warm where the vorticity runs along the knot's spin axis (most of a proton) and cool where it runs against it (most of a neutron), lighter where the surface moves faster, with stripes that run with the flow; or copper proton / silver neutron. Tube thickness is not from the paper. This shows what the paper proposes; it is not a solution computed or checked by us. UNRATIFIED.
<br>Nuclei built from trefoils, placed by the paper's code: ${nucLinks("3d/")}</footer>
<script src="trefoilgl.js"></script>
<script>
const $ = (id) => document.getElementById(id), canvas = $("c"), params = new URLSearchParams(location.search);
const gfx = typeof TrefoilGL === "undefined" ? null : TrefoilGL.create(canvas, { hdr: params.get("hdr") || "auto", colour: params.get("colour") || "flow" });
if (!gfx) $("stage").textContent = "This browser has WebGL turned off, so the 3D view cannot be drawn.";
else {
  // two knots side by side, drawn by the shared instanced renderer: the view's turn is each knot's own orientation
  // (the camera stays put), so each one turns about its own centre. The curve is the unit form times sqrt2 (R0 = 3sqrt2/5).
  gfx.setStyle("viewer");
  const knots = [{ b: 2 / 3 / Math.SQRT2, kind: 1 }, { b: 1 / 3 / Math.SQRT2, kind: 0 }];
  const views = { axis: [0, 0], side: [0, -Math.PI / 2], angle: [0.5, -0.95] };
  let [yaw, pitch] = views[params.get("view")] || views.angle;
  const rot = new Float32Array(9), IDENT = new Float32Array([1, 0, 0, 0, 1, 0, 0, 0, 1]);
  let loop = null;
  const poke = () => loop.invalidate();
  function draw(q) {
    const [w, h] = gfx.fit(q.res);
    gfx.lod = q.lod;
    const fit = Math.min(w / 2, h) / 2 / 1.85 * +$("zoom").value, qv = TrefoilGL.quatOf((gfx.rotation(yaw, pitch, rot), [[rot[0], rot[3], rot[6]], [rot[1], rot[4], rot[7]], [rot[2], rot[5], rot[8]]]));
    knots.forEach((k, i) => gfx.pack(i, { c: [(i ? 1 : -1) * w / (4 * fit), 0, 0], q: qv, lam: Math.SQRT2, b: k.b, rad: +$("tube").value, kind: k.kind, speed: 0, spin: 1 }));
    gfx.count = 2; gfx.avgRad = +$("tube").value;
    gfx.begin([0.063, 0.071, 0.086, 1]);
    gfx.draw({ R: IDENT, scale: [fit / (w / 2), fit / (h / 2)], time: performance.now() / 1000, pxPerUnit: fit, zInv: 1 });
    gfx.end();
  }
  let from = null;
  canvas.onpointerdown = (e) => { from = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); };
  canvas.onpointerup = canvas.onpointercancel = () => (from = null);
  canvas.onpointermove = (e) => { if (!from) return; yaw += (e.clientX - from[0]) * 0.01; pitch += (e.clientY - from[1]) * 0.01; from = [e.clientX, e.clientY]; poke(); };
  canvas.addEventListener("wheel", (e) => { e.preventDefault(); const z = $("zoom"); z.value = +z.value * Math.exp(-e.deltaY * 0.001); poke(); }, { passive: false });
  for (const button of document.querySelectorAll("[data-view]")) button.onclick = () => { [yaw, pitch] = views[button.dataset.view]; poke(); };
  $("tube").oninput = $("zoom").oninput = $("spin").onchange = poke;
  $("colour").value = gfx.colourMode;
  $("colour").onchange = () => { gfx.setColourMode($("colour").value); poke(); };
  gfx.onrestore = () => { gfx.dirty = true; poke(); };
  loop = TrefoilGL.loop({ canvas, animating: () => $("spin").checked || (gfx.colourMode === "flow" && gfx.motion > 0), frame(dt, q) { if ($("spin").checked) yaw += dt * 0.72; draw(q); } });
  window.viewer3d = { gfx, loop, get yaw() { return yaw; } };
}
</script></body></html>
`;
