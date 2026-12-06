// transpose: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in transpose.c.
#include "_prelude.metal"
#include "ilk_transpose.h"

kernel void ilk_transpose(constant ilk_transpose_pc &pc [[buffer(0)]], uint2 lid [[thread_position_in_threadgroup]], uint2 wg [[threadgroup_position_in_grid]]) {
  threadgroup float t[32][33];
  const int tx = int(lid.x), ty = int(lid.y);
  const int c0 = int(wg.x) * 32, r0 = int(wg.y) * 32;
  for (int k = ty; k < 32; k += 8)
    if (r0 + k < pc.R && c0 + tx < pc.C) t[k][tx] = pc.x[(r0 + k) * pc.ldx + c0 + tx];
  threadgroup_barrier(mem_flags::mem_threadgroup);
  for (int k = ty; k < 32; k += 8)
    if (c0 + k < pc.C && r0 + tx < pc.R) pc.y[(c0 + k) * pc.ldy + r0 + tx] = t[tx][k];
}
