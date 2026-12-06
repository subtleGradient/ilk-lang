// mask: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in mask.c.
#include "_prelude.metal"
#include "ilk_mask.h"

kernel void ilk_mask(constant ilk_mask_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int i = int(gid.x), j = int(gid.y);
  if (i < pc.N) pc.b[j * pc.ld + i] = pc.kb[j] <= pc.qb[i] ? 0.0f : as_type<float>(0xff800000u);
}
