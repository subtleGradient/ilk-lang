// The /morph animation (page and data: morph.ts). OURS: artistic, approximate. Drawn by the shared instanced
// renderer (trefoilgl.client.js): the curve, the Kelvin waves and the local-induction push are computed in its vertex
// shader from one row of per-knot data; this file only moves the knots, fills that buffer and does the neighbour pull.
//
// Each nucleon is a (2,3) trefoil: scale * [rho sin2f, -rho cos2f, b sin3f], rho = 0.6 + 0.4 cos3f, turned by its
// frame and moved to its centre. At the two ends of a step the drawing is exactly that. In between:
//   - nucleons are matched between the two nuclei (minimum total squared distance, same kind preferred), after the
//     whole target is turned to fit the source best (its orientation in space carries no meaning);
//   - centres move on curved paths, frames slerp, and each knot turns 1/3 or 2/3 about its own axis (its symmetry);
//   - the centre line is deformed by three things borrowed from thin vortex filaments, none of them integrated in
//     time: helical Kelvin waves (frequency ~ mode^2), a local-induction push (curvature times binormal), and the
//     Biot-Savart velocity of the neighbouring filaments. All fade to zero at both ends;
//   - tracer particles drift in the regularised Biot-Savart field of the filaments (circulation sign and size are
//     chosen for looks).
"use strict";
const $ = (id) => document.getElementById(id);
const TAU = Math.PI * 2;
const HOLD = 1.3, MOVE = 4.2, STEP = HOLD + MOVE; // seconds at speed 1
const TUBE = 1.15; // drawn radius / the paper's r_t
const COLOUR = { p: [0.93, 0.55, 0.27], n: [0.5, 0.68, 0.93] };
const R0 = 0.6, AA = 0.4;
const clamp = (x, a, b) => (x < a ? a : x > b ? b : x);
const smooth = (u) => u * u * u * (u * (u * 6 - 15) + 10);
const lerp = (a, b, u) => a + (b - a) * u;
function rng(seed) { return () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// ------------------------------------------------------------------ quaternions (w x y z) and 3x3 (row major)
const qmul = (a, b) => [
  a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3], a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
  a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1], a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0]];
const qnorm = (q) => { const n = Math.hypot(...q); return q.map((x) => x / n); };
function quatOf(m) {
  const [[a, b, c], [d, e, f], [g, h, i]] = m, t = a + e + i;
  let q;
  if (t > 0) { const s = 2 * Math.sqrt(t + 1); q = [s / 4, (h - f) / s, (c - g) / s, (d - b) / s]; }
  else if (a > e && a > i) { const s = 2 * Math.sqrt(1 + a - e - i); q = [(h - f) / s, s / 4, (b + d) / s, (c + g) / s]; }
  else if (e > i) { const s = 2 * Math.sqrt(1 + e - a - i); q = [(c - g) / s, (b + d) / s, s / 4, (f + h) / s]; }
  else { const s = 2 * Math.sqrt(1 + i - a - e); q = [(d - b) / s, (c + g) / s, (f + h) / s, s / 4]; }
  return qnorm(q);
}
const matOf = ([w, x, y, z]) => [
  1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y),
  2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x),
  2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)];
const apply = (M, v) => [M[0] * v[0] + M[1] * v[1] + M[2] * v[2], M[3] * v[0] + M[4] * v[1] + M[5] * v[2], M[6] * v[0] + M[7] * v[1] + M[8] * v[2]];
function slerp(a, b, u) {
  let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3], s = 1;
  if (d < 0) { d = -d; s = -1; }
  let ka = 1 - u, kb = u * s;
  if (d < 0.9995) { const th = Math.acos(d), st = Math.sin(th); ka = Math.sin((1 - u) * th) / st; kb = s * Math.sin(u * th) / st; }
  return qnorm([0, 1, 2, 3].map((i) => ka * a[i] + kb * b[i]));
}

// ------------------------------------------------------------------ nuclei
const nuclei = new Map(); // id -> prepared nucleus
let INDEX = [];
async function fetchNucleus(id) {
  if (!nuclei.has(id)) {
    const r = await fetch("morph/data/" + encodeURIComponent(id) + ".json");
    if (!r.ok) throw new Error("no trefoils are known for " + id);
    const d = await r.json();
    const mean = [0, 1, 2].map((i) => d.trefoils.reduce((s, t) => s + t.centre[i], 0) / d.trefoils.length);
    d.parts = d.trefoils.map((t) => ({ kind: t.kind, c: t.centre.map((x, i) => x - mean[i]), q: quatOf(t.frame), b: t.b_u, scale: t.scale_fm, rt: t.r_t_fm }));
    nuclei.set(id, d);
  }
  return nuclei.get(id);
}
const radiusOf = (parts) => Math.max(...parts.map((p) => Math.hypot(...p.c) + p.scale * 1.05));

// minimum-cost assignment (Hungarian), rows <= columns; returns the column of each row
function assign(cost, n, m) {
  const u = new Float64Array(n + 1), v = new Float64Array(m + 1), p = new Int32Array(m + 1), way = new Int32Array(m + 1);
  for (let i = 1; i <= n; i++) {
    p[0] = i;
    let j0 = 0;
    const minv = new Float64Array(m + 1).fill(Infinity), used = new Uint8Array(m + 1);
    do {
      used[j0] = 1;
      const i0 = p[j0];
      let delta = Infinity, j1 = 0;
      for (let j = 1; j <= m; j++) if (!used[j]) {
        const cur = cost(i0 - 1, j - 1) - u[i0] - v[j];
        if (cur < minv[j]) { minv[j] = cur; way[j] = j0; }
        if (minv[j] < delta) { delta = minv[j]; j1 = j; }
      }
      for (let j = 0; j <= m; j++) if (used[j]) { u[p[j]] += delta; v[j] -= delta; } else minv[j] -= delta;
      j0 = j1;
    } while (p[j0] !== 0);
    do { const j1 = way[j0]; p[j0] = p[j1]; j0 = j1; } while (j0);
  }
  const out = new Int32Array(n);
  for (let j = 1; j <= m; j++) if (p[j]) out[p[j] - 1] = j - 1;
  return out;
}

const d2 = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2;
// turn the whole target to fit the source: try many rotations, scored by nearest same-kind neighbours
function bestTurn(A, B, seed) {
  const rand = rng(seed);
  const small = A.length < B.length ? A : B, big = small === A ? B : A, turnsBig = big === B;
  const sample = small.filter((_, i) => i % Math.ceil(small.length / 40) === 0);
  const score = (M) => {
    let s = 0;
    for (const p of sample) {
      const c = turnsBig ? p.c : apply(M, p.c);
      let best = Infinity;
      for (const o of big) { const x = d2(c, turnsBig ? apply(M, o.c) : o.c) + (o.kind === p.kind ? 0 : 1.5); if (x < best) best = x; }
      s += best;
    }
    return s;
  };
  let bestQ = [1, 0, 0, 0], best = score(matOf(bestQ)) - 0.05;
  const tries = big.length > 100 ? 90 : 260;
  for (let k = 0; k < tries; k++) {
    // random for the first two thirds, then small nudges of the best
    const q = k < tries * 0.66 ? qnorm([0, 1, 2, 3].map(() => Math.sqrt(-2 * Math.log(rand() + 1e-12)) * Math.cos(TAU * rand())))
      : qnorm(qmul([1, (rand() - 0.5) * 0.3, (rand() - 0.5) * 0.3, (rand() - 0.5) * 0.3], bestQ));
    const s = score(matOf(q));
    if (s < best) { best = s; bestQ = q; }
  }
  return bestQ;
}

// One step of the tour: A (parts as they now stand) to nucleus B. Returns movers and the turned target.
function transition(A, nucB, seed) {
  const turn = bestTurn(A, nucB.parts, seed), M = matOf(turn);
  const B = nucB.parts.map((p) => ({ ...p, c: apply(M, p.c), q: qmul(turn, p.q) }));
  const flip = A.length > B.length, S = flip ? B : A, L = flip ? A : B;
  const col = assign((i, j) => d2(S[i].c, L[j].c) + (S[i].kind === L[j].kind ? 0 : 40), S.length, L.length);
  const pairs = [], taken = new Set();
  for (let i = 0; i < S.length; i++) { taken.add(col[i]); pairs.push(flip ? [L[col[i]], S[i]] : [S[i], L[col[i]]]); }
  const R = Math.max(radiusOf(A), radiusOf(B));
  const rand = rng(seed * 7 + 1);
  const outside = (p) => {
    let v = p.c.map((x) => x + (rand() - 0.5) * 0.8);
    const n = Math.hypot(...v) || 1;
    v = v.map((x) => (x / n) * (R * 1.5 + 2.2 + rand()));
    return { ...p, c: v, q: qmul(qnorm([1, rand() - 0.5, rand() - 0.5, rand() - 0.5]), p.q) };
  };
  L.forEach((p, j) => { if (!taken.has(j)) pairs.push(flip ? [p, outside(p), "out"] : [outside(p), p, "in"]); });
  const movers = pairs.map(([a, b, flight]) => {
    // the three frames of the same curve (its 3-fold axis): take the one nearest to the start
    let q1 = b.q, near = -1;
    for (let k = 0; k < 3; k++) {
      const q = qmul(b.q, [Math.cos((k * Math.PI) / 3), 0, 0, Math.sin((k * Math.PI) / 3)]);
      const dot = Math.abs(q[0] * a.q[0] + q[1] * a.q[1] + q[2] * a.q[2] + q[3] * a.q[3]);
      if (dot > near) { near = dot; q1 = q; }
    }
    const dir = [rand() - 0.5, rand() - 0.5, rand() - 0.5], d = [b.c[0] - a.c[0], b.c[1] - a.c[1], b.c[2] - a.c[2]];
    // sideways bow of the path: swirl about a common axis, plus a little of its own
    const mid = [(a.c[0] + b.c[0]) / 2, (a.c[1] + b.c[1]) / 2, (a.c[2] + b.c[2]) / 2];
    const dist = Math.hypot(...d), k = Math.min(0.8, 0.15 + dist * 0.3);
    const bow = [-mid[1] * 0.35 + dir[0] * k, mid[0] * 0.35 + dir[1] * k, dir[2] * k];
    return { a, b, q1, flight, bow, delay: flight === "in" ? 0.12 + rand() * 0.12 : flight === "out" ? rand() * 0.1 : rand() * 0.18,
      spin: (rand() < 0.5 ? 1 : 2) * (TAU / 3), phase: rand() * TAU, busy: Math.min(1, 0.55 + dist * 0.35) };
  });
  return { movers, A, B };
}


// ------------------------------------------------------------------ the tour
let tour = { ids: [], steps: [], name: "" };
async function setTour(ids, name) {
  const list = await Promise.all(ids.map(fetchNucleus));
  const steps = [];
  let now = list[0].parts;
  for (let i = 0; i + 1 < list.length; i++) {
    const tr = transition(now, list[i + 1], 1000 + i);
    steps.push({ ...tr, from: list[i], to: list[i + 1] });
    now = tr.B;
  }
  tour = { ids, steps, name };
  seek(0);
}
const total = () => tour.steps.length * STEP + HOLD;

// ------------------------------------------------------------------ the state of every knot at tour time T
// Written straight into the renderer's instance buffer; nothing is allocated per frame (the scratch quaternions are fixed).
const sq = [new Float64Array(4), new Float64Array(4), new Float64Array(4)];
function slerpInto(a, b, u, out) {
  let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3], s = 1;
  if (d < 0) { d = -d; s = -1; }
  let ka = 1 - u, kb = u * s;
  if (d < 0.9995) { const th = Math.acos(d), st = Math.sin(th); ka = Math.sin((1 - u) * th) / st; kb = s * Math.sin(u * th) / st; }
  out[0] = ka * a[0] + kb * b[0]; out[1] = ka * a[1] + kb * b[1]; out[2] = ka * a[2] + kb * b[2]; out[3] = ka * a[3] + kb * b[3];
  const n = Math.hypot(out[0], out[1], out[2], out[3]);
  out[0] /= n; out[1] /= n; out[2] /= n; out[3] /= n;
}
// one knot of the step at progress u: the same motion as ever (curved path, slerped frame, a turn about its own axis)
function moverState(m, u, o) {
  const v = clamp((u - m.delay) / (1 - 0.3), 0, 1), s = smooth(v), arc = Math.sin(Math.PI * s), a = m.a, b = m.b;
  o.cx = lerp(a.c[0], b.c[0], s) + m.bow[0] * arc; o.cy = lerp(a.c[1], b.c[1], s) + m.bow[1] * arc; o.cz = lerp(a.c[2], b.c[2], s) + m.bow[2] * arc;
  const turn = m.spin * s, h = Math.sin(turn / 2), w = Math.cos(turn / 2), q = sq[0];
  slerpInto(a.q, m.q1, s, q);
  // q * (rotation about z by turn), w x y z
  o.qw = q[0] * w - q[3] * h; o.qx = q[1] * w + q[2] * h; o.qy = q[2] * w - q[1] * h; o.qz = q[3] * w + q[0] * h;
  o.size = m.flight === "in" ? smooth(clamp(v * 2.2, 0, 1)) : m.flight === "out" ? 1 - smooth(clamp((v - 0.55) / 0.45, 0, 1)) : 1;
  o.kind = s < 0.5 ? a.kind : b.kind;
  o.mix = lerp(a.kind === "n" ? 1 : 0, b.kind === "n" ? 1 : 0, smooth(clamp((v - 0.3) / 0.4, 0, 1)));
  o.env = v <= 0 || v >= 1 ? 0 : Math.sin(Math.PI * v) ** 2 * m.busy;   // wobble envelope: zero (exactly) at both ends
  o.b = lerp(a.b, b.b, s); o.scale = lerp(a.scale, b.scale, s); o.rt = lerp(a.rt, b.rt, s); o.phase = m.phase;
  o.speed = 1.3 * Math.sin(Math.PI * v);              // |v| / v_ref of the knot's own motion (SPEC section 8): zero when it rests, the spin alone lights it
}
const S0 = {};
function stepAt(T) {
  const i = clamp(Math.floor(T / STEP), 0, tour.steps.length - 1), st = tour.steps[i];
  return { i, st, u: clamp((T - i * STEP - HOLD) / MOVE, 0, 1) };
}
const radiusCache = new WeakMap();
const stepRadius = (st) => { let r = radiusCache.get(st); if (!r) radiusCache.set(st, (r = [radiusOf(st.A), radiusOf(st.B)])); return r; };
// the same knots as plain objects, for the page's tests (check.ts) and for anyone who wants them; this one allocates
function knotsAt(T) {
  const { i, u, st } = stepAt(T), knots = [];
  for (const m of st.movers) {
    moverState(m, u, S0);
    if (S0.size <= 0.002) continue;
    const pa = COLOUR[m.a.kind], pb = COLOUR[m.b.kind], t = S0.mix;
    knots.push({ c: [S0.cx, S0.cy, S0.cz], q: [S0.qw, S0.qx, S0.qy, S0.qz], b: S0.b, scale: S0.scale, rt: S0.rt, size: S0.size, kind: S0.kind, env: S0.env, phase: S0.phase,
      colour: [0, 1, 2].map((k) => lerp(pa[k], pb[k], t)) });
  }
  const [ra, rb] = stepRadius(st);
  return { i, u, st, knots, R: lerp(ra, rb, smooth(u)) };
}

// ------------------------------------------------------------------ neighbour pull and tracers (CPU; cost bounded by the knot count)
const QS = new URLSearchParams(location.search), canvas = $("c");
const gfx = typeof TrefoilGL === "undefined" ? null : TrefoilGL.create(canvas, { preserve: QS.get("record") === "1", hdr: QS.get("hdr") || "auto", colour: QS.get("colour") || "flow" });
if (gfx) gfx.setStyle("morph");
let PN = 24, cap = 0, CO, CC, NB, NBN, ENV, SIZE;     // coarse polylines (PN points per knot, world), centres, neighbour lists, envelope, size
const nd = new Float64Array(8), ni = new Int32Array(8);
function ensure(n) {
  if (n <= cap && CO.length >= n * PN * 3) return;
  cap = Math.max(n, 64);
  CO = new Float32Array(cap * PN * 3); CC = new Float32Array(cap * 3); NB = new Int32Array(cap * 8); NBN = new Uint8Array(cap); ENV = new Float32Array(cap); SIZE = new Float32Array(cap);
  gfx.reserve(cap);
}
// coarse polyline of the undeformed centre line, world coordinates: the source of the Biot-Savart sums
function coarseInto(i, cx, cy, cz, qx, qy, qz, qw, b, lam) {
  for (let j = 0; j < PN; j++) {
    const f = (TAU * j) / PN, r = (R0 + AA * Math.cos(3 * f)) * lam;
    const x = r * Math.sin(2 * f), y = -r * Math.cos(2 * f), z = lam * b * Math.sin(3 * f);
    const tx = 2 * (qy * z - qz * y), ty = 2 * (qz * x - qx * z), tz = 2 * (qx * y - qy * x);
    const o = (i * PN + j) * 3;
    CO[o] = cx + x + qw * tx + qy * tz - qz * ty; CO[o + 1] = cy + y + qw * ty + qz * tx - qx * tz; CO[o + 2] = cz + z + qw * tz + qx * ty - qy * tx;
  }
}
// regularised Biot-Savart sum of one coarse loop at (x, y, z), added into out; no 1/4pi
const vb = new Float64Array(3);
function induce(base, x, y, z, core2, w) {
  for (let i = 0; i < PN; i++) {
    const a = base + 3 * i, b = base + 3 * ((i + 1) % PN);
    const dx = CO[b] - CO[a], dy = CO[b + 1] - CO[a + 1], dz = CO[b + 2] - CO[a + 2];
    const rx = x - (CO[a] + CO[b]) / 2, ry = y - (CO[a + 1] + CO[b + 1]) / 2, rz = z - (CO[a + 2] + CO[b + 2]) / 2;
    const s = rx * rx + ry * ry + rz * rz + core2, k = w / (s * Math.sqrt(s));
    vb[0] += (dy * rz - dz * ry) * k; vb[1] += (dz * rx - dx * rz) * k; vb[2] += (dx * ry - dy * rx) * k;
  }
}
function findNeighbours(n, K, reach) {
  const reach2 = reach * reach;
  for (let i = 0; i < n; i++) {
    NBN[i] = 0;
    if (ENV[i] <= 0.02) continue;                      // only a knot that is deforming needs them
    let m = 0;
    for (let j = 0; j < n; j++) {
      if (j === i) continue;
      const dx = CC[3 * i] - CC[3 * j], dy = CC[3 * i + 1] - CC[3 * j + 1], dz = CC[3 * i + 2] - CC[3 * j + 2], s = dx * dx + dy * dy + dz * dz;
      if (s >= reach2 || (m === K && s >= nd[K - 1])) continue;
      let p = m < K ? m++ : K - 1;
      while (p > 0 && nd[p - 1] > s) { nd[p] = nd[p - 1]; ni[p] = ni[p - 1]; p--; }
      nd[p] = s; ni[p] = j;
    }
    NBN[i] = m;
    for (let k = 0; k < m; k++) NB[i * 8 + k] = ni[k];
  }
}
// the pull of the neighbouring filaments on this one, per coarse point, into the renderer's texture rows
function computePull(n) {
  const pull = gfx.pull;
  for (let i = 0; i < n; i++) {
    const e = ENV[i];
    if (e <= 0.02 || !NBN[i]) { if (e > 0) for (let j = 0; j < PN * 4; j++) pull[i * PN * 4 + j] = 0; continue; }
    for (let j = 0; j < PN; j++) {
      const p = (i * PN + j) * 3;
      vb[0] = vb[1] = vb[2] = 0;
      for (let k = 0; k < NBN[i]; k++) { const o = NB[i * 8 + k]; induce(o * PN * 3, CO[p], CO[p + 1], CO[p + 2], 0.12, SIZE[o]); }
      const nn = Math.hypot(vb[0], vb[1], vb[2]), g = nn > 0 ? (0.26 * Math.tanh(nn / 3)) / nn : 0, o4 = (i * PN + j) * 4;
      pull[o4] = vb[0] * g * e; pull[o4 + 1] = vb[1] * g * e; pull[o4 + 2] = vb[2] * g * e; pull[o4 + 3] = 0;
    }
  }
  gfx.touchPull();
}

// ------------------------------------------------------------------ tracers: particles in the filaments' flow, in ring buffers
const TRAIL = 11, MAXT = 700;
const trand = rng(99);
const tpos = new Float32Array(MAXT * 3), ttrail = new Float32Array(MAXT * TRAIL * 3), thead = new Int32Array(MAXT), tlen = new Int32Array(MAXT);
const tlife = new Float32Array(MAXT), tspan = new Float32Array(MAXT);
let tcount = 0;
for (let i = 0; i < MAXT; i++) tlife[i] = trand() * -1;
function resetTracers() { tcount = 0; tlen.fill(0); for (let i = 0; i < MAXT; i++) tlife[i] = trand() * -1; }
function seedTracer(t, n, lam) {
  const k = Math.floor(trand() * n), j = Math.floor(trand() * PN) * 3 + k * PN * 3, r = lam[k] * (0.1 + 0.3 * trand());
  tpos[3 * t] = CO[j] + (trand() - 0.5) * 2 * r; tpos[3 * t + 1] = CO[j + 1] + (trand() - 0.5) * 2 * r; tpos[3 * t + 2] = CO[j + 2] + (trand() - 0.5) * 2 * r;
  tlen[t] = thead[t] = 0;
  tlife[t] = tspan[t] = 0.8 + trand() * 1.8;
}
function stepTracers(n, dt, want, lam) {
  tcount = want;
  for (let t = 0; t < tcount; t++) {
    tlife[t] -= dt;
    if (tlife[t] <= 0) seedTracer(t, n, lam);
    const x = tpos[3 * t], y = tpos[3 * t + 1], z = tpos[3 * t + 2];
    vb[0] = vb[1] = vb[2] = 0;
    for (let k = 0; k < n; k++) {
      const dx = x - CC[3 * k], dy = y - CC[3 * k + 1], dz = z - CC[3 * k + 2];
      if (dx * dx + dy * dy + dz * dz < 4.5) induce(k * PN * 3, x, y, z, 0.03, SIZE[k] * (0.75 + 1.3 * ENV[k]));
    }
    const g = 0.09, nn = Math.hypot(vb[0], vb[1], vb[2]) * g, cap1 = nn > 1.4 ? 1.4 / nn : 1;
    tpos[3 * t] = x + vb[0] * g * cap1 * dt; tpos[3 * t + 1] = y + vb[1] * g * cap1 * dt; tpos[3 * t + 2] = z + vb[2] * g * cap1 * dt;
    // push to the ring
    const len = tlen[t], at = ((thead[t] + len) % TRAIL) * 3 + t * TRAIL * 3;
    ttrail[at] = tpos[3 * t]; ttrail[at + 1] = tpos[3 * t + 1]; ttrail[at + 2] = tpos[3 * t + 2];
    if (len < TRAIL) tlen[t] = len + 1; else thead[t] = (thead[t] + 1) % TRAIL;
  }
}
const lineData = new Float32Array(MAXT * (TRAIL - 1) * 2 * 4);
function tracerLines() {
  let o = 0;
  for (let t = 0; t < tcount; t++) {
    const len = tlen[t];
    if (len < 2) continue;
    const fade = Math.min(1, tlife[t] * 3, (tspan[t] - tlife[t]) * 3) * 0.85, base = t * TRAIL * 3;
    for (let i = 0; i + 1 < len; i++) for (let k = i; k <= i + 1; k++) {
      const at = base + ((thead[t] + k) % TRAIL) * 3;
      lineData[o++] = ttrail[at]; lineData[o++] = ttrail[at + 1]; lineData[o++] = ttrail[at + 2]; lineData[o++] = (fade * (k + 1)) / len;
    }
  }
  return o / 4;
}

// ------------------------------------------------------------------ frame
let trAcc = 0, lineCount = 0, T = 0, clock = 0, playing = true, yaw = 0.5, pitch = -0.95, drift = 0, shownStep = -1, frameNo = 0;
const stats = { frames: 0, ms: 0, knots: 0, wobble: 0, T: 0, parts: [0, 0, 0, 0, 0] };   // parts: knots, neighbours, pull, draw, tracers (ms of the last frame)
const rotM = new Float32Array(9), FULL = { res: 1, lod: 1, detail: 1 }, lamScratch = new Float32Array(1024);
let lamArr = lamScratch;
function frame(dt, quality = FULL) {
  if (!tour.steps.length) return;
  const started = performance.now(), { i, u, st } = stepAt(T), movers = st.movers, n0 = movers.length;
  caption(i, u, st);
  const pn = n0 <= 16 ? 24 : n0 <= 64 ? 16 : 12;       // coarse points of the pull
  if (pn !== PN) { PN = pn; cap = 0; gfx.setPullN(pn); }
  ensure(n0);
  if (lamArr.length < cap) lamArr = new Float32Array(cap);
  // state of every knot, straight into the instance buffer
  const a = gfx.inst, S = TrefoilGL.STRIDE;
  let n = 0, wobble = 0, maxLam = 0, radSum = 0, anyEnv = false;
  for (let k = 0; k < n0; k++) {
    moverState(movers[k], u, S0);
    if (S0.size <= 0.002) continue;
    const o = n * S, rad = S0.rt * TUBE * S0.size;
    a[o] = S0.cx; a[o + 1] = S0.cy; a[o + 2] = S0.cz; a[o + 3] = S0.scale;
    a[o + 4] = S0.qx; a[o + 5] = S0.qy; a[o + 6] = S0.qz; a[o + 7] = S0.qw;
    a[o + 8] = S0.b; a[o + 9] = rad; a[o + 10] = S0.env; a[o + 11] = S0.phase;
    a[o + 12] = S0.mix; a[o + 13] = 0.5 * S0.env; a[o + 14] = S0.speed; a[o + 15] = 1; a[o + 16] = 1;
    CC[3 * n] = S0.cx; CC[3 * n + 1] = S0.cy; CC[3 * n + 2] = S0.cz; ENV[n] = S0.env; SIZE[n] = S0.size; lamArr[n] = S0.scale;
    coarseInto(n, S0.cx, S0.cy, S0.cz, S0.qx, S0.qy, S0.qz, S0.qw, S0.b, S0.scale);
    if (S0.env > wobble) wobble = S0.env;
    if (S0.env > 0.02) anyEnv = true;
    if (S0.scale > maxLam) maxLam = S0.scale;
    radSum += rad; n++;
  }
  gfx.count = n; gfx.maxLam = maxLam; gfx.avgRad = radSum / Math.max(1, n); gfx.touch();
  const tA = performance.now();
  // neighbour pull: cheaper for heavy nuclei and when the governor has stepped down (every other frame, fewer neighbours)
  if (anyEnv) {
    gfx.pullOn = true;
    const K = n <= 16 ? 8 : n <= 64 ? 6 : 4;          // neighbours that pull
    // at 90 Hz and up, or after the governor has stepped down, the pull is refreshed every other frame (it is smooth in time)
    if ((quality.fps < 90 && quality.detail >= 0.7) || (frameNo & 1) === 0) { findNeighbours(n, quality.detail < 0.6 ? Math.min(K, 3) : K, 3.2); stats.parts[1] = performance.now() - tA; computePull(n); }
  } else gfx.pullOn = false;
  frameNo++;
  const tB = performance.now();
  stats.parts[0] = tA - started; stats.parts[2] = tB - tA;
  // view
  const [w, h] = gfx.fit(quality.res);
  const R = lerp(stepRadius(st)[0], stepRadius(st)[1], smooth(u));
  // keep the title and the notes clear of a small nucleus
  const fit = Math.min(w, h * 0.8) / 2 / (R + 0.2), depth = R * 3 + 4;
  gfx.lod = quality.lod;
  gfx.begin([0, 0, 0, 0]);
  gfx.draw({ R: gfx.rotation(yaw + drift, pitch, rotM), scale: [fit / (w / 2), fit / (h / 2)], zk: 0.9 / depth, wk: 1 / (3 * depth), zInv: 1 / depth, time: clock, pxPerUnit: fit });
  const tC = performance.now();
  if ($("flow").checked) {
    // the tracers are small and slow: move them at most 60 times a second and rebuild their lines only then
    trAcc += dt;
    if (trAcc > 0 && (trAcc >= 1 / 62 || !lineCount)) {
      stepTracers(n, Math.min(trAcc, 0.05), Math.round((n <= 64 ? 700 : n <= 150 ? 400 : 260) * Math.max(0.4, quality.detail)), lamArr);
      lineCount = tracerLines(); trAcc = 0;
    }
    gfx.lines(lineData, lineCount, { R: gfx.rotation(yaw + drift, pitch, rotM), scale: [fit / (w / 2), fit / (h / 2)], zk: 0.9 / depth, wk: 1 / (3 * depth) });
  }
  gfx.end();
  stats.parts[3] = tC - tB; stats.parts[4] = performance.now() - tC;
  stats.frames++; stats.ms = performance.now() - started; stats.knots = n; stats.wobble = wobble; stats.T = T;
  stats.tris = gfx.stats.tris; stats.N = gfx.stats.N; stats.M = gfx.stats.M;
}

const sup = (id) => id.replace(/^(\d+)/, "<sup>$1</sup>");
const sourceText = (n) => sup(n.id) + ": " + (n.source === "paper" ? "paper's placement (" + n.note.replace(/\s+/g, " ") + ")" : n.note);
function caption(i, u, st) {
  const state = i + (u < 0.5 ? 0 : 0.5);
  if (state === shownStep) return;
  shownStep = state;
  const a = st.from, b = st.to;
  $("title").innerHTML = '<span class="' + (u < 0.5 ? "" : "dim") + '">' + sup(a.id) + '</span> → <span class="' + (u < 0.5 ? "dim" : "") + '">' + sup(b.id) + "</span>";
  const cur = u < 0.5 ? a : b;
  $("sub").innerHTML = "Z = " + cur.Z + ", N = " + cur.N + " · " + sourceText(cur) + (tour.steps.length > 1 ? " · step " + (i + 1) + "/" + tour.steps.length : "");
  $("from").value = a.id; $("to").value = b.id;
}
function legend() {
  $("key").innerHTML = gfx.colourMode === "flow"
    ? '<span class="sw" style="background:#ff7519"></span>vorticity along the spin<span class="sw" style="background:#1fa0ff"></span>against it · hue sign set per kind (σ = +1 proton, −1 neutron, taken from the label, not derived from the flow) · lightness = surface speed · stripes run with the flow · small knots are iconic (one colour by kind, an outline), mid-size ones show 3 chevrons, fine stripes only when large · colouring OURS, SPEC §8 draft 1, unratified'
    : '<span class="sw" style="background:#e8924a"></span>proton<span class="sw" style="background:#86aee6"></span>neutron';
  if (gfx.hdr.active) $("key").innerHTML += " · HDR";
}
function seek(t) {
  T = clamp(t, 0, total());
  resetTracers(); lineCount = 0;
  shownStep = -1;
  $("scrub").value = T / total();
  loop?.invalidate();
}
function advance(dt) {
  dt = Math.min(dt, 0.06);
  clock += dt;
  drift += dt * 0.16;
  if (playing) {
    T += dt * +$("speed").value;
    if (T >= total()) { T = 0; resetTracers(); lineCount = 0; }
    $("scrub").value = T / total();
  }
}
let loop = null;



// ------------------------------------------------------------------ controls
const PRESETS = {
  light: ["light chain", "1H 2H 3H 3He 4He 6Li 7Li 7Be 9Be 10B 11Li 12C 14C 14N 16O 12C 4He 1H"],
  stable: ["along stability", "1H 2H 3He 4He 6Li 7Li 9Be 10B 11B 12C 13C 14N 15N 16O 19F 20Ne 23Na 24Mg 27Al 28Si 31P 32S 40Ar 40Ca 48Ti 52Cr 56Fe"],
  alpha: ["alpha ladder", "4He 8Be 12C 16O 20Ne 24Mg 28Si 32S 36Ar 40Ca 44Ti 48Cr 52Fe 56Ni"],
};
const have = () => new Set(INDEX.map((e) => e[0]));
function tourIds(name) {
  if (PRESETS[name]) return PRESETS[name][1].split(" ").filter((id) => have().has(id));
  const iso = name.match(/^iso-(\d+)$/);
  if (iso) return INDEX.filter((e) => e[1] === +iso[1]).sort((a, b) => a[2] - b[2]).map((e) => e[0]);
  return name.split(",").map(canonical).filter(Boolean);
}
function canonical(alias) {
  const m = alias.trim().match(/^(\d+)-?([A-Za-z]+)$/) ?? alias.trim().match(/^([A-Za-z]+)-?(\d+)$/);
  if (!m) return undefined;
  const want = (/\d/.test(m[1]) ? m[1] + m[2] : m[2] + m[1]).toLowerCase();
  return INDEX.find((e) => e[0].toLowerCase() === want)?.[0];
}
// "morph to neighbour": one neutron more, else one proton more, else the next one that can be drawn
function neighbour(id) {
  const at = INDEX.findIndex((e) => e[0] === id);
  if (at < 0) return undefined;
  const [, z, n] = INDEX[at], near = (dz, dn) => INDEX.find((e) => e[1] === z + dz && e[2] === n + dn);
  return (near(0, 1) ?? near(1, 0) ?? near(1, 1) ?? INDEX[at + 1] ?? INDEX[at - 1])?.[0];
}
function say(text) { $("sub").textContent = text; }
async function show(query) {
  try {
    const from = query.get("from"), to = query.get("to");
    let ids, name = "";
    if (from || to) {
      const start = canonical(from || "4He");
      ids = [start, to ? canonical(to) : neighbour(start)];
      if (!ids[0] || !ids[1]) return say("No trefoils are known for " + (ids[0] ? to : from) + " yet.");
    } else {
      name = query.get("tour") || "light";
      ids = tourIds(name);
      if (ids.length === 1) ids = [ids[0], ids[0]];
      if (!ids.length) return say("Nothing to show in that tour yet.");
    }
    if (![...$("tour").options].some((o) => o.value === name) && name) $("tour").add(new Option(name, name));
    $("tour").value = name;
    await setTour(ids, name);
    if (query.has("t")) seek(+query.get("t") * total());
    if (query.get("play") === "0") setPlaying(false);
  } catch (e) { say(e.message); }
}
function setPlaying(on) { playing = on; $("play").textContent = on ? "pause" : "play"; }
function wire() {
  $("play").onclick = () => setPlaying(!playing);
  $("scrub").oninput = () => { setPlaying(false); const v = +$("scrub").value; seek(v * total()); };
  const stop = (d) => { const i = Math.round((T - HOLD / 2) / STEP) + d; seek(clamp(i, 0, tour.steps.length) * STEP + HOLD * 0.5); };
  $("prev").onclick = () => stop(-1);
  $("next").onclick = () => { if (playing && T % STEP < HOLD) seek(Math.floor(T / STEP) * STEP + HOLD); else stop(1); };
  $("tour").onchange = () => { if (!$("tour").value) return; history.replaceState(null, "", "?tour=" + $("tour").value); setPlaying(true); show(new URLSearchParams(location.search)); };
  $("go").onclick = () => { const q = new URLSearchParams({ from: $("from").value, to: $("to").value }); history.replaceState(null, "", "?" + q); setPlaying(true); show(q); };
  // one finger or the mouse turns the view; two fingers are the browser's own pinch zoom
  let at = null, fingers = new Set();
  canvas.onpointerdown = (e) => { fingers.add(e.pointerId); at = fingers.size === 1 ? [e.clientX, e.clientY] : null; };
  const up = (e) => { fingers.delete(e.pointerId); at = null; };
  addEventListener("pointerup", up); addEventListener("pointercancel", up);
  canvas.onpointermove = (e) => {
    if (!at) return;
    yaw += (e.clientX - at[0]) * 0.008; pitch += (e.clientY - at[1]) * 0.008; at = [e.clientX, e.clientY];
  };
  // once zoomed in, a finger pans the page again
  window.visualViewport?.addEventListener("resize", () => (canvas.style.touchAction = visualViewport.scale > 1.05 ? "auto" : "pinch-zoom"));
  addEventListener("keydown", (e) => { if (e.code === "Space" && e.target === document.body) { e.preventDefault(); setPlaying(!playing); } });
}

async function main() {
  if (!gfx) return say("This browser has WebGL turned off, so the animation cannot be drawn.");
  INDEX = await (await fetch("morph/data/index.json")).json();
  for (const e of INDEX) $("ids").append(new Option(e[0]));
  $("tour").add(new Option("(a single step)", ""));
  for (const [key, [label]] of Object.entries(PRESETS)) if (tourIds(key).length > 2) $("tour").add(new Option(label, key));
  const symbols = new Map();
  for (const e of INDEX) { const s = e[0].replace(/^\d+/, ""); symbols.set(e[1], [s, (symbols.get(e[1])?.[1] ?? 0) + 1]); }
  for (const [z, [s, n]] of [...symbols].sort((a, b) => a[0] - b[0])) if (n > 1) $("tour").add(new Option("isotopes of " + s + " (" + n + ")", "iso-" + z));
  wire();
  $("colour").value = gfx.colourMode; legend();
  $("colour").onchange = () => { gfx.setColourMode($("colour").value); legend(); loop?.invalidate(); };
  gfx.onrestore = () => { gfx.dirty = true; loop?.invalidate(); };
  const query = QS;
  await show(query);
  // ?record=1: no controls and no clock of its own; record.ts steps it frame by frame
  if (query.get("record") === "1") {
    document.body.classList.add("clean");
    window.step = (dt) => { advance(dt); frame(dt); };
  } else loop = TrefoilGL.loop({ canvas, animating: () => true, frame(dt, q) { advance(dt); frame(dt, q); } });
  window.morph = { stats, total, seek, tour: () => tour, at: knotsAt, gfx, get loop() { return loop; } };
}
main();
