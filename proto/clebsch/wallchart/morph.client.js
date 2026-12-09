// The /morph animation (page and data: morph.ts). OURS: artistic, approximate. Plain WebGL, no libraries.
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
function knotsAt(T) {
  const i = clamp(Math.floor(T / STEP), 0, tour.steps.length - 1), st = tour.steps[i];
  const u = clamp((T - i * STEP - HOLD) / MOVE, 0, 1);
  const knots = st.movers.map((m) => {
    const v = clamp((u - m.delay) / (1 - 0.3), 0, 1), s = smooth(v), arc = Math.sin(Math.PI * s);
    const a = m.a, b = m.b;
    const c = [0, 1, 2].map((k) => lerp(a.c[k], b.c[k], s) + m.bow[k] * arc);
    const turn = m.spin * s;
    const q = qmul(slerp(a.q, m.q1, s), [Math.cos(turn / 2), 0, 0, Math.sin(turn / 2)]);
    const size = m.flight === "in" ? smooth(clamp(v * 2.2, 0, 1)) : m.flight === "out" ? 1 - smooth(clamp((v - 0.55) / 0.45, 0, 1)) : 1;
    const kind = s < 0.5 ? a.kind : b.kind;
    const colour = [0, 1, 2].map((k) => lerp(COLOUR[a.kind][k], COLOUR[b.kind][k], smooth(clamp((v - 0.3) / 0.4, 0, 1))));
    // wobble envelope: zero (exactly) at both ends
    const env = v <= 0 || v >= 1 ? 0 : Math.sin(Math.PI * v) ** 2 * m.busy;
    return { c, M: matOf(q), b: lerp(a.b, b.b, s), scale: lerp(a.scale, b.scale, s), rt: lerp(a.rt, b.rt, s), size, colour, kind, env, phase: m.phase };
  }).filter((k) => k.size > 0.002);
  const R = lerp(radiusOf(st.A), radiusOf(st.B), smooth(u));
  return { i, u, st, knots, R };
}

// ------------------------------------------------------------------ geometry
const COARSE = 24;
let LOD = { n: 0, N: 0, M: 0 };
function lodFor(count) { return count <= 16 ? [240, 12] : count <= 64 ? [160, 8] : count <= 150 ? [110, 6] : [80, 5]; }
const shapeCache = new Map(); // N -> trig tables
function trig(N) {
  if (!shapeCache.has(N)) {
    const c = [];
    for (let m = 1; m <= 4; m++) c.push(Float32Array.from({ length: N }, (_, i) => Math.cos((m * TAU * i) / N)), Float32Array.from({ length: N }, (_, i) => Math.sin((m * TAU * i) / N)));
    shapeCache.set(N, c);
  }
  return shapeCache.get(N);
}
// coarse polyline of the undeformed centre line, world coordinates: the source of the Biot-Savart sums
function coarse(k) {
  const out = new Float32Array(COARSE * 3), M = k.M;
  for (let i = 0; i < COARSE; i++) {
    const f = (TAU * i) / COARSE, r = (R0 + AA * Math.cos(3 * f)) * k.scale;
    const x = r * Math.sin(2 * f), y = -r * Math.cos(2 * f), z = k.scale * k.b * Math.sin(3 * f);
    out[3 * i] = k.c[0] + M[0] * x + M[1] * y + M[2] * z;
    out[3 * i + 1] = k.c[1] + M[3] * x + M[4] * y + M[5] * z;
    out[3 * i + 2] = k.c[2] + M[6] * x + M[7] * y + M[8] * z;
  }
  return out;
}
// regularised Biot-Savart sum of one coarse loop at (x, y, z), added into out; no 1/4pi
function induce(P, x, y, z, core2, w, out) {
  for (let i = 0; i < COARSE; i++) {
    const a = 3 * i, b = 3 * ((i + 1) % COARSE);
    const dx = P[b] - P[a], dy = P[b + 1] - P[a + 1], dz = P[b + 2] - P[a + 2];
    const rx = x - (P[a] + P[b]) / 2, ry = y - (P[a + 1] + P[b + 1]) / 2, rz = z - (P[a + 2] + P[b + 2]) / 2;
    const s = rx * rx + ry * ry + rz * rz + core2, k = w / (s * Math.sqrt(s));
    out[0] += (dy * rz - dz * ry) * k; out[1] += (dz * rx - dx * rz) * k; out[2] += (dx * ry - dy * rx) * k;
  }
}
function neighbours(knots, reach) {
  return knots.map((a, i) => {
    const near = [];
    for (let j = 0; j < knots.length; j++) if (j !== i) { const s = d2(a.c, knots[j].c); if (s < reach * reach) near.push([s, j]); }
    return near.sort((p, q) => p[0] - q[0]).slice(0, 8).map((p) => p[1]);
  });
}

// fills P (N x 3, world): exact trefoil plus the in-flight deformation
function centreline(k, N, time, P, others) {
  const T = trig(N), M = k.M, lam = k.scale, b = k.b, e = k.env;
  let pull = null;
  if (e > 0 && others.length) {
    pull = new Float32Array(COARSE * 3);
    const v = [0, 0, 0], own = k.coarse;
    for (let i = 0; i < COARSE; i++) {
      v[0] = v[1] = v[2] = 0;
      for (const o of others) induce(o.coarse, own[3 * i], own[3 * i + 1], own[3 * i + 2], 0.12, o.size, v);
      const n = Math.hypot(v[0], v[1], v[2]), g = n > 0 ? (0.26 * Math.tanh(n / 3)) / n : 0;
      pull[3 * i] = v[0] * g * e; pull[3 * i + 1] = v[1] * g * e; pull[3 * i + 2] = v[2] * g * e;
    }
  }
  for (let i = 0; i < N; i++) {
    const c1 = T[0][i], s1 = T[1][i], c2 = T[2][i], s2 = T[3][i], c3 = T[4][i], s3 = T[5][i];
    const r = R0 + AA * c3, rd = -3 * AA * s3, rdd = -9 * AA * c3;
    let x = r * s2, y = -r * c2, z = b * s3;
    if (e > 0) {
      const dx = rd * s2 + 2 * r * c2, dy = -rd * c2 + 2 * r * s2, dz = 3 * b * c3;
      const ax = rdd * s2 + 4 * rd * c2 - 4 * r * s2, ay = -rdd * c2 + 4 * rd * s2 + 4 * r * c2, az = -9 * b * s3;
      // continuous normal frame of the curve: n1 = z x t, n2 = t x n1 (t is never along z)
      const sp = Math.hypot(dx, dy, dz), tx = dx / sp, ty = dy / sp, tz = dz / sp;
      const h = Math.hypot(tx, ty), ux = -ty / h, uy = tx / h;
      const wx = -tz * uy, wy = tz * ux, wz = tx * uy - ty * ux;
      // Kelvin waves: helical, running along the filament, faster for shorter waves
      let a = 0, bb = 0;
      const f = (TAU * i) / N;
      for (const [m, amp, om] of [[5, 0.09, 3.1], [8, 0.05, -7.4], [13, 0.024, 14]]) {
        const p = m * f - om * time + k.phase * m;
        a += amp * Math.cos(p); bb += amp * Math.sin(p);
      }
      // a slow low mode makes the whole knot breathe and twist
      a += 0.08 * Math.sin(2 * f - 2.1 * time + k.phase);
      // local induction: velocity = curvature x binormal = (r' x r'') / |r'|^3
      const lia = (0.045 * (1 + Math.sin(2.7 * time + k.phase))) / (sp * sp * sp);
      x += e * (a * ux + bb * wx + lia * (dy * az - dz * ay));
      y += e * (a * uy + bb * wy + lia * (dz * ax - dx * az));
      z += e * (bb * wz + lia * (dx * ay - dy * ax));
    }
    x *= lam; y *= lam; z *= lam;
    let px = k.c[0] + M[0] * x + M[1] * y + M[2] * z, py = k.c[1] + M[3] * x + M[4] * y + M[5] * z, pz = k.c[2] + M[6] * x + M[7] * y + M[8] * z;
    if (pull) {
      const s = (i * COARSE) / N, j = Math.floor(s), t = s - j, j1 = (j + 1) % COARSE;
      px += pull[3 * j] * (1 - t) + pull[3 * j1] * t; py += pull[3 * j + 1] * (1 - t) + pull[3 * j1 + 1] * t; pz += pull[3 * j + 2] * (1 - t) + pull[3 * j1 + 2] * t;
    }
    P[3 * i] = px; P[3 * i + 1] = py; P[3 * i + 2] = pz;
  }
}

// a tube round P: vertices are position(3) normal(3) along(1) around(1)
function tube(P, N, M, radius, V, circle) {
  let ux = 0, uy = 0, uz = 0, o = 0, first = null;
  const frames = new Float32Array(N * 6);
  for (let i = 0; i < N; i++) {
    const a = 3 * ((i + N - 1) % N), b = 3 * ((i + 1) % N);
    let tx = P[b] - P[a], ty = P[b + 1] - P[a + 1], tz = P[b + 2] - P[a + 2];
    let n = Math.hypot(tx, ty, tz); tx /= n; ty /= n; tz /= n;
    if (i === 0) { if (Math.abs(tz) < 0.9) { ux = ty; uy = -tx; uz = 0; } else { ux = 0; uy = tz; uz = -ty; } }
    const d = ux * tx + uy * ty + uz * tz;
    ux -= d * tx; uy -= d * ty; uz -= d * tz;
    n = Math.hypot(ux, uy, uz); ux /= n; uy /= n; uz /= n;
    if (!first) first = [ux, uy, uz, tx, ty, tz];
    frames.set([ux, uy, uz, ty * uz - tz * uy, tz * ux - tx * uz, tx * uy - ty * ux], 6 * i);
  }
  // spread the leftover twist of the parallel transport along the loop so the seam closes
  const [fx, fy, fz, tx, ty, tz] = first;
  const d = ux * tx + uy * ty + uz * tz;
  let lx = ux - d * tx, ly = uy - d * ty, lz = uz - d * tz;
  const n = Math.hypot(lx, ly, lz); lx /= n; ly /= n; lz /= n;
  const twist = Math.atan2((ly * fz - lz * fy) * tx + (lz * fx - lx * fz) * ty + (lx * fy - ly * fx) * tz, lx * fx + ly * fy + lz * fz);
  for (let i = 0; i < N; i++) {
    const ct = Math.cos((twist * i) / N), st = Math.sin((twist * i) / N);
    for (let j = 0; j <= M; j++) {
      const c = circle[2 * j] * ct - circle[2 * j + 1] * st, s = circle[2 * j + 1] * ct + circle[2 * j] * st;
      const nx = frames[6 * i] * c + frames[6 * i + 3] * s, ny = frames[6 * i + 1] * c + frames[6 * i + 4] * s, nz = frames[6 * i + 2] * c + frames[6 * i + 5] * s;
      V[o] = P[3 * i] + nx * radius; V[o + 1] = P[3 * i + 1] + ny * radius; V[o + 2] = P[3 * i + 2] + nz * radius;
      V[o + 3] = nx; V[o + 4] = ny; V[o + 5] = nz; V[o + 6] = i / N; V[o + 7] = j / M; o += 8;
    }
  }
  // ring N repeats ring 0 with along = 1, so the bands do not run backwards over the last segment
  V.copyWithin(o, 0, (M + 1) * 8);
  for (let j = 0; j <= M; j++) V[o + 8 * j + 6] = 1;
}

// ------------------------------------------------------------------ WebGL
const canvas = $("c");
const gl = canvas.getContext("webgl", { alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
function program(vs, fs) {
  const p = gl.createProgram();
  for (const [type, src] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
    const s = gl.createShader(type);
    gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    gl.attachShader(p, s);
  }
  gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
  return p;
}
let G = null;
function setup() {
  const view = "uniform mat3 R; uniform vec2 scale; uniform float depth;" +
    "vec4 project(vec3 p){ vec3 q = R * p; float w = 1.0 - q.z / (depth * 3.0); return vec4(q.xy * scale, -q.z / depth * 0.9 * w, w); }";
  const tubes = program(view + "attribute vec3 p, n; attribute vec2 uv; varying vec3 N; varying vec2 U; varying float z;" +
    "void main(){ N = R * n; U = uv; z = (R * p).z / depth; gl_Position = project(p); }",
    "precision mediump float; uniform vec3 colour; uniform float time, glow; varying vec3 N; varying vec2 U; varying float z;" +
    "void main(){ vec3 n = normalize(N); vec3 L = normalize(vec3(-0.5, 0.6, 0.65)); float diff = max(dot(n, L), 0.0);" +
    "float spec = pow(max(dot(n, normalize(L + vec3(0.0, 0.0, 1.0))), 0.0), 48.0); float rim = pow(1.0 - abs(n.z), 2.5);" +
    // helical bands that creep along and round the core: the twist of the vortex
    "float w = sin(6.2831853 * (U.y * 2.0 + U.x * 24.0) - time * 5.0); float band = 0.86 + 0.14 * smoothstep(-0.3, 0.9, w);" +
    "float streak = pow(0.5 + 0.5 * sin(6.2831853 * (U.x * 3.0) - time * 2.2), 10.0);" +
    "vec3 c = colour * (0.24 + 0.72 * diff) * band + vec3(0.4 * spec) + colour * rim * (0.45 + glow) + colour * streak * (0.18 + 0.5 * glow);" +
    "gl_FragColor = vec4(c * clamp(0.86 + z * 0.3, 0.55, 1.15), 1.0); }");
  const lines = program(view + "attribute vec3 p; attribute float a; varying float A; void main(){ A = a; gl_Position = project(p); }",
    "precision mediump float; varying float A; void main(){ gl_FragColor = vec4(vec3(0.35, 0.75, 1.0) * A, 0.0); }");
  G = {
    tubes, lines,
    t: { p: gl.getAttribLocation(tubes, "p"), n: gl.getAttribLocation(tubes, "n"), uv: gl.getAttribLocation(tubes, "uv") },
    l: { p: gl.getAttribLocation(lines, "p"), a: gl.getAttribLocation(lines, "a") },
    u: Object.fromEntries(["R", "scale", "depth", "colour", "time", "glow"].map((n) => [n, gl.getUniformLocation(tubes, n)])),
    v: Object.fromEntries(["R", "scale", "depth"].map((n) => [n, gl.getUniformLocation(lines, n)])),
    vbo: gl.createBuffer(), ibo: gl.createBuffer(), lbo: gl.createBuffer(),
  };
}
function mesh(count) {
  const [N, M] = lodFor(count);
  if (LOD.N === N && LOD.M === M) return LOD;
  const idx = new Uint16Array(N * M * 6);
  let o = 0;
  for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) {
    const a = i * (M + 1) + j, c = a + M + 1;
    idx.set([a, c, a + 1, a + 1, c, c + 1], o); o += 6;
  }
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, G.ibo); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, idx, gl.STATIC_DRAW);
  const circle = new Float32Array((M + 1) * 2);
  for (let j = 0; j <= M; j++) circle.set([Math.cos((TAU * j) / M), Math.sin((TAU * j) / M)], 2 * j);
  return (LOD = { N, M, count: idx.length, circle, P: new Float32Array(N * 3), V: new Float32Array((N + 1) * (M + 1) * 8) });
}

// ------------------------------------------------------------------ tracers: particles in the filaments' flow
const TRAIL = 11;
let tracers = [];
const rand = rng(99);
function seedTracer(t, knots) {
  const k = knots[Math.floor(rand() * knots.length)], j = Math.floor(rand() * COARSE) * 3;
  const r = k.scale * (0.1 + 0.3 * rand());
  const x = k.coarse[j] + (rand() - 0.5) * 2 * r, y = k.coarse[j + 1] + (rand() - 0.5) * 2 * r, z = k.coarse[j + 2] + (rand() - 0.5) * 2 * r;
  t.x = [x, y, z];
  t.trail = [];
  t.life = t.span = 0.8 + rand() * 1.8;
}
function stepTracers(knots, dt) {
  const want = knots.length <= 64 ? 700 : 400;
  while (tracers.length < want) tracers.push({ life: rand() * -1 });
  tracers.length = want;
  const v = [0, 0, 0];
  for (const t of tracers) {
    t.life -= dt;
    if (t.life <= 0) seedTracer(t, knots);
    const [x, y, z] = t.x;
    v[0] = v[1] = v[2] = 0;
    for (const k of knots) {
      const dx = x - k.c[0], dy = y - k.c[1], dz = z - k.c[2];
      if (dx * dx + dy * dy + dz * dz < 4.5) induce(k.coarse, x, y, z, 0.03, k.size * (0.75 + 1.3 * k.env), v);
    }
    const g = 0.09, n = Math.hypot(v[0], v[1], v[2]) * g, cap = n > 1.4 ? 1.4 / n : 1;
    t.x = [x + v[0] * g * cap * dt, y + v[1] * g * cap * dt, z + v[2] * g * cap * dt];
    t.trail.push(t.x);
    if (t.trail.length > TRAIL) t.trail.shift();
  }
}
const lineData = new Float32Array(700 * (TRAIL - 1) * 2 * 4);
function drawTracers() {
  let o = 0;
  for (const t of tracers) {
    if (!t.trail) continue;
    const fade = Math.min(1, t.life * 3, (t.span - t.life) * 3) * 0.85;
    for (let i = 0; i + 1 < t.trail.length; i++) for (const k of [i, i + 1]) {
      lineData[o++] = t.trail[k][0]; lineData[o++] = t.trail[k][1]; lineData[o++] = t.trail[k][2]; lineData[o++] = (fade * (k + 1)) / t.trail.length;
    }
  }
  gl.useProgram(G.lines);
  gl.bindBuffer(gl.ARRAY_BUFFER, G.lbo); gl.bufferData(gl.ARRAY_BUFFER, lineData.subarray(0, o), gl.DYNAMIC_DRAW);
  gl.enableVertexAttribArray(G.l.p); gl.vertexAttribPointer(G.l.p, 3, gl.FLOAT, false, 16, 0);
  gl.enableVertexAttribArray(G.l.a); gl.vertexAttribPointer(G.l.a, 1, gl.FLOAT, false, 16, 12);
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false);
  gl.drawArrays(gl.LINES, 0, o / 4);
  gl.disable(gl.BLEND); gl.depthMask(true);
}

// ------------------------------------------------------------------ frame
let T = 0, clock = 0, playing = true, yaw = 0.5, pitch = -0.95, drift = 0, shownStep = -1;
const stats = { frames: 0, ms: 0, knots: 0, wobble: 0 };
function frame(dt) {
  if (!tour.steps.length) return;
  const started = performance.now();
  const { i, u, st, knots, R } = knotsAt(T);
  caption(i, u, st);
  const w = Math.round(canvas.clientWidth * Math.min(devicePixelRatio, 2)), h = Math.round(canvas.clientHeight * Math.min(devicePixelRatio, 2));
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.enable(gl.DEPTH_TEST);
  const a = yaw + drift, cy = Math.cos(a), sy = Math.sin(a), cp = Math.cos(pitch), sp = Math.sin(pitch);
  const rot = [cy, cp * sy, sp * sy, -sy, cp * cy, sp * cy, 0, -sp, cp];
  // keep the title and the notes clear of a small nucleus
  const fit = Math.min(w, h * 0.8) / 2 / (R + 0.2), scale = [fit / (w / 2), fit / (h / 2)], depth = R * 3 + 4;
  for (const k of knots) k.coarse = coarse(k);
  const near = neighbours(knots, 3.2);
  const lod = mesh(st.movers.length);
  gl.useProgram(G.tubes);
  gl.uniformMatrix3fv(G.u.R, false, rot); gl.uniform2f(G.u.scale, ...scale); gl.uniform1f(G.u.depth, depth); gl.uniform1f(G.u.time, clock);
  gl.bindBuffer(gl.ARRAY_BUFFER, G.vbo); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, G.ibo);
  for (const [name, size, off] of [["p", 3, 0], ["n", 3, 12], ["uv", 2, 24]]) { gl.enableVertexAttribArray(G.t[name]); gl.vertexAttribPointer(G.t[name], size, gl.FLOAT, false, 32, off); }
  let wobble = 0;
  knots.forEach((k, j) => {
    centreline(k, lod.N, clock, lod.P, near[j].map((n) => knots[n]));
    tube(lod.P, lod.N, lod.M, k.rt * TUBE * k.size, lod.V, lod.circle);
    gl.bufferData(gl.ARRAY_BUFFER, lod.V, gl.DYNAMIC_DRAW);
    gl.uniform3fv(G.u.colour, k.colour); gl.uniform1f(G.u.glow, 0.5 * k.env);
    gl.drawElements(gl.TRIANGLES, lod.count, gl.UNSIGNED_SHORT, 0);
    wobble = Math.max(wobble, k.env);
  });
  for (const name of ["n", "uv"]) gl.disableVertexAttribArray(G.t[name]);
  if ($("flow").checked) {
    if (dt > 0) stepTracers(knots, Math.min(dt, 0.05));
    gl.useProgram(G.lines);
    gl.uniformMatrix3fv(G.v.R, false, rot); gl.uniform2f(G.v.scale, ...scale); gl.uniform1f(G.v.depth, depth);
    drawTracers();
  }
  stats.frames++; stats.ms = performance.now() - started; stats.knots = knots.length; stats.wobble = wobble; stats.T = T;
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
function seek(t) {
  T = clamp(t, 0, total());
  tracers = [];
  shownStep = -1;
  $("scrub").value = T / total();
}
function advance(dt) {
  clock += dt;
  drift += dt * 0.16;
  if (playing) {
    T += dt * +$("speed").value;
    if (T >= total()) { T = 0; tracers = []; }
    $("scrub").value = T / total();
  }
}
let last = 0;
function loop(now) {
  const dt = last ? Math.min((now - last) / 1000, 0.06) : 0;
  last = now;
  advance(dt);
  frame(dt);
  requestAnimationFrame(loop);
}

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
  if (!gl) return say("This browser has WebGL turned off, so the animation cannot be drawn.");
  setup();
  INDEX = await (await fetch("morph/data/index.json")).json();
  for (const e of INDEX) $("ids").append(new Option(e[0]));
  $("tour").add(new Option("(a single step)", ""));
  for (const [key, [label]] of Object.entries(PRESETS)) if (tourIds(key).length > 2) $("tour").add(new Option(label, key));
  const symbols = new Map();
  for (const e of INDEX) { const s = e[0].replace(/^\d+/, ""); symbols.set(e[1], [s, (symbols.get(e[1])?.[1] ?? 0) + 1]); }
  for (const [z, [s, n]] of [...symbols].sort((a, b) => a[0] - b[0])) if (n > 1) $("tour").add(new Option("isotopes of " + s + " (" + n + ")", "iso-" + z));
  wire();
  const query = new URLSearchParams(location.search);
  await show(query);
  // ?record=1: no controls and no clock of its own; record.ts steps it frame by frame
  if (query.get("record") === "1") {
    document.body.classList.add("clean");
    window.step = (dt) => { advance(dt); frame(dt); };
  } else requestAnimationFrame(loop);
  window.morph = { stats, total, seek, tour: () => tour, at: knotsAt, line: centreline };
}
main();
