// The /live simulation core (page: live.ts, drawing and controls: live.client.js). OURS. Plain WebGPU, no libraries.
//
//   state per trefoil   5 x vec4 = 80 bytes, the same layout on the GPU and the CPU:
//                       0 centre x (fm), spin phase    1 orientation quaternion (w x y z)    2 velocity v = p/M (c)
//                       3 slow angular velocity (world)    4 angular momentum L (world, spec model only)
//   one step            written twice with the same arithmetic: WGSL compute (one thread per trefoil, or per pair)
//                       and JS (the CPU fallback). Both use the same integer hash for the noise, so the same state
//                       gives the same answer up to float rounding (live.selfTest() checks it).
//   two models          MODELS.placeholder  artistic stand-in: a spring to the placement, slip-friction contact
//                       MODELS.spec         a port of dynamics/SPEC.md (gyrostats on Module 02's pair potential), with
//                                           the two choices of dynamics/dyn.py that are newer than SPEC.md (see MODELS.spec)
//   ensemble            R copies with different noise seeds (same kicks) run side by side; copy 0 is drawn.
"use strict";
const clamp = (x, a, b) => (x < a ? a : x > b ? b : x);
const TAU = Math.PI * 2;
const SW = 5;          // vec4 per knot in the state
const CB = 216;        // `consts`: station templates take vec4 0..215 (LOC then TAN), per-knot constants follow, 4 vec4 each
const NS = 18, NT = 3; // stations per curve, spin phases averaged (Module 02)

const MODELS = {
  // SPEC draft 2 (dynamics/SPEC.md section 11): the default scene is his exact placement with the synchronous spin drawn, nothing
  // else of ours. Where his own ansatz has modes (only 4He so far) the nucleus jiggles in those; elsewhere it stands still.
  static: {
    id: "static", kind: "static", h: 0.02, sps: 300, spinFull: 0.08,
    title: "his placement, static (spin drawn)",
    label: "His placement exactly (the paper's default architecture) with the synchronous spin R·R_z(ω_s t) drawn, and nothing moving: this nucleus has no ansatz modes yet (SPEC draft 2 §10: only ⁴He so far), and running free dynamics from his placement would not be his nucleus. Kicks and noise do nothing here.",
    temp: (s) => 5 * s * s, gamma: (d) => 0.04 * d, gear: (g) => 25 * g, kickV: 0.05, kickW: 0.05,
  },
  ansatz: {
    id: "ansatz", kind: "ansatz", h: 0.02, sps: 300, spinFull: 0.08,
    title: "his ansatz modes, his V (⁴He)",
    label: "⁴He's motion inside his own parametrisation (Module 02's ⁴He seed, l.224-241): the superposition of the three small-oscillation modes of his V at his optimum, ħω = 248, 428 and 506 MeV (dynamics/receipts/he4_ansatz.json), amplitude √T/ω per mode with the noise knob as T and random phases, the synchronous spin drawn. The displacements are tiny (≈0.004 fm at T = 0.6 MeV) and are drawn enlarged by the 'motion ×' control. A kick adds energy to the modes. OURS: the noise and kick mapping, the damping of kicks; his: V, the ansatz, the modes.",
    temp: (s) => 5 * s * s, gamma: (d) => 0.04 * d, gear: (g) => 25 * g, kickV: 0.05, kickW: 0.05,
  },
  placeholder: {
    id: "placeholder", kind: "ph", h: 0.005, sps: 200, spinFull: 1.5,
    title: "placeholder-v0 (OURS, artistic)",
    label: "placeholder-v0: a spring to the placement, slip-friction contact between touching knots, damping, Langevin noise. Artistic; units arbitrary.",
    // slider values -> model quantities
    temp: (s) => 2 * s * s, gamma: (d) => d, gear: (g) => g, kickV: 1.2, kickW: 4,
    inertia: 0.5, kPos: 30, kTilt: 40, kSpin: 8, kc: 60,
  },
  spec: {
    id: "spec", kind: "spec", h: 0.02, sps: 300, spinFull: 0.08,
    title: "free: his V without his constraints (relaxes away from his layout)",
    // dyn.py (2026-12-09 09:30) has two choices that SPEC.md draft 1 lacks: the Pauli stand-in kappa = 1 in cS and a gear
    // friction shell of 2.0 (SPEC.md: 1.5). We follow dyn.py, the code the receipts come from, and say so on the page.
    label: "Free dynamics, an opt-in: gyrostats on Module 02's pair potential V (18 stations × 3 spin phases) started from his placement, with none of his constraints. His placements are not equilibria of his V under his contact rule (forces of 40–470 MeV/fm remain, SPEC §9), so this RELAXES AWAY from his layout, toward the compact clump that static V favours and Module 04 rejects. It shows what his V does when his ansatz is lifted; it is not his nucleus. Soft wall, BAOAB with exact gyrostat drift, Langevin bath in MeV, units fm, c, MeV. OURS: wall, friction, bath, kicks. The Pauli stand-in (?pauli=1) and the tether (?tether=1) are OURS debug flags, off.",
    temp: (s) => 5 * s * s, gamma: (d) => 0.04 * d, gear: (g) => 25 * g, kickV: 0.05, kickW: 0.05,
    kw: 2000, pauli: 0, rcut: 8, relaxTime: 60, relaxGamma: 0.5,
    tetX: 3000, tetR: 1000,   // SPEC 3.7, the optional hold on the placement (OURS, artistic)
  },
};

// ================================================================== constants of Module 02 (M02 l.32-54), as in dyn.py
const HBAR_C = 197.3269804, ALPHA = 1 / 137.035999084, M_P = 938.272088, M_N = 939.565420, M_E = 0.51099895;
const R_E = (ALPHA * HBAR_C) / M_E, KAP = (ALPHA * M_N ** 3) / HBAR_C ** 2, R_PI = HBAR_C / (KAP * (R_E / 3) ** 2), R_2PI = 0.5 * R_PI;
const R0_U = 0.6, A_U = 0.4, B_KIND = [Math.SQRT2 / 3, Math.SQRT2 / 6]; // kind 0 = n, 1 = p
const RST_N = 0.014954337, R_TN = HBAR_C / (Math.sqrt(3) * M_N), R_TP = HBAR_C / (Math.sqrt(3) * M_P);
const L_N = R_TN / RST_N, L_P = (M_N / M_P) * L_N;
const G_S = 265.97, G_M = 506.16, G_B = 21.82, C_FB = 37.92, R2_EP = 0.8195 ** 2, GEAR_RG = 2.0;
const KIND = { M: [M_N, M_P], rt: [R_TN, R_TP], L: [L_N, L_P] };

/** n_s stations at equal arc length on the unit-contact curve scaled to length L (M02 build_arclength_tube): positions, unit tangents. */
function arclengthTube(b, Lphys, ns = NS) {
  const nf = 1800, dphi = TAU / nf, r = [], t = [], js = [];
  let tot = 0;
  for (let i = 0; i < nf; i++) {
    const f = (TAU * i) / nf, rho = R0_U + A_U * Math.cos(3 * f), w = b * Math.sin(3 * f);
    r.push([rho * Math.sin(2 * f), -rho * Math.cos(2 * f), w]);
    const d = [-3 * A_U * Math.sin(3 * f) * Math.sin(2 * f) + 2 * rho * Math.cos(2 * f), 3 * A_U * Math.sin(3 * f) * Math.cos(2 * f) + 2 * rho * Math.sin(2 * f), 3 * b * Math.cos(3 * f)];
    const j = Math.hypot(...d); js.push(j); t.push(d.map((x) => x / j)); tot += j * dphi;
  }
  const lam = Lphys / tot, cum = [0];
  for (let i = 0; i < nf; i++) cum.push(cum[i] + lam * js[i] * dphi);
  const rr = r.map((p) => p.map((x) => x * lam)); rr.push(rr[0]); t.push(t[0]);
  const rs = [], ts = [];
  for (let k = 0; k < ns; k++) {
    const s = (Lphys * k) / ns;
    let lo = 0, hi = nf; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (cum[m] <= s) lo = m; else hi = m; }
    const u = (s - cum[lo]) / (cum[lo + 1] - cum[lo] || 1);
    rs.push([0, 1, 2].map((c) => rr[lo][c] + u * (rr[lo + 1][c] - rr[lo][c])));
    const tt = [0, 1, 2].map((c) => t[lo][c] + u * (t[lo + 1][c] - t[lo][c])), n = Math.hypot(...tt);
    ts.push(tt.map((x) => x / n));
  }
  return [rs, ts];
}
/** (I1, I3) of the curve with the mass spread uniformly over arc length (SPEC 2; same rule as dyn.py inertia()). */
function inertiaOf(kind, n = 20000) {
  const b = B_KIND[kind], L = KIND.L[kind], M = KIND.M[kind], r = [];
  for (let i = 0; i < n; i++) { const f = (TAU * i) / n, rho = R0_U + A_U * Math.cos(3 * f); r.push([rho * Math.sin(2 * f), -rho * Math.cos(2 * f), b * Math.sin(3 * f)]); }
  const js = r.map((_, i) => { const a = r[Math.max(i - 1, 0)], c = r[Math.min(i + 1, n - 1)], d = i === 0 || i === n - 1 ? 1 : 2; return Math.hypot((c[0] - a[0]) / d, (c[1] - a[1]) / d, (c[2] - a[2]) / d); });
  const sj = js.reduce((s, x) => s + x, 0), lam = L / sj;
  let x2 = 0, y2 = 0, z2 = 0;
  r.forEach((p, i) => { const w = js[i] / sj; x2 += w * (p[0] * lam) ** 2; y2 += w * (p[1] * lam) ** 2; z2 += w * (p[2] * lam) ** 2; });
  return [M * 0.5 * (x2 + y2 + 2 * z2), M * (x2 + y2)];
}
let KCONST = null;
function kindConstants() {
  if (KCONST) return KCONST;
  const [rs] = arclengthTube(B_KIND[0], L_N, 48);
  const rho2 = rs.reduce((s, p) => s + p[0] ** 2 + p[1] ** 2, 0) / rs.length;
  const omegaS = HBAR_C ** 2 / (2 * 0.5 * (M_P + M_N) * rho2) / HBAR_C; // hbar omega_s = T_rot (SPEC H3), c/fm
  const loc = [], tan = [], per = [];
  for (const k of [0, 1]) {
    const [r0, t0] = arclengthTube(B_KIND[k], KIND.L[k]);
    for (let t = 0; t < NT; t++) {
      const a = (t * TAU) / (3 * NT), c = Math.cos(a), s = Math.sin(a);
      for (let i = 0; i < NS; i++) {
        loc.push([c * r0[i][0] - s * r0[i][1], s * r0[i][0] + c * r0[i][1], r0[i][2], 0]);
        tan.push([c * t0[i][0] - s * t0[i][1], s * t0[i][0] + c * t0[i][1], t0[i][2], 0]);
      }
    }
    const [I1, I3] = inertiaOf(k);
    per.push({ M: KIND.M[k], I1, I3, S: I3 * omegaS, rt: KIND.rt[k], ds: KIND.L[k] / NS });
  }
  return (KCONST = { omegaS, loc, tan, per });
}

// ================================================================== placeholder-v0: forces() is the swappable part
const WGSL_FORCES = /* wgsl */ `
struct FT { f: vec3f, t: vec3f };
fn forces(rep: u32, i: u32) -> FT {
  let g = rep * P.nA + i;
  let xs = sIn[SW * g].xyz; let q = sIn[SW * g + 1u];
  let x0 = consts[CB + 4u * i]; let q0 = consts[CB + 4u * i + 1u];
  var f = -P.kPos * (xs - x0.xyz);
  // orientation error as a rotation vector, split into the turn about the knot's own axis and the tilt
  let qe = qmul(q, qconj(q0));
  let s = length(qe.yzw);
  var rv = vec3f(0.0);
  if (s > 1e-7) { rv = qe.yzw / s * select(-1.0, 1.0, qe.x >= 0.0) * (2.0 * atan2(s, abs(qe.x))); }
  let e3 = qrot(q, vec3f(0.0, 0.0, 1.0));
  let th = dot(rv, e3);
  var t = -P.kTilt * (rv - th * e3) - (P.kSpin / 3.0) * sin(3.0 * th) * e3;   // 3-fold symmetric spin potential
  let vi = sIn[SW * g + 2u].xyz; let wi = sIn[SW * g + 3u].xyz;
  for (var k = 0u; k < P.nK; k++) {
    let e = nbr[i * P.nK + k];
    if (e.x < 0.0) { continue; }
    let gj = rep * P.nA + u32(e.x);
    let d = sIn[SW * gj].xyz - xs;
    let dist = length(d);
    if (dist < 1e-6) { continue; }
    let n = d / dist;
    let wt = clamp((P.dcut - dist) / (P.dcut - P.dfull), 0.0, 1.0);
    let dmin = 0.85 * e.y;
    if (dist < dmin) { f -= P.kc * (dmin - dist) * n; }
    // slip velocity of the surfaces at the midpoint between the two centres; friction removes its tangential part
    let sl = (vi - sIn[SW * gj + 2u].xyz) + 0.5 * dist * cross(wi + sIn[SW * gj + 3u].xyz, n);
    let st = sl - dot(sl, n) * n;
    let fi = -P.mu * wt * st;
    f += fi;
    t += cross(0.5 * dist * n, fi);
  }
  return FT(f, t);
}`;
function jsForces(S, rep, i, P, sys, out) {
  const g = (rep * P.nA + i) * SW * 4, h = 4 * (CB + 4 * i), C = sys.consts, e = i * P.nK;
  const x = S[g], y = S[g + 1], z = S[g + 2], qw = S[g + 4], qx = S[g + 5], qy = S[g + 6], qz = S[g + 7];
  let fx = -P.kPos * (x - C[h]), fy = -P.kPos * (y - C[h + 1]), fz = -P.kPos * (z - C[h + 2]);
  const aw = C[h + 4], ax = -C[h + 5], ay = -C[h + 6], az = -C[h + 7];     // conj(q0)
  const ew = qw * aw - qx * ax - qy * ay - qz * az, ex = qw * ax + qx * aw + qy * az - qz * ay;
  const ey = qw * ay - qx * az + qy * aw + qz * ax, ez = qw * az + qx * ay - qy * ax + qz * aw;
  const s = Math.hypot(ex, ey, ez);
  let rx = 0, ry = 0, rz = 0;
  if (s > 1e-7) { const k = (ew >= 0 ? 1 : -1) * (2 * Math.atan2(s, Math.abs(ew))) / s; rx = ex * k; ry = ey * k; rz = ez * k; }
  const e3x = 2 * (qx * qz + qw * qy), e3y = 2 * (qy * qz - qw * qx), e3z = 1 - 2 * (qx * qx + qy * qy);
  const th = rx * e3x + ry * e3y + rz * e3z, sp = (P.kSpin / 3) * Math.sin(3 * th);
  let tx = -P.kTilt * (rx - th * e3x) - sp * e3x, ty = -P.kTilt * (ry - th * e3y) - sp * e3y, tz = -P.kTilt * (rz - th * e3z) - sp * e3z;
  const vx = S[g + 8], vy = S[g + 9], vz = S[g + 10], wx = S[g + 12], wy = S[g + 13], wz = S[g + 14];
  for (let k = 0; k < P.nK; k++) {
    const j = sys.nbr[4 * (e + k)];
    if (j < 0) continue;
    const gj = (rep * P.nA + j) * SW * 4;
    const dx = S[gj] - x, dy = S[gj + 1] - y, dz = S[gj + 2] - z;
    const dist = Math.hypot(dx, dy, dz);
    if (dist < 1e-6) continue;
    const nx = dx / dist, ny = dy / dist, nz = dz / dist;
    const wt = clamp((P.dcut - dist) / (P.dcut - P.dfull), 0, 1);
    const dmin = 0.85 * sys.nbr[4 * (e + k) + 1];
    if (dist < dmin) { const m = P.kc * (dmin - dist); fx -= m * nx; fy -= m * ny; fz -= m * nz; }
    const bx = wx + S[gj + 12], by = wy + S[gj + 13], bz = wz + S[gj + 14], hd = 0.5 * dist;
    const slx = (vx - S[gj + 8]) + hd * (by * nz - bz * ny), sly = (vy - S[gj + 9]) + hd * (bz * nx - bx * nz), slz = (vz - S[gj + 10]) + hd * (bx * ny - by * nx);
    const sn = slx * nx + sly * ny + slz * nz;
    const m = -P.mu * wt, fix = m * (slx - sn * nx), fiy = m * (sly - sn * ny), fiz = m * (slz - sn * nz);
    fx += fix; fy += fiy; fz += fiz;
    tx += hd * (ny * fiz - nz * fiy); ty += hd * (nz * fix - nx * fiz); tz += hd * (nx * fiy - ny * fix);
  }
  out[0] = fx; out[1] = fy; out[2] = fz; out[3] = tx; out[4] = ty; out[5] = tz;
}

// ================================================================== the shaders
const WGSL = /* wgsl */ `
struct Params {
  dt: f32, kPos: f32, kTilt: f32, kSpin: f32,
  gV: f32, gW: f32, mu: f32, kc: f32,
  temp: f32, inertia: f32, dcut: f32, dfull: f32,
  nA: u32, nK: u32, nR: u32, step: u32,
  kickKnot: i32, kickId: u32, ema: f32, kw: f32,
  kickV: f32, kickW: f32, pauli: f32, gGear: f32,
  nC: u32, spinOn: f32, tetX: f32, tetR: f32,
};
const SW: u32 = ${SW}u;
const CB: u32 = ${CB}u;
@group(0) @binding(0) var<uniform> P: Params;
@group(0) @binding(1) var<storage, read> sIn: array<vec4f>;
@group(0) @binding(2) var<storage, read_write> sOut: array<vec4f>;
@group(0) @binding(3) var<storage, read> consts: array<vec4f>;
@group(0) @binding(4) var<storage, read> nbr: array<vec4f>;
@group(0) @binding(5) var<storage, read_write> obs: array<f32>;
@group(0) @binding(6) var<storage, read_write> stn: array<vec4f>;
@group(0) @binding(7) var<storage, read_write> pout: array<vec4f>;
@group(0) @binding(8) var<storage, read> cnb: array<i32>;

fn qmul(a: vec4f, b: vec4f) -> vec4f {
  return vec4f(a.x * b.x - a.y * b.y - a.z * b.z - a.w * b.w, a.x * b.y + a.y * b.x + a.z * b.w - a.w * b.z,
               a.x * b.z - a.y * b.w + a.z * b.x + a.w * b.y, a.x * b.w + a.y * b.z - a.z * b.y + a.w * b.x);
}
fn qconj(a: vec4f) -> vec4f { return vec4f(a.x, -a.y, -a.z, -a.w); }
fn qrot(q: vec4f, v: vec3f) -> vec3f { let u = q.yzw; return v + 2.0 * cross(u, cross(u, v) + q.x * v); }
fn qvec(v: vec3f) -> vec4f {   // rotation by the rotation vector v
  let th = length(v);
  if (th < 1e-9) { return vec4f(1.0, 0.5 * v); }
  return vec4f(cos(0.5 * th), sin(0.5 * th) / th * v);
}

fn pcg(v: u32) -> u32 {
  let s = v * 747796405u + 2891336453u;
  let w = ((s >> ((s >> 28u) + 4u)) ^ s) * 277803737u;
  return (w >> 22u) ^ w;
}
fn u01(h: u32) -> f32 { return f32(h >> 8u) * (1.0 / 16777216.0); }
// near-gaussian: six uniforms summed (variance 1/2) times sqrt 2; no log or cos, so CPU and GPU agree
fn gauss(a: u32, b: u32, c: u32) -> f32 {
  var h = pcg(a ^ pcg(b ^ pcg(c)));
  var s = 0.0;
  for (var k = 0u; k < 6u; k++) { h = pcg(h + k); s += u01(h); }
  return (s - 3.0) * 1.41421356;
}
fn gvec(a: u32, i: u32, off: u32, c: u32) -> vec3f {
  return vec3f(gauss(a, i * 8u + off, c), gauss(a, i * 8u + off + 1u, c), gauss(a, i * 8u + off + 2u, c));
}
${WGSL_FORCES}

// ---------------------------------------------------------------- placeholder: one thread per knot
@compute @workgroup_size(64)
fn step(@builtin(global_invocation_id) gid: vec3u) {
  let g = gid.x;
  if (g >= P.nR * P.nA) { return; }
  let rep = g / P.nA; let i = g % P.nA;
  let ft = forces(rep, i);
  let s0 = sIn[SW * g]; let q = sIn[SW * g + 1u];
  let v0 = sIn[SW * g + 2u].xyz; let w0 = sIn[SW * g + 3u].xyz;
  var v = v0 + P.dt * (ft.f - P.gV * v0) + sqrt(2.0 * P.gV * P.temp * P.dt) * gvec(rep, i, 0u, P.step);
  var w = w0 + P.dt * (ft.t / P.inertia - P.gW * w0) + sqrt(2.0 * P.gW * P.temp * P.dt / P.inertia) * gvec(rep, i, 3u, P.step);
  if (P.kickKnot == -1 || P.kickKnot == i32(i)) {
    // the same kick in every replica: its direction depends on the knot and the kick id only
    v += P.kickV * normalize(gvec(0xC1C1u, i, 0u, P.kickId) + vec3f(1e-9));
    w += P.kickW * normalize(gvec(0xC1C1u, i, 3u, P.kickId) + vec3f(1e-9));
  }
  let x = s0.xyz + P.dt * v;
  let qn = normalize(q + 0.5 * P.dt * qmul(vec4f(0.0, w), q));
  let ph = s0.w + P.dt * dot(w, qrot(qn, vec3f(0.0, 0.0, 1.0)));
  sOut[SW * g] = vec4f(x, ph); sOut[SW * g + 1u] = qn;
  sOut[SW * g + 2u] = vec4f(v, 0.0); sOut[SW * g + 3u] = vec4f(w, 0.0); sOut[SW * g + 4u] = vec4f(0.0);
}

// per replica: kinetic energy, and the lockstep indicator C = sum w_i.w_j / sum |w_i||w_j| over touching pairs
@compute @workgroup_size(64)
fn observe(@builtin(global_invocation_id) gid: vec3u) {
  let rep = gid.x;
  if (rep >= P.nR) { return; }
  var ke = 0.0; var num = 0.0; var den = 0.0; var sp = 0.0;
  for (var i = 0u; i < P.nA; i++) {
    let g = rep * P.nA + i;
    let v = sIn[SW * g + 2u].xyz; let w = sIn[SW * g + 3u].xyz;
    ke += 0.5 * dot(v, v) + 0.5 * P.inertia * dot(w, w);
    sp += length(w);
    for (var k = 0u; k < P.nC; k++) {
      let j = cnb[i * P.nC + k];
      if (j > i32(i)) {
        let wj = sIn[SW * (rep * P.nA + u32(j)) + 3u].xyz;
        num += dot(w, wj); den += length(w) * length(wj);
      }
    }
  }
  let c = select(0.0, num / den, den > 1e-4);
  obs[8u * rep] = ke; obs[8u * rep + 1u] = c;
  obs[8u * rep + 2u] = mix(obs[8u * rep + 2u], c, P.ema);
  obs[8u * rep + 3u] = sp / f32(P.nA);
  obs[8u * rep + 4u] = 0.0;
}

// ---------------------------------------------------------------- spec: stations, pairs, integrate
fn kcon(i: u32) -> vec4f { return consts[CB + 4u * i + 2u]; }       // M, I1, I3, S
fn kcon2(i: u32) -> vec4f { return consts[CB + 4u * i + 3u]; }      // rt, ds, kind, 0

@compute @workgroup_size(64)
fn sStations(@builtin(global_invocation_id) gid: vec3u) {
  let g = gid.x;
  if (g >= P.nR * P.nA) { return; }
  let i = g % P.nA;
  let kind = u32(kcon2(i).z);
  let x = sIn[SW * g].xyz; let q = sIn[SW * g + 1u];
  for (var m = 0u; m < 54u; m++) {
    stn[108u * g + m] = vec4f(x + qrot(q, consts[kind * 54u + m].xyz), 0.0);
    stn[108u * g + 54u + m] = vec4f(qrot(q, consts[108u + kind * 54u + m].xyz), 0.0);
  }
}

// one thread per (replica, knot i, neighbour slot k): force and torque on i from the pair (i, j), and half the pair's energy
@compute @workgroup_size(64)
fn sPair(@builtin(global_invocation_id) gid: vec3u) {
  let n = gid.x;
  if (n >= P.nR * P.nA * P.nK) { return; }
  let k = n % P.nK; let gi = n / P.nK; let i = gi % P.nA; let rep = gi / P.nA;
  let e = nbr[i * P.nK + k];
  pout[2u * n] = vec4f(0.0); pout[2u * n + 1u] = vec4f(0.0);
  if (e.x < 0.0) { return; }
  let j = u32(e.x); let gj = rep * P.nA + j;
  let ci = kcon2(i); let cj = kcon2(j);
  let ds = ci.y * cj.y;
  let sig2 = ci.x * ci.x + cj.x * cj.x; let rsum = ci.x + cj.x;
  let fac = ds / (4.0 * 3.14159265358979 * 3.0);
  let xi = sIn[SW * gi].xyz; let xj = sIn[SW * gj].xyz;
  let qi = sIn[SW * gi + 1u]; let qj = sIn[SW * gj + 1u];
  let vi = sIn[SW * gi + 2u].xyz; let vj = sIn[SW * gj + 2u].xyz;
  let wi = sIn[SW * gi + 3u].xyz; let wj = sIn[SW * gj + 3u].xyz;
  let e3i = qrot(qi, vec3f(0.0, 0.0, 1.0)); let e3j = qrot(qj, vec3f(0.0, 0.0, 1.0));
  let s = dot(e3i, e3j);
  let like = select(0.0, 1.0, ci.z == cj.z);
  let pp = select(0.0, 1.0, ci.z == 1.0 && cj.z == 1.0);
  let cS = -${G_S} + ${C_FB} * max(0.0, -s) + P.pauli * ${G_S} * 0.5 * (1.0 + s) * like;
  let kw = P.kw / 3.0;
  let rg = ${GEAR_RG} * rsum;
  var F = vec3f(0.0); var tau = vec3f(0.0); var V = 0.0; var sumS = 0.0;
  for (var t = 0u; t < 3u; t++) {
    for (var a = 0u; a < 18u; a++) {
      let Xa = stn[108u * gi + t * 18u + a].xyz; let Ta = stn[108u * gi + 54u + t * 18u + a].xyz;
      let arm = Xa - xi;
      let ui = vi + cross(wi, arm);
      var Fa = vec3f(0.0); var Ga = vec3f(0.0);
      for (var b = 0u; b < 18u; b++) {
        let Xb = stn[108u * gj + t * 18u + b].xyz; let Tb = stn[108u * gj + 54u + t * 18u + b].xyz;
        let df = Xa - Xb;
        let r2 = dot(df, df);
        let u = r2 + sig2; let d = sqrt(u);
        let g = ${R_E * R_E} / (u + ${R_E * R_E});
        let fS = g * exp(-d / ${R_2PI}) / d; let fM = g * exp(-d / ${R_PI}) / d;
        let base = -1.0 / (u + ${R_E * R_E}) - 0.5 / u;
        let fSp = fS * (base - 0.5 / (d * ${R_2PI})); let fMp = fM * (base - 0.5 / (d * ${R_PI}));
        let td = dot(Ta, Tb);
        let r = sqrt(max(r2, 1e-30));
        let pen = max(rsum - r, 0.0);
        V += fac * (cS * fS - ${G_M} * td * fM + ${G_B} / (u * u)) + kw * 0.5 * pen * pen;
        let dvdu = fac * (cS * fSp - ${G_M} * td * fMp - 2.0 * ${G_B} / (u * u * u)) - kw * pen / (2.0 * r);
        var Fab = -2.0 * dvdu * df;
        if (P.gGear > 0.0) {
          let wgt = max(1.0 - r / rg, 0.0) / 3.0;
          if (wgt > 0.0) {
            let armj = Xb - xj;
            let vr = ui - (vj + cross(wj, armj));
            let nh = df / r;
            Fab += -P.gGear * wgt * (vr - dot(vr, nh) * nh);
          }
        }
        Fa += Fab;
        Ga += (fac * ${G_M}) * fM * Tb;
        sumS += fS;
      }
      F += Fa;
      tau += cross(arm, Fa) + cross(Ta, Ga);
    }
  }
  sumS *= fac;
  let dcs = -${C_FB} * select(0.0, 1.0, s < 0.0) + 0.5 * P.pauli * ${G_S} * like;
  tau -= dcs * sumS * cross(e3i, e3j);
  let dc = xi - xj; let dc2 = dot(dc, dc) + ${R2_EP};
  let vC = pp * ${ALPHA * HBAR_C} / sqrt(dc2);
  F += (vC / dc2) * dc;
  pout[2u * n] = vec4f(F, 0.5 * (V + vC));
  pout[2u * n + 1u] = vec4f(tau, 0.0);
}

fn omegaOf(q: vec4f, L: vec3f, I1: f32, I3: f32, S: f32) -> vec3f {
  let e3 = qrot(q, vec3f(0.0, 0.0, 1.0));
  let lam = L - S * e3;
  return lam / I1 + (1.0 / I3 - 1.0 / I1) * dot(e3, lam) * e3;
}
fn drift(q: vec4f, L: vec3f, I1: f32, I3: f32, S: f32, h: f32) -> vec4f {
  let e3 = qrot(q, vec3f(0.0, 0.0, 1.0));
  let c = dot(e3, L) * (1.0 / I3 - 1.0 / I1) - S / I3;
  let qz = vec4f(cos(0.5 * c * h), 0.0, 0.0, sin(0.5 * c * h));
  return normalize(qmul(qmul(qvec(L * (h / I1)), q), qz));
}

// BAOAB with the first kick of a step merged with the last of the one before: B(h) A(h/2) O A(h/2)
@compute @workgroup_size(64)
fn sIntegrate(@builtin(global_invocation_id) gid: vec3u) {
  let g = gid.x;
  if (g >= P.nR * P.nA) { return; }
  let rep = g / P.nA; let i = g % P.nA;
  let kc = kcon(i); let M = kc.x; let I1 = kc.y; let I3 = kc.z; let S = kc.w * P.spinOn;
  var F = vec3f(0.0); var tau = vec3f(0.0);
  for (var k = 0u; k < P.nK; k++) { let n = g * P.nK + k; F += pout[2u * n].xyz; tau += pout[2u * n + 1u].xyz; }
  let s0 = sIn[SW * g]; var q = sIn[SW * g + 1u];
  if (P.tetX > 0.0 || P.tetR > 0.0) {   // SPEC 3.7: F = -kx (x - x0), tau = -kr/2 vee(M - M^T) = -2 kr w v for M = R R0^T, qe = (w, v)
    let c0 = consts[CB + 4u * i]; let q0 = consts[CB + 4u * i + 1u];
    let qe = qmul(q, qconj(q0));
    F += -P.tetX * (s0.xyz - c0.xyz);
    tau += -2.0 * P.tetR * qe.x * qe.yzw;
  }
  var p = M * sIn[SW * g + 2u].xyz; var L = sIn[SW * g + 4u].xyz; var x = s0.xyz;
  let h = P.dt;
  p += h * F; L += h * tau;
  if (P.kickKnot == -1 || P.kickKnot == i32(i)) {
    p += M * P.kickV * normalize(gvec(0xC1C1u, i, 0u, P.kickId) + vec3f(1e-9));
    let sg = select(-1.0, 1.0, gauss(0xC1C1u, i * 8u + 3u, P.kickId) >= 0.0);
    L += I3 * P.kickW * sg * qrot(q, vec3f(0.0, 0.0, 1.0));
  }
  x += 0.5 * h * p / M; q = drift(q, L, I1, I3, S, 0.5 * h);
  if (P.gV > 0.0) {
    let c = exp(-P.gV * h); let sq = sqrt(max(0.0, 1.0 - c * c));
    p = c * p + sq * sqrt(M * P.temp) * gvec(rep, i, 0u, P.step);
    let e3 = qrot(q, vec3f(0.0, 0.0, 1.0));
    var lb = qrot(qconj(q), L - S * e3);
    lb = c * lb + sq * sqrt(P.temp) * vec3f(sqrt(I1), sqrt(I1), sqrt(I3)) * gvec(rep, i, 3u, P.step);
    L = qrot(q, lb) + S * e3;
  }
  x += 0.5 * h * p / M; q = drift(q, L, I1, I3, S, 0.5 * h);
  let w = omegaOf(q, L, I1, I3, S);
  let ph = s0.w + h * dot(w, qrot(q, vec3f(0.0, 0.0, 1.0)));
  sOut[SW * g] = vec4f(x, ph); sOut[SW * g + 1u] = q;
  sOut[SW * g + 2u] = vec4f(p / M, 0.0); sOut[SW * g + 3u] = vec4f(w, 0.0); sOut[SW * g + 4u] = vec4f(L, 0.0);
}

@compute @workgroup_size(64)
fn observeSpec(@builtin(global_invocation_id) gid: vec3u) {
  let rep = gid.x;
  if (rep >= P.nR) { return; }
  var ke = 0.0; var pe = 0.0; var te = 0.0; var num = 0.0; var den = 0.0; var sp = 0.0;
  for (var i = 0u; i < P.nA; i++) {
    let g = rep * P.nA + i;
    let kc = kcon(i); let S = kc.w * P.spinOn;
    let v = sIn[SW * g + 2u].xyz; let w = sIn[SW * g + 3u].xyz;
    let e3 = qrot(sIn[SW * g + 1u], vec3f(0.0, 0.0, 1.0));
    let lam = sIn[SW * g + 4u].xyz - S * e3;
    ke += 0.5 * kc.x * dot(v, v) + 0.5 * dot(lam, w);
    sp += length(w);
    for (var k = 0u; k < P.nC; k++) {
      let j = cnb[i * P.nC + k];
      if (j > i32(i)) {
        let wj = sIn[SW * (rep * P.nA + u32(j)) + 3u].xyz;
        num += dot(w, wj); den += length(w) * length(wj);
      }
    }
    for (var k = 0u; k < P.nK; k++) { pe += pout[2u * (g * P.nK + k)].w; }
    if (P.tetX > 0.0 || P.tetR > 0.0) {
      let c0 = consts[CB + 4u * i]; let q0 = consts[CB + 4u * i + 1u]; let qe = qmul(sIn[SW * g + 1u], qconj(q0)); let dx = sIn[SW * g].xyz - c0.xyz;
      te += 0.5 * P.tetX * dot(dx, dx) + 2.0 * P.tetR * (1.0 - qe.x * qe.x);
    }
  }
  let c = select(0.0, num / den, den > 1e-9);
  obs[8u * rep] = ke; obs[8u * rep + 1u] = c;
  obs[8u * rep + 2u] = mix(obs[8u * rep + 2u], c, P.ema);
  obs[8u * rep + 3u] = sp / f32(P.nA);
  obs[8u * rep + 4u] = pe;
  obs[8u * rep + 5u] = te;
}
`;

// ================================================================== JS twins of the hash, the noise and the kernels
const pcg = (v) => { const s = (Math.imul(v, 747796405) + 2891336453) >>> 0; const w = Math.imul(((s >>> ((s >>> 28) + 4)) ^ s) >>> 0, 277803737) >>> 0; return ((w >>> 22) ^ w) >>> 0; };
const u01 = (h) => (h >>> 8) * (1 / 16777216);
function gauss(a, b, c) {
  let h = pcg((a ^ pcg((b ^ pcg(c)) >>> 0)) >>> 0), s = 0;
  for (let k = 0; k < 6; k++) { h = pcg((h + k) >>> 0); s = Math.fround(s + u01(h)); }
  return (s - 3) * 1.41421356;
}
const gvec = (a, i, off, c, out) => { out[0] = gauss(a, i * 8 + off, c); out[1] = gauss(a, i * 8 + off + 1, c); out[2] = gauss(a, i * 8 + off + 2, c); };
const FT = new Float64Array(6), GV = new Float64Array(3);
const IDX = (rep, i, A) => (rep * A + i) * SW * 4;

function jsStep(sIn, sOut, rep, i, P, sys) {
  jsForces(sIn, rep, i, P, sys, FT);
  const g = IDX(rep, i, P.nA);
  let vx = sIn[g + 8], vy = sIn[g + 9], vz = sIn[g + 10], wx = sIn[g + 12], wy = sIn[g + 13], wz = sIn[g + 14];
  const nv = Math.sqrt(2 * P.gV * P.temp * P.dt), nw = Math.sqrt(2 * P.gW * P.temp * P.dt / P.inertia);
  gvec(rep, i, 0, P.step, GV);
  vx += P.dt * (FT[0] - P.gV * vx) + nv * GV[0]; vy += P.dt * (FT[1] - P.gV * vy) + nv * GV[1]; vz += P.dt * (FT[2] - P.gV * vz) + nv * GV[2];
  gvec(rep, i, 3, P.step, GV);
  wx += P.dt * (FT[3] / P.inertia - P.gW * wx) + nw * GV[0]; wy += P.dt * (FT[4] / P.inertia - P.gW * wy) + nw * GV[1]; wz += P.dt * (FT[5] / P.inertia - P.gW * wz) + nw * GV[2];
  if (P.kickKnot === -1 || P.kickKnot === i) {
    gvec(0xC1C1, i, 0, P.kickId, GV);
    let n = Math.hypot(GV[0] + 1e-9, GV[1], GV[2]); vx += P.kickV * (GV[0] + 1e-9) / n; vy += P.kickV * GV[1] / n; vz += P.kickV * GV[2] / n;
    gvec(0xC1C1, i, 3, P.kickId, GV);
    n = Math.hypot(GV[0] + 1e-9, GV[1], GV[2]); wx += P.kickW * (GV[0] + 1e-9) / n; wy += P.kickW * GV[1] / n; wz += P.kickW * GV[2] / n;
  }
  const qw = sIn[g + 4], qx = sIn[g + 5], qy = sIn[g + 6], qz = sIn[g + 7], h = 0.5 * P.dt;
  let nw_ = qw + h * (-wx * qx - wy * qy - wz * qz), nx = qx + h * (wx * qw + wy * qz - wz * qy);
  let ny = qy + h * (-wx * qz + wy * qw + wz * qx), nz = qz + h * (wx * qy - wy * qx + wz * qw);
  const nn = Math.hypot(nw_, nx, ny, nz); nw_ /= nn; nx /= nn; ny /= nn; nz /= nn;
  const e3x = 2 * (nx * nz + nw_ * ny), e3y = 2 * (ny * nz - nw_ * nx), e3z = 1 - 2 * (nx * nx + ny * ny);
  sOut[g] = sIn[g] + P.dt * vx; sOut[g + 1] = sIn[g + 1] + P.dt * vy; sOut[g + 2] = sIn[g + 2] + P.dt * vz;
  sOut[g + 3] = sIn[g + 3] + P.dt * (wx * e3x + wy * e3y + wz * e3z);
  sOut[g + 4] = nw_; sOut[g + 5] = nx; sOut[g + 6] = ny; sOut[g + 7] = nz;
  sOut[g + 8] = vx; sOut[g + 9] = vy; sOut[g + 10] = vz; sOut[g + 11] = 0; sOut[g + 12] = wx; sOut[g + 13] = wy; sOut[g + 14] = wz; sOut[g + 15] = 0;
  sOut[g + 16] = sOut[g + 17] = sOut[g + 18] = sOut[g + 19] = 0;
}
function jsObserve(S, rep, P, sys, obs) {
  let ke = 0, num = 0, den = 0, sp = 0;
  for (let i = 0; i < P.nA; i++) {
    const g = IDX(rep, i, P.nA), w2 = S[g + 12] ** 2 + S[g + 13] ** 2 + S[g + 14] ** 2;
    ke += 0.5 * (S[g + 8] ** 2 + S[g + 9] ** 2 + S[g + 10] ** 2) + 0.5 * P.inertia * w2;
    const wl = Math.sqrt(w2); sp += wl;
    for (let k = 0; k < P.nC; k++) {
      const j = sys.cnb[i * P.nC + k];
      if (j > i) { const gj = IDX(rep, j, P.nA); num += S[g + 12] * S[gj + 12] + S[g + 13] * S[gj + 13] + S[g + 14] * S[gj + 14]; den += wl * Math.hypot(S[gj + 12], S[gj + 13], S[gj + 14]); }
    }
  }
  const c = den > 1e-4 ? num / den : 0, o = 8 * rep;
  obs[o] = ke; obs[o + 1] = c; obs[o + 2] += P.ema * (c - obs[o + 2]); obs[o + 3] = sp / P.nA; obs[o + 4] = 0;
}

// ---- spec
function jsStations(S, stn, rep, i, P, sys) {
  const g = IDX(rep, i, P.nA), gi = rep * P.nA + i, C = sys.consts, kind = C[4 * (CB + 4 * i + 3) + 2];
  const x = S[g], y = S[g + 1], z = S[g + 2], qw = S[g + 4], qx = S[g + 5], qy = S[g + 6], qz = S[g + 7];
  const m00 = 1 - 2 * (qy * qy + qz * qz), m01 = 2 * (qx * qy - qw * qz), m02 = 2 * (qx * qz + qw * qy);
  const m10 = 2 * (qx * qy + qw * qz), m11 = 1 - 2 * (qx * qx + qz * qz), m12 = 2 * (qy * qz - qw * qx);
  const m20 = 2 * (qx * qz - qw * qy), m21 = 2 * (qy * qz + qw * qx), m22 = 1 - 2 * (qx * qx + qy * qy);
  for (let m = 0; m < 54; m++) {
    const a = 4 * (kind * 54 + m), b = 4 * (108 + kind * 54 + m), o = (gi * 54 + m) * 6;
    stn[o] = x + m00 * C[a] + m01 * C[a + 1] + m02 * C[a + 2]; stn[o + 1] = y + m10 * C[a] + m11 * C[a + 1] + m12 * C[a + 2]; stn[o + 2] = z + m20 * C[a] + m21 * C[a + 1] + m22 * C[a + 2];
    stn[o + 3] = m00 * C[b] + m01 * C[b + 1] + m02 * C[b + 2]; stn[o + 4] = m10 * C[b] + m11 * C[b + 1] + m12 * C[b + 2]; stn[o + 5] = m20 * C[b] + m21 * C[b + 1] + m22 * C[b + 2];
  }
}
function jsSpecPair(S, stn, pout, rep, i, k, P, sys) {
  const A = P.nA, n = (rep * A + i) * P.nK + k, o = 8 * n, C = sys.consts, jf = sys.nbr[4 * (i * P.nK + k)];
  pout.fill(0, o, o + 8);
  if (jf < 0) return;
  const j = jf, gi = IDX(rep, i, A), gj = IDX(rep, j, A), si = rep * A + i, sj = rep * A + j;
  const rti = C[4 * (CB + 4 * i + 3)], dsi = C[4 * (CB + 4 * i + 3) + 1], kinds_i = C[4 * (CB + 4 * i + 3) + 2];
  const rtj = C[4 * (CB + 4 * j + 3)], dsj = C[4 * (CB + 4 * j + 3) + 1], kinds_j = C[4 * (CB + 4 * j + 3) + 2];
  const sig2 = rti * rti + rtj * rtj, rsum = rti + rtj, fac = (dsi * dsj) / (4 * Math.PI * 3);
  const xi = S[gi], yi = S[gi + 1], zi = S[gi + 2], xj = S[gj], yj = S[gj + 1], zj = S[gj + 2];
  const e3 = (g) => { const qw = S[g + 4], qx = S[g + 5], qy = S[g + 6], qz = S[g + 7]; return [2 * (qx * qz + qw * qy), 2 * (qy * qz - qw * qx), 1 - 2 * (qx * qx + qy * qy)]; };
  const ei = e3(gi), ej = e3(gj), s = ei[0] * ej[0] + ei[1] * ej[1] + ei[2] * ej[2];
  const like = kinds_i === kinds_j ? 1 : 0, pp = kinds_i === 1 && kinds_j === 1 ? 1 : 0;
  const cS = -G_S + C_FB * Math.max(0, -s) + P.pauli * G_S * 0.5 * (1 + s) * like;
  const kw = P.kw / 3, rg = GEAR_RG * rsum, gg = P.gGear;
  const vi = [S[gi + 8], S[gi + 9], S[gi + 10]], wi = [S[gi + 12], S[gi + 13], S[gi + 14]], vj = [S[gj + 8], S[gj + 9], S[gj + 10]], wj = [S[gj + 12], S[gj + 13], S[gj + 14]];
  let Fx = 0, Fy = 0, Fz = 0, tx = 0, ty = 0, tz = 0, V = 0, sumS = 0;
  const E2 = R_E * R_E;
  for (let t = 0; t < 3; t++) for (let a = 0; a < 18; a++) {
    const ia = ((si * 54) + t * 18 + a) * 6, Xax = stn[ia], Xay = stn[ia + 1], Xaz = stn[ia + 2], Tax = stn[ia + 3], Tay = stn[ia + 4], Taz = stn[ia + 5];
    const armx = Xax - xi, army = Xay - yi, armz = Xaz - zi;
    const uix = vi[0] + wi[1] * armz - wi[2] * army, uiy = vi[1] + wi[2] * armx - wi[0] * armz, uiz = vi[2] + wi[0] * army - wi[1] * armx;
    let Fax = 0, Fay = 0, Faz = 0, Gx = 0, Gy = 0, Gz = 0;
    for (let b = 0; b < 18; b++) {
      const ib = ((sj * 54) + t * 18 + b) * 6, dx = Xax - stn[ib], dy = Xay - stn[ib + 1], dz = Xaz - stn[ib + 2];
      const Tbx = stn[ib + 3], Tby = stn[ib + 4], Tbz = stn[ib + 5];
      const r2 = dx * dx + dy * dy + dz * dz, u = r2 + sig2, d = Math.sqrt(u), g = E2 / (u + E2);
      const fS = (g * Math.exp(-d / R_2PI)) / d, fM = (g * Math.exp(-d / R_PI)) / d;
      const base = -1 / (u + E2) - 0.5 / u, fSp = fS * (base - 0.5 / (d * R_2PI)), fMp = fM * (base - 0.5 / (d * R_PI));
      const td = Tax * Tbx + Tay * Tby + Taz * Tbz, r = Math.sqrt(Math.max(r2, 1e-30)), pen = Math.max(rsum - r, 0);
      V += fac * (cS * fS - G_M * td * fM + G_B / (u * u)) + kw * 0.5 * pen * pen;
      const dvdu = fac * (cS * fSp - G_M * td * fMp - (2 * G_B) / (u * u * u)) - (kw * pen) / (2 * r), m = -2 * dvdu;
      let fx = m * dx, fy = m * dy, fz = m * dz;
      if (gg > 0) {
        const wgt = Math.max(1 - r / rg, 0) / 3;
        if (wgt > 0) {
          const ajx = stn[ib] - xj, ajy = stn[ib + 1] - yj, ajz = stn[ib + 2] - zj;
          const vrx = uix - (vj[0] + wj[1] * ajz - wj[2] * ajy), vry = uiy - (vj[1] + wj[2] * ajx - wj[0] * ajz), vrz = uiz - (vj[2] + wj[0] * ajy - wj[1] * ajx);
          const dn = (vrx * dx + vry * dy + vrz * dz) / (r * r), k = -gg * wgt;
          fx += k * (vrx - dn * dx); fy += k * (vry - dn * dy); fz += k * (vrz - dn * dz);
        }
      }
      Fax += fx; Fay += fy; Faz += fz;
      const c = fac * G_M * fM; Gx += c * Tbx; Gy += c * Tby; Gz += c * Tbz;
      sumS += fS;
    }
    Fx += Fax; Fy += Fay; Fz += Faz;
    tx += army * Faz - armz * Fay + Tay * Gz - Taz * Gy; ty += armz * Fax - armx * Faz + Taz * Gx - Tax * Gz; tz += armx * Fay - army * Fax + Tax * Gy - Tay * Gx;
  }
  sumS *= fac;
  const dcs = -C_FB * (s < 0 ? 1 : 0) + 0.5 * P.pauli * G_S * like;
  const cx = ei[1] * ej[2] - ei[2] * ej[1], cy = ei[2] * ej[0] - ei[0] * ej[2], cz = ei[0] * ej[1] - ei[1] * ej[0];
  tx -= dcs * sumS * cx; ty -= dcs * sumS * cy; tz -= dcs * sumS * cz;
  const dcx = xi - xj, dcy = yi - yj, dcz = zi - zj, dc2 = dcx * dcx + dcy * dcy + dcz * dcz + R2_EP, vC = (pp * ALPHA * HBAR_C) / Math.sqrt(dc2);
  Fx += (vC / dc2) * dcx; Fy += (vC / dc2) * dcy; Fz += (vC / dc2) * dcz;
  pout[o] = Fx; pout[o + 1] = Fy; pout[o + 2] = Fz; pout[o + 3] = 0.5 * (V + vC); pout[o + 4] = tx; pout[o + 5] = ty; pout[o + 6] = tz;
}
/** The same as jsSpecPair, for the pair (i, j) once: fills the slot of i and the slot of j (the GPU computes both ordered pairs). */
const FBX = new Float64Array(18), FBY = new Float64Array(18), FBZ = new Float64Array(18), GBX = new Float64Array(18), GBY = new Float64Array(18), GBZ = new Float64Array(18);
function jsSpecPairSym(S, stn, pout, rep, i, k, P, sys) {
  const A = P.nA, ni = (rep * A + i) * P.nK + k, jf = sys.nbr[4 * (i * P.nK + k)];
  const j = jf, nj = (rep * A + j) * P.nK + sys.rev[i * P.nK + k], oi = 8 * ni, oj = 8 * nj, C = sys.consts;
  const gi = IDX(rep, i, A), gj = IDX(rep, j, A), si = rep * A + i, sj = rep * A + j;
  const rti = C[4 * (CB + 4 * i + 3)], dsi = C[4 * (CB + 4 * i + 3) + 1], ki = C[4 * (CB + 4 * i + 3) + 2];
  const rtj = C[4 * (CB + 4 * j + 3)], dsj = C[4 * (CB + 4 * j + 3) + 1], kj = C[4 * (CB + 4 * j + 3) + 2];
  const sig2 = rti * rti + rtj * rtj, rsum = rti + rtj, fac = (dsi * dsj) / (4 * Math.PI * 3);
  const xi = S[gi], yi = S[gi + 1], zi = S[gi + 2], xj = S[gj], yj = S[gj + 1], zj = S[gj + 2];
  const e3 = (g) => { const qw = S[g + 4], qx = S[g + 5], qy = S[g + 6], qz = S[g + 7]; return [2 * (qx * qz + qw * qy), 2 * (qy * qz - qw * qx), 1 - 2 * (qx * qx + qy * qy)]; };
  const ei = e3(gi), ej = e3(gj), s = ei[0] * ej[0] + ei[1] * ej[1] + ei[2] * ej[2];
  const like = ki === kj ? 1 : 0, pp = ki === 1 && kj === 1 ? 1 : 0;
  const cS = -G_S + C_FB * Math.max(0, -s) + P.pauli * G_S * 0.5 * (1 + s) * like;
  const kw = P.kw / 3, rg = GEAR_RG * rsum, gg = P.gGear, E2 = R_E * R_E;
  const vix = S[gi + 8], viy = S[gi + 9], viz = S[gi + 10], wix = S[gi + 12], wiy = S[gi + 13], wiz = S[gi + 14];
  const vjx = S[gj + 8], vjy = S[gj + 9], vjz = S[gj + 10], wjx = S[gj + 12], wjy = S[gj + 13], wjz = S[gj + 14];
  let Fx = 0, Fy = 0, Fz = 0, tx = 0, ty = 0, tz = 0, ux = 0, uy = 0, uz = 0, V = 0, sumS = 0;
  for (let t = 0; t < 3; t++) {
    FBX.fill(0); FBY.fill(0); FBZ.fill(0); GBX.fill(0); GBY.fill(0); GBZ.fill(0);
    for (let a = 0; a < 18; a++) {
      const ia = ((si * 54) + t * 18 + a) * 6, Xax = stn[ia], Xay = stn[ia + 1], Xaz = stn[ia + 2], Tax = stn[ia + 3], Tay = stn[ia + 4], Taz = stn[ia + 5];
      const armx = Xax - xi, army = Xay - yi, armz = Xaz - zi;
      const uix = vix + wiy * armz - wiz * army, uiy = viy + wiz * armx - wix * armz, uiz = viz + wix * army - wiy * armx;
      let Fax = 0, Fay = 0, Faz = 0, Gx = 0, Gy = 0, Gz = 0;
      for (let b = 0; b < 18; b++) {
        const ib = ((sj * 54) + t * 18 + b) * 6, dx = Xax - stn[ib], dy = Xay - stn[ib + 1], dz = Xaz - stn[ib + 2];
        const Tbx = stn[ib + 3], Tby = stn[ib + 4], Tbz = stn[ib + 5];
        const r2 = dx * dx + dy * dy + dz * dz, u = r2 + sig2, d = Math.sqrt(u), g = E2 / (u + E2);
        const fS = (g * Math.exp(-d / R_2PI)) / d, fM = (g * Math.exp(-d / R_PI)) / d;
        const base = -1 / (u + E2) - 0.5 / u, fSp = fS * (base - 0.5 / (d * R_2PI)), fMp = fM * (base - 0.5 / (d * R_PI));
        const td = Tax * Tbx + Tay * Tby + Taz * Tbz, r = Math.sqrt(Math.max(r2, 1e-30)), pen = Math.max(rsum - r, 0);
        V += fac * (cS * fS - G_M * td * fM + G_B / (u * u)) + kw * 0.5 * pen * pen;
        const dvdu = fac * (cS * fSp - G_M * td * fMp - (2 * G_B) / (u * u * u)) - (kw * pen) / (2 * r), m = -2 * dvdu;
        let fx = m * dx, fy = m * dy, fz = m * dz;
        if (gg > 0) {
          const wgt = Math.max(1 - r / rg, 0) / 3;
          if (wgt > 0) {
            const ajx = stn[ib] - xj, ajy = stn[ib + 1] - yj, ajz = stn[ib + 2] - zj;
            const vrx = uix - (vjx + wjy * ajz - wjz * ajy), vry = uiy - (vjy + wjz * ajx - wjx * ajz), vrz = uiz - (vjz + wjx * ajy - wjy * ajx);
            const dn = (vrx * dx + vry * dy + vrz * dz) / (r * r), kk = -gg * wgt;
            fx += kk * (vrx - dn * dx); fy += kk * (vry - dn * dy); fz += kk * (vrz - dn * dz);
          }
        }
        Fax += fx; Fay += fy; Faz += fz;
        FBX[b] -= fx; FBY[b] -= fy; FBZ[b] -= fz;
        const c = fac * G_M * fM;
        Gx += c * Tbx; Gy += c * Tby; Gz += c * Tbz;
        GBX[b] += c * Tax; GBY[b] += c * Tay; GBZ[b] += c * Taz;
        sumS += fS;
      }
      Fx += Fax; Fy += Fay; Fz += Faz;
      tx += army * Faz - armz * Fay + Tay * Gz - Taz * Gy; ty += armz * Fax - armx * Faz + Taz * Gx - Tax * Gz; tz += armx * Fay - army * Fax + Tax * Gy - Tay * Gx;
    }
    for (let b = 0; b < 18; b++) {
      const ib = ((sj * 54) + t * 18 + b) * 6, armx = stn[ib] - xj, army = stn[ib + 1] - yj, armz = stn[ib + 2] - zj, Tbx = stn[ib + 3], Tby = stn[ib + 4], Tbz = stn[ib + 5];
      ux += army * FBZ[b] - armz * FBY[b] + Tby * GBZ[b] - Tbz * GBY[b]; uy += armz * FBX[b] - armx * FBZ[b] + Tbz * GBX[b] - Tbx * GBZ[b]; uz += armx * FBY[b] - army * FBX[b] + Tbx * GBY[b] - Tby * GBX[b];
    }
  }
  sumS *= fac;
  const dcs = -C_FB * (s < 0 ? 1 : 0) + 0.5 * P.pauli * G_S * like;
  const cx = ei[1] * ej[2] - ei[2] * ej[1], cy = ei[2] * ej[0] - ei[0] * ej[2], cz = ei[0] * ej[1] - ei[1] * ej[0];
  tx -= dcs * sumS * cx; ty -= dcs * sumS * cy; tz -= dcs * sumS * cz;
  ux += dcs * sumS * cx; uy += dcs * sumS * cy; uz += dcs * sumS * cz;
  const dcx = xi - xj, dcy = yi - yj, dcz = zi - zj, dc2 = dcx * dcx + dcy * dcy + dcz * dcz + R2_EP, vC = (pp * ALPHA * HBAR_C) / Math.sqrt(dc2);
  Fx += (vC / dc2) * dcx; Fy += (vC / dc2) * dcy; Fz += (vC / dc2) * dcz;
  const ve = 0.5 * (V + vC);
  pout[oi] = Fx; pout[oi + 1] = Fy; pout[oi + 2] = Fz; pout[oi + 3] = ve; pout[oi + 4] = tx; pout[oi + 5] = ty; pout[oi + 6] = tz; pout[oi + 7] = 0;
  pout[oj] = -Fx; pout[oj + 1] = -Fy; pout[oj + 2] = -Fz; pout[oj + 3] = ve; pout[oj + 4] = ux; pout[oj + 5] = uy; pout[oj + 6] = uz; pout[oj + 7] = 0;
}
const qmulJ = (a, b, o) => {
  const w = a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3], x = a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2];
  const y = a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1], z = a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0];
  o[0] = w; o[1] = x; o[2] = y; o[3] = z; return o;
};
const qrotJ = (q, v, o) => {
  const [w, x, y, z] = q, cx = y * v[2] - z * v[1] + w * v[0], cy = z * v[0] - x * v[2] + w * v[1], cz = x * v[1] - y * v[0] + w * v[2];
  o[0] = v[0] + 2 * (y * cz - z * cy); o[1] = v[1] + 2 * (z * cx - x * cz); o[2] = v[2] + 2 * (x * cy - y * cx); return o;
};
const Q1 = [0, 0, 0, 0], Q2 = [0, 0, 0, 0], Q3 = [0, 0, 0, 0], V1 = [0, 0, 0], V2 = [0, 0, 0], V3 = [0, 0, 0], ZZ = [0, 0, 1];
function jsDrift(q, L, I1, I3, S, h) {
  const e3 = qrotJ(q, ZZ, V3), c = (e3[0] * L[0] + e3[1] * L[1] + e3[2] * L[2]) * (1 / I3 - 1 / I1) - S / I3;
  const a = [L[0] * (h / I1), L[1] * (h / I1), L[2] * (h / I1)], th = Math.hypot(a[0], a[1], a[2]);
  const qa = th < 1e-9 ? [1, 0.5 * a[0], 0.5 * a[1], 0.5 * a[2]] : [Math.cos(0.5 * th), (Math.sin(0.5 * th) / th) * a[0], (Math.sin(0.5 * th) / th) * a[1], (Math.sin(0.5 * th) / th) * a[2]];
  const qz = [Math.cos(0.5 * c * h), 0, 0, Math.sin(0.5 * c * h)];
  qmulJ(qmulJ(qa, q, Q1), qz, Q2);
  const n = Math.hypot(Q2[0], Q2[1], Q2[2], Q2[3]);
  q[0] = Q2[0] / n; q[1] = Q2[1] / n; q[2] = Q2[2] / n; q[3] = Q2[3] / n;
}
const omegaJ = (q, L, I1, I3, S, o) => {
  const e3 = qrotJ(q, ZZ, V3), lx = L[0] - S * e3[0], ly = L[1] - S * e3[1], lz = L[2] - S * e3[2], d = (1 / I3 - 1 / I1) * (e3[0] * lx + e3[1] * ly + e3[2] * lz);
  o[0] = lx / I1 + d * e3[0]; o[1] = ly / I1 + d * e3[1]; o[2] = lz / I1 + d * e3[2]; return o;
};
const qs = [1, 0, 0, 0], Ls = [0, 0, 0], ps = [0, 0, 0], Ws = [0, 0, 0], Conj = [1, 0, 0, 0];
function jsSpecIntegrate(sIn, sOut, pout, rep, i, P, sys) {
  const A = P.nA, g = IDX(rep, i, A), gi = rep * A + i, C = sys.consts, h = P.dt;
  const M = C[4 * (CB + 4 * i + 2)], I1 = C[4 * (CB + 4 * i + 2) + 1], I3 = C[4 * (CB + 4 * i + 2) + 2], S = C[4 * (CB + 4 * i + 2) + 3] * P.spinOn;
  let Fx = 0, Fy = 0, Fz = 0, tx = 0, ty = 0, tz = 0;
  for (let k = 0; k < P.nK; k++) { const o = 8 * (gi * P.nK + k); Fx += pout[o]; Fy += pout[o + 1]; Fz += pout[o + 2]; tx += pout[o + 4]; ty += pout[o + 5]; tz += pout[o + 6]; }
  qs[0] = sIn[g + 4]; qs[1] = sIn[g + 5]; qs[2] = sIn[g + 6]; qs[3] = sIn[g + 7];
  if (P.tetX > 0 || P.tetR > 0) {
    const cb = 4 * (CB + 4 * i), a0 = C[cb + 4], ax = -C[cb + 5], ay = -C[cb + 6], az = -C[cb + 7];       // conj(q0)
    const ew = qs[0] * a0 - qs[1] * ax - qs[2] * ay - qs[3] * az, ex = qs[0] * ax + qs[1] * a0 + qs[2] * az - qs[3] * ay;
    const ey = qs[0] * ay - qs[1] * az + qs[2] * a0 + qs[3] * ax, ez = qs[0] * az + qs[1] * ay - qs[2] * ax + qs[3] * a0;
    Fx -= P.tetX * (sIn[g] - C[cb]); Fy -= P.tetX * (sIn[g + 1] - C[cb + 1]); Fz -= P.tetX * (sIn[g + 2] - C[cb + 2]);
    tx -= 2 * P.tetR * ew * ex; ty -= 2 * P.tetR * ew * ey; tz -= 2 * P.tetR * ew * ez;
  }
  ps[0] = M * sIn[g + 8] + h * Fx; ps[1] = M * sIn[g + 9] + h * Fy; ps[2] = M * sIn[g + 10] + h * Fz;
  Ls[0] = sIn[g + 16] + h * tx; Ls[1] = sIn[g + 17] + h * ty; Ls[2] = sIn[g + 18] + h * tz;
  let x = sIn[g], y = sIn[g + 1], z = sIn[g + 2];
  if (P.kickKnot === -1 || P.kickKnot === i) {
    gvec(0xC1C1, i, 0, P.kickId, GV);
    const n = Math.hypot(GV[0] + 1e-9, GV[1], GV[2]);
    ps[0] += M * P.kickV * (GV[0] + 1e-9) / n; ps[1] += M * P.kickV * GV[1] / n; ps[2] += M * P.kickV * GV[2] / n;
    const sg = gauss(0xC1C1, i * 8 + 3, P.kickId) >= 0 ? 1 : -1, e3 = qrotJ(qs, ZZ, V1);
    Ls[0] += I3 * P.kickW * sg * e3[0]; Ls[1] += I3 * P.kickW * sg * e3[1]; Ls[2] += I3 * P.kickW * sg * e3[2];
  }
  x += 0.5 * h * ps[0] / M; y += 0.5 * h * ps[1] / M; z += 0.5 * h * ps[2] / M;
  jsDrift(qs, Ls, I1, I3, S, 0.5 * h);
  if (P.gV > 0) {
    const c = Math.exp(-P.gV * h), sq = Math.sqrt(Math.max(0, 1 - c * c));
    gvec(rep, i, 0, P.step, GV);
    const sm = sq * Math.sqrt(M * P.temp);
    ps[0] = c * ps[0] + sm * GV[0]; ps[1] = c * ps[1] + sm * GV[1]; ps[2] = c * ps[2] + sm * GV[2];
    const e3 = qrotJ(qs, ZZ, V1);
    const lam = [Ls[0] - S * e3[0], Ls[1] - S * e3[1], Ls[2] - S * e3[2]];
    Conj[0] = qs[0]; Conj[1] = -qs[1]; Conj[2] = -qs[2]; Conj[3] = -qs[3];
    const lb = qrotJ(Conj, lam, V2);
    gvec(rep, i, 3, P.step, GV);
    const sT = sq * Math.sqrt(P.temp), lx = c * lb[0] + sT * Math.sqrt(I1) * GV[0], ly = c * lb[1] + sT * Math.sqrt(I1) * GV[1], lz = c * lb[2] + sT * Math.sqrt(I3) * GV[2];
    const back = qrotJ(qs, [lx, ly, lz], V2);
    Ls[0] = back[0] + S * e3[0]; Ls[1] = back[1] + S * e3[1]; Ls[2] = back[2] + S * e3[2];
  }
  x += 0.5 * h * ps[0] / M; y += 0.5 * h * ps[1] / M; z += 0.5 * h * ps[2] / M;
  jsDrift(qs, Ls, I1, I3, S, 0.5 * h);
  omegaJ(qs, Ls, I1, I3, S, Ws);
  const e3 = qrotJ(qs, ZZ, V1);
  sOut[g] = x; sOut[g + 1] = y; sOut[g + 2] = z; sOut[g + 3] = sIn[g + 3] + h * (Ws[0] * e3[0] + Ws[1] * e3[1] + Ws[2] * e3[2]);
  sOut[g + 4] = qs[0]; sOut[g + 5] = qs[1]; sOut[g + 6] = qs[2]; sOut[g + 7] = qs[3];
  sOut[g + 8] = ps[0] / M; sOut[g + 9] = ps[1] / M; sOut[g + 10] = ps[2] / M; sOut[g + 11] = 0;
  sOut[g + 12] = Ws[0]; sOut[g + 13] = Ws[1]; sOut[g + 14] = Ws[2]; sOut[g + 15] = 0;
  sOut[g + 16] = Ls[0]; sOut[g + 17] = Ls[1]; sOut[g + 18] = Ls[2]; sOut[g + 19] = 0;
}
function jsObserveSpec(S, pout, rep, P, sys, obs) {
  let ke = 0, pe = 0, te = 0, num = 0, den = 0, sp = 0;
  const C = sys.consts;
  for (let i = 0; i < P.nA; i++) {
    const g = IDX(rep, i, P.nA), gi = rep * P.nA + i, M = C[4 * (CB + 4 * i + 2)], Sx = C[4 * (CB + 4 * i + 2) + 3] * P.spinOn;
    qs[0] = S[g + 4]; qs[1] = S[g + 5]; qs[2] = S[g + 6]; qs[3] = S[g + 7];
    const e3 = qrotJ(qs, ZZ, V1), wx = S[g + 12], wy = S[g + 13], wz = S[g + 14];
    const lx = S[g + 16] - Sx * e3[0], ly = S[g + 17] - Sx * e3[1], lz = S[g + 18] - Sx * e3[2];
    ke += 0.5 * M * (S[g + 8] ** 2 + S[g + 9] ** 2 + S[g + 10] ** 2) + 0.5 * (lx * wx + ly * wy + lz * wz);
    const wl = Math.hypot(wx, wy, wz); sp += wl;
    for (let k = 0; k < P.nC; k++) {
      const j = sys.cnb[i * P.nC + k];
      if (j > i) { const gj = IDX(rep, j, P.nA); num += wx * S[gj + 12] + wy * S[gj + 13] + wz * S[gj + 14]; den += wl * Math.hypot(S[gj + 12], S[gj + 13], S[gj + 14]); }
    }
    for (let k = 0; k < P.nK; k++) pe += pout[8 * (gi * P.nK + k) + 3];
    if (P.tetX > 0 || P.tetR > 0) {
      const cb = 4 * (CB + 4 * i), a0 = C[cb + 4], ax = -C[cb + 5], ay = -C[cb + 6], az = -C[cb + 7];
      const ew = qs[0] * a0 - qs[1] * ax - qs[2] * ay - qs[3] * az;
      te += 0.5 * P.tetX * ((S[g] - C[cb]) ** 2 + (S[g + 1] - C[cb + 1]) ** 2 + (S[g + 2] - C[cb + 2]) ** 2) + 2 * P.tetR * (1 - ew * ew);
    }
  }
  const c = den > 1e-9 ? num / den : 0, o = 8 * rep;
  obs[o] = ke; obs[o + 1] = c; obs[o + 2] += P.ema * (c - obs[o + 2]); obs[o + 3] = sp / P.nA; obs[o + 4] = pe; obs[o + 5] = te;
}

// ================================================================== quaternions and the system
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
const KMAX = 24, DCUT = 1.8, DFULL = 1.4;
/** symmetric neighbour lists of at most `cap` per knot from the pairs closer than `cut`, nearest first */
function neighbourLists(parts, cut, cap) {
  const A = parts.length, pairs = [];
  for (let i = 0; i < A; i++) for (let j = i + 1; j < A; j++) {
    const d = Math.hypot(parts[i].c[0] - parts[j].c[0], parts[i].c[1] - parts[j].c[1], parts[i].c[2] - parts[j].c[2]);
    if (d < cut) pairs.push([d, i, j]);
  }
  pairs.sort((a, b) => a[0] - b[0]);
  const deg = new Int32Array(A), list = Array.from({ length: A }, () => []), kept = [];
  for (const [d, i, j] of pairs) if (deg[i] < cap && deg[j] < cap) { list[i].push([j, d]); list[j].push([i, d]); deg[i]++; deg[j]++; kept.push([i, j]); }
  const nK = Math.max(1, ...deg), idx = new Float32Array(A * nK * 4), cnt = new Int32Array(A * nK).fill(-1);
  for (let n = 0; n < A * nK; n++) idx[4 * n] = -1;
  list.forEach((l, i) => l.forEach(([j, d], k) => { idx[4 * (i * nK + k)] = j; idx[4 * (i * nK + k) + 1] = d; cnt[i * nK + k] = j; }));
  // rev[i * nK + k] = the slot of i in the list of its k-th neighbour (the CPU computes each pair once and fills both slots)
  const rev = new Int32Array(A * nK).fill(-1);
  for (let i = 0; i < A; i++) for (let k = 0; k < nK; k++) { const j = cnt[i * nK + k]; if (j >= 0) for (let kk = 0; kk < nK; kk++) if (cnt[j * nK + kk] === i) rev[i * nK + k] = kk; }
  return { nK, nbr: idx, cnt, pairs: kept, rev };
}
/** Everything the engines share: placement, constants, neighbour lists (built once from the placement). */
function buildSystem(nuc, model) {
  const T = nuc.trefoils, A = T.length, kc = kindConstants();
  const mean = [0, 1, 2].map((i) => T.reduce((s, t) => s + t.centre[i], 0) / A);
  const parts = T.map((t) => ({ kind: t.kind, c: t.centre.map((x, i) => x - mean[i]), q: quatOf(t.frame), b: t.b_u, scale: t.scale_fm, rt: t.r_t_fm }));
  const contact = neighbourLists(parts, DCUT, KMAX);               // touching pairs: the lockstep indicator and the contact lines
  const inter = model.kind !== "spec" ? contact : neighbourLists(parts, model.rcut, 48);
  const consts = new Float32Array((CB + 4 * A) * 4);
  kc.loc.forEach((v, n) => consts.set(v, 4 * n)); kc.tan.forEach((v, n) => consts.set(v, 4 * (108 + n)));
  const init = new Float32Array(A * SW * 4);
  parts.forEach((p, i) => {
    const k = p.kind === "p" ? 1 : 0, c = kc.per[k], b = 4 * (CB + 4 * i);
    consts.set([...p.c, p.scale], b); consts.set(p.q, b + 4); consts.set([c.M, c.I1, c.I3, c.S], b + 8); consts.set([c.rt, c.ds, k, 0], b + 12);
    init.set(p.c, i * SW * 4); init.set(p.q, i * SW * 4 + 4);
    // spin: L = S e3 (at rest in the slow frame)
    const [w, x, y, z] = p.q, S = c.S;
    init.set([S * 2 * (x * z + w * y), S * 2 * (y * z - w * x), S * (1 - 2 * (x * x + y * y))], i * SW * 4 + 16);
  });
  const R = Math.max(...parts.map((p) => Math.hypot(...p.c) + p.scale * 1.05));
  return { model, A, nK: inter.nK, nbr: inter.nbr, rev: inter.rev, nC: contact.nK, cnb: contact.cnt, parts, consts, init, R, pairs: contact.pairs, maxDeg: Math.max(1, ...contact.cnt.length ? [contact.nK] : [1]), omegaS: kc.omegaS };
}

// ================================================================== parameters, shared by both engines
function makeParams(model) {
  return {
    dt: model.h, kPos: model.kPos ?? 0, kTilt: model.kTilt ?? 0, kSpin: model.kSpin ?? 0, gV: 0.6, gW: 0.6, mu: 6, kc: model.kc ?? 0, temp: 0.25, inertia: model.inertia ?? 1,
    dcut: DCUT, dfull: DFULL, nA: 0, nK: 0, nR: 1, step: 0, kickKnot: -2, kickId: 0, ema: 0.05, kw: model.kw ?? 0,
    kickV: model.kickV, kickW: model.kickW, pauli: model.pauli ?? 0, gGear: 0, nC: 0, spinOn: 1, tetX: 0, tetR: 0, exag: 1,
  };
}
const PSTRIDE = 256, PBYTES = 112;
function packParams(p, out, at) {
  const f = new Float32Array(out, at, 28), u = new Uint32Array(out, at, 28), n = new Int32Array(out, at, 28);
  f.set([p.dt, p.kPos, p.kTilt, p.kSpin, p.gV, p.gW, p.mu, p.kc, p.temp, p.inertia, p.dcut, p.dfull]);
  u[12] = p.nA; u[13] = p.nK; u[14] = p.nR; u[15] = p.step;
  n[16] = p.kickKnot; u[17] = p.kickId; f[18] = p.ema; f[19] = p.kw;
  f[20] = p.kickV; f[21] = p.kickW; f[22] = p.pauli; f[23] = p.gGear;
  u[24] = p.nC; f[25] = p.spinOn; f[26] = p.tetX; f[27] = p.tetR;
}

// ================================================================== engines
function setConsts(sys, c, q) {
  for (let i = 0; i < sys.A; i++) {
    const b = 4 * (CB + 4 * i);
    sys.consts[b] = c[3 * i]; sys.consts[b + 1] = c[3 * i + 1]; sys.consts[b + 2] = c[3 * i + 2];
    sys.consts[b + 4] = q[4 * i]; sys.consts[b + 5] = q[4 * i + 1]; sys.consts[b + 6] = q[4 * i + 2]; sys.consts[b + 7] = q[4 * i + 3];
  }
}

/** His own ansatz, analytically: x = x_eq + sum_k q_k vec_k, rotations through exp([sum_k q_k dtheta_k]x), q_k = sqrt(T)/w_k sin(w_k t + phi) plus the
 *  kicked part of each mode (an exactly rotating, damped oscillator). No integration: nothing can drift from his layout. No modes: a static scene. */
class AnsatzEngine {
  constructor(sys, R, ansatz) {
    this.kind = "analytic"; this.sys = sys; this.R = R; this.model = sys.model; this.busy = false;
    this.modes = (ansatz?.modes ?? []).map((m) => ({ w: Math.sqrt(m.omega2), vec: Float64Array.from(m.vec.flat()), hw: m.hbar_omega_MeV }));
    const nm = this.modes.length, A = sys.A;
    this.phi = new Float64Array(R * nm).map((_, n) => TAU * u01(pcg((Math.imul(n + 1, 2654435761) ^ 0x5bd1e995) >>> 0)));
    this.kickState = new Float64Array(2 * nm);       // per mode: u = q and w = qdot / omega of the kicked part (the same in every copy)
    this.view = new Float32Array(A * SW * 4); this.obs = new Float32Array(R * 8);
    this.T = 0.6; this.exag = 1; this.reset();
  }
  reset(init) {
    if (init) this.sys.init = init;
    this.t = 0; this.kickState.fill(0); this.obs.fill(0); this.view.set(this.sys.init); this.busy = false;
  }
  setLayout() {}
  advance(n, p, kick) {
    const sys = this.sys, nm = this.modes.length, dt = n * p.dt;
    this.T = Math.max(0, p.temp); this.exag = p.exag ?? 1;
    const decay = Math.exp(-p.gV * dt);
    for (let k = 0; k < nm; k++) {
      const th = this.modes[k].w * dt, c = Math.cos(th), s = Math.sin(th), u = this.kickState[2 * k], w = this.kickState[2 * k + 1];
      this.kickState[2 * k] = (u * c + w * s) * decay; this.kickState[2 * k + 1] = (-u * s + w * c) * decay;
    }
    this.t += dt;
    if (kick && nm) this.applyKick(kick, p);
    this.compute(p);
    return n;
  }
  /** a push (momentum M dv) and a twist (angular momentum I3 dw about the knot's own axis), projected on the modes */
  applyKick(kick, p) {
    const C = this.sys.consts, A = this.sys.A, g = [0, 0, 0], init = this.sys.init;
    for (let i = 0; i < A; i++) {
      if (kick.knot !== -1 && kick.knot !== i) continue;
      const M = C[4 * (CB + 4 * i + 2)], I3 = C[4 * (CB + 4 * i + 2) + 2];
      gvec(0xC1C1, i, 0, kick.id, g);
      const n = Math.hypot(g[0] + 1e-9, g[1], g[2]), dv = [p.kickV * (g[0] + 1e-9) / n, p.kickV * g[1] / n, p.kickV * g[2] / n];
      const sg = gauss(0xC1C1, i * 8 + 3, kick.id) >= 0 ? 1 : -1, q = init.subarray(i * SW * 4 + 4, i * SW * 4 + 8);
      const e3 = [2 * (q[1] * q[3] + q[0] * q[2]), 2 * (q[2] * q[3] - q[0] * q[1]), 1 - 2 * (q[1] * q[1] + q[2] * q[2])];
      for (let k = 0; k < this.modes.length; k++) {
        const v = this.modes[k].vec, o = 6 * i;
        const dq = M * (dv[0] * v[o] + dv[1] * v[o + 1] + dv[2] * v[o + 2]) + I3 * p.kickW * sg * (e3[0] * v[o + 3] + e3[1] * v[o + 4] + e3[2] * v[o + 5]);
        this.kickState[2 * k + 1] += dq / this.modes[k].w;
      }
    }
  }
  compute(p) {
    const sys = this.sys, A = sys.A, nm = this.modes.length, R = this.R, init = sys.init, q = new Float64Array(nm), qd = new Float64Array(nm);
    for (let r = 0; r < R; r++) {
      let ke = 0, pe = 0;
      for (let k = 0; k < nm; k++) {
        const m = this.modes[k], a = Math.sqrt(this.T) / m.w, ph = m.w * this.t + this.phi[r * nm + k];
        q[k] = a * Math.sin(ph) + this.kickState[2 * k]; qd[k] = a * m.w * Math.cos(ph) + m.w * this.kickState[2 * k + 1];
        ke += 0.5 * qd[k] * qd[k]; pe += 0.5 * m.w * m.w * q[k] * q[k];
      }
      const om = new Float64Array(3 * A);
      for (let i = 0; i < A; i++) {
        let dx = 0, dy = 0, dz = 0, tx = 0, ty = 0, tz = 0, vx = 0, vy = 0, vz = 0, wx = 0, wy = 0, wz = 0;
        for (let k = 0; k < nm; k++) {
          const v = this.modes[k].vec, o = 6 * i;
          dx += q[k] * v[o]; dy += q[k] * v[o + 1]; dz += q[k] * v[o + 2]; tx += q[k] * v[o + 3]; ty += q[k] * v[o + 4]; tz += q[k] * v[o + 5];
          vx += qd[k] * v[o]; vy += qd[k] * v[o + 1]; vz += qd[k] * v[o + 2]; wx += qd[k] * v[o + 3]; wy += qd[k] * v[o + 4]; wz += qd[k] * v[o + 5];
        }
        om[3 * i] = wx; om[3 * i + 1] = wy; om[3 * i + 2] = wz;
        if (r === 0) {
          const g = i * SW * 4, e = this.exag, th = Math.hypot(tx, ty, tz) * e, k = th < 1e-9 ? 0.5 : Math.sin(0.5 * th) / th;
          const rot = [th < 1e-9 ? 1 : Math.cos(0.5 * th), tx * e * k, ty * e * k, tz * e * k], q0 = [init[g + 4], init[g + 5], init[g + 6], init[g + 7]], o2 = [0, 0, 0, 0];
          qmulJ(rot, q0, o2);
          this.view[g] = init[g] + e * dx; this.view[g + 1] = init[g + 1] + e * dy; this.view[g + 2] = init[g + 2] + e * dz;
          this.view[g + 4] = o2[0]; this.view[g + 5] = o2[1]; this.view[g + 6] = o2[2]; this.view[g + 7] = o2[3];
          this.view[g + 8] = vx; this.view[g + 9] = vy; this.view[g + 10] = vz; this.view[g + 12] = wx; this.view[g + 13] = wy; this.view[g + 14] = wz;
        }
      }
      let num = 0, den = 0, sp = 0;
      for (let i = 0; i < A; i++) {
        const wi = Math.hypot(om[3 * i], om[3 * i + 1], om[3 * i + 2]); sp += wi;
        for (let kk = 0; kk < sys.nC; kk++) {
          const j = sys.cnb[i * sys.nC + kk];
          if (j > i) { num += om[3 * i] * om[3 * j] + om[3 * i + 1] * om[3 * j + 1] + om[3 * i + 2] * om[3 * j + 2]; den += wi * Math.hypot(om[3 * j], om[3 * j + 1], om[3 * j + 2]); }
        }
      }
      const c = den > 1e-9 ? num / den : 0, o = 8 * r;
      this.obs[o] = ke; this.obs[o + 1] = c; this.obs[o + 2] += 0.05 * (c - this.obs[o + 2]); this.obs[o + 3] = sp / A; this.obs[o + 4] = pe; this.obs[o + 5] = 0;
    }
  }
  dispose() {}
}

class CpuEngine {
  constructor(sys, R) {
    this.kind = "CPU"; this.sys = sys; this.R = R; this.model = sys.model;
    const A = sys.A, n = R * A * SW * 4;
    this.a = new Float32Array(n); this.b = new Float32Array(n);
    this.obs = new Float32Array(R * 8); this.view = new Float32Array(A * SW * 4);
    if (this.model.kind === "spec") { this.stn = new Float32Array(R * A * 54 * 6); this.pout = new Float32Array(R * A * sys.nK * 8); }
    this.reset();
  }
  reset(init) {
    if (init) this.sys.init = init;
    const n = this.sys.A * SW * 4;
    for (let r = 0; r < this.R; r++) this.a.set(this.sys.init, r * n);
    this.obs.fill(0); this.view.set(this.a.subarray(0, n)); this.stepNo = 0; this.busy = false;
    if (this.pout) this.pout.fill(0);
  }
  /** the layout the tether (and the placeholder's spring) pulls to: centres c (3 each) and quaternions q (w x y z, 4 each) */
  setLayout(c, q) { setConsts(this.sys, c, q); }
  /** F, torque and V of every knot of replica 0 at the current state (spec model; used by the tests) */
  forcesNow(p) {
    const A = this.sys.A, sys = this.sys;
    Object.assign(p, { nA: A, nK: sys.nK, nR: this.R, nC: sys.nC });
    for (let i = 0; i < A; i++) jsStations(this.a, this.stn, 0, i, p, sys);
    this.pout.fill(0); for (let i = 0; i < A; i++) for (let k = 0; k < sys.nK; k++) if (sys.nbr[4 * (i * sys.nK + k)] > i) jsSpecPairSym(this.a, this.stn, this.pout, 0, i, k, p, sys);
    return Array.from({ length: A }, (_, i) => { const s = new Float64Array(7); for (let k = 0; k < sys.nK; k++) { const o = 8 * (i * sys.nK + k); for (let c = 0; c < 3; c++) { s[c] += this.pout[o + c]; s[3 + c] += this.pout[o + 4 + c]; } s[6] += this.pout[o + 3]; } return s; });
  }
  advance(n, p, kick) {
    const A = this.sys.A, sys = this.sys, R = this.R;
    Object.assign(p, { nA: A, nK: sys.nK, nR: R, nC: sys.nC });
    for (let s = 0; s < n; s++) {
      p.step = this.stepNo++; p.kickKnot = s === 0 && kick ? kick.knot : -2; if (kick) p.kickId = kick.id;
      if (this.model.kind === "ph") {
        for (let r = 0; r < R; r++) for (let i = 0; i < A; i++) jsStep(this.a, this.b, r, i, p, sys);
      } else {
        for (let r = 0; r < R; r++) for (let i = 0; i < A; i++) jsStations(this.a, this.stn, r, i, p, sys);
        this.pout.fill(0); for (let r = 0; r < R; r++) for (let i = 0; i < A; i++) for (let k = 0; k < sys.nK; k++) if (sys.nbr[4 * (i * sys.nK + k)] > i) jsSpecPairSym(this.a, this.stn, this.pout, r, i, k, p, sys);
        for (let r = 0; r < R; r++) for (let i = 0; i < A; i++) jsSpecIntegrate(this.a, this.b, this.pout, r, i, p, sys);
      }
      [this.a, this.b] = [this.b, this.a];
    }
    for (let r = 0; r < R; r++) this.model.kind === "ph" ? jsObserve(this.a, r, p, sys, this.obs) : jsObserveSpec(this.a, this.pout, r, p, sys, this.obs);
    this.view.set(this.a.subarray(0, A * SW * 4));
    return n;
  }
  dispose() {}
}

class GpuEngine {
  static async create(sys, R) {
    if (!navigator.gpu) throw new Error("no navigator.gpu");
    const adapter = await navigator.gpu.requestAdapter();
    if (!adapter) throw new Error("no WebGPU adapter");
    const need = Math.min(9, adapter.limits.maxStorageBuffersPerShaderStage);
    const device = await adapter.requestDevice({ requiredLimits: { maxStorageBuffersPerShaderStage: need } });
    const e = new GpuEngine(); e.device = device; e.adapter = adapter;
    device.pushErrorScope("validation");
    const module = device.createShaderModule({ code: WGSL });
    const info = await module.getCompilationInfo();
    const bad = info.messages.filter((m) => m.type === "error").map((m) => `${m.lineNum}: ${m.message}`);
    if (bad.length) throw new Error("WGSL: " + bad.slice(0, 3).join("; "));
    const types = [["uniform", true], ["read-only-storage"], ["storage"], ["read-only-storage"], ["read-only-storage"], ["storage"], ["storage"], ["storage"], ["read-only-storage"]];
    e.layout = device.createBindGroupLayout({ entries: types.map(([type, dyn], binding) => ({ binding, visibility: GPUShaderStage.COMPUTE, buffer: { type, hasDynamicOffset: !!dyn } })) });
    const pl = device.createPipelineLayout({ bindGroupLayouts: [e.layout] });
    e.pipe = {};
    for (const n of ["step", "observe", "sStations", "sPair", "sIntegrate", "observeSpec"]) e.pipe[n] = device.createComputePipeline({ layout: pl, compute: { module, entryPoint: n } });
    const err = await device.popErrorScope();
    if (err) throw new Error("WebGPU: " + err.message);
    device.addEventListener?.("uncapturederror", (ev) => console.warn("WebGPU: " + ev.error.message));
    e.kind = "WebGPU"; e.sys = sys; e.model = sys.model;
    e.setup(R, sys);
    return e;
  }
  setLayout(c, q) { setConsts(this.sys, c, q); this.device.queue.writeBuffer(this.consts, 0, this.sys.consts); }
  /** (re)allocate for R copies of `sys` (a new system when the model or the nucleus changed) */
  setup(R, sys = this.sys) {
    const { device } = this;
    this.sys = sys; this.model = sys.model;
    const A = sys.A, spec = this.model.kind === "spec";
    this.dispose();
    this.R = R;
    const S = GPUBufferUsage.STORAGE, C = GPUBufferUsage.COPY_SRC, D = GPUBufferUsage.COPY_DST;
    const mk = (size, usage) => device.createBuffer({ size: Math.max(16, size), usage });
    const bytes = R * A * SW * 16;
    this.s = [mk(bytes, S | C | D), mk(bytes, S | C | D)];
    this.consts = mk(sys.consts.byteLength, S | D); this.nbr = mk(sys.nbr.byteLength, S | D); this.cnb = mk(sys.cnb.byteLength, S | D);
    this.obsBuf = mk(R * 32, S | C | D);
    this.stn = mk(spec ? R * A * 108 * 16 : 16, S); this.pout = mk(spec ? R * A * sys.nK * 32 : 16, S | D);
    this.ubuf = mk(PSTRIDE * 64, GPUBufferUsage.UNIFORM | D);
    this.obsOff = Math.ceil((A * SW * 16) / 16) * 16;
    this.stage = mk(this.obsOff + R * 32, GPUBufferUsage.MAP_READ | D);
    device.queue.writeBuffer(this.consts, 0, sys.consts); device.queue.writeBuffer(this.nbr, 0, sys.nbr); device.queue.writeBuffer(this.cnb, 0, sys.cnb);
    this.groups = [0, 1].map((k) => device.createBindGroup({ layout: this.layout, entries: [
      { binding: 0, resource: { buffer: this.ubuf, size: PBYTES } }, { binding: 1, resource: { buffer: this.s[k] } }, { binding: 2, resource: { buffer: this.s[1 - k] } },
      { binding: 3, resource: { buffer: this.consts } }, { binding: 4, resource: { buffer: this.nbr } }, { binding: 5, resource: { buffer: this.obsBuf } },
      { binding: 6, resource: { buffer: this.stn } }, { binding: 7, resource: { buffer: this.pout } }, { binding: 8, resource: { buffer: this.cnb } }] }));
    this.view = new Float32Array(A * SW * 4); this.obs = new Float32Array(R * 8);
    this.params = new ArrayBuffer(PSTRIDE * 64);
    this.reset();
  }
  reset(init) {
    const { device, sys, R } = this, A = sys.A;
    if (init) sys.init = init;
    const all = new Float32Array(R * A * SW * 4);
    for (let r = 0; r < R; r++) all.set(sys.init, r * A * SW * 4);
    device.queue.writeBuffer(this.s[0], 0, all);
    device.queue.writeBuffer(this.obsBuf, 0, new Float32Array(R * 8));
    if (this.model.kind === "spec") device.queue.writeBuffer(this.pout, 0, new Float32Array(R * A * sys.nK * 8));
    this.cur = 0; this.stepNo = 0; this.busy = false; this.view.set(sys.init); this.obs.fill(0);
  }
  advance(n, p, kick) {
    if (this.busy) return 0;
    const { device, sys, R } = this, A = sys.A, spec = this.model.kind === "spec", pipe = this.pipe;
    n = Math.min(n, 60);
    Object.assign(p, { nA: A, nK: sys.nK, nR: R, nC: sys.nC });
    const enc = device.createCommandEncoder();
    for (let s = 0; s < n; s++) {
      p.step = this.stepNo++; p.kickKnot = s === 0 && kick ? kick.knot : -2; if (kick) p.kickId = kick.id;
      packParams(p, this.params, s * PSTRIDE);
    }
    if (n === 0) packParams(Object.assign(p, { kickKnot: -2 }), this.params, 0);
    device.queue.writeBuffer(this.ubuf, 0, this.params, 0, Math.max(1, n) * PSTRIDE);
    const pass = enc.beginComputePass();
    const run = (name, count, off) => { pass.setPipeline(pipe[name]); pass.setBindGroup(0, this.groups[this.cur], [off]); pass.dispatchWorkgroups(Math.ceil(count / 64)); };
    for (let s = 0; s < n; s++) {
      if (!spec) run("step", R * A, s * PSTRIDE);
      else { run("sStations", R * A, s * PSTRIDE); run("sPair", R * A * sys.nK, s * PSTRIDE); run("sIntegrate", R * A, s * PSTRIDE); }
      this.cur = 1 - this.cur;
    }
    run(spec ? "observeSpec" : "observe", R, 0);
    pass.end();
    enc.copyBufferToBuffer(this.s[this.cur], 0, this.stage, 0, A * SW * 16);
    enc.copyBufferToBuffer(this.obsBuf, 0, this.stage, this.obsOff, R * 32);
    device.queue.submit([enc.finish()]);
    this.busy = true;
    const stage = this.stage;
    stage.mapAsync(GPUMapMode.READ).then(() => {
      if (stage !== this.stage) return;
      const m = stage.getMappedRange();
      this.view.set(new Float32Array(m, 0, A * SW * 4)); this.obs.set(new Float32Array(m, this.obsOff, R * 8));
      stage.unmap(); this.busy = false; this.reads = (this.reads ?? 0) + 1;
    }, () => { this.busy = false; });
    return n;
  }
  dispose() { for (const b of [...(this.s ?? []), this.consts, this.nbr, this.cnb, this.obsBuf, this.stn, this.pout, this.ubuf, this.stage]) b?.destroy(); }
}
