// swiglu: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in swiglu.c.
#include "_prelude.metal"
#include "ilk_swiglu.h"

kernel void ilk_swiglu(constant ilk_swiglu_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int l = int(gid.x), f = int(gid.y);
  if (l >= pc.L) return;
  const float a = pc.gu[f * pc.ld + l], u = pc.gu[(pc.F + f) * pc.ld + l];
  const float e = exp_neg(-abs(a));
  const float sg = a >= 0.0f ? 1.0f / (1.0f + e) : e / (1.0f + e);
  pc.g[f * pc.ld + l] = a * sg * u;
}
