// geglu: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// geglu.c. One thread per (column, feature).
#include "_prelude.metal"
#include "ilk_geglu.h"

kernel void ilk_geglu(constant ilk_geglu_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), j = int(gid.y);
  if (l < pc.L) pc.g[j * pc.ld + l] = gelu_erfc(pc.gu[j * pc.ld + l]) * pc.gu[(j + 384) * pc.ld + l];
}
