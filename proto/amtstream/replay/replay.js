// amtstream replay viewer. Reads amtstream/1 runs through ../amtstream.js (served at /amtstream.js).
// Everything drawn is a stored record or labelled: geometry at a stored time is ACTUAL; between stored times of one
// topology epoch it is a linear INTERPOLATION of corner positions (no field is interpolated; colours are held from
// the earlier stored state); across an epoch change it is HELD. Channels absent from a run are listed, never drawn.
import { listRuns, openRun } from "./amtstream.js";

const $ = (id) => document.getElementById(id);
const BASE = new URL(".", location.href).href;
const RUNS = new URL("runs/", BASE).href;

// ------------------------------------------------------------------------------------------ channel taxonomy
const KIND = (n) => {
  if (n === "J" || n === "speed") return ["stored-state product", ""];
  if (n.startsWith("memory_")) return ["stored", ""];
  if (n.startsWith("F_") || n === "vorticity") return ["read-time kinematics of stored x,v", ""];
  if (["pressure", "rate"].includes(n) || n.startsWith("stress_")) return ["MEET law, read-time (failed causality)", "law"];
  if (n === "q" || n.startsWith("slip_") || n.startsWith("rot_")) return ["PP channel, stored", ""];
  return ["", ""];
};
const PP_ABSENT = ["q", "slip (3)", "rotation (3)"];

// ------------------------------------------------------------------------------------------ small math
const mat = {
  persp(f, a, n, r) { const t = 1 / Math.tan(f / 2), d = n - r; return [t / a, 0, 0, 0, 0, t, 0, 0, 0, 0, (r + n) / d, -1, 0, 0, 2 * r * n / d, 0]; },
  mul(a, b) { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; },
  view(yaw, pitch, dist, c) {
    const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    // rotate about Y by yaw then about X by pitch, after translating the centre to the origin; then push back by dist
    const R = [cy, sp * sy, -cp * sy, 0, 0, cp, sp, 0, sy, -sp * cy, cp * cy, 0, 0, 0, 0, 1];
    const T = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -c[0], -c[1], -c[2], 1];
    const D = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, -dist, 1];
    return mat.mul(D, mat.mul(R, T));
  },
};
const proj = (m, p) => { const x = m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12], y = m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13],
  z = m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14], w = m[3] * p[0] + m[7] * p[1] + m[11] * p[2] + m[15]; return [x / w, y / w, z / w, w]; };

// ------------------------------------------------------------------------------------------ WebGL
const VS = `#version 300 es
in vec3 aPos; in float aVal; uniform mat4 uMVP, uMV; uniform float uSize; out vec3 vP; out float vVal;
void main(){ vec4 p = uMV*vec4(aPos,1.); vP = p.xyz; vVal = aVal; gl_Position = uMVP*vec4(aPos,1.); gl_PointSize = uSize; }`;
const FS = `#version 300 es
precision highp float; in vec3 vP; in float vVal; uniform vec4 uColor; uniform int uMode; uniform vec2 uRange; out vec4 o;
vec3 turbo(float x){ x = clamp(x,0.,1.); vec4 v4 = vec4(1.,x,x*x,x*x*x); vec2 v2 = v4.zw*v4.z;
  return vec3(dot(v4,vec4(0.13572138,4.61539260,-42.66032258,132.13108234))+dot(v2,vec2(-152.94239396,59.28637943)),
              dot(v4,vec4(0.09140261,2.19418839,4.84296658,-14.18503333))+dot(v2,vec2(4.27729857,2.82956604)),
              dot(v4,vec4(0.10667330,12.64194608,-60.58204836,110.36276771))+dot(v2,vec2(-89.90310912,27.34824973))); }
void main(){
  if (uMode==2){ vec2 d = gl_PointCoord-.5; if (dot(d,d)>.25) discard; o = vec4(turbo((vVal-uRange.x)/(uRange.y-uRange.x)),uColor.a); return; }
  if (uMode==1){ o = uColor; return; }
  vec3 n = normalize(cross(dFdx(vP), dFdy(vP))); float l = .35+.65*abs(n.z); o = vec4(uColor.rgb*l, uColor.a); }`;

function makeGL(canvas) {
  const gl = canvas.getContext("webgl2", { antialias: true, alpha: false, preserveDrawingBuffer: true });
  if (!gl) return null;
  const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
  const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, FS)); gl.bindAttribLocation(p, 0, "aPos"); gl.bindAttribLocation(p, 1, "aVal"); gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
  const u = Object.fromEntries(["uMVP", "uMV", "uColor", "uMode", "uRange", "uSize"].map((n) => [n, gl.getUniformLocation(p, n)]));
  return { gl, p, u, bufs: new Map() };
}

// ------------------------------------------------------------------------------------------ the app
const app = {
  run: null, runId: null, samples: [], events: [], meta: null, end: null, cams: { yaw: 0.6, pitch: 0.4, dist: 3, c: [0.5, 0.5, 0.5] },
  t: 0, view: null, picked: null, layers: { exterior: true, seams: true, elements: true, wire: true }, field: "J",
  cache: new Map(), playing: false, drawSeq: 0, lastDraw: null, api: null,
};
window.app = app;

const fmt = (x, d = 5) => (x === 0 ? "0" : Math.abs(x) >= 1e4 || Math.abs(x) < 1e-3 ? x.toExponential(3) : (+x.toPrecision(d)).toString());
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const setStatus = (s) => { $("status").textContent = s; };

async function cached(key, fn) { if (!app.cache.has(key)) app.cache.set(key, fn()); return app.cache.get(key); }

// ---- timeline: one entry per stored 'elements' record; each has the mesh records of the same step
function buildTimeline(run) {
  const by = (name) => new Map(run.select({ kind: "mesh", name }).map((r) => [r.step, r]));
  const ext = by("exterior"), sm = by("seams");
  const diag = new Map(run.select({ kind: "scalars", name: "diag" }).map((r) => [r.step, r]));
  const s = run.select({ kind: "particles", name: "elements" }).map((r) => ({
    step: r.step, t: r.t, el: r, ext: ext.get(r.step) ?? null, seam: sm.get(r.step) ?? null, diag: diag.get(r.step) ?? null,
    origin: r.origin ?? "stored", present: r.channels_present ?? [], law: r.channels_law ?? [], names: r.attr_names,
  }));
  s.sort((a, b) => a.t - b.t);
  return s;
}

async function loadMesh(run, rec) { return rec ? cached(`m${rec.seq}`, () => run.mesh(rec)) : null; }
async function loadEl(run, e) { return cached(`e${e.el.seq}`, () => run.particles(e.el)); }

function locate(t) {
  const S = app.samples;
  let i = 0;
  while (i + 1 < S.length && S[i + 1].t <= t + 1e-12) i++;
  return i;
}

// the geometry the viewer would draw at time t, and what kind it is
async function stateAt(t) {
  const S = app.samples, run = app.run;
  if (!S.length) return null;
  t = Math.min(Math.max(t, S[0].t), S.at(-1).t);
  const i = locate(t), a = S[i], b = S[i + 1];
  const tol = 1e-9 * Math.max(1, Math.abs(a.t));
  let kind = "actual", f = 0;
  const [ma, sa, ea] = await Promise.all([loadMesh(run, a.ext), loadMesh(run, a.seam), loadEl(run, a)]);
  let mb = null, sb = null, eb = null;
  if (b && t - a.t > tol) {
    [mb, sb, eb] = await Promise.all([loadMesh(run, b.ext), loadMesh(run, b.seam), loadEl(run, b)]);
    const same = (x, y) => (x == null && y == null) || (x && y && x.epoch === y.epoch && x.verts.length === y.verts.length);
    if (same(ma, mb) && same(sa, sb) && ea.pos.length === eb.pos.length) { kind = "interpolated"; f = (t - a.t) / (b.t - a.t); }
    else kind = "held";
  }
  const lerp = (x, y) => { if (!x || kind !== "interpolated") return x ? Float32Array.from(x.verts) : null; const o = new Float32Array(x.verts.length); for (let k = 0; k < o.length; k++) o[k] = x.verts[k] + f * (y.verts[k] - x.verts[k]); return o; };
  const pos = kind === "interpolated" ? Float32Array.from(ea.pos, (v, k) => v + f * (eb.pos[k] - v)) : Float32Array.from(ea.pos);
  return { t, i, kind, f, a, b, extV: lerp(ma, mb), seamV: lerp(sa, sb), ext: ma, seam: sa, el: ea, pos, tag: kind === "actual" ? a : a };
}

// ------------------------------------------------------------------------------------------ drawing
const R = { g: null };
function buf(key, data, target = null) {
  const { gl, bufs } = R.g; target ??= gl.ARRAY_BUFFER;
  let b = bufs.get(key); if (!b) { b = gl.createBuffer(); bufs.set(key, b); }
  gl.bindBuffer(target, b); gl.bufferData(target, data, gl.DYNAMIC_DRAW); return b;
}
function edgeIndex(faces) { const o = new Uint32Array(faces.length * 2); for (let i = 0; i < faces.length; i += 3) { const k = i * 2; o[k] = faces[i]; o[k + 1] = faces[i + 1]; o[k + 2] = faces[i + 1]; o[k + 3] = faces[i + 2]; o[k + 4] = faces[i + 2]; o[k + 5] = faces[i]; } return o; }

function fieldRange(el, name) {
  const j = el.attrNames.indexOf(name); if (j < 0) return null;
  const k = el.attrNames.length; let lo = Infinity, hi = -Infinity;
  for (let n = 0; n < el.pos.length / 3; n++) { const v = el.attrs[n * k + j]; if (v < lo) lo = v; if (v > hi) hi = v; }
  if (!(hi > lo)) { const m = Math.max(1e-12, Math.abs(lo) * 1e-6); lo -= m; hi += m; }
  return { j, k, lo, hi };
}

function matrices(canvas) {
  const c = app.cams, aspect = canvas.width / canvas.height;
  const V = mat.view(c.yaw, c.pitch, c.dist, c.c), P = mat.persp(0.9, aspect, 0.05, 100);
  return { V, MVP: mat.mul(P, V) };
}

async function draw() {
  const seq = ++app.drawSeq;
  const st = await stateAt(app.t);
  if (!st || seq !== app.drawSeq) return;
  app.lastDraw = st;
  const canvas = $("gl"), { gl, p, u } = R.g;
  const w = Math.max(1, Math.round(canvas.clientWidth * devicePixelRatio)), h = Math.max(1, Math.round(canvas.clientHeight * devicePixelRatio));
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  const { V, MVP } = matrices(canvas); app.view = { V, MVP, w: canvas.clientWidth, h: canvas.clientHeight };
  gl.viewport(0, 0, w, h); gl.clearColor(0.03, 0.04, 0.06, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  gl.useProgram(p);
  gl.uniformMatrix4fv(u.uMVP, false, MVP); gl.uniformMatrix4fv(u.uMV, false, V); gl.uniform1f(u.uSize, 1);
  gl.disableVertexAttribArray(1); gl.vertexAttrib1f(1, 0);
  const mesh = (name, verts, m, color, wireColor) => {
    if (!verts) return;
    buf(name + "v", verts); gl.bindBuffer(gl.ARRAY_BUFFER, R.g.bufs.get(name + "v")); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
    const fk = `${name}f${m.epoch}`;
    if (!R.g.bufs.has(fk)) buf(fk, new Uint32Array(m.faces), gl.ELEMENT_ARRAY_BUFFER);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, R.g.bufs.get(fk));
    gl.uniform1i(u.uMode, 0); gl.uniform4fv(u.uColor, color); gl.depthMask(color[3] >= 1); gl.drawElements(gl.TRIANGLES, m.faces.length, gl.UNSIGNED_INT, 0); gl.depthMask(true);
    if (app.layers.wire) {
      const ek = `${name}e${m.epoch}`; if (!R.g.bufs.has(ek)) buf(ek, edgeIndex(m.faces), gl.ELEMENT_ARRAY_BUFFER);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, R.g.bufs.get(ek));
      gl.uniform1i(u.uMode, 1); gl.uniform4fv(u.uColor, wireColor); gl.drawElements(gl.LINES, m.faces.length * 2, gl.UNSIGNED_INT, 0);
    }
  };
  if (app.layers.exterior) mesh("ext", st.extV, st.ext, [0.45, 0.6, 0.85, 0.14], [0.55, 0.7, 0.95, 0.45]);
  if (app.layers.seams) mesh("seam", st.seamV, st.seam, [1.0, 0.35, 0.75, 0.95], [1, 0.9, 0.95, 0.9]);
  const rng = fieldRange(st.el, app.field);
  if (app.layers.elements && st.el.pos.length) {
    buf("ep", st.pos); gl.bindBuffer(gl.ARRAY_BUFFER, R.g.bufs.get("ep")); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
    if (rng) {
      const vals = new Float32Array(st.el.pos.length / 3); for (let n = 0; n < vals.length; n++) vals[n] = st.el.attrs[n * rng.k + rng.j];
      buf("ev", vals); gl.bindBuffer(gl.ARRAY_BUFFER, R.g.bufs.get("ev")); gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 1, gl.FLOAT, false, 0, 0);
    }
    gl.uniform1i(u.uMode, 2); gl.uniform2f(u.uRange, rng?.lo ?? 0, rng?.hi ?? 1); gl.uniform4fv(u.uColor, [1, 1, 1, 0.9]);
    gl.uniform1f(u.uSize, Math.max(3, Math.min(9, canvas.clientWidth / 90) * devicePixelRatio)); gl.drawArrays(gl.POINTS, 0, st.el.pos.length / 3);
    gl.disableVertexAttribArray(1);
  }
  if (app.picked != null) {   // picked element ring
    const q = st.pos.subarray(app.picked * 3, app.picked * 3 + 3);
    buf("pk", Float32Array.from(q)); gl.bindBuffer(gl.ARRAY_BUFFER, R.g.bufs.get("pk")); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
    gl.disable(gl.DEPTH_TEST); gl.uniform1i(u.uMode, 1); gl.uniform4fv(u.uColor, [1, 1, 0.2, 1]); gl.uniform1f(u.uSize, 16 * devicePixelRatio); gl.drawArrays(gl.POINTS, 0, 1);
  }
  updateChrome(st, rng);
}

function updateChrome(st, rng) {
  const m = app.meta, phys = m.physical_time, tu = m.t_units;
  const a = st.a;
  $("clock").textContent = phys ? `t = ${fmt(st.t, 6)} ${tu}` : `tick ${fmt(st.t, 6)} (no physical time)`;
  $("stepinfo").textContent = st.kind === "actual" ? `stored state, step ${a.step}` : `between steps ${a.step} and ${st.b.step}`;
  const kinds = { actual: ["ACTUAL stored state", "actual"], interpolated: ["INTERPOLATED corner positions (not a computed state)", "interp"], held: ["HELD earlier state: topology epoch changes next", "held"] };
  const chips = [[kinds[st.kind][0], kinds[st.kind][1]], [`origin: ${a.origin}`, a.origin.startsWith("regenerated") ? "held" : "actual"]];
  if (app.end && app.end.data.status !== "ok") chips.push([`STOPPED: ${app.end.data.status}`, "stop"]);
  if (st.kind !== "actual") chips.push([`colors from step ${a.step}`, "held"]);
  $("badges").innerHTML = chips.map(([s, c]) => `<span class="chip ${c}">${esc(s)}</span>`).join("");
  $("legend").innerHTML = rng ? `<span>${fmt(rng.lo, 3)}</span><canvas id="lg"></canvas><span>${fmt(rng.hi, 3)}</span><span>${esc(app.field)}</span>` : "";
  const lg = $("lg"); if (lg) { lg.width = 128; lg.height = 1; const c2 = lg.getContext("2d"); for (let x = 0; x < 128; x++) { c2.fillStyle = turboCss(x / 127); c2.fillRect(x, 0, 1, 1); } }
  $("time").value = st.t;
  // diagnostics (nearest earlier stored state: never interpolated)
  const d = a.diag?.values; const u = a.diag?.units ?? {};
  $("diag").innerHTML = d ? Object.entries(d).map(([k, v]) => `<tr><td>${esc(k)}</td><td class="n">${fmt(v, 7)}</td><td class="dim">${esc(u[k] ?? "")}</td></tr>`).join("")
    + (st.kind !== "actual" ? `<tr><td colspan=3 class="dim">values of step ${a.step}; not interpolated</td></tr>` : "") : `<tr><td class="dim">no diagnostics at this step</td></tr>`;
  drawSpark(st);
  const evs = app.events;
  document.querySelectorAll("#events li").forEach((li, k) => li.classList.toggle("cur", evs[k] && evs[k].t != null && evs[k].t <= st.t + 1e-12 && (evs[k + 1]?.t == null || evs[k + 1].t > st.t + 1e-12)));
  if (app.picked != null) renderPick(st);
  window.__lastKind = st.kind;
}

function turboCss(x) { const r = Math.round; const v = [1, x, x * x, x * x * x]; const w = [x * x * x * x, x * x * x * x * x];
  const c = (a, b) => v.reduce((s, q, k) => s + q * a[k], 0) + w[0] * b[0] + w[1] * b[1];
  const R_ = c([0.13572138, 4.6153926, -42.66032258, 132.13108234], [-152.94239396, 59.28637943]), G = c([0.09140261, 2.19418839, 4.84296658, -14.18503333], [4.27729857, 2.82956604]), B = c([0.1066733, 12.64194608, -60.58204836, 110.36276771], [-89.90310912, 27.34824973]);
  const cl = (z) => Math.max(0, Math.min(255, r(z * 255))); return `rgb(${cl(R_)},${cl(G)},${cl(B)})`; }

function drawSpark(st) {
  const cv = $("spark"), key = $("sparkSel").value; const w = cv.clientWidth || 300, h = 54;
  cv.width = w * devicePixelRatio; cv.height = h * devicePixelRatio; const c = cv.getContext("2d"); c.scale(devicePixelRatio, devicePixelRatio);
  c.clearRect(0, 0, w, h);
  const pts = app.samples.filter((s) => s.diag && key in s.diag.values).map((s) => [s.t, s.diag.values[key]]);
  if (pts.length < 1) { c.fillStyle = "#9aa5b4"; c.font = "11px sans-serif"; c.fillText("not recorded", 4, 20); return; }
  const t0 = app.samples[0].t, t1 = app.samples.at(-1).t, ys = pts.map((p) => p[1]); let lo = Math.min(...ys), hi = Math.max(...ys); if (hi === lo) { hi += 1e-12; lo -= 1e-12; }
  const X = (t) => 4 + (w - 8) * (t1 > t0 ? (t - t0) / (t1 - t0) : 0), Y = (v) => h - 6 - (h - 12) * (v - lo) / (hi - lo);
  c.strokeStyle = "#6ea8fe"; c.fillStyle = "#6ea8fe"; c.beginPath(); pts.forEach(([t, v], k) => (k ? c.lineTo(X(t), Y(v)) : c.moveTo(X(t), Y(v)))); c.stroke();
  pts.forEach(([t, v]) => c.fillRect(X(t) - 1.5, Y(v) - 1.5, 3, 3));
  c.strokeStyle = "#f0b34a"; c.beginPath(); c.moveTo(X(st.t), 0); c.lineTo(X(st.t), h); c.stroke();
  c.fillStyle = "#9aa5b4"; c.font = "10px sans-serif"; c.fillText(`${fmt(lo, 3)} … ${fmt(hi, 3)}`, 4, 10);
}

// ------------------------------------------------------------------------------------------ pick
function renderPick(st) {
  const el = st.el, a = st.a, i = app.picked, k = el.attrNames.length;
  const rows = el.attrNames.map((n, j) => { const [why, tag] = KIND(n); return `<tr><td>${esc(n)}</td><td class="n">${fmt(el.attrs[i * k + j], 6)}</td><td><span class="tag ${tag}">${esc(why)}</span></td></tr>`; });
  const absent = []; if (!el.attrNames.includes("q")) absent.push(...PP_ABSENT.map((n) => `${n}: not recorded at this step`));
  if (app.meta.physical_time === false) absent.push("no constitutive law was applied to this control: no stress or pressure");
  else if (!el.attrNames.includes("stress_xx")) absent.push("stress: not reconstructed");
  const ctr = st.pos.subarray(i * 3, i * 3 + 3);
  $("pick").innerHTML = `<div>element <b>${el.ids[i]}</b> · centroid (${[...ctr].map((x) => fmt(x, 4)).join(", ")}) <span class="dim">(${st.kind === "actual" ? "stored" : "interpolated"})</span></div>
    <div class="dim">channels of stored step ${a.step}${st.kind !== "actual" ? " (held, not interpolated)" : ""}</div>
    <table>${rows.join("")}</table><div class="dim">${absent.map(esc).join("<br>")}</div>`;
}
function pickAt(cx, cy) {
  const st = app.lastDraw; if (!st || !app.view) return null;
  const { MVP, w, h } = app.view; let best = null, bd = 28 * 28;
  for (let n = 0; n < st.pos.length / 3; n++) {
    const q = proj(MVP, [st.pos[3 * n], st.pos[3 * n + 1], st.pos[3 * n + 2]]); if (q[3] <= 0) continue;
    const sx = (q[0] * 0.5 + 0.5) * w, sy = (0.5 - q[1] * 0.5) * h, d = (sx - cx) ** 2 + (sy - cy) ** 2;
    if (d < bd || (best && d === bd && q[2] < best[1])) { bd = d; best = [n, q[2]]; }
  }
  if (!best) return null; app.picked = best[0]; draw(); return best[0];
}
app.pickAt = pickAt;

// ------------------------------------------------------------------------------------------ run loading
function renderProv() {
  const m = app.meta, p = m.params ?? {}, b = p.build ?? {}, end = app.end;
  const s = end?.data ?? {};
  const rows = [
    ["status", `${s.status ?? "open"}${s.reason ? " — " + s.reason : ""}${s.last_valid_step != null ? ` (last valid step ${s.last_valid_step})` : ""}`],
    ["custody", m.custody ? `${m.custody.klass}, evidence: ${m.custody.evidence ? "YES" : "no"} · ${m.custody.pin}` : "none recorded"],
    ["control", m.control], ["synthetic flag", String(m.synthetic)], ["physical time", String(m.physical_time)],
    ["case / variant", `${p.case} · ${p.variant}`], ["replay mode", `${p.mode} (${p.origin})`],
    ["recipe sha256", `<span class="mono">${esc(p.recipe)}</span>`], ["params sha256", `<span class="mono">${esc(m.params_sha256)}</span>`],
    ["generator seed", JSON.stringify(p.seed)], ["dt / schema", `${p.dt} · ${p.schema}`], ["upstream", `${p.upstream} · MEET commit ${esc(String(p.meet_commit).slice(0, 10))}`],
    ["source files", `${Object.keys(p.sources ?? {}).length} hashed in recipe`],
    ["build", `${b.host} ${b.cpu} · py ${b.python} · numpy ${b.numpy} · ${b.precision} · threads ${b.threads}`],
    ["reconstructed by", `${m.host} · ${m.solver} · ${m.created}`], ["units", esc(JSON.stringify(m.units))],
    ["records", `${app.run.records.length}` + ` (chunks sha256 ${app.verified ?? "not verified yet"})`],
  ];
  $("prov").innerHTML = `<table>${rows.map(([k, v]) => `<tr><td class="dim">${esc(k)}</td><td>${typeof v === "string" && v.startsWith("<span") ? v : esc(v ?? "")}</td></tr>`).join("")}</table>`;
  const names = [...app.run.names().keys()];
  const want = ["field/U", "slice/", "polylines/", "hist/", "particles/tracers"];
  $("absent").innerHTML = `<b>Recorded:</b> ${esc(names.join(", "))}.<br><b>Not recorded in this run</b> (nothing is drawn for them): vortex lines, dense 3D fields, slices, histograms, tracer paths, PP tensor channels except where listed per step. Missing channels are never filled with zero.`;
}

function renderEvents() {
  const ev = app.events;
  $("events").innerHTML = ev.map((e) => `<li data-k="${e.seq}"><b>${esc(e.name)}</b> ${e.t != null ? `@ ${fmt(e.t, 6)} ${e.t_units}` : ""}${e.step != null ? ` · step ${e.step}` : ""} <span class="dim">${esc(JSON.stringify(e.data).slice(0, 110))}</span></li>`).join("") || "<li class=dim>none</li>";
  document.querySelectorAll("#events li[data-k]").forEach((li, k) => li.addEventListener("click", () => { if (ev[k].t != null) seek(ev[k].t); }));
}

function renderTicks() {
  const S = app.samples; if (!S.length) return; const t0 = S[0].t, t1 = S.at(-1).t, W = (t) => (t1 > t0 ? (100 * (t - t0)) / (t1 - t0) : 0);
  $("ticks").innerHTML = S.map((s) => `<i style="left:calc(${W(s.t)}% - 1px)"></i>`).join("") + app.events.filter((e) => e.t != null && e.name !== "verify" && e.name !== "input").map((e) => `<i class="ev" style="left:calc(${W(e.t)}% - 1px)"></i>`).join("");
}

export async function open(id) {
  app.cache.clear(); R.g.bufs.forEach((b) => R.g.gl.deleteBuffer(b)); R.g.bufs.clear(); app.picked = null; $("pick").innerHTML = "Tap an element dot in the view."; app.verified = null;
  const run = await openRun(RUNS + id + "/", { verify: false });
  app.run = run; app.runId = id; app.meta = run.meta; app.end = run.end;
  app.samples = buildTimeline(run); app.events = run.events();
  const m = run.meta;
  $("banner").className = m.synthetic ? "" : "bad";
  const stopped = app.end && app.end.data.status !== "ok";
  const cu = m.custody ? ` Custody: ${m.custody.klass}, pinned, evidence: ${m.custody.evidence ? "YES" : "no"}.` : " NO CUSTODY RECORDED.";
  $("banner").textContent = `${m.control ?? "No control statement recorded"}${cu}${stopped ? `  STOPPED ${app.end.data.status.toUpperCase()}: ${app.end.data.reason ?? ""}. No state is shown after the last valid step.` : ""}`;
  if (stopped || !app.end || !m.custody || m.custody.evidence !== false) $("banner").className = "bad";
  const first = await loadMesh(run, app.samples[0].ext);
  if (first) { const v = first.verts; const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let k = 0; k < v.length; k += 3) for (let a = 0; a < 3; a++) { lo[a] = Math.min(lo[a], v[k + a]); hi[a] = Math.max(hi[a], v[k + a]); }
    app.cams.c = lo.map((x, a) => (x + hi[a]) / 2); app.cams.dist = 1.8 * Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) + 0.5; }
  const el0 = await loadEl(run, app.samples[0]);
  const names = new Set(app.samples.flatMap((s) => s.names)); $("field").innerHTML = [...names].map((n) => `<option>${esc(n)}</option>`).join("");
  app.field = names.has(app.field) ? app.field : "J"; $("field").value = app.field;
  const keys = [...new Set(app.samples.flatMap((s) => Object.keys(s.diag?.values ?? {})))]; const cur = $("sparkSel").value;
  $("sparkSel").innerHTML = keys.map((n) => `<option>${esc(n)}</option>`).join(""); if (keys.includes(cur)) $("sparkSel").value = cur; else if (keys.includes("missing_volume")) $("sparkSel").value = "missing_volume";
  const S = app.samples; const sl = $("time"); sl.min = S[0].t; sl.max = S.at(-1).t; app.t = S[0].t; sl.value = app.t;
  $("L-seams").disabled = !S.some((s) => s.seam); $("L-seams").parentElement.classList.toggle("off", $("L-seams").disabled);
  renderProv(); renderEvents(); renderTicks();
  location.hash = id;
  setStatus(`${S.length} stored states, ${S[0].t} … ${S.at(-1).t} ${m.t_units}`);
  await draw();
}

export async function seek(t, snap = $("snap").checked) {
  const S = app.samples;
  if (snap) { let best = S[0]; for (const s of S) if (Math.abs(s.t - t) < Math.abs(best.t - t)) best = s; t = best.t; }
  app.t = t; await draw();
}
app.seek = seek; app.open = open;
function step(dir) { const S = app.samples, i = locate(app.t); const j = dir > 0 ? Math.min(S.length - 1, S[i].t < app.t - 1e-12 ? i + 1 : i + 1) : (S[i].t < app.t - 1e-12 ? i : Math.max(0, i - 1)); seek(S[j].t, false); }

// ------------------------------------------------------------------------------------------ server API
async function api(path, opts) { const r = await fetch(new URL(path, BASE), opts); if (!r.ok && r.status !== 202) throw new Error(`${path}: HTTP ${r.status}`); return r.json(); }

async function refreshRuns(select) {
  const idx = await listRuns(RUNS).catch(() => ({ runs: [] }));
  const runs = idx.runs.filter((r) => r.series === "replay");
  $("run").innerHTML = runs.map((r) => `<option value="${esc(r.run)}">${esc(r.label)} · ${esc(r.run)}</option>`).join("") || "<option value=''>(no runs)</option>";
  if (select) $("run").value = select;
  return runs;
}

async function initApi() {
  try {
    const a = await api("api/archive"); app.api = a; $("host").textContent = `· server on ${a.host}`;
    $("rArchive").innerHTML = a.archive.map((x) => `<option value="${esc(x.name)}" ${x.readable ? "" : "disabled"}>${esc(x.name)} (${esc(x.case)}${x.readable ? "" : ", unreadable here: " + esc(x.why)})</option>`).join("");
    $("rMode").innerHTML = a.modes.map((m) => `<option>${m}</option>`).join("");
    $("rMode").title = "stored: decode the epoch · checkpoint: regenerate from the last stored checkpoint · recipe: rerun the generator and compare · lost-seams: faces failure injection";
  } catch (e) {
    $("rGo").disabled = true; $("regenNote").textContent = "No replay server here (static copy): only runs already reconstructed can be shown. " + e.message;
  }
}

async function regenerate() {
  const body = { archive: $("rArchive").value, mode: $("rMode").value, lo: $("rLo").value === "" ? null : +$("rLo").value, hi: $("rHi").value === "" ? null : +$("rHi").value };
  $("rGo").disabled = true; $("rStatus").textContent = "queued…";
  try {
    let job = await api("api/regenerate", { method: "POST", body: JSON.stringify(body), headers: { "Content-Type": "application/json" } });
    while (job.state === "queued" || job.state === "running") { job = await api(`api/job/${job.id}?wait=20`); $("rStatus").textContent = `${job.state}…`; }
    if (job.state !== "done") { $("rStatus").textContent = `FAILED rc=${job.rc}: ${job.stderr ?? ""}`; return; }
    $("rStatus").textContent = `${job.result.status}${job.result.reused ? " (cached run reused)" : ""}: ${job.result.run}`;
    await refreshRuns(job.result.run); await open(job.result.run);
  } catch (e) { $("rStatus").textContent = String(e); } finally { $("rGo").disabled = false; }
}

async function verifyRun() {
  setStatus("verifying chunk sha256…"); const r = await openRun(RUNS + app.runId + "/", { verify: true }); let n = 0;
  for (const rec of r.records) for (const part of Object.keys(rec.parts ?? {})) { await r.part(rec, part); n++; }
  app.verified = `ok, ${n} chunks`; renderProv(); setStatus(`verified ${n} chunks against their records`);
}

// ------------------------------------------------------------------------------------------ input
function wireInput() {
  const cv = $("gl"), ptr = new Map(); let moved = 0, pinch = 0;
  cv.addEventListener("pointerdown", (e) => { cv.setPointerCapture(e.pointerId); ptr.set(e.pointerId, [e.clientX, e.clientY]); moved = 0; pinch = 0; });
  cv.addEventListener("pointermove", (e) => {
    if (!ptr.has(e.pointerId)) return; const [px, py] = ptr.get(e.pointerId); ptr.set(e.pointerId, [e.clientX, e.clientY]);
    if (ptr.size === 2) { const [a, b] = [...ptr.values()]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) app.cams.dist = Math.min(30, Math.max(0.3, app.cams.dist * pinch / d)); pinch = d; moved = 99; }
    else { app.cams.yaw += (e.clientX - px) * 0.01; app.cams.pitch = Math.max(-1.5, Math.min(1.5, app.cams.pitch + (e.clientY - py) * 0.01)); moved += Math.abs(e.clientX - px) + Math.abs(e.clientY - py); }
    draw();
  });
  cv.addEventListener("pointerup", (e) => { const was = ptr.size; ptr.delete(e.pointerId); if (moved < 6 && was === 1) { const r = cv.getBoundingClientRect(); pickAt(e.clientX - r.left, e.clientY - r.top); } });
  cv.addEventListener("pointercancel", (e) => ptr.delete(e.pointerId));
  cv.addEventListener("wheel", (e) => { e.preventDefault(); app.cams.dist = Math.min(30, Math.max(0.3, app.cams.dist * Math.exp(e.deltaY * 0.001))); draw(); }, { passive: false });
  $("time").addEventListener("input", (e) => seek(+e.target.value));
  $("prev").onclick = () => step(-1); $("next").onclick = () => step(1);
  $("snap").onchange = () => seek(app.t);
  $("run").onchange = (e) => e.target.value && open(e.target.value);
  $("field").onchange = (e) => { app.field = e.target.value; draw(); };
  $("sparkSel").onchange = () => app.lastDraw && drawSpark(app.lastDraw);
  for (const k of ["exterior", "seams", "elements", "wire"]) $(`L-${k}`).onchange = (e) => { app.layers[k] = e.target.checked; draw(); };
  $("rGo").onclick = regenerate; $("verify").onclick = () => verifyRun().catch((e) => setStatus(String(e)));
  $("play").onclick = () => {
    app.playing = !app.playing; $("play").textContent = app.playing ? "⏸ pause" : "▶ play"; if (!app.playing) return;
    const S = app.samples; let last = performance.now(); const span = S.at(-1).t - S[0].t; if (app.t >= S.at(-1).t) app.t = S[0].t;
    const tick = async (now) => { if (!app.playing) return; app.t = Math.min(S.at(-1).t, app.t + span * (now - last) / 8000); last = now; await draw(); if (app.t >= S.at(-1).t) { app.playing = false; $("play").textContent = "▶ play"; return; } requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };
  addEventListener("resize", () => draw());
}

async function main() {
  try { R.g = makeGL($("gl")); } catch (e) { $("banner").textContent = "WebGL2 shader error: " + e.message; throw e; }
  if (!R.g) { $("banner").textContent = "WebGL2 is not available in this browser; the replay cannot draw."; $("banner").className = "bad"; return; }
  wireInput(); await initApi();
  const runs = await refreshRuns(); const want = decodeURIComponent(location.hash.slice(1));
  const pick = runs.find((r) => r.run === want) ?? runs.find((r) => /meet.*-checkpoint-/.test(r.run)) ?? runs[0];
  if (pick) { $("run").value = pick.run; await open(pick.run); } else $("banner").textContent = "No replay runs found. Regenerate one from a compact input.";
  const tq = new URLSearchParams(location.search).get("t"); if (tq != null) await seek(+tq, false);
  document.body.dataset.ready = "1";
  if (new URLSearchParams(location.search).has("selftest")) (await import("./selftest.js")).run(app, { open, seek, regenerate, refreshRuns });
}
main().catch((e) => { document.body.dataset.error = String(e.stack ?? e); console.error(e); });
