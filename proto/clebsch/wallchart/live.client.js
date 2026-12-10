// The /live page: drawing (instanced WebGL2), controls and readouts. The simulation itself is live.sim.js
// (WebGPU compute with a JS twin, two models). OURS: artistic and approximate where the page says so.
"use strict";
// an element the page does not have (an older page with a newer script) is a detached stand-in, so that an optional control can
// never stop the page: the page and the scripts are read from disk at each request, so this is only a belt on top of braces
const spare = new Map();
const $ = (id) => document.getElementById(id) ?? (spare.get(id) ?? spare.set(id, document.createElement("input")).get(id));
const { nuc: NUC, paper: PAPER } = window.LIVE;
const QS = new URLSearchParams(location.search);

// ------------------------------------------------------------------ geometry (body frame), as in /morph
const R0 = 0.6, AA = 0.4, SW4 = SW * 4;
function trefoilLine(b, scale, N) {
  const P_ = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) {
    const f = (TAU * i) / N, r = R0 + AA * Math.cos(3 * f);
    P_[3 * i] = scale * r * Math.sin(2 * f); P_[3 * i + 1] = -scale * r * Math.cos(2 * f); P_[3 * i + 2] = scale * b * Math.sin(3 * f);
  }
  return P_;
}
// ------------------------------------------------------------------ drawing: the shared renderer
// trefoilgl.client.js (README "Fast 3D"): one instanced draw call, the flow colouring of SPEC section 8 as the default
// (?colour=kind: copper and silver), HDR where there is a display for it, and the frame-rate governor (never above
// 120 Hz, stepping down to a steady 12 fps). /live fills one row per knot each frame and draws; it adds a 2D overlay
// with the signs of the slow spin and the contacts, which the shared shader has no way to show.
const canvas = $("c"), TUBE = 1.15;
let gfx = null, loop = null;

// ------------------------------------------------------------------ camera
let yaw = 0.5, pitch = -0.95;
const cam = { fit: 1, w: 1, h: 1, scale: [1, 1], depth: 10, rot: [1, 0, 0, 0, 1, 0, 0, 0, 1] };
const ROT = new Float32Array(9);
function updateCamera(sys, w, h) {
  gfx.rotation(yaw, pitch, ROT); cam.rot = ROT;
  const R = cf.radius, fit = Math.min(w, h * 0.86) / 2 / (R + 0.45);
  cam.w = w; cam.h = h; cam.fit = fit; cam.scale = [fit / (w / 2), fit / (h / 2)]; cam.depth = R * 3 + 4;
}

// ------------------------------------------------------------------ the reference frame
// Tap a knot and the camera rides its rigid body: the centre and the full orientation of the knot (the spec model's
// synchronous turn about its own axis included: that is a rigid turn of the shape), so its lobes stand still on screen
// and everything else orbits, turns and travels round it. What stays moving is the surface flow of the shared shader
// (stripes, weather-like). The pose is taken from the rigid state of the knot, never from vertices, and low-passed lightly
// (FRAME_TAU), so noise does not shake the camera. Going in and out is a 0.5 s blend (slerp) from the camera's pose at that
// moment, so nothing jumps. The viewing distance is the same: the whole nucleus is framed, the knot at the centre.
const FRAME_TAU = 0.03, FRAME_BLEND = 0.5, TRAIL = 36;
const cf = {
  ref: -1, beta: 1, c: [0, 0, 0], q: [1, 0, 0, 0],                     // the camera frame's pose now (frame -> world)
  from: { c: [0, 0, 0], q: [1, 0, 0, 0] }, sm: { c: [0, 0, 0], q: [1, 0, 0, 0], ok: false },
  radius: 1, Rinv: new Float64Array(9), trails: null, head: 0, filled: 0, ownSpin: false,
};
const qconj = (q) => [q[0], -q[1], -q[2], -q[3]];
function qmulA(a, b) {
  return [a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3], a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
    a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1], a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0]];
}
function qslerp(a, b, u) {
  let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3], sg = 1;
  if (d < 0) { d = -d; sg = -1; }
  let ka = 1 - u, kb = u * sg;
  if (d < 0.9995) { const th = Math.acos(d), st = Math.sin(th); ka = Math.sin((1 - u) * th) / st; kb = sg * Math.sin(u * th) / st; }
  const q = [ka * a[0] + kb * b[0], ka * a[1] + kb * b[1], ka * a[2] + kb * b[2], ka * a[3] + kb * b[3]], n = Math.hypot(...q);
  return q.map((x) => x / n);
}
/** the knot's rigid orientation: R, with the synchronous spin unless "show its own spin" is on (then the spin is left out of the frame) */
function refOrientation(i) {
  const v = engine.view, g = SW4 * i + 4;
  if (cf.ownSpin || sys.model.kind === "ph") return [v[g], v[g + 1], v[g + 2], v[g + 3]];
  return drawnQ(v, i, [1, 0, 0, 0]).slice();
}
function centreOfMass(out) {
  const v = engine.view;
  let x = 0, y = 0, z = 0;
  for (let i = 0; i < sys.A; i++) { x += v[SW4 * i]; y += v[SW4 * i + 1]; z += v[SW4 * i + 2]; }
  out[0] = x / sys.A; out[1] = y / sys.A; out[2] = z / sys.A;
  return out;
}
const smooth01 = (u) => u * u * (3 - 2 * u);
function selectFrame(k, silent) {
  k = k >= 0 && k < sys.A ? k : -1;
  if (k === cf.ref) return;
  cf.from = { c: cf.c.slice(), q: cf.q.slice() };
  cf.beta = 0; cf.ref = k; cf.sm.ok = false; cf.head = cf.filled = 0;
  if (!silent) {
    const q = new URLSearchParams(location.search);
    if (k >= 0) q.set("frame", k); else q.delete("frame");
    if (cf.ownSpin) q.set("ownspin", "1"); else q.delete("ownspin");
    window.history.replaceState(null, "", location.pathname + (q.size ? "?" + q : ""));
  }
  for (const id of ["free", "ksel"]) $(id).style.display = k >= 0 ? "" : "none";
  $("frameinfo").textContent = k >= 0 ? "" : "frame: free camera (the centre of the nucleus)";
}
/** each frame: the pose of the camera frame, the blend, the framing radius, the trails */
function updateFrame(dtw) {
  const v = engine.view, cm = centreOfMass([0, 0, 0]);
  let tc = cm, tq = [1, 0, 0, 0];
  if (cf.ref >= 0) {
    const i = cf.ref, rc = [v[SW4 * i], v[SW4 * i + 1], v[SW4 * i + 2]], rq = refOrientation(i), sm = cf.sm;
    if (!sm.ok) { sm.c = rc; sm.q = rq; sm.ok = true; }
    else if (dtw > 0) { const a = 1 - Math.exp(-dtw / FRAME_TAU); sm.c = sm.c.map((x, c) => x + a * (rc[c] - x)); sm.q = qslerp(sm.q, rq, a); }
    tc = sm.c; tq = sm.q;
  }
  if (cf.beta < 1) {
    cf.beta = Math.min(1, cf.beta + dtw / FRAME_BLEND);
    const u = smooth01(cf.beta);
    cf.c = cf.from.c.map((x, c) => x + u * (tc[c] - x)); cf.q = qslerp(cf.from.q, tq, u);
  } else { cf.c = tc.slice(); cf.q = tq.slice(); }
  // Rinv: world -> frame, row-major
  const [w, x, y, z] = cf.q, R = cf.Rinv;   // transpose of the matrix of q
  R[0] = 1 - 2 * (y * y + z * z); R[3] = 2 * (x * y - w * z); R[6] = 2 * (x * z + w * y);
  R[1] = 2 * (x * y + w * z); R[4] = 1 - 2 * (x * x + z * z); R[7] = 2 * (y * z - w * x);
  R[2] = 2 * (x * z - w * y); R[5] = 2 * (y * z + w * x); R[8] = 1 - 2 * (x * x + y * y);
  // R as written is the matrix of q (columns are the frame's axes in the world); its transpose takes the world into the frame
  // framing radius: the farthest knot from the frame's centre (slowly followed, so the distance does not pump)
  let need = 0;
  for (let i = 0; i < sys.A; i++) need = Math.max(need, Math.hypot(v[SW4 * i] - cf.c[0], v[SW4 * i + 1] - cf.c[1], v[SW4 * i + 2] - cf.c[2]) + sys.parts[i].scale * 1.05);
  need = Math.max(need, 0.5);
  cf.radius = cf.radius === 1 ? need : cf.radius + (need - cf.radius) * (dtw > 0 ? 1 - Math.exp(-dtw / 0.25) : 0);
  // trails of the other knots' centres, in the frame's coordinates
  if (cf.ref >= 0 && cf.beta >= 1 && dtw > 0 && sys.A <= 40) {
    if (!cf.trails || cf.trails.length !== sys.A * TRAIL * 3) cf.trails = new Float32Array(sys.A * TRAIL * 3);
    const P = [0, 0, 0];
    for (let i = 0; i < sys.A; i++) { camPoint(v[SW4 * i], v[SW4 * i + 1], v[SW4 * i + 2], P); cf.trails.set(P, (i * TRAIL + cf.head) * 3); }
    cf.head = (cf.head + 1) % TRAIL; cf.filled = Math.min(TRAIL, cf.filled + 1);
  }
}
/** a world point in the camera frame (the rest of the view, yaw and pitch, is applied after this) */
function camPoint(x, y, z, out) {
  const R = cf.Rinv, dx = x - cf.c[0], dy = y - cf.c[1], dz = z - cf.c[2];
  // Rinv holds the matrix of q row-major: its transpose is the inverse
  out[0] = R[0] * dx + R[1] * dy + R[2] * dz; out[1] = R[3] * dx + R[4] * dy + R[5] * dz; out[2] = R[6] * dx + R[7] * dy + R[8] * dz;
  return out;
}
// GLSL's R * p with the array passed column-major (see /morph): x' = a0 x + a3 y + a6 z, ...
const toView = (p) => { const a = cam.rot; return [a[0] * p[0] + a[3] * p[1] + a[6] * p[2], a[1] * p[0] + a[4] * p[1] + a[7] * p[2], a[2] * p[0] + a[5] * p[1] + a[8] * p[2]]; };
const qrotJS = (q, v) => {
  const [w, x, y, z] = q, cx = y * v[2] - z * v[1] + w * v[0], cy = z * v[0] - x * v[2] + w * v[1], cz = x * v[1] - y * v[0] + w * v[2];
  return [v[0] + 2 * (y * cz - z * cy), v[1] + 2 * (z * cx - x * cz), v[2] + 2 * (x * cy - y * cx)];
};
const SAMPLE = 48, CP = [0, 0, 0];
let pickLine = null; // per kind: SAMPLE points of the centre line, body frame
function pickAt(sys, view, cx, cy, extra) {
  const rect = canvas.getBoundingClientRect();
  const nx = (2 * (cx - rect.left)) / rect.width - 1, ny = 1 - (2 * (cy - rect.top)) / rect.height;
  const ax = nx / cam.scale[0], ay = ny / cam.scale[1], k = 1 / (3 * cam.depth);
  const dir = [-ax * k, -ay * k, 1], dl = Math.hypot(...dir), org = [ax, ay, 0];
  let best = -1, bestZ = -Infinity;
  sys.parts.forEach((part, i) => {
    const pos = view.subarray(SW4 * i, SW4 * i + 3), q = drawnQ(view, i, QTMP), line = pickLine[part.kind];
    const thr = part.rt * TUBE * 1.9 + 0.05 + extra;
    for (let s = 0; s < SAMPLE; s++) {
      const l = qrotJS(q, [line[3 * s], line[3 * s + 1], line[3 * s + 2]]), v = toView(camPoint(pos[0] + l[0], pos[1] + l[1], pos[2] + l[2], CP));
      const rx = v[0] - org[0], ry = v[1] - org[1], rz = v[2], dd = (rx * dir[0] + ry * dir[1] + rz * dir[2]) / dl;
      const dist = Math.sqrt(Math.max(0, rx * rx + ry * ry + rz * rz - dd * dd));
      if (dist < thr && v[2] > bestZ) { bestZ = v[2]; best = i; }
    }
  });
  return best;
}
/** screen position (CSS px, page) of a knot's centre, for tests */
function screenOf(i) {
  const v = toView(camPoint(engine.view[SW4 * i], engine.view[SW4 * i + 1], engine.view[SW4 * i + 2], [0, 0, 0])), w = 1 - v[2] / (cam.depth * 3), rect = canvas.getBoundingClientRect();
  return [rect.left + ((v[0] * cam.scale[0]) / w / 2 + 0.5) * rect.width, rect.top + (0.5 - (v[1] * cam.scale[1]) / w / 2) * rect.height];
}

// ------------------------------------------------------------------ draw
/** the orientation as drawn: the spec model turns every knot at the synchronous spin rate about its own axis (SPEC H4) */
const QTMP = [1, 0, 0, 0];
function drawnQ(view, i, out) {
  const g = SW4 * i + 4, w = view[g], x = view[g + 1], y = view[g + 2], z = view[g + 3];
  if (sys.model.kind === "ph") { out[0] = w; out[1] = x; out[2] = y; out[3] = z; return out; }
  const a = 0.5 * sys.omegaS * simTime, c = Math.cos(a), s = Math.sin(a);
  out[0] = w * c - z * s; out[1] = x * c + y * s; out[2] = y * c - x * s; out[3] = z * c + w * s;
  return out;
}
const flash = new Float32Array(4096);
const IN = { zk: 0, wk: 0, R: null, scale: null, time: 0, pxPerUnit: 1, zInv: 1 };
function draw(sys, q) {
  const v = engine.view, [w, h] = gfx.fit(q.res);
  updateCamera(sys, w, h);
  // the scene in the camera frame: the centre of the nucleus (a kick gives the assembly momentum), or a knot's own frame
  gfx.reserve(sys.A);
  const cq = qconj(cf.q), P3 = [0, 0, 0];
  const a = gfx.inst, S = gfx.STRIDE, F = TrefoilGL.F, spinFull = sys.model.spinFull;
  for (let i = 0; i < sys.A; i++) {
    const o = i * S, g = SW4 * i, part = sys.parts[i], dq = drawnQ(v, i, QTMP);
    camPoint(v[g], v[g + 1], v[g + 2], P3);
    a[o + F.cx] = P3[0]; a[o + F.cy] = P3[1]; a[o + F.cz] = P3[2]; a[o + F.lam] = part.scale;
    const rq = qmulA(cq, dq);
    if (i === cf.ref) { cf.drawnQ = rq[0] < 0 ? rq.map((x) => -x) : rq; }
    a[o + F.qx] = rq[1]; a[o + F.qy] = rq[2]; a[o + F.qz] = rq[3]; a[o + F.qw] = rq[0];
    a[o + F.b] = part.b; a[o + F.rad] = part.rt * TUBE; a[o + F.env] = 0; a[o + F.phase] = 0;
    a[o + F.kind] = part.kind === "p" ? 0 : 1; a[o + F.glow] = flash[i];
    // lighter where the slow spin about the knot's own axis is fast (the shared shader adds the synchronous spin itself)
    a[o + F.speed] = Math.min(1, Math.abs(slowSpin(v, g)) / spinFull); a[o + F.spin] = 1; a[o + F.shade] = 1; a[o + 17] = a[o + 18] = a[o + 19] = 0;
  }
  gfx.count = sys.A; gfx.maxLam = sys.maxLam; gfx.avgRad = sys.avgRad; gfx.touch();
  gfx.begin([0, 0, 0, 0]);
  IN.R = cam.rot; IN.scale = cam.scale; IN.time = clock; IN.pxPerUnit = cam.fit; IN.zInv = Math.min(1, 3 / sys.R);
  IN.zk = 0.9 / cam.depth; IN.wk = 1 / (3 * cam.depth);
  gfx.draw(IN);
  gfx.end();
  overlay(sys, v);
}
/** slow spin rate about the knot's own axis: w . e3 */
const slowSpin = (v, g) => v[g + 12] * 2 * (v[g + 5] * v[g + 7] + v[g + 4] * v[g + 6]) + v[g + 13] * 2 * (v[g + 6] * v[g + 7] - v[g + 4] * v[g + 5]) + v[g + 14] * (1 - 2 * (v[g + 5] * v[g + 5] + v[g + 6] * v[g + 6]));
// 2D overlay: a dot at each knot (warm: it turns + about its own axis, cool: -, size = the rate) and a line between touching
// knots (green: they turn the same way, magenta: counter-rotating, gear-like)
const ov = $("ov"), octx = ov.getContext("2d");
function project(x, y, z, out) { camPoint(x, y, z, CPT); projCam(CPT[0], CPT[1], CPT[2], out); }
const CPT = [0, 0, 0];
function projCam(x, y, z, out) {
  const p = toView2(x, y, z), w = 1 - p[2] / (cam.depth * 3), r = ov.width;
  out[0] = ((p[0] * cam.scale[0]) / w / 2 + 0.5) * r; out[1] = (0.5 - (p[1] * cam.scale[1]) / w / 2) * ov.height;
}
const PT = [0, 0], PT2 = [0, 0], VW = [0, 0, 0];
function toView2(x, y, z) { const a = cam.rot; VW[0] = a[0] * x + a[3] * y + a[6] * z; VW[1] = a[1] * x + a[4] * y + a[7] * z; VW[2] = a[2] * x + a[5] * y + a[8] * z; return VW; }
function overlay(sys, v) {
  const dpr = Math.min(devicePixelRatio || 1, 2), cw = Math.round(canvas.clientWidth * dpr), ch = Math.round(canvas.clientHeight * dpr);
  if (ov.width !== cw || ov.height !== ch) { ov.width = cw; ov.height = ch; }
  octx.clearRect(0, 0, ov.width, ov.height);
  const pxU = cam.fit * ov.width / Math.max(1, cam.w);
  // trails of the others' centres in the reference frame: only when the picture is large (small = iconic: no fine detail)
  if (cf.ref >= 0 && cf.filled > 3 && cam.fit * cf.radius > 150 && cf.trails) {
    octx.lineWidth = Math.max(1, ov.width / 700); octx.lineCap = "round";
    for (let i = 0; i < sys.A; i++) {
      if (i === cf.ref) continue;
      octx.beginPath();
      let first = true, n = 0;
      for (let k = 0; k < cf.filled; k++) {
        const slot = (cf.head - cf.filled + k + TRAIL * 2) % TRAIL, o = (i * TRAIL + slot) * 3;
        projCam(cf.trails[o], cf.trails[o + 1], cf.trails[o + 2], PT);
        if (first) { octx.moveTo(PT[0], PT[1]); first = false; } else octx.lineTo(PT[0], PT[1]);
        n++;
      }
      octx.strokeStyle = sys.parts[i].kind === "p" ? "rgba(255,170,110,0.35)" : "rgba(130,180,255,0.35)";
      octx.stroke();
    }
  }
  if (cf.ref >= 0) {
    // the reference knot: a bold ring round its centre, readable at phone size, dark under-stroke for contrast
    const g = SW4 * cf.ref;
    project(v[g], v[g + 1], v[g + 2], PT);
    cf.ringXY = [PT[0] * canvas.clientWidth / ov.width, PT[1] * canvas.clientHeight / ov.height];
    const rr = Math.max(10, 1.25 * sys.parts[cf.ref].scale * pxU), lw0 = Math.max(2, ov.width / 220);
    for (const [w, col] of [[lw0 * 2.2, "rgba(0,0,0,0.55)"], [lw0, "rgba(255,236,140,0.97)"]]) { octx.lineWidth = w; octx.strokeStyle = col; octx.beginPath(); octx.arc(PT[0], PT[1], rr, 0, 6.2832); octx.stroke(); }
  }
  if (!$("links").checked) return;
  // the governor's resolution scale only changes the drawing buffer, not the picture: the overlay has its own size
  const scaleToOv = ov.width / Math.max(1, cam.w);
  const lw = Math.max(1, ov.width / 500);
  octx.lineWidth = lw; octx.lineCap = "round";
  const np = Math.min(sys.pairs.length, 500);
  for (let k = 0; k < np; k++) {
    const i = sys.pairs[k][0], j = sys.pairs[k][1], gi = SW4 * i, gj = SW4 * j;
    const ax = v[gi + 12], ay = v[gi + 13], az = v[gi + 14], bx = v[gj + 12], by = v[gj + 13], bz = v[gj + 14];
    const den = Math.sqrt(ax * ax + ay * ay + az * az) * Math.sqrt(bx * bx + by * by + bz * bz);
    if (den < 1e-9) continue;
    const c = (ax * bx + ay * by + az * bz) / den, a = clamp(den / (2 * sys.model.spinFull * sys.model.spinFull), 0.12, 0.9);
    project(v[gi], v[gi + 1], v[gi + 2], PT); project(v[gj], v[gj + 1], v[gj + 2], PT2);
    octx.strokeStyle = c >= 0 ? "rgba(60,230,110," + a + ")" : "rgba(255,70,220," + a + ")";
    octx.beginPath(); octx.moveTo(PT[0], PT[1]); octx.lineTo(PT2[0], PT2[1]); octx.stroke();
  }
  for (let i = 0; i < sys.A; i++) {
    const g = SW4 * i, sp = slowSpin(v, g) / sys.model.spinFull, m = Math.min(1, Math.abs(sp));
    if (m < 0.05) continue;
    project(v[g], v[g + 1], v[g + 2], PT);
    octx.fillStyle = sp > 0 ? "rgba(255,150,70,0.9)" : "rgba(90,210,255,0.9)";
    octx.beginPath(); octx.arc(PT[0], PT[1], lw * (1.5 + 3.5 * m), 0, 6.2832); octx.fill();
  }
}

// ------------------------------------------------------------------ the loop
// The page draws the latest state the worker sent and handles input; it never computes physics (live.worker.js).
let sys = null, engine = null, clock = 0, simTime = 0, playing = true, last = 0, kickCount = 0, relaxLeft = 1, worker = null, ready = false;
let modelId = "spec";
const stats = { fps: 0, frames: 0, steps: 0, engine: "", reason: "", knots: 0, replicas: 1, frameMs: 0, model: "", realtime: 1, kicks: 0, startLabel: "", relaxSource: "" };
const history = []; // [mean, sd, now] of the lockstep EMA over the replicas (or the one replica's value), per sample
function spinOf(i, view) { const g = SW4 * i; return view[g + 12] * 2 * (view[g + 5] * view[g + 7] + view[g + 4] * view[g + 6]) + view[g + 13] * 2 * (view[g + 6] * view[g + 7] - view[g + 4] * view[g + 5]) + view[g + 14] * (1 - 2 * (view[g + 5] ** 2 + view[g + 6] ** 2)); }
/** the sliders, sent to the worker when they change, and their meaning in the model's units next to them */
let sentCtrl = "";
function controls() {
  return { noise: +$("noise").value, damp: +$("damp").value, gear: +$("gear").value, kstr: +$("kstr").value, speed: +$("speed").value, playing, exag: +$("exag").value };
}
function syncControls() {
  const c = controls(), key = JSON.stringify(c), m = sys.model, sp = m.kind !== "ph";
  if (key === sentCtrl) return;
  sentCtrl = key; worker.postMessage({ type: "ctrl", c });
  const T = m.temp(c.noise), g = m.gamma(c.damp), gear = m.gear(c.gear);
  $("noise-v").textContent = sp ? "T " + T.toFixed(2) + " MeV" + (Math.abs(T - 2.42) < 0.2 ? " ≈ pocket bath" : "") : "T " + T.toFixed(2);
  $("damp-v").textContent = sp ? "γ " + g.toFixed(3) + " c/fm" : "γ " + g.toFixed(2);
  $("gear-v").textContent = gear > 0 ? (sp ? gear.toFixed(0) : gear.toFixed(1)) : "off";
  $("kstr-v").textContent = sp ? "Δv " + (m.kickV * c.kstr).toFixed(3) + " c" : "Δv " + (m.kickV * c.kstr).toFixed(1);
}
function kick(knot) {
  if (relaxLeft > 0 || sys.model.kind === "static") return;
  worker.postMessage({ type: "kick", knot });
  stats.kicks = ++kickCount;
  if (knot >= 0) flash[knot] = 1; else flash.fill(1, 0, sys.A);
  if (!playing) setPlaying(true);
}
/** one frame: the controls, the readouts, the picture (the governor decides how often and how sharp: q.res, q.lod) */
function frame(dtw, q) {
  const t0 = performance.now();
  syncControls();
  clock += dtw;
  updateFrame(dtw);
  for (let i = 0; i < sys.A; i++) flash[i] = Math.max(0, flash[i] - dtw * 1.6);
  gfx.lod = q.lod;
  const td = performance.now();
  draw(sys, q);
  if (stats.frames < 3) (stats.startup ??= {})["draw" + stats.frames] = Math.round(performance.now() - td);
  stats.frames++; stats.frameMs = performance.now() - t0;
  stats.fps = loop ? loop.stats.fps : stats.fps;
  if (stats.frames % 6 === 0) hud();
}
/** messages of the worker: the state to draw, and how the start went */
function onWorker(e) {
  const m = e.data;
  switch (m.type) {
    case "ready":
      engine.kind = m.engine; engine.R = m.replicas; stats.engine = m.engine; stats.reason = m.reason; stats.replicas = m.replicas;
      for (const r of m.engine === "WebGPU" ? [1, 64, 256, 1024] : [1, 4, 8]) $("reps").add(new Option(r === 1 ? "1" : r + " (ensemble)", String(r)));
      $("reps").value = String(m.replicas); ready = true;
      break;
    case "model": {
      modelId = m.id; sys.model = MODELS[m.id]; sys.omegaS = m.omegaS; sys.nC = m.nC; sys.pairs = m.pairs;
      engine.kind = m.engine; engine.R = m.replicas; stats.replicas = m.replicas; stats.model = m.id; stats.engine = m.engine; stats.reason = m.reason;
      $("model-sel").value = m.id; history.length = 0; simTime = 0; sentCtrl = ""; flash.fill(0);
      if (engine.obs.length !== 8 * m.replicas) engine.obs = new Float32Array(8 * m.replicas);
      relaxLeft = 0; $("exag").parentElement.style.display = m.id === "ansatz" ? "" : "none";
      caption();
      break;
    }
    case "progress":
      relaxLeft = m.frac >= 1 ? 0 : 1; $("prog").value = m.frac; $("proglabel").textContent = m.text ? m.text + " (" + Math.round(m.frac * 100) + "%)" : "";
      $("relaxbar").style.display = m.frac >= 1 || !m.text ? "none" : "block";
      break;
    case "relaxed":
      relaxLeft = 0; stats.startLabel = m.label; stats.relaxSource = m.source; $("startinfo").textContent = m.label; $("relaxbar").style.display = "none";
      break;
    case "state":
      if (m.seq !== undefined && m.seq < stepSeq) break;
      engine.view = m.view; if (m.obs.length === engine.obs.length || true) engine.obs = m.obs;
      simTime = m.simTime; stats.steps = m.steps; stats.realtime = m.realtime;
      if (m.seq !== undefined && stepWaiter) { const w = stepWaiter; stepWaiter = null; w(); }
      break;
    case "selfTest": { const w = testWaiters.get(m.id); if (w) { testWaiters.delete(m.id); w(m.result); } break; }
    case "error": $("msg").textContent = "The simulation stopped: " + m.message.split("\n")[0]; console.warn(m.message); window.liveError = m.message; break;
  }
}
let stepSeq = 0, stepWaiter = null;
const testWaiters = new Map();
// ------------------------------------------------------------------ readout and plot
function hud() {
  const o = engine.obs, R = engine.R, v = engine.view;
  let cs = 0, cs2 = 0;
  for (let r = 0; r < R; r++) { const c = o[8 * r + 2]; cs += c; cs2 += c * c; }
  const mean = cs / R, sd = Math.sqrt(Math.max(0, cs2 / R - mean * mean));
  if (stats.frames % 12 === 0) { history.push([mean, sd, o[1]]); if (history.length > 200) history.shift(); }
  stats.v = o[4]; stats.lockstep = o[1]; stats.lockstepEma = o[2]; stats.ke = o[0]; stats.ensembleMean = mean; stats.ensembleSd = sd; stats.simTime = simTime;
  const cls = (c) => (c > 0.05 ? "pos" : c < -0.05 ? "neg" : "");
  const sign = (c) => (c > 0.05 ? " co-rotating" : c < -0.05 ? " counter-rotating (gear-like)" : " no pattern");
  const spec = sys.model.kind !== "ph", rt = stats.realtime < 0.9 ? " · " + engine.kind + ": " + Math.round(stats.realtime * 100) + "% of real time" : "";
  $("read").innerHTML = "t = " + simTime.toFixed(1) + (spec ? " fm/c" : "") + " · KE = " + o[0].toFixed(spec ? 1 : 2) + (spec ? " MeV" : "") + (sys.model.kind === "ansatz" ? " · mode energy " + o[4].toFixed(2) + " MeV" : spec ? " · V = " + o[4].toFixed(0) + " MeV" : "") + " · mean |ω| = " + o[3].toFixed(spec ? 3 : 2) + (spec ? " c/fm" : "") + rt +
    "<br>lockstep C = <span class='" + cls(o[2]) + "'>" + (o[2] >= 0 ? "+" : "") + o[2].toFixed(2) + "</span>" + sign(o[2]) + " <span style='opacity:.6'>(now " + o[1].toFixed(2) + ")</span>" +
    (R > 1 ? "<br>" + R + " copies: C = " + mean.toFixed(2) + " ± " + sd.toFixed(2) : "");
  // how far the state is from his placement: rms of the centres (the centre of mass taken out) and the mean turn of the slow orientation
  {
    const vv = engine.view, A = sys.A, P0 = sys.parts;
    let cx = 0, cy = 0, cz = 0;
    for (let i = 0; i < A; i++) { cx += vv[SW4 * i] - P0[i].c[0]; cy += vv[SW4 * i + 1] - P0[i].c[1]; cz += vv[SW4 * i + 2] - P0[i].c[2]; }
    cx /= A; cy /= A; cz /= A;
    let s2 = 0, ang = 0;
    for (let i = 0; i < A; i++) {
      const g = SW4 * i;
      s2 += (vv[g] - P0[i].c[0] - cx) ** 2 + (vv[g + 1] - P0[i].c[1] - cy) ** 2 + (vv[g + 2] - P0[i].c[2] - cz) ** 2;
      const q0 = P0[i].q, d = Math.abs(vv[g + 4] * q0[0] + vv[g + 5] * q0[1] + vv[g + 6] * q0[2] + vv[g + 7] * q0[3]);   // |cos| of half the turn
      ang += 2 * Math.acos(Math.min(1, d));
    }
    stats.placementRms = Math.sqrt(s2 / A); stats.placementDeg = (ang / A) * 57.29578;
    $("placeinfo").textContent = "from his placement: rms " + stats.placementRms.toFixed(2) + " fm, mean turn " + stats.placementDeg.toFixed(0) + "° (centre of mass removed; spin not counted)";
  }
  const note = sys.model.kind === "ansatz" ? "motion drawn ×" + $("exag").value + " (true size: ×1)" : sys.model.kind === "static" ? "static: no ansatz modes for this nucleus yet; spin drawn" : "";
  $("modenote").textContent = note;
  if (cf.ref >= 0) $("frameinfo").textContent = "frame: knot " + cf.ref + " (" + (sys.parts[cf.ref].kind === "p" ? "proton" : "neutron") + "): the camera rides its body (" + (cf.ownSpin ? "its own spin shown" : "spin locked too") + "); flow on its surface keeps moving";
  drawPlot(o, R);
}
function drawPlot(o, R) {
  const c = $("plot"), g = c.getContext("2d"), W = c.width, H = c.height;
  g.clearRect(0, 0, W, H);
  g.font = "18px system-ui"; g.fillStyle = "#9fb0d8";
  g.fillText(R > 1 ? "lockstep C of " + R + " copies" : "lockstep C (EMA)", 8, 20);
  const Y = (c_) => 36 + (1 - (c_ + 1) / 2) * 120;
  g.strokeStyle = "#35406a"; g.lineWidth = 1; g.beginPath(); g.moveTo(0, Y(0)); g.lineTo(W, Y(0)); g.stroke();
  const x0 = 8, x1 = R > 1 ? W - 118 : W - 8;
  g.beginPath();
  history.forEach(([m, s], k) => { const x = x0 + (k / 199) * (x1 - x0); k ? g.lineTo(x, Y(clamp(m, -1, 1))) : g.moveTo(x, Y(clamp(m, -1, 1))); });
  g.strokeStyle = "#8fd1ff"; g.lineWidth = 2; g.stroke();
  if (R > 1) {
    g.beginPath();
    history.forEach(([m, s], k) => { const x = x0 + (k / 199) * (x1 - x0); k ? g.lineTo(x, Y(clamp(m + s, -1, 1))) : g.moveTo(x, Y(clamp(m + s, -1, 1))); });
    for (let k = history.length - 1; k >= 0; k--) { const [m, s] = history[k], x = x0 + (k / 199) * (x1 - x0); g.lineTo(x, Y(clamp(m - s, -1, 1))); }
    g.closePath(); g.fillStyle = "#8fd1ff44"; g.fill();
    // histogram of the copies, sideways, at the right
    const bins = new Float32Array(20);
    for (let r = 0; r < R; r++) bins[Math.min(19, Math.floor(((clamp(o[8 * r + 2], -1, 0.9999) + 1) / 2) * 20))]++;
    const mx = Math.max(...bins);
    g.fillStyle = "#ffb86b";
    bins.forEach((b, k) => { const y = Y(-1 + (k + 1) * 0.1), h = 120 / 20 - 1; g.fillRect(W - 8 - (b / mx) * 100, y, (b / mx) * 100, h); });
  } else {
    g.beginPath();
    history.forEach(([, , now], k) => { const x = x0 + (k / 199) * (x1 - x0); k ? g.lineTo(x, Y(clamp(now, -1, 1))) : g.moveTo(x, Y(clamp(now, -1, 1))); });
    g.strokeStyle = "#ffffff55"; g.lineWidth = 1; g.stroke();
  }
  g.fillStyle = "#7f8cb3"; g.font = "13px system-ui"; g.fillText("+1 co-rotate", 8, 50); g.fillText("−1 gears", 8, 168);
}
function caption() {
  const sup = (id) => id.replace(/^(\d+)/, "<sup>$1</sup>");
  $("title").innerHTML = sup(NUC.id);
  const m = sys.model;
  $("sub").textContent = "Z = " + NUC.Z + ", N = " + NUC.N + " · " + sys.A + " trefoils · " + (NUC.source === "paper" ? "paper's placement: " : "") + NUC.note.replace(/\s+/g, " ") + " · " + engine.kind +
    (engine.kind === "WebGPU" ? " compute" : engine.kind === "analytic" ? " (analytic: nothing integrated)" : " (JS)") + (engine.R > 1 ? " × " + engine.R : "");
  $("model").textContent = m.title; $("modeltext").textContent = m.label;
  document.title = NUC.id + " live · Chart of the Nuclides";
  stats.model = m.id;
}

// ------------------------------------------------------------------ controls
function setPlaying(on) { playing = on; $("play").textContent = on ? "pause" : "play"; sentCtrl = ""; }
function setReplicas(R) {
  history.length = 0; simTime = 0;
  worker.postMessage({ type: "setReplicas", R });
}
function setModel(id) { worker.postMessage({ type: "setModel", id }); }
function wire() {
  $("play").onclick = () => setPlaying(!playing);
  $("colour").onchange = () => { gfx.setColourMode($("colour").value); const q = new URLSearchParams(location.search); q.set("colour", gfx.colourMode); window.history.replaceState(null, "", "?" + q); loop?.invalidate(); };
  $("whatis").onclick = (e) => { e.preventDefault(); $("modeltext").style.display = $("modeltext").style.display === "block" ? "none" : "block"; };
  $("kall").onclick = () => kick(-1);

  $("free").onclick = () => selectFrame(-1);
  $("ksel").onclick = () => { if (cf.ref >= 0) kick(cf.ref); };
  $("ownspin").onchange = () => { cf.ownSpin = $("ownspin").checked; cf.sm.ok = false; cf.from = { c: cf.c.slice(), q: cf.q.slice() }; cf.beta = 0; const q = new URLSearchParams(location.search); if (cf.ownSpin) q.set("ownspin", "1"); else q.delete("ownspin"); window.history.replaceState(null, "", location.pathname + (q.size ? "?" + q : "")); };
  $("reset").onclick = () => { worker.postMessage({ type: "reset" }); history.length = 0; flash.fill(0); };
  $("reps").onchange = () => setReplicas(+$("reps").value);
  $("model-sel").onchange = () => setModel($("model-sel").value);
  $("nuc").onchange = () => { if ($("nuc").value) location.href = "/live/" + $("nuc").value + location.search; };
  $("go").onclick = () => { const v = $("other").value.trim(); if (v) location.href = "/live/" + encodeURIComponent(v) + location.search; };
  $("other").onkeydown = (e) => { if (e.key === "Enter") $("go").click(); };
  // one finger or the mouse orbits; a short tap on a knot makes it the reference frame (tap it again, or empty space, to
  // let go); a long press on a knot (about 0.45 s, no movement) or shift-click kicks it; two fingers are the browser's own pinch zoom
  const fingers = new Set();
  let at = null, moved = 0, t0 = 0, tn0 = 0, tx = 0, ty = 0, pressTimer = 0, consumed = false, touch = false;
  const pickHere = () => pickAt(sys, engine.view, tx, ty, touch ? 0.12 : 0.03);
  canvas.onpointerdown = (e) => {
    fingers.add(e.pointerId); at = fingers.size === 1 ? [e.clientX, e.clientY] : null; moved = 0; t0 = e.timeStamp; tn0 = performance.now(); tx = e.clientX; ty = e.clientY;
    touch = e.pointerType === "touch"; consumed = false; clearTimeout(pressTimer);
    // after 0.45 s, and after the frame has taken in the pointer moves that were already waiting (a busy page may hold them back)
    if (at) pressTimer = setTimeout(() => requestAnimationFrame(() => { if (at && moved < 8 && fingers.size === 1) { const hit = pickHere(); if (hit >= 0) { kick(hit); consumed = true; } } }), 450);
  };
  const up = (e) => {
    clearTimeout(pressTimer);
    const was = fingers.has(e.pointerId) && fingers.size === 1 && at && e.type === "pointerup";
    fingers.delete(e.pointerId);
    if (was && moved < 8 && !consumed && Math.min(e.timeStamp - t0, performance.now() - tn0) < 450) {   // the event's own time or the clock, whichever is shorter: a busy page may handle an event late, a synthetic one may carry no time
      const hit = pickHere();
      if (e.shiftKey && hit >= 0) kick(hit);
      else if (hit >= 0 && hit !== cf.ref) selectFrame(hit);
      else selectFrame(-1);
    }
    at = null;
  };
  addEventListener("pointerup", up); addEventListener("pointercancel", up);
  canvas.onpointermove = (e) => {
    if (!at) return;
    const dx = e.clientX - at[0], dy = e.clientY - at[1];
    moved += Math.abs(dx) + Math.abs(dy);
    if (moved >= 8) { yaw += dx * 0.008; pitch = clamp(pitch + dy * 0.008, -2.9, 0.2); }
    at = [e.clientX, e.clientY];
  };
  window.visualViewport?.addEventListener("resize", () => (canvas.style.touchAction = visualViewport.scale > 1.05 ? "auto" : "pinch-zoom"));
  addEventListener("keydown", (e) => { if (e.code === "Space" && e.target === document.body) { e.preventDefault(); setPlaying(!playing); } });
}

// the engine comparison runs in the worker too
let testId = 0;
const selfTest = (n = 200, temp = 0.3, model = modelId) => new Promise((ok) => { const id = ++testId; testWaiters.set(id, ok); worker.postMessage({ type: "selfTest", id, n, temp, model }); });

/** what the page needs of a nucleus before the worker has answered: the placement as given, drawn at once */
function lightSystem(nuc) {
  const T = nuc.trefoils, A = T.length;
  const mean = [0, 1, 2].map((i) => T.reduce((s, t) => s + t.centre[i], 0) / A);
  const parts = T.map((t) => ({ kind: t.kind, c: t.centre.map((x, i) => x - mean[i]), q: quatOf(t.frame), b: t.b_u, scale: t.scale_fm, rt: t.r_t_fm }));
  const view = new Float32Array(A * SW4);
  parts.forEach((p, i) => { view.set(p.c, i * SW4); view.set(p.q, i * SW4 + 4); });
  return { A, maxLam: Math.max(...parts.map((p) => p.scale)), avgRad: parts.reduce((x, p) => x + p.rt * TUBE, 0) / A, parts, view, pairs: neighbourLists(parts, DCUT, KMAX).pairs, nC: 0, model: MODELS.placeholder, omegaS: 0.4139485541661126, R: Math.max(...parts.map((p) => Math.hypot(...p.c) + p.scale * 1.05)) };
}

async function main() {
  try {
    sys = lightSystem(NUC);
    pickLine = {};
    for (const part of sys.parts) if (!pickLine[part.kind]) pickLine[part.kind] = trefoilLine(part.b, part.scale, SAMPLE);
    for (const id of PAPER) $("nuc").add(new Option(id, id, false, id === NUC.id));
    if (!PAPER.includes(NUC.id)) $("nuc").add(new Option(NUC.id, "", true, true), 0);
    $("nuc").value = PAPER.includes(NUC.id) ? NUC.id : "";
    $("l3d").href = NUC.source === "paper" ? "/3d/" + NUC.id + "/" : "/3d/zoo/nuc-" + NUC.Z + "-" + NUC.N + "/";
    for (const [id, m] of Object.entries(MODELS)) $("model-sel").add(new Option(m.title, id));
    const tg = performance.now();
    gfx = typeof TrefoilGL === "undefined" ? null : TrefoilGL.create(canvas, { preserve: QS.get("record") === "1", hdr: QS.get("record") === "1" ? "off" : QS.get("hdr") || "auto", colour: QS.get("colour") || "flow" });
    if (!gfx) { $("msg").textContent = "This browser has WebGL2 turned off, so the simulation cannot be drawn."; return; }
    gfx.setStyle("viewer");
    $("colour").value = gfx.colourMode;
    // the placement as given is on screen from the first frame; the worker brings the physics when it is ready
    stats.startup = { createRenderer: Math.round(performance.now() - tg) };
    engine = { kind: "…", R: 1, view: sys.view, obs: new Float32Array(8), busy: false };
    stats.knots = sys.A;
    for (const k of ["noise", "damp", "gear", "speed", "kstr"]) if (QS.has(k)) $(k).value = QS.get(k);
    if (QS.get("play") === "0") setPlaying(false);
    cf.ownSpin = QS.get("ownspin") === "1"; $("ownspin").checked = cf.ownSpin;
    selectFrame(QS.has("frame") ? +QS.get("frame") : -1, true);
    $("frameinfo").textContent = "frame: free camera (the centre of the nucleus)";
    worker = new Worker("/live.worker.js");
    worker.onmessage = onWorker;
    worker.onerror = (e) => { $("msg").textContent = "The simulation worker failed: " + e.message; window.liveError = e.message; };
    const record = QS.get("record") === "1";
    worker.postMessage({ type: "init", nuc: NUC, version: window.LIVE.version, qs: Object.fromEntries(QS), ctrl: controls(), manual: record });
    wire();
    if (record) {
      document.body.classList.add("clean");
      // no clock of its own: record-live.ts steps it frame by frame, and waits for the worker's answer before each picture
      window.step = async (dtw) => {
        yaw += dtw * 0.12; syncControls();
        const seq = ++stepSeq;
        await new Promise((ok) => { stepWaiter = ok; worker.postMessage({ type: "advance", dtw, seq }); });
        frame(dtw, { res: 1, lod: 1 });
      };
    } else {
      // the shared loop paces the frames (display rate up to 120 Hz) and steps the quality down when a frame runs late
      loop = TrefoilGL.loop({ canvas, animating: () => true, frame });
    }
    window.live = {
      stats, MODELS, selfTest, kick, setPlaying, kindConstants: () => null, note: (t) => ($("note").textContent = t),
      screenOf, P: () => null, sys: () => sys, engine: () => engine, relaxing: () => (ready ? relaxLeft : 1), camera: (y, p) => { yaw = y; pitch = p; },
      pick: (x, y, extra = 0.03) => pickAt(sys, engine.view, x, y, extra), worker: () => worker, loop: () => loop, gfx: () => gfx, selectFrame,
      frame: () => ({ ref: cf.ref, beta: cf.beta, radius: cf.radius, ownSpin: cf.ownSpin, q: cf.q.slice(), c: cf.c.slice() }),
      drawTime: () => IN.time,
      // the reference knot as the camera sees it: where it is on screen, and its orientation relative to the camera frame
      probe: (i) => { if (i === cf.ref && cf.ringXY && cf.drawnQ) { const r = canvas.getBoundingClientRect(); return { screen: [r.left + cf.ringXY[0], r.top + cf.ringXY[1]], q: cf.drawnQ, beta: cf.beta }; } const dq = drawnQ(engine.view, i, [1, 0, 0, 0]); let rq = qmulA(qconj(cf.q), dq.slice()); if (rq[0] < 0) rq = rq.map((x) => -x); return { screen: screenOf(i), q: rq, beta: cf.beta }; },
      knots: () => Array.from({ length: sys.A }, (_, i) => { const g = SW4 * i, v = engine.view; return { x: [v[g], v[g + 1], v[g + 2]], q: [...v.subarray(g + 4, g + 8)], w: [v[g + 12], v[g + 13], v[g + 14]], v: [v[g + 8], v[g + 9], v[g + 10]], phase: v[g + 3], spin: spinOf(i, v) }; }),
      get ready() { return ready; },
    };
  } catch (e) { $("msg").textContent = "The simulation could not start: " + e.message; console.warn(e); window.liveError = String(e.stack ?? e); }
}
main();
