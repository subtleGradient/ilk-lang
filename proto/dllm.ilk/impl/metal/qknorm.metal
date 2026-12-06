// qknorm: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in qknorm.c.
#include "_prelude.metal"
#include "ilk_qknorm.h"

kernel void ilk_qknorm(constant ilk_qknorm_pc &pc [[buffer(0)]], uint2 lid [[thread_position_in_threadgroup]], uint2 wg [[threadgroup_position_in_grid]]) {
  threadgroup float red[8][32];
  threadgroup float st[32];
  const int cx = int(lid.x), ry = int(lid.y);
  const int l = int(wg.x) * 32 + cx, h0 = int(wg.y) * pc.hd;
  const bool on = l < pc.L;
  float s = 0.0f;
  if (on) for (int d = ry; d < pc.hd; d += 8) { const float v = pc.x[(h0 + d) * pc.ld + l]; s += v * v; }
  red[ry][cx] = s;
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (ry == 0) { float t = 0.0f; for (int q = 0; q < 8; q++) t += red[q][cx]; st[cx] = 1.0f / sqrt(t / float(pc.hd) + 1e-6f); }
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (!on) return;
  const float r = st[cx];
  for (int d = ry; d < pc.hd; d += 8) pc.x[(h0 + d) * pc.ld + l] = pc.x[(h0 + d) * pc.ld + l] * r * pc.w[d];
}
