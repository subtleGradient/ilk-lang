// gather: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in gather.c.
#include "_prelude.metal"
#include "ilk_gather.h"

kernel void ilk_gather(constant ilk_gather_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int t = int(gid.x), r = int(gid.y);
  if (t >= pc.ldy) return;
  pc.y[r * pc.ldy + t] = t < pc.n ? pc.x[r * pc.ldx + pc.cols[t]] : 0.0f;
}
