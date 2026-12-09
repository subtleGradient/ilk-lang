// The /live page: drawing (instanced WebGL2), controls and readouts. The simulation itself is live.sim.js
// (WebGPU compute with a JS twin, two models). OURS: artistic and approximate where the page says so.
"use strict";
const $ = (id) => document.getElementById(id);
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
// tube round a closed centre line; vertices: position(3) normal(3) along(1) around(1); the seam closes (parallel transport, twist spread)
function tubeMesh(Pt, N, M, radius) {
  const V = new Float32Array((N + 1) * (M + 1) * 8), frames = new Float32Array(N * 6), circle = [];
  for (let j = 0; j <= M; j++) circle.push(Math.cos((TAU * j) / M), Math.sin((TAU * j) / M));
  let ux = 0, uy = 0, uz = 0, first = null;
  for (let i = 0; i < N; i++) {
    const a = 3 * ((i + N - 1) % N), b = 3 * ((i + 1) % N);
    let tx = Pt[b] - Pt[a], ty = Pt[b + 1] - Pt[a + 1], tz = Pt[b + 2] - Pt[a + 2];
    let n = Math.hypot(tx, ty, tz); tx /= n; ty /= n; tz /= n;
    if (i === 0) { if (Math.abs(tz) < 0.9) { ux = ty; uy = -tx; uz = 0; } else { ux = 0; uy = tz; uz = -ty; } }
    const d = ux * tx + uy * ty + uz * tz;
    ux -= d * tx; uy -= d * ty; uz -= d * tz;
    n = Math.hypot(ux, uy, uz); ux /= n; uy /= n; uz /= n;
    if (!first) first = [ux, uy, uz, tx, ty, tz];
    frames.set([ux, uy, uz, ty * uz - tz * uy, tz * ux - tx * uz, tx * uy - ty * ux], 6 * i);
  }
  const [fx, fy, fz, tx, ty, tz] = first, d = ux * tx + uy * ty + uz * tz;
  let lx = ux - d * tx, ly = uy - d * ty, lz = uz - d * tz;
  const nl = Math.hypot(lx, ly, lz); lx /= nl; ly /= nl; lz /= nl;
  const twist = Math.atan2((ly * fz - lz * fy) * tx + (lz * fx - lx * fz) * ty + (lx * fy - ly * fx) * tz, lx * fx + ly * fy + lz * fz);
  let o = 0;
  for (let i = 0; i <= N; i++) {
    const k = i % N, ct = Math.cos((twist * k) / N), st = Math.sin((twist * k) / N);
    for (let j = 0; j <= M; j++) {
      const c = circle[2 * j] * ct - circle[2 * j + 1] * st, s = circle[2 * j + 1] * ct + circle[2 * j] * st;
      const nx = frames[6 * k] * c + frames[6 * k + 3] * s, ny = frames[6 * k + 1] * c + frames[6 * k + 4] * s, nz = frames[6 * k + 2] * c + frames[6 * k + 5] * s;
      V[o] = Pt[3 * k] + nx * radius; V[o + 1] = Pt[3 * k + 1] + ny * radius; V[o + 2] = Pt[3 * k + 2] + nz * radius;
      V[o + 3] = nx; V[o + 4] = ny; V[o + 5] = nz; V[o + 6] = i / N; V[o + 7] = j / M; o += 8;
    }
  }
  const idx = new Uint16Array(N * M * 6);
  o = 0;
  for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) { const a = i * (M + 1) + j, c = a + M + 1; idx.set([a, c, a + 1, a + 1, c, c + 1], o); o += 6; }
  return { V, idx };
}

// ------------------------------------------------------------------ WebGL2 drawing: one instanced mesh per kind
const canvas = $("c");
let gl = null, GLX = null;
const TUBE = 1.15, COLOUR = { p: [0.93, 0.55, 0.27], n: [0.5, 0.68, 0.93] };
function program(vs, fs) {
  const p = gl.createProgram();
  for (const [type, src] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
    const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    gl.attachShader(p, s);
  }
  gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
  return p;
}
const VIEW = "uniform mat3 R; uniform vec2 scale; uniform float depth; uniform vec3 cen;" +
  "vec4 project(vec3 p){ vec3 q = R * (p - cen); float w = 1.0 - q.z / (depth * 3.0); return vec4(q.xy * scale, -q.z / depth * 0.9 * w, w); }";
function setupGL(sys) {
  gl = canvas.getContext("webgl2", { alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
  if (!gl) return false;
  const tubes = program("#version 300 es\n" + VIEW + `
    in vec3 aP; in vec3 aN; in vec2 aUV; in vec4 iPos; in vec4 iQ; in vec4 iS;
    out vec3 N; out vec2 U; out float z; out vec4 S;
    vec3 qrot(vec4 q, vec3 v){ vec3 u = q.yzw; return v + 2.0 * cross(u, cross(u, v) + q.x * v); }
    void main(){ vec3 p = iPos.xyz + qrot(iQ, aP * iPos.w); N = R * qrot(iQ, aN); U = aUV; S = iS; z = (R * (p - cen)).z / depth; gl_Position = project(p); }`,
  `#version 300 es
    precision mediump float; uniform vec3 colour; uniform float time; in vec3 N; in vec2 U; in float z; in vec4 S; out vec4 o;
    void main(){ vec3 n = normalize(N); vec3 L = normalize(vec3(-0.5, 0.6, 0.65)); float diff = max(dot(n, L), 0.0);
      float spec = pow(max(dot(n, normalize(L + vec3(0.0, 0.0, 1.0))), 0.0), 48.0); float rim = pow(1.0 - abs(n.z), 2.5);
      // six beads that slide along the tube at the spin rate (S.y = spin phase), and one fixed white mark that turns with the body
      float along = fract(U.x - S.y * 0.0795775);
      float bead = smoothstep(0.06, 0.015, abs(fract(along * 6.0) - 0.5));
      float mark = smoothstep(0.02, 0.0, min(U.x, 1.0 - U.x));
      vec3 tint = S.x > 0.0 ? vec3(1.0, 0.35, 0.1) : vec3(0.1, 0.75, 1.0);
      float amt = clamp(abs(S.x), 0.0, 1.0);
      vec3 c = colour * (0.24 + 0.72 * diff) + vec3(0.4 * spec) + colour * rim * 0.45;
      c = mix(c, c * 0.45 + tint * (0.35 + 0.55 * diff), 0.65 * amt);
      c += tint * rim * amt * 0.8 + S.z * vec3(0.9, 0.9, 0.7);
      c = mix(c, vec3(1.0, 0.97, 0.85), clamp(bead * 0.85 + mark, 0.0, 1.0));
      o = vec4(c * clamp(0.86 + z * 0.3, 0.55, 1.15), 1.0); }`);
  const lines = program("#version 300 es\n" + VIEW + "in vec3 aP; in vec3 aC; out vec3 C; void main(){ C = aC; gl_Position = project(aP); }",
    "#version 300 es\nprecision mediump float; in vec3 C; out vec4 o; void main(){ o = vec4(C, 0.0); }");
  const [N, M] = sys.A <= 16 ? [200, 10] : sys.A <= 64 ? [120, 7] : sys.A <= 150 ? [80, 6] : [60, 5];
  GLX = { tubes, lines, meshes: {}, u: {}, ul: {}, lbo: gl.createBuffer(), lvao: gl.createVertexArray(), L: new Float32Array(Math.max(1, sys.pairs.length) * 12) };
  gl.bindVertexArray(GLX.lvao); gl.bindBuffer(gl.ARRAY_BUFFER, GLX.lbo); gl.bufferData(gl.ARRAY_BUFFER, GLX.L.byteLength, gl.DYNAMIC_DRAW);
  for (const [name, off] of [["aP", 0], ["aC", 12]]) { const l = gl.getAttribLocation(lines, name); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 3, gl.FLOAT, false, 24, off); }
  gl.bindVertexArray(null);
  for (const n of ["R", "scale", "depth", "cen", "colour", "time"]) GLX.u[n] = gl.getUniformLocation(tubes, n);
  for (const n of ["R", "scale", "depth", "cen"]) GLX.ul[n] = gl.getUniformLocation(lines, n);
  for (const kind of ["p", "n"]) {
    const ids = sys.parts.map((p, i) => [p, i]).filter(([p]) => p.kind === kind);
    if (!ids.length) continue;
    const ref = ids[0][0];
    const { V, idx } = tubeMesh(trefoilLine(ref.b, ref.scale, N), N, M, ref.rt * TUBE);
    const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    const vbo = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vbo); gl.bufferData(gl.ARRAY_BUFFER, V, gl.STATIC_DRAW);
    const ibo = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ibo); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, idx, gl.STATIC_DRAW);
    for (const [name, size, off] of [["aP", 3, 0], ["aN", 3, 12], ["aUV", 2, 24]]) { const l = gl.getAttribLocation(tubes, name); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, size, gl.FLOAT, false, 32, off); }
    const inst = gl.createBuffer(), data = new Float32Array(ids.length * 12);
    gl.bindBuffer(gl.ARRAY_BUFFER, inst);
    gl.bufferData(gl.ARRAY_BUFFER, data.byteLength, gl.DYNAMIC_DRAW);
    for (const [name, off] of [["iPos", 0], ["iQ", 16], ["iS", 32]]) { const l = gl.getAttribLocation(tubes, name); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 4, gl.FLOAT, false, 48, off); gl.vertexAttribDivisor(l, 1); }
    GLX.meshes[kind] = { vao, inst, data, ids: ids.map(([, i]) => i), count: idx.length, scale: ref.scale };
  }
  gl.bindVertexArray(null);
  return true;
}

// ------------------------------------------------------------------ camera
let yaw = 0.5, pitch = -0.95;
const cam = { cen: [0, 0, 0], w: 1, h: 1, scale: [1, 1], depth: 10, rot: [1, 0, 0, 0, 1, 0, 0, 0, 1] };
function updateCamera(sys) {
  const dpr = Math.min(devicePixelRatio, 2), w = Math.round(canvas.clientWidth * dpr), h = Math.round(canvas.clientHeight * dpr);
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  cam.rot = [cy, cp * sy, sp * sy, -sy, cp * cy, sp * cy, 0, -sp, cp];
  const topPad = h < 520 ? 0 : 0;
  const fit = Math.min(w, h * 0.86) / 2 / (sys.R + 0.45) + topPad;
  cam.w = w; cam.h = h; cam.scale = [fit / (w / 2), fit / (h / 2)]; cam.depth = sys.R * 3 + 4;
}
// GLSL's R * p with the array passed column-major (see /morph): x' = a0 x + a3 y + a6 z, ...
const toView = (p) => { const a = cam.rot; return [a[0] * p[0] + a[3] * p[1] + a[6] * p[2], a[1] * p[0] + a[4] * p[1] + a[7] * p[2], a[2] * p[0] + a[5] * p[1] + a[8] * p[2]]; };
const qrotJS = (q, v) => {
  const [w, x, y, z] = q, cx = y * v[2] - z * v[1] + w * v[0], cy = z * v[0] - x * v[2] + w * v[1], cz = x * v[1] - y * v[0] + w * v[2];
  return [v[0] + 2 * (y * cz - z * cy), v[1] + 2 * (z * cx - x * cz), v[2] + 2 * (x * cy - y * cx)];
};
const SAMPLE = 48;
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
      const l = qrotJS(q, [line[3 * s], line[3 * s + 1], line[3 * s + 2]]), v = toView([pos[0] + l[0] - cam.cen[0], pos[1] + l[1] - cam.cen[1], pos[2] + l[2] - cam.cen[2]]);
      const rx = v[0] - org[0], ry = v[1] - org[1], rz = v[2], dd = (rx * dir[0] + ry * dir[1] + rz * dir[2]) / dl;
      const dist = Math.sqrt(Math.max(0, rx * rx + ry * ry + rz * rz - dd * dd));
      if (dist < thr && v[2] > bestZ) { bestZ = v[2]; best = i; }
    }
  });
  return best;
}
/** screen position (CSS px, page) of a knot's centre, for tests */
function screenOf(i) {
  const v = toView([0, 1, 2].map((c) => engine.view[SW4 * i + c] - cam.cen[c])), w = 1 - v[2] / (cam.depth * 3), rect = canvas.getBoundingClientRect();
  return [rect.left + ((v[0] * cam.scale[0]) / w / 2 + 0.5) * rect.width, rect.top + (0.5 - (v[1] * cam.scale[1]) / w / 2) * rect.height];
}

// ------------------------------------------------------------------ draw
/** the orientation as drawn: the spec model turns every knot at the synchronous spin rate about its own axis (SPEC H4) */
const QTMP = [1, 0, 0, 0];
function drawnQ(view, i, out) {
  const g = SW4 * i + 4, w = view[g], x = view[g + 1], y = view[g + 2], z = view[g + 3];
  if (sys.model.kind !== "spec") { out[0] = w; out[1] = x; out[2] = y; out[3] = z; return out; }
  const a = 0.5 * sys.omegaS * simTime, c = Math.cos(a), s = Math.sin(a);
  out[0] = w * c - z * s; out[1] = x * c + y * s; out[2] = y * c - x * s; out[3] = z * c + w * s;
  return out;
}
const flash = new Float32Array(4096), KINDS = ["p", "n"];
function draw(sys) {
  updateCamera(sys);
  gl.viewport(0, 0, cam.w, cam.h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.enable(gl.DEPTH_TEST);
  const v = engine.view;
  // the view follows the centre of the nucleus: a kick gives the whole assembly momentum, and it would drift out of the picture
  let mx = 0, my = 0, mz = 0;
  for (let i = 0; i < sys.A; i++) { mx += v[SW4 * i]; my += v[SW4 * i + 1]; mz += v[SW4 * i + 2]; }
  cam.cen[0] = mx / sys.A; cam.cen[1] = my / sys.A; cam.cen[2] = mz / sys.A;
  gl.useProgram(GLX.tubes);
  gl.uniform3f(GLX.u.cen, cam.cen[0], cam.cen[1], cam.cen[2]);
  gl.uniformMatrix3fv(GLX.u.R, false, cam.rot); gl.uniform2f(GLX.u.scale, cam.scale[0], cam.scale[1]); gl.uniform1f(GLX.u.depth, cam.depth); gl.uniform1f(GLX.u.time, clock);
  for (const kind of KINDS) {
    const m = GLX.meshes[kind];
    if (!m) continue;
    const d = m.data;
    for (let k = 0; k < m.ids.length; k++) {
      const i = m.ids[k], o = 12 * k, g = SW4 * i;
      d[o] = v[g]; d[o + 1] = v[g + 1]; d[o + 2] = v[g + 2]; d[o + 3] = sys.parts[i].scale / m.scale;
      const dq = drawnQ(v, i, QTMP);
      d[o + 4] = dq[0]; d[o + 5] = dq[1]; d[o + 6] = dq[2]; d[o + 7] = dq[3];
      // slow spin rate about the knot's own axis: w . e3 (the spec model's synchronous spin is drawn by the turn itself)
      const qw = v[g + 4], qx = v[g + 5], qy = v[g + 6], qz = v[g + 7];
      const g3 = v[g + 12] * 2 * (qx * qz + qw * qy) + v[g + 13] * 2 * (qy * qz - qw * qx) + v[g + 14] * (1 - 2 * (qx * qx + qy * qy));
      d[o + 8] = clamp(g3 / sys.model.spinFull, -1, 1); d[o + 9] = v[g + 3] + fastPhase(); d[o + 10] = flash[i]; d[o + 11] = 0;
    }
    gl.bindVertexArray(m.vao); gl.bindBuffer(gl.ARRAY_BUFFER, m.inst); gl.bufferSubData(gl.ARRAY_BUFFER, 0, d);
    gl.uniform3fv(GLX.u.colour, COLOUR[kind]);
    gl.drawElementsInstanced(gl.TRIANGLES, m.count, gl.UNSIGNED_SHORT, 0, m.ids.length);   // one draw call per kind
  }
  gl.bindVertexArray(null);
  const np = sys.pairs.length;
  if ($("links").checked && np) {
    // a thin line between touching knots: green where they spin the same way, magenta where they counter-rotate
    const L = GLX.L;
    for (let k = 0; k < np; k++) {
      const i = sys.pairs[k][0], j = sys.pairs[k][1], gi = SW4 * i, gj = SW4 * j;
      const ax = v[gi + 12], ay = v[gi + 13], az = v[gi + 14], bx = v[gj + 12], by = v[gj + 13], bz = v[gj + 14];
      const den = Math.hypot(ax, ay, az) * Math.hypot(bx, by, bz), c = den > 1e-9 ? (ax * bx + ay * by + az * bz) / den : 0, a = clamp(den / 2, 0.12, 1), o = 12 * k;
      const r = c >= 0 ? 0.2 : 1, gg = c >= 0 ? 0.9 : 0.25, bb = c >= 0 ? 0.4 : 0.85;
      L[o] = v[gi]; L[o + 1] = v[gi + 1]; L[o + 2] = v[gi + 2]; L[o + 3] = r * a; L[o + 4] = gg * a; L[o + 5] = bb * a;
      L[o + 6] = v[gj]; L[o + 7] = v[gj + 1]; L[o + 8] = v[gj + 2]; L[o + 9] = r * a; L[o + 10] = gg * a; L[o + 11] = bb * a;
    }
    gl.useProgram(GLX.lines);
    gl.uniform3f(GLX.ul.cen, cam.cen[0], cam.cen[1], cam.cen[2]);
    gl.uniformMatrix3fv(GLX.ul.R, false, cam.rot); gl.uniform2f(GLX.ul.scale, cam.scale[0], cam.scale[1]); gl.uniform1f(GLX.ul.depth, cam.depth);
    gl.bindVertexArray(GLX.lvao); gl.bindBuffer(gl.ARRAY_BUFFER, GLX.lbo); gl.bufferSubData(gl.ARRAY_BUFFER, 0, L, 0, np * 12);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false);
    gl.drawArrays(gl.LINES, 0, np * 2);
    gl.disable(gl.BLEND); gl.depthMask(true); gl.bindVertexArray(null);
  }
}
const fastPhase = () => (sys.model.kind === "spec" ? sys.omegaS * simTime : 0);

// ------------------------------------------------------------------ the loop
let sys = null, engine = null, clock = 0, simTime = 0, playing = true, last = 0, acc = 0, kickCount = 0, pendingKick = null, relax = null;
let modelId = "spec";
const stats = { fps: 0, frames: 0, steps: 0, engine: "", reason: "", knots: 0, replicas: 1, frameMs: 0, model: "", realtime: 1 };
const history = []; // [mean, sd, now] of the lockstep EMA over the replicas (or the one replica's value), per sample
function spinOf(i, view) { const g = SW4 * i; return view[g + 12] * 2 * (view[g + 5] * view[g + 7] + view[g + 4] * view[g + 6]) + view[g + 13] * 2 * (view[g + 6] * view[g + 7] - view[g + 4] * view[g + 5]) + view[g + 14] * (1 - 2 * (view[g + 5] ** 2 + view[g + 6] ** 2)); }
function applyControls() {
  const m = sys.model, s = +$("noise").value, d = +$("damp").value;
  P.temp = m.temp(s); P.gV = P.gW = m.gamma(d);
  P.mu = m.gear(+$("gear").value) * Math.min(1, 4 / Math.max(4, sys.nC)); // placeholder, dense nuclei: keep the explicit step stable
  P.gGear = m.kind === "spec" ? m.gear(+$("gear").value) : 0;
  P.kickV = m.kickV * +$("kstr").value; P.kickW = m.kickW * +$("kstr").value;
  P.spinOn = 1;
  const sp = m.kind === "spec", T = P.temp;
  $("noise-v").textContent = sp ? "T " + T.toFixed(2) + " MeV" + (Math.abs(T - 2.42) < 0.2 ? " ≈ pocket bath" : "") : "T " + T.toFixed(2);
  $("damp-v").textContent = sp ? "γ " + P.gV.toFixed(3) + " c/fm" : "γ " + P.gV.toFixed(2);
  $("gear-v").textContent = P.gGear > 0 || P.mu > 0 ? (sp ? P.gGear.toFixed(0) : P.mu.toFixed(1)) : "off";
  $("kstr-v").textContent = sp ? "Δv " + P.kickV.toFixed(3) + " c" : "Δv " + P.kickV.toFixed(1);
}
function kick(knot) {
  if (relax) return;
  pendingKick = { knot, id: ++kickCount }; stats.kicks = kickCount;
  if (knot >= 0) flash[knot] = 1; else flash.fill(1, 0, sys.A);
  if (!playing) setPlaying(true);
}
function loop(now) {
  const dtw = last ? Math.min((now - last) / 1000, 0.1) : 0;
  last = now; clock += dtw;
  stats.fps = stats.fps ? stats.fps * 0.93 + 0.07 / Math.max(dtw, 1e-3) : 60;
  frame(dtw);
  requestAnimationFrame(loop);
}
let P = null;
/** Start the spec model from the nearest minimum of V: damped dynamics with the spin off, as dyn.py quench() does. */
function startRelax() {
  const m = sys.model;
  relax = m.kind === "spec" ? { left: Math.round(m.relaxTime / m.h) } : null;
  $("msg").textContent = relax ? "relaxing the placement to the nearest minimum of V …" : "";
}
function frame(dtw) {
  const t0 = performance.now();
  applyControls();
  const m = sys.model;
  if (relax) {
    // gradient-flow-like relaxation: no noise, no spin, strong damping; then the state becomes the new reset state
    const p = { ...P, temp: 0, gV: m.relaxGamma, gW: m.relaxGamma, gGear: 0, spinOn: 0 };
    const n = Math.min(relax.left, engine.kind === "CPU" ? 40 : 60);
    if (n > 0) { if (engine.advance(n, p, null) > 0) relax.left -= n; }
    else if (!engine.busy) finishRelax();
  } else if (playing || pendingKick) {
    acc += dtw * +$("speed").value * m.sps;
    let n = Math.floor(acc);
    n = Math.min(n, engine.kind === "CPU" ? 8 : 30);
    if (pendingKick && n < 1) n = 1;
    acc -= Math.floor(acc);
    if (n > 0) {
      const did = engine.advance(n, P, pendingKick);
      if (did > 0) { pendingKick = null; simTime += did * P.dt; stats.steps += did; }
      stats.realtime = stats.realtime * 0.9 + 0.1 * (did / Math.max(1, n));
    }
  }
  for (let i = 0; i < sys.A; i++) flash[i] = Math.max(0, flash[i] - dtw * 1.6);
  draw(sys);
  stats.frames++; stats.frameMs = performance.now() - t0;
  if (stats.frames % 6 === 0) hud();
}
function finishRelax() {
  const v = engine.view, init = new Float32Array(sys.init), A = sys.A, kc = kindConstants();
  for (let i = 0; i < A; i++) {
    init.set(v.subarray(SW4 * i, SW4 * i + 3), SW4 * i); init.set(v.subarray(SW4 * i + 4, SW4 * i + 8), SW4 * i + 4);
    init.fill(0, SW4 * i + 8, SW4 * i + 16);
    const [w, x, y, z] = [v[SW4 * i + 4], v[SW4 * i + 5], v[SW4 * i + 6], v[SW4 * i + 7]], S = kc.per[sys.consts[4 * (CB + 4 * i + 3) + 2]].S;
    init.set([S * 2 * (x * z + w * y), S * 2 * (y * z - w * x), S * (1 - 2 * (x * x + y * y))], SW4 * i + 16);
  }
  relax = null;
  engine.reset(init);
  simTime = 0; history.length = 0; $("msg").textContent = "";
}
// ------------------------------------------------------------------ readout and plot
function hud() {
  const o = engine.obs, R = engine.R, v = engine.view;
  let cs = 0, cs2 = 0;
  for (let r = 0; r < R; r++) { const c = o[8 * r + 2]; cs += c; cs2 += c * c; }
  const mean = cs / R, sd = Math.sqrt(Math.max(0, cs2 / R - mean * mean));
  if (stats.frames % 12 === 0) { history.push([mean, sd, o[1]]); if (history.length > 200) history.shift(); }
  stats.lockstep = o[1]; stats.lockstepEma = o[2]; stats.ke = o[0]; stats.ensembleMean = mean; stats.ensembleSd = sd; stats.simTime = simTime;
  const cls = (c) => (c > 0.05 ? "pos" : c < -0.05 ? "neg" : "");
  const sign = (c) => (c > 0.05 ? " co-rotating" : c < -0.05 ? " counter-rotating (gear-like)" : " no pattern");
  const spec = sys.model.kind === "spec", rt = stats.realtime < 0.9 ? " · " + engine.kind + ": " + Math.round(stats.realtime * 100) + "% of real time" : "";
  $("read").innerHTML = "t = " + simTime.toFixed(1) + (spec ? " fm/c" : "") + " · KE = " + o[0].toFixed(spec ? 1 : 2) + (spec ? " MeV" : "") + (spec ? " · V = " + o[4].toFixed(0) + " MeV" : "") + " · mean |ω| = " + o[3].toFixed(spec ? 3 : 2) + (spec ? " c/fm" : "") + rt +
    "<br>lockstep C = <span class='" + cls(o[2]) + "'>" + (o[2] >= 0 ? "+" : "") + o[2].toFixed(2) + "</span>" + sign(o[2]) + " <span style='opacity:.6'>(now " + o[1].toFixed(2) + ")</span>" +
    (R > 1 ? "<br>" + R + " copies: C = " + mean.toFixed(2) + " ± " + sd.toFixed(2) : "");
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
    (engine.kind === "WebGPU" ? " compute" : " (JS)") + (engine.R > 1 ? " × " + engine.R : "");
  $("model").textContent = m.title; $("modeltext").textContent = m.label;
  document.title = NUC.id + " live · Chart of the Nuclides";
  stats.model = m.id;
}

// ------------------------------------------------------------------ controls
function setPlaying(on) { playing = on; $("play").textContent = on ? "pause" : "play"; }
async function setReplicas(R) {
  if (engine.kind === "WebGPU") engine.setup(R, sys); else { engine.dispose(); engine = new CpuEngine(sys, R); }
  stats.replicas = engine.R; history.length = 0; simTime = 0; startRelax(); caption();
  if (engine.R !== R) $("reps").value = String(engine.R);
}
/** a new model changes the pair lists and the constants, so the system and the engine are rebuilt */
async function setModel(id) {
  modelId = id; $("model-sel").value = id;
  sys = buildSystem(NUC, MODELS[id]); P = makeParams(MODELS[id]); P.nA = sys.A;
  for (const k of ["noise", "damp", "gear", "kstr"]) if (QS.has(k)) $(k).value = QS.get(k);
  if (engine.kind === "WebGPU") engine.setup(engine.R, sys); else { engine.dispose(); engine = new CpuEngine(sys, engine.R); }
  flash.fill(0); pendingKick = null; acc = 0; simTime = 0; history.length = 0;
  startRelax(); caption();
  history.length = 0;
}
function wire() {
  $("play").onclick = () => setPlaying(!playing);
  $("whatis").onclick = (e) => { e.preventDefault(); $("modeltext").style.display = $("modeltext").style.display === "block" ? "none" : "block"; };
  $("kall").onclick = () => kick(-1);
  $("reset").onclick = () => { engine.reset(); simTime = 0; history.length = 0; flash.fill(0); pendingKick = null; acc = 0; };
  $("reps").onchange = () => setReplicas(+$("reps").value);
  $("model-sel").onchange = () => setModel($("model-sel").value);
  $("nuc").onchange = () => { if ($("nuc").value) location.href = "/live/" + $("nuc").value + location.search; };
  $("go").onclick = () => { const v = $("other").value.trim(); if (v) location.href = "/live/" + encodeURIComponent(v) + location.search; };
  $("other").onkeydown = (e) => { if (e.key === "Enter") $("go").click(); };
  // one finger or the mouse orbits, a short tap on a knot kicks it; two fingers are the browser's own pinch zoom
  const fingers = new Set();
  let at = null, moved = 0, t0 = 0, tx = 0, ty = 0;
  canvas.onpointerdown = (e) => { fingers.add(e.pointerId); at = fingers.size === 1 ? [e.clientX, e.clientY] : null; moved = 0; t0 = performance.now(); tx = e.clientX; ty = e.clientY; };
  const up = (e) => {
    const was = fingers.has(e.pointerId) && fingers.size === 1 && at && e.type === "pointerup";
    fingers.delete(e.pointerId);
    if (was && moved < 8 && performance.now() - t0 < 600) {
      const hit = pickAt(sys, engine.view, tx, ty, e.pointerType === "touch" ? 0.12 : 0.03);
      if (hit >= 0) kick(hit);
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

// compare the two engines on the same start: the largest difference over the first replicas after n steps
async function selfTest(n = 200, temp = 0.3, id = modelId) {
  const model = MODELS[id], s = buildSystem(NUC, model), p = { ...makeParams(model), temp, gGear: model.kind === "spec" ? 5 : 0, gV: model.kind === "spec" ? 0.02 : 0.6, nA: s.A, nK: s.nK };
  p.mu = 6;
  // the placement has 90-degree pairs, where the spin-axis term jumps with the sign of e3_i.e3_j: start from a jittered copy,
  // so that float rounding does not decide a branch
  for (let i = 0; i < s.A; i++) {
    const g = SW4 * i, v = [gauss(5, i * 8, 1), gauss(5, i * 8 + 1, 1), gauss(5, i * 8 + 2, 1)].map((x) => x * 0.12), a = Math.hypot(...v), h = 0.5 * a, k = a > 0 ? Math.sin(h) / a : 0;
    for (let c = 0; c < 3; c++) s.init[g + c] += 0.05 * gauss(6, i * 8 + c, 1);
    const q = [s.init[g + 4], s.init[g + 5], s.init[g + 6], s.init[g + 7]], r = [Math.cos(h), v[0] * k, v[1] * k, v[2] * k], o = [0, 0, 0, 0];
    qmulJ(r, q, o);
    const n = Math.hypot(...o); for (let c = 0; c < 4; c++) s.init[g + 4 + c] = o[c] / n;
    const e = qrotJ(o.map((x) => x / n), [0, 0, 1], [0, 0, 0]), S = s.consts[4 * (CB + 4 * i + 2) + 3];
    for (let c = 0; c < 3; c++) s.init[g + 16 + c] = S * e[c];
  }
  const out = { cpu: true, gpu: false, n, model: id, maxDiff: null, reason: fallbackReason };
  const a = new CpuEngine(s, 2);
  a.advance(n, { ...p }, { knot: 0, id: 1 });
  let g = null;
  try { g = await GpuEngine.create(s, 2); } catch (e) { out.reason = String(e.message ?? e); }
  if (g) {
    for (let done = 0; done < n;) {
      const k = Math.min(50, n - done);
      g.advance(k, { ...p }, done === 0 ? { knot: 0, id: 1 } : null); done += k;
      while (g.busy) await new Promise((r) => setTimeout(r, 2));
    }
    out.gpu = true; let d = 0, scale = 0;
    for (let i = 0; i < a.view.length; i++) { d = Math.max(d, Math.abs(a.view[i] - g.view[i])); scale = Math.max(scale, Math.abs(a.view[i])); }
    let worst = [0, 0]; for (let i = 0; i < a.view.length; i++) { const dd = Math.abs(a.view[i] - g.view[i]); if (dd > worst[0]) worst = [dd, i]; }
    out.worst = { knot: Math.floor(worst[1] / SW4), slot: worst[1] % SW4, cpu: a.view[worst[1]], gpu: g.view[worst[1]] };
    out.maxDiff = d; out.scale = scale; out.cpuC = a.obs[1]; out.gpuC = g.obs[1]; g.dispose();
  }
  return out;
}

async function main() {
  try {
    pickLine = {};
    const first = buildSystem(NUC, MODELS.placeholder);
    for (const part of first.parts) if (!pickLine[part.kind]) pickLine[part.kind] = trefoilLine(part.b, part.scale, SAMPLE);
    for (const id of PAPER) $("nuc").add(new Option(id, id, false, id === NUC.id));
    if (!PAPER.includes(NUC.id)) $("nuc").add(new Option(NUC.id, "", true, true), 0);
    $("nuc").value = PAPER.includes(NUC.id) ? NUC.id : "";
    $("l3d").href = NUC.source === "paper" ? "/3d/" + NUC.id + "/" : "/3d/zoo/nuc-" + NUC.Z + "-" + NUC.N + "/";
    for (const [id, m] of Object.entries(MODELS)) $("model-sel").add(new Option(m.title, id));
    // default: the spec model where it is cheap enough (A <= 60 on the GPU), else the artistic one
    sys = first;
    const want = +(QS.get("replicas") || 1);
    engine = await makeEngine(first, want);
    const wantModel = QS.get("model") || (engine.kind === "WebGPU" ? (first.A <= 60 ? "spec" : "placeholder") : first.A <= 6 ? "spec" : "placeholder");
    if (!setupGL(first)) { $("msg").textContent = "This browser has WebGL turned off, so the simulation cannot be drawn."; return; }
    for (const r of engine.kind === "WebGPU" ? [1, 64, 256, 1024] : [1, 4, 8]) $("reps").add(new Option(r === 1 ? "1" : r + " (ensemble)", String(r)));
    $("reps").value = String(engine.R);
    stats.engine = engine.kind; stats.reason = fallbackReason; stats.knots = first.A; stats.replicas = engine.R;
    await setModel(MODELS[wantModel] ? wantModel : "placeholder");
    wire();
    for (const k of ["noise", "damp", "gear", "speed", "kstr"]) if (QS.has(k)) $(k).value = QS.get(k);
    if (QS.get("play") === "0") setPlaying(false);
    if (QS.get("record") === "1") {
      document.body.classList.add("clean");
      // no clock of its own: record-live.ts steps it frame by frame, and waits for the GPU's answer before each picture
      const idle = async () => { while (engine.busy) await new Promise((r) => setTimeout(r, 1)); };
      window.step = async (dtw) => { await idle(); clock += dtw; yaw += dtw * 0.12; frame(dtw); await idle(); frame(0); };
    } else requestAnimationFrame(loop);
    window.live = {
      stats, MODELS, selfTest, kick, CpuEngine, GpuEngine, buildSystem, makeParams, setModel, kindConstants, note: (t) => ($("note").textContent = t),
      screenOf, setPlaying, P: () => P, sys: () => sys, engine: () => engine, relaxing: () => relax ? relax.left : 0, camera: (y, p) => { yaw = y; pitch = p; },
      knots: () => Array.from({ length: sys.A }, (_, i) => { const g = SW4 * i, v = engine.view; return { x: [v[g], v[g + 1], v[g + 2]], q: [...v.subarray(g + 4, g + 8)], w: [v[g + 12], v[g + 13], v[g + 14]], v: [v[g + 8], v[g + 9], v[g + 10]], phase: v[g + 3], spin: spinOf(i, v) }; }),
      ready: true,
    };
  } catch (e) { $("msg").textContent = "The simulation could not start: " + e.message; console.warn(e); window.liveError = String(e.stack ?? e); }
}
let fallbackReason = "";
async function makeEngine(sys, R) {
  if (QS.get("cpu") !== "1") {
    try { return await GpuEngine.create(sys, R); } catch (e) { fallbackReason = String(e.message ?? e); }
  } else fallbackReason = "?cpu=1";
  return new CpuEngine(sys, Math.min(R, 8));
}
main();
