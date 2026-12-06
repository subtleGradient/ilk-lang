// embed: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in embed.c.
#include "_prelude.metal"
#include "ilk_embed.h"

kernel void ilk_embed(constant ilk_embed_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), d = int(gid.y);
  if (l >= pc.ld) return;
  pc.x[d * pc.ld + l] = l < pc.L ? pc.E[pc.ids[l] * pc.D + d] : 0.0f;
}
