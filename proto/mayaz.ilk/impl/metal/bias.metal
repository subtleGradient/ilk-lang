// bias: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// bias.c. One thread per (key, query).
#include "_prelude.metal"
#include "ilk_bias.h"

kernel void ilk_bias(constant ilk_bias_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), m = int(gid.y);
  if (l >= pc.Lq) return;
  const int sm = m < pc.L ? pc.seg[m] : -1, sl = l < pc.L ? pc.seg[l] : -1;
  const int pm = m < pc.L ? pc.pos[m] : 0, pl = l < pc.L ? pc.pos[l] : 0;
  const bool eye = m == l;
  const bool g = eye || (sm >= 0 && sl >= 0 && (sm == 0 || sl == 0 || sm == sl));
  const bool lo = g && (eye || abs(pm - pl) <= 64);
  const float ninf = as_type<float>(0xff800000u);
  pc.bg[m * pc.ld + l] = g ? 0.0f : ninf;
  pc.bl[m * pc.ld + l] = lo ? 0.0f : ninf;
}
