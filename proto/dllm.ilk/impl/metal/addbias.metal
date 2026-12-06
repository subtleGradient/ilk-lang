// addbias: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in addbias.c.
#include "_prelude.metal"
#include "ilk_addbias.h"

kernel void ilk_addbias(constant ilk_addbias_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), r = int(gid.y);
  if (l < pc.L) pc.x[r * pc.ld + l] += pc.b[r];
}
