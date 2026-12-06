// rope_gather: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in rope_gather.c.
#include "_prelude.metal"
#include "ilk_rope_gather.h"

kernel void ilk_rope_gather(constant ilk_rope_gather_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), j = int(gid.y), h2 = pc.hd / 2;
  if (l >= pc.ld) return;
  pc.cs[j * pc.ld + l] = l < pc.L ? pc.tc[(pc.p0 + l) * h2 + j] : 1.0f;
  pc.sn[j * pc.ld + l] = l < pc.L ? pc.ts[(pc.p0 + l) * h2 + j] : 0.0f;
}
