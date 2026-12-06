// gemm: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// gemm.c. The agx kernel's design in Metal's terms: simdgroup_float8x8 for the 8x8x8 cooperative
// matrices, a simdgroup (32 threads) per 32x32 tile, four simdgroups per 128-thread threadgroup.
//   big (64 or more 32x32 tiles): a 64x64 tile per threadgroup. A full tile with K % 8 = 0 starts from Z0 by matrix
//     load and goes straight to C by matrix store: no threadgroup memory, no scalar epilogue.
//   small: one 32x32 tile per threadgroup, its 4 simdgroups split K (interleaved 8-steps); the partials are summed in
//     threadgroup memory in a fixed order (deterministic). Small GEMMs are latency-bound.
#include "_prelude.metal"
#include "ilk_gemm.h"


#define ACC simdgroup_float8x8
#define ROW(r) ACC c##r##0 = make_filled_simdgroup_matrix<float, 8, 8>(0.0f), c##r##1 = c##r##0, c##r##2 = c##r##0, c##r##3 = c##r##0;
#define LDA(t) simdgroup_load(a##t, pc.Q + qa + t * 8, ulong(pc.ldq), ulong2(0), true);
#define LDB(t) simdgroup_load(b##t, pc.P + pa + t * 8, ulong(pc.ldp));
#define MMA(r) simdgroup_multiply_accumulate(c##r##0, a##r, b0, c##r##0); simdgroup_multiply_accumulate(c##r##1, a##r, b1, c##r##1); \
               simdgroup_multiply_accumulate(c##r##2, a##r, b2, c##r##2); simdgroup_multiply_accumulate(c##r##3, a##r, b3, c##r##3);
#define ZLD(r, q) simdgroup_load(c##r##q, pc.Z0 + (j0 + r * 8) * pc.ldz + i0 + q * 8, ulong(pc.ldz));
#define ZROW(r) ZLD(r, 0) ZLD(r, 1) ZLD(r, 2) ZLD(r, 3)
#define CST(r, q) simdgroup_store(c##r##q, pc.C + (j0 + r * 8) * pc.ldc + i0 + q * 8, ulong(pc.ldc));
#define CROW(r) CST(r, 0) CST(r, 1) CST(r, 2) CST(r, 3)
#define ST(r, q) simdgroup_store(c##r##q, sh + base + r * 256 + q * 8, 32);
#define STROW(r) ST(r, 0) ST(r, 1) ST(r, 2) ST(r, 3)

kernel void ilk_gemm(constant ilk_gemm_pc &pc [[buffer(0)]], uint2 wg [[threadgroup_position_in_grid]],
                     uint sg [[simdgroup_index_in_threadgroup]], uint lane [[thread_index_in_simdgroup]],
                     uint tid [[thread_index_in_threadgroup]]) {
  threadgroup float sh[4096];
  const bool big = ((pc.I + 31) / 32) * ((pc.J + 31) / 32) >= 64;
  const int i0 = big ? int(wg.x) * 64 + int(sg & 1u) * 32 : int(wg.x) * 32;
  const int j0 = big ? int(wg.y) * 64 + int(sg >> 1u) * 32 : int(wg.y) * 32;
  if (big && (i0 >= pc.I || j0 >= pc.J)) return;
  const uint pbase = uint((i0 / 32) * pc.pb), qbase = uint((j0 / 32) * pc.qb);
  const int K8 = pc.K & ~7;
  const bool fast = big && i0 + 32 <= pc.I && j0 + 32 <= pc.J && K8 == pc.K;
  ROW(0) ROW(1) ROW(2) ROW(3)
  if (fast && pc.has_Z0 != 0) { ZROW(0) ZROW(1) ZROW(2) ZROW(3) }
  ACC a0, a1, a2, a3, b0, b1, b2, b3;
  for (int k = big ? 0 : int(sg) * 8; k < K8; k += big ? 8 : 32) {
    const uint qa = qbase + uint(k * pc.ldq), pa = pbase + uint(k * pc.ldp);
    LDA(0) LDA(1) LDA(2) LDA(3)
    LDB(0) LDB(1) LDB(2) LDB(3)
    MMA(0) MMA(1) MMA(2) MMA(3)
  }
  if (fast) { CROW(0) CROW(1) CROW(2) CROW(3) return; }
  const uint base = sg * 1024u;
  STROW(0) STROW(1) STROW(2) STROW(3)
  if (big) simdgroup_barrier(mem_flags::mem_threadgroup); else threadgroup_barrier(mem_flags::mem_threadgroup);
  const uint lane0 = big ? lane : tid, step = big ? 32u : 128u;
  for (uint e = lane0; e < 1024u; e += step) {      // the slow path: partials, the K tail, Z0, the I/J edges
    const int r = int(e >> 5u), c = int(e & 31u), j = j0 + r, i = i0 + c;
    if (j < pc.J && i < pc.I) {
      float v = big ? sh[base + e] : ((sh[e] + sh[1024u + e]) + sh[2048u + e]) + sh[3072u + e];
      for (int k = K8; k < pc.K; k++) v += pc.Q[qbase + uint(k * pc.ldq + r)] * pc.P[pbase + uint(k * pc.ldp + c)];
      if (pc.has_Z0 != 0) v += pc.Z0[j * pc.ldz + i];
      pc.C[j * pc.ldc + i] = v;
    }
  }
}
