// rope_heads: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in rope_heads.c.
#include "_prelude.metal"
#include "ilk_rope_heads.h"

kernel void ilk_rope_heads(constant ilk_rope_heads_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), p = int(gid.y), h2 = pc.hd / 2;
  if (l >= pc.L) return;
  const int d = p % h2, ia = ((p / h2) * pc.hd + d) * pc.ld + l, ib = ia + h2 * pc.ld;
  const float a = pc.x[ia], b = pc.x[ib], c = pc.cs[d * pc.ld + l], s = pc.sn[d * pc.ld + l];
  pc.x[ia] = a * c - b * s;
  pc.x[ib] = b * c + a * s;
}
