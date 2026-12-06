// rope_gather: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// rope_gather.c. One thread per (column, angle), padding included.
#include "_prelude.metal"
#include "ilk_rope_gather.h"

kernel void ilk_rope_gather(constant ilk_rope_gather_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), j = int(gid.y);
  if (l >= pc.ld) return;
  pc.cs[j * pc.ld + l] = l < pc.L ? pc.tc[pc.pos[l] * 32 + j] : 1.0f;
  pc.sn[j * pc.ld + l] = l < pc.L ? pc.ts[pc.pos[l] * 32 + j] : 0.0f;
}
