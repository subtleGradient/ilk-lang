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

export function assemblyPage(id: string): string {
  const all = assemblies()!;
  const nuc = all.nuclides.find((e) => e.id === id)!;
  const { nuclides, ...meta } = all;
  return viewerPage(id, { ...nuc, fallback: `../../glyphs/nuc-${nuc.Z}-${nuc.N}-768.webp` }, meta, nuclides.map((e) => [e.id, e.variants.length]));
}

/** One zoo shape (our search, not the paper) in the same viewer, at /3d/zoo/<card>/. */
export function zooPage(card: string, shape: { Z: number; N: number; round: number; energy: number; how: string; trefoils: unknown[] }, curve: unknown): string {
  const nuc = {
    id: card, Z: shape.Z, N: shape.N, fallback: `../../../glyphs/zoo/${card}.webp`,
    zoo: `OURS zoo search, round ${shape.round}: ${shape.energy.toFixed(1)} MeV static energy (${shape.how}). Rough, UNRATIFIED; not the paper's placement.`,
    variants: [{ key: "zoo", label: `OURS zoo search, round ${shape.round}`, trefoils: shape.trefoils }],
  };
  return viewerPage(card, nuc, { curve }, []);
}

/** The page the zoo captures run in: no nucleus of its own; glyphs.ts hands it one shape after another. */
export const batchPage = (curve: unknown) => viewerPage("batch", { id: "batch", Z: 0, N: 0, fallback: "", zoo: " ", variants: [{ key: "zoo", label: "", trefoils: [] }] }, { curve }, []);

function viewerPage(id: string, nuc: object, meta: object, list: unknown[]): string {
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
<label title="tube radius as a multiple of the paper's r_t = ħc/(√3 M)">tube × <input type="range" id="tube" min="0.5" max="3" step="0.1" value="1"></label>
<label>zoom <input type="range" id="zoom" min="0.5" max="3" step="0.05" value="1"></label>
<label title="tex l.738: inside a nucleus the proton is squeezed onto the neutron's b. The code uses the free proton's b."><input type="checkbox" id="medium"> proton b = √2/3 (tex l.738)</label>
<a href="../">single nucleons</a> <a id="morph" href="../../morph.html?from=${esc(id)}">▶ morph to neighbour</a></header>
<div id="stage"><canvas id="c"></canvas><div id="legend"><span class="sw" style="background:#db8c4d"></span>proton<span class="sw" style="background:#8fa8cc"></span>neutron · <span id="count"></span></div></div>
<div id="cap"></div>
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
$("var").onchange = () => { v = nuc.variants.find((x) => x.key === $("var").value); history.replaceState(null, "", "?v=" + v.key + (embed ? "&embed=1" : "")); if (gl) { build(); draw(); } caption(); };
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
function tube(c, radius, S, N, M) {
  const p = [], tg = [], nm = [];
  for (let i = 0; i < N; i++) { const s = 2 * Math.PI * i / N; p.push(c(s).map((x) => x * S)); tg.push(unit(add(c(s + 1e-4), c(s - 1e-4), -1))); }
  let fr = unit(cross(tg[0], Math.abs(tg[0][2]) < 0.9 ? [0, 0, 1] : [1, 0, 0]));
  for (let i = 0; i < N; i++) { fr = unit(add(fr, tg[i], -dot(fr, tg[i]))); nm.push(fr); }
  const last = unit(add(fr, tg[0], -dot(fr, tg[0]))), twist = Math.atan2(dot(cross(last, nm[0]), tg[0]), dot(last, nm[0]));
  const pos = [], nor = [], idx = [];
  for (let i = 0; i < N; i++) {
    const side = cross(tg[i], nm[i]);
    for (let j = 0; j < M; j++) {
      const q = 2 * Math.PI * j / M + twist * i / N, out = add(nm[i].map((x) => x * Math.cos(q)), side, Math.sin(q));
      pos.push(...add(p[i], out, radius * S)); nor.push(...out);
      const a = i * M + j, cc = ((i + 1) % N) * M + j, a1 = i * M + (j + 1) % M, c1 = ((i + 1) % N) * M + (j + 1) % M;
      idx.push(a, cc, a1, a1, cc, c1);
    }
  }
  return { pos: new Float32Array(pos), nor: new Float32Array(nor), idx: new Uint16Array(idx) };
}
const canvas = $("c"), gl = canvas.getContext("webgl", { alpha: true, antialias: true, preserveDrawingBuffer: true });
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
const shader = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
const prog = gl.createProgram();
gl.attachShader(prog, shader(gl.VERTEX_SHADER, "attribute vec3 p, n; uniform mat3 R; uniform vec2 scale; uniform float flatView; varying vec3 N; varying float z;" +
  "void main(){ vec3 q = R * p; N = R * n; z = q.z * (1.0 - flatView); float w = 1.0 - z / 9.0; gl_Position = vec4(q.xy * scale, -q.z / 6.0 * w, w); }"));
gl.attachShader(prog, shader(gl.FRAGMENT_SHADER, "precision mediump float; uniform vec3 colour; varying vec3 N; varying float z;" +
  "void main(){ vec3 n = normalize(N); vec3 L = normalize(vec3(-0.5, 0.6, 0.65)); float diff = max(dot(n, L), 0.0);" +
  "float spec = pow(max(dot(n, normalize(L + vec3(0.0, 0.0, 1.0))), 0.0), 40.0); float depth = clamp(0.82 + z * 0.14, 0.6, 1.05);" +
  "gl_FragColor = vec4(colour * (0.28 + 0.75 * diff) * depth + vec3(0.45 * spec), 1.0); }"));
gl.linkProgram(prog); gl.useProgram(prog); gl.enable(gl.DEPTH_TEST);
const COLOUR = { p: [0.86, 0.55, 0.3], n: [0.56, 0.66, 0.8] };
let meshes = [];
// Every nucleon of a kind is the same tube: mesh it once in its own frame, then rotate and shift copies.
const templates = new Map();
const IDENTITY = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
function placed(t, radius, S, N, M) {
  const key = [t.kind === "p" && $("medium").checked, t.b_u, t.scale_fm, radius, N, M].join();
  if (!templates.has(key)) templates.set(key, tube(geometry({ ...t, centre: [0, 0, 0], frame: IDENTITY }), radius, 1, N, M));
  const m = templates.get(key), F = t.frame, c = t.centre, pos = new Float32Array(m.pos.length), nor = new Float32Array(m.nor.length);
  for (let i = 0; i < pos.length; i += 3) for (let j = 0; j < 3; j++) {
    pos[i + j] = S * (c[j] + F[j][0] * m.pos[i] + F[j][1] * m.pos[i + 1] + F[j][2] * m.pos[i + 2]);
    nor[i + j] = F[j][0] * m.nor[i] + F[j][1] * m.nor[i + 1] + F[j][2] * m.nor[i + 2];
  }
  return { pos, nor, idx: m.idx };
}
function build() {
  for (const m of meshes) m.buffers.forEach((b) => gl.deleteBuffer(b));
  const curves = v.trefoils.map((t) => [t, geometry(t)]);
  let R = 0;
  for (const [t, c] of curves) for (let i = 0; i < (window.coarse ? 24 : 64); i++) R = Math.max(R, Math.hypot(...c(2 * Math.PI * i / 64)) + t.r_t_fm);
  const S = 1.6 / Math.max(R, 1e-9), k = +$("tube").value;
  meshes = curves.map(([t]) => {
    // a coarser mesh for the heavy nuclei and for the zoo captures, which draw 3,340 of them
    const [N, M] = window.coarse ? [96, 6] : v.trefoils.length > 60 ? [140, 8] : [300, 12];
    const m = placed(t, t.r_t_fm * k, S, N, M), buffers = [gl.createBuffer(), gl.createBuffer(), gl.createBuffer()];
    gl.bindBuffer(gl.ARRAY_BUFFER, buffers[0]); gl.bufferData(gl.ARRAY_BUFFER, m.pos, gl.STATIC_DRAW);
    gl.bindBuffer(gl.ARRAY_BUFFER, buffers[1]); gl.bufferData(gl.ARRAY_BUFFER, m.nor, gl.STATIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, buffers[2]); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, m.idx, gl.STATIC_DRAW);
    return { buffers, count: m.idx.length, colour: COLOUR[t.kind] };
  });
  const z = v.trefoils.filter((t) => t.kind === "p").length;
  $("count").textContent = z + " p + " + (v.trefoils.length - z) + " n · " + (2 * R).toFixed(2) + " fm across" + (embed ? " · tubes ×1.5" : "");
}
let yaw = 0.5, pitch = -0.95;
function draw() {
  const w = Math.round(canvas.clientWidth * devicePixelRatio), h = Math.round(canvas.clientHeight * devicePixelRatio);
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  gl.viewport(0, 0, w, h); gl.clearColor(0.063, 0.071, 0.086, capture ? 0 : 1); if (capture) gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  gl.uniformMatrix3fv(gl.getUniformLocation(prog, "R"), false, [cy, cp * sy, sp * sy, -sy, cp * cy, sp * cy, 0, -sp, cp]);
  const fit = Math.min(w, h) / 2 / 1.85 * +$("zoom").value;
  gl.uniform2f(gl.getUniformLocation(prog, "scale"), fit / (w / 2), fit / (h / 2));
  for (const m of meshes) {
    ["p", "n"].forEach((name, j) => { const at = gl.getAttribLocation(prog, name); gl.bindBuffer(gl.ARRAY_BUFFER, m.buffers[j]); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 3, gl.FLOAT, false, 0, 0); });
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, m.buffers[2]); gl.uniform3fv(gl.getUniformLocation(prog, "colour"), m.colour);
    gl.drawElements(gl.TRIANGLES, m.count, gl.UNSIGNED_SHORT, 0);
  }
}
let from = null;
canvas.onpointerdown = (e) => { from = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); };
canvas.onpointerup = canvas.onpointercancel = () => (from = null);
canvas.onpointermove = (e) => { if (!from) return; yaw += (e.clientX - from[0]) * 0.01; pitch += (e.clientY - from[1]) * 0.01; from = [e.clientX, e.clientY]; draw(); };
if (!embed) canvas.addEventListener("wheel", (e) => { e.preventDefault(); const z = $("zoom"); z.value = +z.value * Math.exp(-e.deltaY * 0.001); draw(); }, { passive: false });
$("tube").oninput = () => { build(); draw(); };
$("medium").onchange = () => { build(); caption(); draw(); };
$("zoom").oninput = draw;
function turn() { if ($("spin").checked) { yaw += 0.012; draw(); requestAnimationFrame(turn); } }
$("spin").onchange = turn;
addEventListener("resize", draw);
if (v.trefoils.length) { build(); draw(); }
if (embed) { $("spin").checked = true; $("tube").value = 1.5; build(); turn(); }
if (capture) window.glyph = (opts) => {
  [yaw, pitch] = [opts.yaw, opts.pitch];
  $("zoom").value = 0.9; $("tube").value = opts.tube;
  document.body.style.background = "transparent";
  Object.assign(canvas.style, { width: opts.render / devicePixelRatio + "px", height: opts.render / devicePixelRatio + "px" });
  build(); draw();
  return crop(canvas, opts);
};
// A heavy zoo nucleus: a slice through the middle, seen flat along the middle principal axis (longest axis
// across, shortest up), on a field of fixed size in fm. Colour: copper proton, silver neutron; dark near the
// centre, light at the surface.
if (capture) window.sliceOf = (trefoils, opts) => {
  window.coarse = true;
  const P = opts.view, rot = (x) => P.map((row) => dot(row, x));
  const turned = trefoils.map((t) => {
    const cols = [0, 1, 2].map((j) => rot([t.frame[0][j], t.frame[1][j], t.frame[2][j]]));
    return { ...t, centre: rot(add(t.centre, opts.mean, -1)), frame: [0, 1, 2].map((i) => cols.map((c) => c[i])) };
  });
  const w = opts.px, h = Math.round(opts.px * opts.field.h / opts.field.w);
  canvas.width = w; canvas.height = h;
  gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.uniformMatrix3fv(gl.getUniformLocation(prog, "R"), false, [1, 0, 0, 0, 1, 0, 0, 0, 1]);
  gl.uniform1f(gl.getUniformLocation(prog, "flatView"), 1);
  const S = 1 / opts.field.w, k = opts.k;
  gl.uniform2f(gl.getUniformLocation(prog, "scale"), 2 * k, 2 * k * opts.field.w / opts.field.h);
  const buffers = [gl.createBuffer(), gl.createBuffer(), gl.createBuffer()];
  for (const t of turned) {
    if (Math.abs(t.centre[2]) > opts.field.slab / 2) continue;
    const m = placed(t, t.r_t_fm * opts.field.tube, S, 80, 6);
    const shade = 0.35 + 0.9 * Math.min(1, Math.hypot(...t.centre) / opts.radius);
    ["p", "n"].forEach((name, j) => {
      const at = gl.getAttribLocation(prog, name);
      gl.bindBuffer(gl.ARRAY_BUFFER, buffers[j]); gl.bufferData(gl.ARRAY_BUFFER, j ? m.nor : m.pos, gl.STREAM_DRAW);
      gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 3, gl.FLOAT, false, 0, 0);
    });
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, buffers[2]); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, m.idx, gl.STREAM_DRAW);
    gl.uniform3fv(gl.getUniformLocation(prog, "colour"), COLOUR[t.kind].map((c) => c * shade));
    gl.drawElements(gl.TRIANGLES, m.idx.length, gl.UNSIGNED_SHORT, 0);
  }
  buffers.forEach((b) => gl.deleteBuffer(b));
  gl.uniform1f(gl.getUniformLocation(prog, "flatView"), 0);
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
if (gl) viewer(); else noWebGL();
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
<label>tube <input type="range" id="tube" min="0.04" max="0.32" step="0.01" value="0.16"></label>
<label>zoom <input type="range" id="zoom" min="0.5" max="2.5" step="0.05" value="1"></label></header>
<div id="stage"><canvas id="c"></canvas><div class="name" style="left:0">neutron · b = 2/3</div><div class="name" style="left:50%">proton · b = 1/3</div></div>
<footer>Centre line: eq. “exact_closed_trefoil” of the asymmetric-tensor repository (Cavitation Mechanics), with its R₀, a and b.
Tube thickness is not from the paper. This shows what the paper proposes; it is not a solution computed or checked by us. UNRATIFIED.
<br>Nuclei built from trefoils, placed by the paper's code: ${nucLinks("3d/")}</footer>
<script>
const R0 = 3 * Math.SQRT2 / 5, A = 2 * Math.SQRT2 / 5;
const unit = (v) => { const n = Math.hypot(...v); return v.map((x) => x / n); };
const add = (a, b, s = 1) => a.map((x, i) => x + s * b[i]);
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const u0 = unit([2, -1, -1]), v0 = unit([0, 1, -1]), d = unit([1, 1, 1]);
// in the frame (u0, v0, d111) so that z is the spin axis
function curve(t, b) {
  const r = [0, 1, 2].map((i) => (R0 + A * Math.cos(3 * t)) * (Math.sin(2 * t) * u0[i] - Math.cos(2 * t) * v0[i]) + b * Math.sin(3 * t) * d[i]);
  return [dot(r, u0), dot(r, v0), dot(r, d)];
}
// closed tube by parallel transport; the leftover twist is spread along the loop so the seam closes
function tube(b, radius, N = 480, M = 20) {
  const p = [], t = [], n = [];
  for (let i = 0; i < N; i++) {
    const s = 2 * Math.PI * i / N;
    p.push(curve(s, b));
    t.push(unit(add(curve(s + 1e-4, b), curve(s - 1e-4, b), -1)));
  }
  let frame = unit(cross(t[0], [0, 0, 1]));
  for (let i = 0; i < N; i++) { frame = unit(add(frame, t[i], -dot(frame, t[i]))); n.push(frame); }
  const last = unit(add(frame, t[0], -dot(frame, t[0])));
  const twist = Math.atan2(dot(cross(last, n[0]), t[0]), dot(last, n[0]));
  const pos = [], nor = [], idx = [];
  for (let i = 0; i < N; i++) {
    const side = cross(t[i], n[i]);
    for (let j = 0; j < M; j++) {
      const q = 2 * Math.PI * j / M + twist * i / N;
      const out = add(n[i].map((x) => x * Math.cos(q)), side, Math.sin(q));
      pos.push(...add(p[i], out, radius));
      nor.push(...out);
      const a = i * M + j, c = ((i + 1) % N) * M + j, a1 = i * M + (j + 1) % M, c1 = ((i + 1) % N) * M + (j + 1) % M;
      idx.push(a, c, a1, a1, c, c1);
    }
  }
  return { pos: new Float32Array(pos), nor: new Float32Array(nor), idx: new Uint16Array(idx) };
}
const canvas = document.getElementById("c"), gl = canvas.getContext("webgl", { antialias: true, preserveDrawingBuffer: true });
if (!gl) document.getElementById("stage").textContent = "This browser has WebGL turned off, so the 3D view cannot be drawn.";
const shader = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
const prog = gl.createProgram();
gl.attachShader(prog, shader(gl.VERTEX_SHADER, "attribute vec3 p, n; uniform mat3 R; uniform vec2 scale; varying vec3 N; varying float z;" +
  "void main(){ vec3 q = R * p; N = R * n; z = q.z; float w = 1.0 - q.z / 9.0; gl_Position = vec4(q.xy * scale, -q.z / 6.0 * w, w); }"));
gl.attachShader(prog, shader(gl.FRAGMENT_SHADER, "precision mediump float; uniform vec3 colour; varying vec3 N; varying float z;" +
  "void main(){ vec3 n = normalize(N); vec3 L = normalize(vec3(-0.5, 0.6, 0.65)); float diff = max(dot(n, L), 0.0);" +
  "float spec = pow(max(dot(n, normalize(L + vec3(0.0, 0.0, 1.0))), 0.0), 40.0); float depth = clamp(0.82 + z * 0.14, 0.6, 1.05);" +
  "gl_FragColor = vec4(colour * (0.28 + 0.75 * diff) * depth + vec3(0.45 * spec), 1.0); }"));
gl.linkProgram(prog); gl.useProgram(prog); gl.enable(gl.DEPTH_TEST);
const knots = [{ b: 2 / 3, colour: [0.56, 0.66, 0.8] }, { b: 1 / 3, colour: [0.86, 0.55, 0.3] }];
for (const k of knots) k.buffers = [gl.createBuffer(), gl.createBuffer(), gl.createBuffer()];
function build() {
  const radius = +document.getElementById("tube").value;
  for (const k of knots) {
    const m = tube(k.b, radius);
    gl.bindBuffer(gl.ARRAY_BUFFER, k.buffers[0]); gl.bufferData(gl.ARRAY_BUFFER, m.pos, gl.STATIC_DRAW);
    gl.bindBuffer(gl.ARRAY_BUFFER, k.buffers[1]); gl.bufferData(gl.ARRAY_BUFFER, m.nor, gl.STATIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, k.buffers[2]); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, m.idx, gl.STATIC_DRAW);
    k.count = m.idx.length;
  }
}
const views = { axis: [0, 0], side: [0, -Math.PI / 2], angle: [0.5, -0.95] };
let [yaw, pitch] = views[new URLSearchParams(location.search).get("view")] || views.angle;
function draw() {
  const w = Math.round(canvas.clientWidth * devicePixelRatio), h = Math.round(canvas.clientHeight * devicePixelRatio);
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  gl.clearColor(0.063, 0.071, 0.086, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  // turn about the spin axis (z), then tip toward the viewer; column-major
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  gl.uniformMatrix3fv(gl.getUniformLocation(prog, "R"), false, [cy, cp * sy, sp * sy, -sy, cp * cy, sp * cy, 0, -sp, cp]);
  const half = w / 2, fit = Math.min(half, h) / 2 / 1.85 * +document.getElementById("zoom").value;
  gl.uniform2f(gl.getUniformLocation(prog, "scale"), fit / (half / 2), fit / (h / 2));
  knots.forEach((k, i) => {
    gl.viewport(i * half, 0, half, h);
    ["p", "n"].forEach((name, j) => {
      const at = gl.getAttribLocation(prog, name);
      gl.bindBuffer(gl.ARRAY_BUFFER, k.buffers[j]); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 3, gl.FLOAT, false, 0, 0);
    });
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, k.buffers[2]); gl.uniform3fv(gl.getUniformLocation(prog, "colour"), k.colour);
    gl.drawElements(gl.TRIANGLES, k.count, gl.UNSIGNED_SHORT, 0);
  });
}
let from = null;
canvas.onpointerdown = (e) => { from = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); };
canvas.onpointerup = canvas.onpointercancel = () => (from = null);
canvas.onpointermove = (e) => {
  if (!from) return;
  yaw += (e.clientX - from[0]) * 0.01; pitch += (e.clientY - from[1]) * 0.01;
  from = [e.clientX, e.clientY]; draw();
};
canvas.addEventListener("wheel", (e) => { e.preventDefault(); const z = document.getElementById("zoom"); z.value = +z.value * Math.exp(-e.deltaY * 0.001); draw(); }, { passive: false });
for (const button of document.querySelectorAll("[data-view]")) button.onclick = () => { [yaw, pitch] = views[button.dataset.view]; draw(); };
document.getElementById("tube").oninput = () => { build(); draw(); };
document.getElementById("zoom").oninput = draw;
function turn() { if (document.getElementById("spin").checked) { yaw += 0.012; draw(); requestAnimationFrame(turn); } }
document.getElementById("spin").onchange = turn;
addEventListener("resize", draw);
build(); draw();
</script></body></html>
`;
