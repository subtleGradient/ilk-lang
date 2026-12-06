// The webgpu engine: the whole forward pass of a decision on the GPU, as WGSL compute shaders ported from the
// package's vulkan tier (impl/vulkan/*.comp, itself agx's kernels plus a plain-fp32 gemm). One kernel per column, the
// same grids, the same arena carving, the same dispatch order as impl/vulkan/decide_gpu.c. Raw WGSL, no toolkit
// (README: "WebGPU engine" records why not TypeGPU).
//
// CPU work, explicitly: tokenizer, renderer, softmax and tournament (mayaz.js, in JS, as for every engine), and the
// one-time weight packing below (a JS port of impl/c99/_model.c's mayaz_open, written straight into the mapped GPU
// buffer). No Wasm is needed: nothing on the per-decision path is CPU arithmetic beyond the calibrated softmax.
//
// WebGPU differs from the vulkan tier in three ways. No buffer addresses: every kernel sees two storage buffers, W
// (packed weights, read-only) and A (the arena, read-write, inputs at its tail), and takes float offsets into them;
// gemm's operands may live in either, chosen by override constants (one pipeline per combination). No push
// constants: each dispatch's parameters sit in one uniform buffer at a dynamic offset, written once per decision.
// No explicit barriers: WebGPU orders the dispatches of a pass.
import { MayazError } from "./mayaz.js";                 // mayaz.js imports this module dynamically, on first use

const NV = 50368, MAXL = 1536, MAXP = 512, MAXK = 64, D = 256;
const N_TOTAL = 17684480;                                    // floats in golden/weights.f32
const PACKED = N_TOTAL + 64 * 32 + 2 * 512 * 32 + 256 * 96 + 4096;   // as mayaz_open
const SLOT = 256, SLOTS = 320;                               // uniform slots (a decision uses 221)
const IO = 3 * MAXL + 3 * 64;                                // ids, pos, seg (MAXL each), os, oe, z (64 each), as i32/f32
const now = () => (globalThis.performance ? performance.now() : Date.now());

// impl/c99/_prelude.h's INV_FREQ: the graph's exact fp32 values, as C hex floats
const INV_FREQ = ["1.0000000000000p+0", "1.6014740000000p-1", "1.e4383e0000000p-2", "1.4cfa020000000p-2",
  "1.c9f25c0000000p-3", "1.3ae8ea0000000p-3", "1.b119680000000p-4", "1.29d2c60000000p-4", "1.99999a0000000p-5",
  "1.19a9f60000000p-5", "1.8360320000000p-6", "1.0a619c0000000p-6", "1.6e5b7e0000000p-7", "1.f7db100000000p-8",
  "1.5a7abc0000000p-8", "1.dc846e0000000p-9", "1.47ae140000000p-9", "1.c2a98a0000000p-10", "1.35e68e0000000p-10",
  "1.aa35c60000000p-11", "1.2515fe0000000p-11", "1.9315a60000000p-12", "1.152efc0000000p-12", "1.7d36c00000000p-13",
  "1.0624de0000000p-13", "1.6887a00000000p-14", "1.efd74c0000000p-15", "1.54f7d00000000p-15", "1.d4effe0000000p-16",
  "1.4277b80000000p-16", "1.bb7e600000000p-17", "1.30f89a0000000p-17"].map((h) => {
  const [m, e] = h.split("p");
  const [a, b] = m.split(".");
  return Math.fround((parseInt(a, 16) + parseInt(b, 16) / 16 ** b.length) * 2 ** Number(e));
});

// ---- weights: impl/c99/_model.c's packing, into dst (a Float32Array of PACKED floats, zeroed). Returns the offsets.
export function packWeights(src, dst) {
  if (src.length !== N_TOTAL) throw new MayazError("asset-mismatch", `weights: ${src.length} floats, the model needs ${N_TOTAL}`);
  let cur = 0, s = 0;
  const take = (n) => { const p = cur; cur += (n + 31) & ~31; return p; };
  const rd = (n) => { const p = take(n); dst.set(src.subarray(s, s + n), p); s += n; return p; };
  // a matrix [K][N] (in, out) becomes N/32 contiguous panels [K][32]; q (the first 256 columns of wqkv) scaled by 1/8
  const rdm = (K, N, qscale) => {
    const p = take(K * N);
    for (let b = 0; b < N / 32; b++) {
      const sc = qscale && b * 32 < 256 ? 0.125 : 1;
      for (let k = 0; k < K; k++) {
        const i = s + k * N + b * 32, o = p + (b * K + k) * 32;
        if (sc === 1) dst.set(src.subarray(i, i + 32), o);
        else for (let t = 0; t < 32; t++) dst[o + t] = src[i + t] * sc;
      }
    }
    s += K * N;
    return p;
  };
  const w = { layer: [] };
  w.emb = rd(NV * D); w.emb_norm = rd(D);
  for (let l = 0; l < 8; l++) {
    const L = {};
    if (l) L.attn_norm = rd(D);
    L.wqkv = rdm(256, 768, true); L.wo = rdm(256, 256); L.mlp_norm = rd(D); L.wi = rdm(256, 768); L.wmo = rdm(384, 256);
    if (l === 6) w.final_norm = rd(D);
    w.layer.push(L);
  }
  w.head_norm = rd(D); w.head_norm_b = rd(D); w.proj_q = rdm(512, 256); const pqb = rd(D);
  w.norm_q = rd(D); w.norm_q_b = rd(D); w.proj_v = rdm(512, 256); const pvb = rd(D); w.norm_v = rd(D);
  w.bil = rdm(256, 256);
  if (s !== N_TOTAL) throw new MayazError("asset-mismatch", "weights: layout does not match golden/weights.toml");
  w.pq_bias = take(256 * 32); w.pv_bias = take(256 * 64);
  for (let k = 0; k < 256; k++) {
    dst.fill(dst[pqb + k], w.pq_bias + k * 32, w.pq_bias + k * 32 + 32);
    dst.fill(dst[pvb + k], w.pv_bias + k * 64, w.pv_bias + k * 64 + 64);
  }
  w.rope_cos = take(MAXP * 32); w.rope_sin = take(MAXP * 32);
  for (let p = 0; p < MAXP; p++) for (let j = 0; j < 32; j++) {
    const ang = Math.fround(p * INV_FREQ[j]);                // fp32 product, as in the graph (exact in double, rounded once)
    dst[w.rope_cos + p * 32 + j] = Math.cos(ang);
    dst[w.rope_sin + p * 32 + j] = Math.sin(ang);
  }
  if (cur > PACKED) throw new Error("packWeights: layout overflow");
  return w;
}

// ---- kernels: WGSL ports of impl/vulkan/<column>.comp. Each module declares the same three bindings.
const HEAD = (fields) => `
struct Params { ${fields.map((f) => `${f}: i32,`).join(" ")} }
@group(0) @binding(0) var<storage, read> W: array<f32>;
@group(0) @binding(1) var<storage, read_write> A: array<f32>;
@group(0) @binding(2) var<uniform> pc: Params;
fn ai(i: i32) -> i32 { return bitcast<i32>(A[i]); }
var<private> NINF: u32 = 0xff800000u;   // -inf at run time (a const-expression may not produce infinity)
`;
// impl/vulkan/_prelude.glsl: agx's exp and erfc (Cephes exp, Numerical Recipes erfc), unchanged
const PRELUDE = `
fn exp_neg(x0: f32) -> f32 {
  let x = max(x0, -87.33654);
  let n = floor(x * 1.44269504088896341 + 0.5);
  var r = x - n * 0.693359375;
  r = r - n * -2.12194440e-4;
  var p = 1.9875691500e-4;
  p = p * r + 1.3981999507e-3;
  p = p * r + 8.3334519073e-3;
  p = p * r + 4.1665795894e-2;
  p = p * r + 1.6666665459e-1;
  p = p * r + 5.0000001201e-1;
  return (p * r * r + r + 1.0) * bitcast<f32>(u32(i32(n) + 127) << 23u);
}
fn gelu_erfc(a: f32) -> f32 {
  let z = abs(a) * 0.70710678118654752;
  let t = 1.0 / (1.0 + 0.5 * z);
  var p = 0.17087277;
  p = p * t - 0.82215223; p = p * t + 1.48851587; p = p * t - 1.13520398; p = p * t + 0.27886807;
  p = p * t - 0.18628806; p = p * t + 0.09678418; p = p * t + 0.37409196; p = p * t + 1.00002368;
  p = p * t - 1.26551223;
  let e = t * exp_neg(p - z * z);
  return select(2.0 - e, e, a < 0.0) * (0.5 * a);
}
`;
// the row statistics shared by embed and ln: mean, then centred mean and variance, over 256 rows of a column
const STATS = `
var<workgroup> red: array<array<array<f32, 32>, 8>, 2>;
var<workgroup> st: array<array<f32, 32>, 3>;
`;

export const KERNELS = {
  // embed: xT[k][l] = layernorm(E[ids[l]][k]) * g[k], zero past L up to ld (E, g in W; ids in A)
  embed: { wg: [32, 8], p: ["xT", "E", "g", "ids", "L", "ld"], grid: (p) => [(p.ld + 31) >> 5, 1, 1], src: STATS + `
@compute @workgroup_size(32, 8)
fn main(@builtin(local_invocation_id) lid: vec3u, @builtin(workgroup_id) wid: vec3u) {
  let cx = i32(lid.x); let ry = i32(lid.y);
  let l = i32(wid.x) * 32 + cx;
  let on = l < pc.L;
  var row = 0;
  if (on) { row = ai(pc.ids + l) * 256; }
  var s = 0.0;
  if (on) { for (var k = ry * 32; k < ry * 32 + 32; k++) { s += W[pc.E + row + k]; } }
  red[0][ry][cx] = s;
  workgroupBarrier();
  if (ry == 0) { var t = 0.0; for (var q = 0; q < 8; q++) { t += red[0][q][cx]; } st[0][cx] = t * (1.0 / 256.0); }
  workgroupBarrier();
  let m = st[0][cx];
  var c = 0.0; var q2 = 0.0;
  if (on) { for (var k = ry * 32; k < ry * 32 + 32; k++) { let d = W[pc.E + row + k] - m; c += d; q2 += d * d; } }
  red[0][ry][cx] = c;
  red[1][ry][cx] = q2;
  workgroupBarrier();
  if (ry == 0) {
    var tc = 0.0; var tq = 0.0;
    for (var q = 0; q < 8; q++) { tc += red[0][q][cx]; tq += red[1][q][cx]; }
    tc *= 1.0 / 256.0;
    st[1][cx] = tc;
    st[2][cx] = 1.0 / sqrt(tq * (1.0 / 256.0) - tc * tc + 1e-5);
  }
  workgroupBarrier();
  if (l >= pc.ld) { return; }
  let cc = st[1][cx]; let r = st[2][cx];
  for (var k = ry * 32; k < ry * 32 + 32; k++) {
    var v = 0.0;
    if (on) { v = ((W[pc.E + row + k] - m) - cc) * r * W[pc.g + k]; }
    A[pc.xT + k * pc.ld + l] = v;
  }
}` },
  rope_gather: { wg: [64, 1], p: ["cs", "sn", "tc", "ts", "pos", "L", "ld"], grid: (p) => [(p.ld + 63) >> 6, 32, 1], src: `
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  let l = i32(gid.x); let j = i32(gid.y);
  if (l >= pc.ld) { return; }
  var c = 1.0; var s = 0.0;
  if (l < pc.L) { let p = ai(pc.pos + l) * 32 + j; c = W[pc.tc + p]; s = W[pc.ts + p]; }
  A[pc.cs + j * pc.ld + l] = c;
  A[pc.sn + j * pc.ld + l] = s;
}` },
  bias: { wg: [64, 1], p: ["bg", "bl", "pos", "seg", "L", "Lq", "ld"], grid: (p) => [(p.Lq + 63) >> 6, p.Lq, 1], src: `
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  let l = i32(gid.x); let m = i32(gid.y);
  if (l >= pc.Lq) { return; }
  var sm = -1; var sl = -1; var pm = 0; var pl = 0;
  if (m < pc.L) { sm = ai(pc.seg + m); pm = ai(pc.pos + m); }
  if (l < pc.L) { sl = ai(pc.seg + l); pl = ai(pc.pos + l); }
  let eye = m == l;
  let g = eye || (sm >= 0 && sl >= 0 && (sm == 0 || sl == 0 || sm == sl));
  let lo = g && (eye || abs(pm - pl) <= 64);
  let ninf = bitcast<f32>(NINF);
  A[pc.bg + m * pc.ld + l] = select(ninf, 0.0, g);
  A[pc.bl + m * pc.ld + l] = select(ninf, 0.0, lo);
}` },
  // ln: y = layernorm(x) * g (+ b) over 256 rows, for columns < L (g, b in W)
  ln: { wg: [32, 8], p: ["y", "x", "g", "b", "has_b", "L", "ld"], grid: (p) => [(p.L + 31) >> 5, 1, 1], src: STATS + `
@compute @workgroup_size(32, 8)
fn main(@builtin(local_invocation_id) lid: vec3u, @builtin(workgroup_id) wid: vec3u) {
  let cx = i32(lid.x); let ry = i32(lid.y);
  let l = i32(wid.x) * 32 + cx;
  let on = l < pc.L;
  var s = 0.0;
  if (on) { for (var k = ry * 32; k < ry * 32 + 32; k++) { s += A[pc.x + k * pc.ld + l]; } }
  red[0][ry][cx] = s;
  workgroupBarrier();
  if (ry == 0) { var t = 0.0; for (var q = 0; q < 8; q++) { t += red[0][q][cx]; } st[0][cx] = t * (1.0 / 256.0); }
  workgroupBarrier();
  let m = st[0][cx];
  var c = 0.0; var q2 = 0.0;
  if (on) { for (var k = ry * 32; k < ry * 32 + 32; k++) { let d = A[pc.x + k * pc.ld + l] - m; c += d; q2 += d * d; } }
  red[0][ry][cx] = c;
  red[1][ry][cx] = q2;
  workgroupBarrier();
  if (ry == 0) {
    var tc = 0.0; var tq = 0.0;
    for (var q = 0; q < 8; q++) { tc += red[0][q][cx]; tq += red[1][q][cx]; }
    tc *= 1.0 / 256.0;
    st[1][cx] = tc;
    st[2][cx] = 1.0 / sqrt(tq * (1.0 / 256.0) - tc * tc + 1e-5);
  }
  workgroupBarrier();
  if (!on) { return; }
  let cc = st[1][cx]; let r = st[2][cx];
  for (var k = ry * 32; k < ry * 32 + 32; k++) {
    var v = ((A[pc.x + k * pc.ld + l] - m) - cc) * r * W[pc.g + k];
    if (pc.has_b != 0) { v += W[pc.b + k]; }
    A[pc.y + k * pc.ld + l] = v;
  }
}` },
  rope: { wg: [64, 1], p: ["x", "cs", "sn", "L", "ld"], grid: (p) => [(p.L + 63) >> 6, 256, 1], src: `
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  let l = i32(gid.x); let p = i32(gid.y);
  if (l >= pc.L) { return; }
  let d = p % 32;
  let ia = pc.x + ((p / 32) * 64 + d) * pc.ld + l; let ib = ia + 32 * pc.ld;
  let a = A[ia]; let b = A[ib]; let c = A[pc.cs + d * pc.ld + l]; let s = A[pc.sn + d * pc.ld + l];
  A[ia] = a * c - b * s;
  A[ib] = b * c + a * s;
}` },
  softmax: { wg: [32, 8], p: ["s", "r", "L", "M", "ld"], grid: (p) => [(p.L + 31) >> 5, 1, 1], src: `
var<workgroup> red: array<array<f32, 32>, 8>;
var<workgroup> st: array<f32, 32>;
@compute @workgroup_size(32, 8)
fn main(@builtin(local_invocation_id) lid: vec3u, @builtin(workgroup_id) wid: vec3u) {
  let cx = i32(lid.x); let ry = i32(lid.y);
  let l = i32(wid.x) * 32 + cx;
  let on = l < pc.L && pc.M >= 1;
  var mx = bitcast<f32>(NINF);
  if (on) { for (var m = ry; m < pc.M; m += 8) { mx = max(mx, A[pc.s + m * pc.ld + l]); } }
  red[ry][cx] = mx;
  workgroupBarrier();
  if (ry == 0) { var t = red[0][cx]; for (var q = 1; q < 8; q++) { t = max(t, red[q][cx]); } st[cx] = t; }
  workgroupBarrier();
  let cm = st[cx];
  var sum = 0.0;
  if (on) { for (var m = ry; m < pc.M; m += 8) { let e = exp_neg(A[pc.s + m * pc.ld + l] - cm); A[pc.s + m * pc.ld + l] = e; sum += e; } }
  workgroupBarrier();
  red[ry][cx] = sum;
  workgroupBarrier();
  if (ry == 0 && on) { var t = 0.0; for (var q = 0; q < 8; q++) { t += red[q][cx]; } A[pc.r + l] = 1.0 / t; }
}` },
  colscale: { wg: [64, 1], p: ["y", "r", "R", "L", "ld"], grid: (p) => [(p.L + 63) >> 6, p.R, 1], src: `
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  let l = i32(gid.x); let i = i32(gid.y);
  if (l < pc.L) { A[pc.y + i * pc.ld + l] *= A[pc.r + l]; }
}` },
  geglu: { wg: [64, 1], p: ["g", "gu", "L", "ld"], grid: (p) => [(p.L + 63) >> 6, 384, 1], src: `
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  let l = i32(gid.x); let j = i32(gid.y);
  if (l < pc.L) { A[pc.g + j * pc.ld + l] = gelu_erfc(A[pc.gu + j * pc.ld + l]) * A[pc.gu + (j + 384) * pc.ld + l]; }
}` },
  pool: { wg: [64, 1], p: ["qv", "ov", "hT", "os", "oe", "qs", "qe", "K", "ld", "ldo"], grid: () => [4, 1, 1], src: `
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  let k = i32(gid.x);
  var s = 0.0;
  for (var l = pc.qs; l < pc.qe; l++) { s += A[pc.hT + k * pc.ld + l]; }
  for (var c = 0; c < 32; c++) { A[pc.qv + k * 32 + c] = 0.0; A[pc.qv + (k + 256) * 32 + c] = 0.0; }
  A[pc.qv + k * 32] = A[pc.hT + k * pc.ld];
  A[pc.qv + (k + 256) * 32] = s / f32(select(1, pc.qe - pc.qs, pc.qe > pc.qs));
  for (var o = 0; o < pc.ldo; o++) {
    var a = 0.0; var b = 0.0;
    if (o < pc.K) { a = A[pc.hT + k * pc.ld + ai(pc.os + o)]; b = A[pc.hT + k * pc.ld + ai(pc.oe + o)]; }
    A[pc.ov + k * pc.ldo + o] = a;
    A[pc.ov + (k + 256) * pc.ldo + o] = b;
  }
}` },
  bilin: { wg: [64, 1], p: ["z", "vT", "u", "K", "ldv", "ldu"], grid: (p) => [(p.K + 63) >> 6, 1, 1], src: `
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  let o = i32(gid.x);
  if (o >= pc.K) { return; }
  var s = 0.0;
  for (var e = 0; e < 256; e++) { s += A[pc.vT + e * pc.ldv + o] * A[pc.u + e * pc.ldu]; }
  A[pc.z + o] = s / 16.0;
}` },
  // gemm: impl/vulkan/gemm.comp. C[j][i] = Z0[j][i] + sum_k P(k, i) Q(k, j), P and Q in 32-wide panels. Where P, Q and
  // Z0 live (W or A, or no Z0) is fixed per pipeline by override constants. Two paths chosen from the shape alone:
  // big (40 or more 64x64 tiles): 64x64 per workgroup, 4x4 per invocation, K in steps of 16 through workgroup memory;
  // small: 32x32 per workgroup as four groups of 64 that split K, partials summed in a fixed order.
  gemm: { wg: [256, 1], p: ["C", "Z0", "P", "Q", "I", "J", "K", "ldc", "ldz", "ldp", "ldq", "pb", "qb"],
    grid: (p) => { const big = ((p.I + 63) >> 6) * ((p.J + 63) >> 6) >= 40;
      return big ? [(p.I + 63) >> 6, (p.J + 63) >> 6, 1] : [(p.I + 31) >> 5, (p.J + 31) >> 5, 1]; }, src: `
override PW: bool = false;
override QW: bool = false;
override ZK: i32 = 0;            // 0: no Z0, 1: Z0 in A, 2: Z0 in W
var<workgroup> sp: array<vec4f, 512>;
var<workgroup> sq: array<vec4f, 512>;
fn p_at(k: i32, i: i32) -> f32 {
  if (k >= pc.K || i >= pc.I) { return 0.0; }
  let x = pc.P + (i >> 5) * pc.pb + k * pc.ldp + (i & 31);
  if (PW) { return W[x]; }
  return A[x];
}
fn q_at(k: i32, j: i32) -> f32 {
  if (k >= pc.K || j >= pc.J) { return 0.0; }
  let x = pc.Q + (j >> 5) * pc.qb + k * pc.ldq + (j & 31);
  if (QW) { return W[x]; }
  return A[x];
}
fn put(j: i32, i: i32, v: vec4f) {
  if (j >= pc.J) { return; }
  for (var m = 0; m < 4; m++) {
    if (i + m < pc.I) {
      var z = 0.0;
      if (ZK == 1) { z = A[pc.Z0 + j * pc.ldz + i + m]; } else if (ZK == 2) { z = W[pc.Z0 + j * pc.ldz + i + m]; }
      A[pc.C + j * pc.ldc + i + m] = z + v[m];
    }
  }
}
@compute @workgroup_size(256)
fn main(@builtin(local_invocation_index) li: u32, @builtin(workgroup_id) wid: vec3u) {
  let t = i32(li);
  let big = ((pc.I + 63) / 64) * ((pc.J + 63) / 64) >= 40;
  var c0 = vec4f(0.0); var c1 = vec4f(0.0); var c2 = vec4f(0.0); var c3 = vec4f(0.0);
  if (big) {
    let tx = t & 15; let ty = t >> 4;
    let i0 = i32(wid.x) * 64; let j0 = i32(wid.y) * 64;
    for (var k0 = 0; k0 < pc.K; k0 += 16) {
      for (var r = 0; r < 4; r++) {
        let e = t + 256 * r; let kk = e >> 6; let c = e & 63;
        sp[kk * 16 + (c >> 2)][c & 3] = p_at(k0 + kk, i0 + c);
        sq[kk * 16 + (c >> 2)][c & 3] = q_at(k0 + kk, j0 + c);
      }
      workgroupBarrier();
      for (var kk = 0; kk < 16; kk++) {
        let b = sp[kk * 16 + tx]; let a = sq[kk * 16 + ty];
        c0 += a.x * b; c1 += a.y * b; c2 += a.z * b; c3 += a.w * b;
      }
      workgroupBarrier();
    }
    let i = i0 + 4 * tx; let j = j0 + 4 * ty;
    put(j, i, c0); put(j + 1, i, c1); put(j + 2, i, c2); put(j + 3, i, c3);
    return;
  }
  let gq = t >> 6; let lt = t & 63; let tx = lt & 7; let ty = lt >> 3; let base = gq * 128;
  let i0 = i32(wid.x) * 32; let j0 = i32(wid.y) * 32;
  let steps = (pc.K + 63) / 64;
  for (var s = 0; s < steps; s++) {
    let kb = s * 64 + gq * 16;
    for (var r = 0; r < 8; r++) {
      let e = lt + 64 * r; let kk = e >> 5; let c = e & 31;
      sp[base + kk * 8 + (c >> 2)][c & 3] = p_at(kb + kk, i0 + c);
      sq[base + kk * 8 + (c >> 2)][c & 3] = q_at(kb + kk, j0 + c);
    }
    workgroupBarrier();
    for (var kk = 0; kk < 16; kk++) {
      let b = sp[base + kk * 8 + tx]; let a = sq[base + kk * 8 + ty];
      c0 += a.x * b; c1 += a.y * b; c2 += a.z * b; c3 += a.w * b;
    }
    workgroupBarrier();
  }
  let o = (gq & 1) * 256 + (4 * ty) * 8 + tx;
  if (gq < 2) { sp[o] = c0; sp[o + 8] = c1; sp[o + 16] = c2; sp[o + 24] = c3; }
  else        { sq[o] = c0; sq[o + 8] = c1; sq[o + 16] = c2; sq[o + 24] = c3; }
  workgroupBarrier();
  let row = t >> 3; let x = t & 7;
  put(j0 + row, i0 + 4 * x, ((sp[row * 8 + x] + sp[256 + row * 8 + x]) + sq[row * 8 + x]) + sq[256 + row * 8 + x]);
}` },
  // fill: the evidence hook (mayaz_poison): every float of A[off, off + n) set to the bits given
  fill: { wg: [256, 1], p: ["off", "n", "bits"], grid: () => [1024, 1, 1], src: `
@compute @workgroup_size(256)
fn main(@builtin(global_invocation_id) gid: vec3u) {
  for (var i = i32(gid.x); i < pc.n; i += 1024 * 256) { A[pc.off + i] = bitcast<f32>(pc.bits); }
}` },
};
export const wgsl = (name) => HEAD(KERNELS[name].p) + PRELUDE + KERNELS[name].src;
// gemm's operand placements (P in W, Q in W, Z0: 0 none / 1 A / 2 W), all that decide uses
const GEMMS = { "A,W,-": [0, 1, 0], "W,A,-": [1, 0, 0], "A,A,A": [0, 0, 1], "A,A,-": [0, 0, 0], "A,W,A": [0, 1, 1], "A,W,W": [0, 1, 2] };

// the self-check at load: golden/items.jsonl's synthetic/004 (23 tokens, every kernel) and its onnxruntime fp32
// logits. A device that misses them by more than the contract's 1e-4 is refused (and auto or fallback moves on),
// so an untested GPU or driver cannot give wrong decisions silently.
const SELF_CHECK = { id: "synthetic/004",
  ids: [50281, 5092, 891, 2075, 342, 619, 3120, 275, 480, 3682, 50282, 7371, 6860, 32, 50282, 50285, 9290, 17195, 50286, 50285, 35757, 2281, 50286],
  pos: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 15, 16, 17, 18],
  seg: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2],
  qs: 11, qe: 14, os: [15, 19], oe: [18, 22], logits: [3.211987018585205, 2.392686367034912], tol: 1e-4 };

// what the engine needs from an adapter (all within WebGPU's defaults, except possibly the buffer sizes)
function arenaFloats(Lp) {
  return 2756 * Lp + 6 * Lp * Lp + 512 * 32 + 512 * 64 + 256 * 32 * 3 + 256 * 64 * 2;
}
export const NEEDS = {
  maxStorageBufferBindingSize: Math.max(4 * PACKED, 4 * (arenaFloats(MAXL) + IO)),
  maxBufferSize: Math.max(4 * PACKED, 4 * (arenaFloats(MAXL) + IO)),
  maxComputeWorkgroupStorageSize: 16384,
  maxComputeInvocationsPerWorkgroup: 256,
  maxComputeWorkgroupSizeX: 256,
  maxComputeWorkgroupsPerDimension: MAXL,
  maxStorageBuffersPerShaderStage: 2,
  maxUniformBufferBindingSize: SLOT,
};

const adapterInfo = (a) => {
  const i = a.info ?? {};
  return { vendor: i.vendor ?? "", architecture: i.architecture ?? "", device: i.device ?? "", description: i.description ?? "",
    fallbackAdapter: Boolean(i.isFallbackAdapter ?? a.isFallbackAdapter) };
};

// probe: an adapter that can run the engine, or the reason there is none. Cheap: no device, no weights.
// allowFallbackAdapter: accept a software adapter (SwiftShader: WebGPU semantics, CPU work; reported as such).
// needs: extra or stricter limits (the test page uses an impossible one to exercise the insufficient-limits path).
export async function probe({ allowFallbackAdapter = false, powerPreference = "high-performance", needs = {} } = {}) {
  const gpu = globalThis.navigator?.gpu;
  if (!gpu) return { reason: "navigator.gpu is absent (no WebGPU in this browser or context)" };
  let adapter;
  try { adapter = await gpu.requestAdapter({ powerPreference }); } catch (e) { return { reason: `requestAdapter threw: ${e.message}` }; }
  if (!adapter) return { reason: "requestAdapter returned null (WebGPU disabled, blocklisted, or no usable GPU)" };
  const info = adapterInfo(adapter);
  if (info.fallbackAdapter && !allowFallbackAdapter)
    return { reason: `only a fallback (software) adapter is available (${info.vendor} ${info.architecture}); ` +
      "it is not GPU work, so the engine refuses it", info };
  const short = Object.entries({ ...NEEDS, ...needs }).filter(([k, v]) => !(adapter.limits[k] >= v)).map(([k, v]) => `${k} ${adapter.limits[k]} < ${v}`);
  if (short.length) return { reason: `adapter limits too small: ${short.join(", ")}`, info };
  return { adapter, info };
}

export class WebGPUEngine {
  // weights: the verified f32 blob (Uint8Array). Throws MayazError engine-unavailable / out-of-memory.
  static async create(weights, { onProgress = null, allowFallbackAdapter = false, probed = null } = {}) {
    const t = {}, t0 = now();
    const pr = probed ?? await probe({ allowFallbackAdapter });
    if (!pr.adapter) throw new MayazError("engine-unavailable", `webgpu: ${pr.reason}`, pr);
    const adapter = pr.adapter;
    const requiredLimits = {};
    for (const k of ["maxStorageBufferBindingSize", "maxBufferSize"]) requiredLimits[k] = Math.max(NEEDS[k], 0);
    let device;
    try { device = await adapter.requestDevice({ requiredLimits }); }
    catch (e) { throw new MayazError("engine-unavailable", `webgpu: requestDevice failed: ${e.message}`); }
    t.adapterMs = now() - t0;
    const e = new WebGPUEngine(device, pr.info);
    device.lost.then((l) => { e.lost = `${l.reason}${l.message ? `: ${l.message}` : ""}`; });
    device.addEventListener?.("uncapturederror", (ev) => { e.errors.push(ev.error?.message ?? String(ev.error)); });
    try {
      device.pushErrorScope("out-of-memory");
      device.pushErrorScope("validation");
      // pipelines (compiled concurrently) and one shared layout: W, A, and the uniform slot
      const t1 = now();
      e.layout = device.createBindGroupLayout({ entries: [
        { binding: 0, visibility: GPUShaderStage.COMPUTE, buffer: { type: "read-only-storage" } },
        { binding: 1, visibility: GPUShaderStage.COMPUTE, buffer: { type: "storage" } },
        { binding: 2, visibility: GPUShaderStage.COMPUTE, buffer: { type: "uniform", hasDynamicOffset: true, minBindingSize: SLOT } }] });
      const layout = device.createPipelineLayout({ bindGroupLayouts: [e.layout] });
      const jobs = [];
      for (const name of Object.keys(KERNELS)) {
        const module = device.createShaderModule({ code: wgsl(name), label: name });
        jobs.push(module.getCompilationInfo().then((ci) => {
          const errs = ci.messages.filter((m) => m.type === "error");
          if (errs.length) throw new MayazError("engine-unavailable", `webgpu: WGSL ${name}: ` +
            errs.map((m) => `${m.lineNum}:${m.linePos} ${m.message}`).join("; "));
        }));
        const vars = name === "gemm" ? Object.entries(GEMMS) : [["", null]];
        for (const [v, c] of vars) jobs.push(device.createComputePipelineAsync({ layout, label: name + v,
          compute: { module, entryPoint: "main", ...(c ? { constants: { PW: c[0], QW: c[1], ZK: c[2] } } : {}) } })
          .then((p) => { e.pipes[name + v] = p; }));
      }
      await Promise.all(jobs);
      t.compileMs = now() - t1;
      // the weights, packed into a mapped buffer (no second copy in the JS heap)
      const t2 = now();
      e.W = device.createBuffer({ size: 4 * PACKED, usage: GPUBufferUsage.STORAGE, mappedAtCreation: true, label: "W" });
      const src = weights.byteOffset % 4 ? new Float32Array(weights.slice().buffer) :
        new Float32Array(weights.buffer, weights.byteOffset, weights.byteLength >> 2);
      onProgress?.({ stage: "open", loaded: 0, total: weights.byteLength });
      e.w = packWeights(src, new Float32Array(e.W.getMappedRange()));
      e.W.unmap();
      t.packMs = now() - t2;
      e.arenaFloats = arenaFloats(MAXL);
      e.A = device.createBuffer({ size: 4 * (e.arenaFloats + IO), usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_SRC |
        GPUBufferUsage.COPY_DST, label: "A" });
      e.U = device.createBuffer({ size: SLOT * SLOTS, usage: GPUBufferUsage.UNIFORM | GPUBufferUsage.COPY_DST, label: "U" });
      e.R = device.createBuffer({ size: 4 * MAXK, usage: GPUBufferUsage.MAP_READ | GPUBufferUsage.COPY_DST, label: "z" });
      e.bind = device.createBindGroup({ layout: e.layout, entries: [{ binding: 0, resource: { buffer: e.W } },
        { binding: 1, resource: { buffer: e.A } }, { binding: 2, resource: { buffer: e.U, size: SLOT } }] });
      e.params = new ArrayBuffer(SLOT * SLOTS);
      e.gpuBytes = 4 * PACKED + 4 * (e.arenaFloats + IO) + SLOT * SLOTS + 4 * MAXK;
      await device.queue.onSubmittedWorkDone();
      t.uploadMs = now() - t2 - t.packMs;
      onProgress?.({ stage: "open", loaded: weights.byteLength, total: weights.byteLength });
      const verr = await device.popErrorScope();
      const oerr = await device.popErrorScope();
      if (oerr) throw new MayazError("out-of-memory", `webgpu: ${oerr.message}`);
      if (verr) throw new MayazError("engine-unavailable", `webgpu: validation failed while loading: ${verr.message}`);
    } catch (err) {
      e.close();
      if (err instanceof MayazError) throw err;
      throw new MayazError("engine-unavailable", `webgpu: ${err.message}`);
    }
    if (e.lost) { e.close(); throw new MayazError("engine-unavailable", `webgpu: device lost while loading (${e.lost})`); }
    t.openMs = now() - t0;
    const t3 = now(), c = SELF_CHECK;
    let z;
    try { z = await e.logits(c.ids, c.pos, c.seg, c.qs, c.qe, c.os, c.oe); }
    catch (err) { e.close(); throw new MayazError("engine-unavailable", `webgpu: self-check failed to run: ${err.message}`); }
    const err = Math.max(...c.logits.map((r, i) => (Number.isFinite(z[i]) ? Math.abs(z[i] - r) : Infinity)));
    e.selfCheck = { item: c.id, maxAbsErr: err, tol: c.tol, pass: err <= c.tol, ms: now() - t3 };
    if (!(err <= c.tol)) {
      e.close();
      throw new MayazError("engine-unavailable", `webgpu: self-check ${c.id} missed the reference logits by ${err} ` +
        `(tolerance ${c.tol}) on ${pr.info.vendor} ${pr.info.description || pr.info.architecture}: refusing this device`);
    }
    t.selfCheckMs = e.selfCheck.ms;
    e.timings = t;
    return e;
  }

  constructor(device, info) {
    this.name = "webgpu";
    this.device = device;
    this.adapter = info;
    this.pipes = {};
    this.errors = [];
    this.lost = null;
    this.queue = Promise.resolve();
    this.last = null;
  }

  get identity() {
    const kernels = {};
    for (const k of Object.keys(KERNELS)) kernels[k] = wgsl(k);
    return { adapter: this.adapter, kernels, gemmVariants: Object.keys(GEMMS) };
  }

  // the decision, recorded as impl/vulkan/decide_gpu.c records it. Calls are serialised per engine.
  logits(ids, pos, seg, qs, qe, os, oe) {
    const run = this.queue.then(() => this.#logits(ids, pos, seg, qs, qe, os, oe));
    this.queue = run.catch(() => {});
    return run;
  }

  async #logits(ids, pos, seg, qs, qe, os, oe) {
    if (!this.device) throw new MayazError("closed", "this model is closed");
    if (this.lost) throw new MayazError("device-lost", `webgpu: the GPU device was lost (${this.lost})`, { lost: this.lost });
    const L = ids.length, K = os.length, Lp = (L + 31) & ~31, Lq = (L + 15) & ~15, w = this.w;
    const t0 = now();
    let at = 0;
    const take = (n) => { at += n; return at - n; };
    let xT = take(256 * Lp), aT = take(256 * Lp);
    const qk = take(512 * Lp), v = take(Lp * 256), oT = take(256 * Lp), gu = take(768 * Lp), g = take(384 * Lp);
    const bg = take(Lp * Lp), bl = take(Lp * Lp), cs = take(32 * Lp), sn = take(32 * Lp), sh = [], rh = [];
    for (let h = 0; h < 4; h++) { sh.push(take(Lp * Lp)); rh.push(take(Lp)); }
    const qv = take(512 * 32), ov = take(512 * 64), qp = take(256 * 32), qn = take(256 * 32), vp = take(256 * 64);
    const vn = take(256 * 64), u = take(256 * 32);
    const io = this.arenaFloats, aIds = io, aPos = io + MAXL, aSeg = io + 2 * MAXL, aOs = io + 3 * MAXL, aOe = aOs + 64, aZ = aOe + 64;
    const inp = new Int32Array(IO);
    inp.set(ids, 0); inp.set(pos, MAXL); inp.set(seg, 2 * MAXL); inp.set(os, 3 * MAXL); inp.set(oe, 3 * MAXL + 64);
    // the dispatch list: [pipeline, params] in order
    const list = [];
    const k = (name, p) => list.push([name, p]);
    const gemm = (where, C, Z0, P, Q, I, J, Kd, ldc, ldz, ldp, ldq, pb, qb) =>
      list.push(["gemm" + where, { C, Z0, P, Q, I, J, K: Kd, ldc, ldz, ldp, ldq, pb, qb }]);
    k("embed", { xT, E: w.emb, g: w.emb_norm, ids: aIds, L, ld: Lp });
    k("rope_gather", { cs, sn, tc: w.rope_cos, ts: w.rope_sin, pos: aPos, L, ld: Lp });
    k("bias", { bg, bl, pos: aPos, seg: aSeg, L, Lq, ld: Lp });
    for (let l = 0; l < 8; l++) {
      const Wl = w.layer[l];
      const mask = l === 1 || l === 2 || l === 4 || l === 5 ? bl : bg;
      let a = xT;
      if (l) { k("ln", { y: aT, x: xT, g: Wl.attn_norm, b: 0, has_b: 0, L: Lq, ld: Lp }); a = aT; }
      gemm("A,W,-", qk, 0, a, Wl.wqkv, Lq, 512, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
      gemm("W,A,-", v, 0, Wl.wqkv + 16 * 256 * 32, a, 256, Lq, 256, 256, 256, 32, Lp, 256 * 32, 32);
      k("rope", { x: qk, cs, sn, L: Lq, ld: Lp });
      for (let h = 0; h < 4; h++) gemm("A,A,A", sh[h], mask, qk + h * 64 * Lp, qk + (256 + h * 64) * Lp, Lq, Lq, 64, Lp, Lp, Lp, Lp, 32, 32);
      for (let h = 0; h < 4; h++) k("softmax", { s: sh[h], r: rh[h], L: Lq, M: Lq, ld: Lp });
      for (let h = 0; h < 4; h++) gemm("A,A,-", oT + h * 64 * Lp, 0, sh[h], v + h * 64, Lq, 64, Lq, Lp, Lp, Lp, 256, 32, 32);
      for (let h = 0; h < 4; h++) k("colscale", { y: oT + h * 64 * Lp, r: rh[h], R: 64, L: Lq, ld: Lp });
      gemm("A,W,A", xT, xT, oT, Wl.wo, Lq, 256, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
      k("ln", { y: aT, x: xT, g: Wl.mlp_norm, b: 0, has_b: 0, L: Lq, ld: Lp });
      gemm("A,W,-", gu, 0, aT, Wl.wi, Lq, 768, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
      k("geglu", { g, gu, L: Lq, ld: Lp });
      gemm("A,W,A", xT, xT, g, Wl.wmo, Lq, 256, 384, Lp, Lp, Lp, 32, 32, 384 * 32);
      if (l === 6) { k("ln", { y: aT, x: xT, g: w.final_norm, b: 0, has_b: 0, L: Lq, ld: Lp }); [xT, aT] = [aT, xT]; }
    }
    k("ln", { y: aT, x: xT, g: w.head_norm, b: w.head_norm_b, has_b: 1, L: Lq, ld: Lp });
    k("pool", { qv, ov, hT: aT, os: aOs, oe: aOe, qs, qe, K, ld: Lp, ldo: 64 });
    gemm("A,W,W", qp, w.pq_bias, qv, w.proj_q, 32, 256, 512, 32, 32, 32, 32, 32, 512 * 32);
    gemm("A,W,W", vp, w.pv_bias, ov, w.proj_v, 64, 256, 512, 64, 64, 64, 32, 32, 512 * 32);
    k("ln", { y: qn, x: qp, g: w.norm_q, b: w.norm_q_b, has_b: 1, L: 1, ld: 32 });
    k("ln", { y: vn, x: vp, g: w.norm_v, b: 0, has_b: 0, L: K, ld: 64 });
    gemm("A,W,-", u, 0, qn, w.bil, 32, 256, 256, 32, 32, 32, 32, 32, 256 * 32);
    k("bilin", { z: aZ, vT: vn, u, K, ldv: 64, ldu: 32 });
    if (list.length > SLOTS) throw new Error(`webgpu: ${list.length} dispatches, ${SLOTS} uniform slots`);
    const P = new Int32Array(this.params);
    const dev = this.device, q = dev.queue;
    dev.pushErrorScope("validation");
    q.writeBuffer(this.A, 4 * io, inp);
    const enc = dev.createCommandEncoder();
    const pass = enc.beginComputePass();
    list.forEach(([name, p], i) => {
      const kern = KERNELS[name.startsWith("gemm") ? "gemm" : name];
      kern.p.forEach((f, j) => { P[i * (SLOT >> 2) + j] = p[f]; });
      const [gx, gy, gz] = kern.grid(p);
      pass.setPipeline(this.pipes[name]);
      pass.setBindGroup(0, this.bind, [i * SLOT]);
      pass.dispatchWorkgroups(gx, gy, gz);
    });
    pass.end();
    enc.copyBufferToBuffer(this.A, 4 * aZ, this.R, 0, 4 * K);
    q.writeBuffer(this.U, 0, this.params, 0, list.length * SLOT);
    q.submit([enc.finish()]);
    const t1 = now();
    const [err, mapped] = await Promise.all([dev.popErrorScope().catch((x) => x),
      this.R.mapAsync(GPUMapMode.READ, 0, 4 * K).then(() => true, () => false)]);
    // a device lost mid-call can fail the readback before device.lost settles: give it a moment to say so
    if (!mapped && !this.lost) await Promise.race([dev.lost, new Promise((r) => setTimeout(r, 200))]);
    if (this.lost) throw new MayazError("device-lost", `webgpu: the GPU device was lost (${this.lost})`, { lost: this.lost });
    if (err || !mapped) {
      if (this.R.mapState === "mapped") this.R.unmap();
      throw new MayazError("engine-failed", `webgpu: ${err?.message ?? "the logits could not be read back"}`);
    }
    const z = new Float32Array(this.R.getMappedRange(0, 4 * K)).slice();
    this.R.unmap();
    this.last = { dispatches: list.length, encodeMs: t1 - t0, gpuMs: now() - t1 };
    return z;
  }

  // the evidence hook: the arena (inputs and logits included) set to NaN
  async poison() {
    if (!this.device || this.lost) return;
    const P = new Int32Array(this.params);
    P[0] = 0; P[1] = this.arenaFloats + IO; P[2] = 0x7fc00000;
    this.device.queue.writeBuffer(this.U, 0, this.params, 0, SLOT);
    const enc = this.device.createCommandEncoder();
    const pass = enc.beginComputePass();
    pass.setPipeline(this.pipes.fill);
    pass.setBindGroup(0, this.bind, [0]);
    pass.dispatchWorkgroups(1024);
    pass.end();
    this.device.queue.submit([enc.finish()]);
    await this.device.queue.onSubmittedWorkDone();
  }

  // the evidence hook for device loss: destroys the device, as a driver reset or a lost GPU process would
  async loseDevice() {
    this.device?.destroy();
    for (let i = 0; i < 100 && !this.lost; i++) await new Promise((r) => setTimeout(r, 10));
  }

  close() {
    for (const b of [this.W, this.A, this.U, this.R]) b?.destroy();
    this.device?.destroy();
    this.device = null;
    this.W = this.A = this.U = this.R = null;
    this.pipes = {};
  }
}
