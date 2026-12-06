// pool: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// pool.c. One thread per feature, 256 of them.
#include "_prelude.metal"
#include "ilk_pool.h"

kernel void ilk_pool(constant ilk_pool_pc &pc [[buffer(0)]], uint gid [[thread_position_in_grid]]) {
  const int k = int(gid);
  float s = 0.0f;
  for (int l = pc.qs; l < pc.qe; l++) s += pc.hT[k * pc.ld + l];
  for (int c = 0; c < 32; c++) { pc.qv[k * 32 + c] = 0.0f; pc.qv[(k + 256) * 32 + c] = 0.0f; }
  pc.qv[k * 32] = pc.hT[k * pc.ld];
  pc.qv[(k + 256) * 32] = s / float(pc.qe > pc.qs ? pc.qe - pc.qs : 1);
  for (int o = 0; o < pc.ldo; o++) {
    pc.ov[k * pc.ldo + o] = o < pc.K ? pc.hT[k * pc.ld + pc.os[o]] : 0.0f;
    pc.ov[(k + 256) * pc.ldo + o] = o < pc.K ? pc.hT[k * pc.ld + pc.oe[o]] : 0.0f;
  }
}
