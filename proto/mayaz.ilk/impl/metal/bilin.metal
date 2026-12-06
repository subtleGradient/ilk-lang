// bilin: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// bilin.c. One thread per option.
#include "_prelude.metal"
#include "ilk_bilin.h"

kernel void ilk_bilin(constant ilk_bilin_pc &pc [[buffer(0)]], uint gid [[thread_position_in_grid]]) {
  const int o = int(gid);
  if (o >= pc.K) return;
  float s = 0.0f;
  for (int e = 0; e < 256; e++) s += pc.vT[e * pc.ldv + o] * pc.u[e * pc.ldu];
  pc.z[o] = s / 16.0f;
}
