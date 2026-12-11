// softmax: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// softmax.c. 32 columns x 8 interleaved row slices: max and sum meet in threadgroup memory in
// a fixed order (deterministic). Every sum is Kahan's: a plain fp32 sum's error grows with M, 5 times the tolerance when
// two keys dominate 576 (Metal has no double). The runtime compiles with MTLMathModeSafe, which keeps the correction.
#include "_prelude.metal"
#include "ilk_softmax.h"

static inline void kahan(thread float &sum, thread float &lost, float x) {
  const float y = x - lost, t = sum + y;
  lost = (t - sum) - y;
  sum = t;
}

kernel void ilk_softmax(constant ilk_softmax_pc &pc [[buffer(0)]], uint2 lid [[thread_position_in_threadgroup]],
                        uint2 wg [[threadgroup_position_in_grid]]) {
  threadgroup float red[8][32];
  threadgroup float st[32];
  const int cx = int(lid.x), ry = int(lid.y);
  const int l = int(wg.x) * 32 + cx;
  const bool on = l < pc.L && pc.M >= 1;
  float mx = as_type<float>(0xff800000u);
  if (on) for (int m = ry; m < pc.M; m += 8) mx = max(mx, pc.s[m * pc.ld + l]);
  red[ry][cx] = mx;
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (ry == 0) { float t = red[0][cx]; for (int q = 1; q < 8; q++) t = max(t, red[q][cx]); st[cx] = t; }
  threadgroup_barrier(mem_flags::mem_threadgroup);
  const float cm = st[cx];
  float sum = 0.0f, lost = 0.0f;
  if (on) for (int m = ry; m < pc.M; m += 8) { const float e = exp_neg(pc.s[m * pc.ld + l] - cm); pc.s[m * pc.ld + l] = e; kahan(sum, lost, e); }
  threadgroup_barrier(mem_flags::mem_threadgroup);
  red[ry][cx] = sum;
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (ry == 0 && on) { float t = 0.0f, c = 0.0f; for (int q = 0; q < 8; q++) kahan(t, c, red[q][cx]); pc.r[l] = 1.0f / t; }
}
