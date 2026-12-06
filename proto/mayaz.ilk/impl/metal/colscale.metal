// colscale: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// colscale.c. One thread per (column, row).
#include "_prelude.metal"
#include "ilk_colscale.h"

kernel void ilk_colscale(constant ilk_colscale_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), i = int(gid.y);
  if (l < pc.L) pc.y[i * pc.ld + l] *= pc.r[l];
}
