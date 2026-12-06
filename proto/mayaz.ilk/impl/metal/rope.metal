// rope: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// rope.c. One thread per (token, rotated pair).
#include "_prelude.metal"
#include "ilk_rope.h"

kernel void ilk_rope(constant ilk_rope_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), p = int(gid.y);
  if (l >= pc.L) return;
  const int d = p % 32, ia = ((p / 32) * 64 + d) * pc.ld + l, ib = ia + 32 * pc.ld;
  const float a = pc.x[ia], b = pc.x[ib], c = pc.cs[d * pc.ld + l], s = pc.sn[d * pc.ld + l];
  pc.x[ia] = a * c - b * s;
  pc.x[ib] = b * c + a * s;
}
