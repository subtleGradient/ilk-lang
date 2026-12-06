// expneg: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// expneg.c. One thread per value.
#include "_prelude.metal"
#include "ilk_expneg.h"

kernel void ilk_expneg(constant ilk_expneg_pc &pc [[buffer(0)]], uint gid [[thread_position_in_grid]]) {
  const int i = int(gid);
  if (i < pc.n) pc.y[i] = exp_neg(pc.x[i]);
}
