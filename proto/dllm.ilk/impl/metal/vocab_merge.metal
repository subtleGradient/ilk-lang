// vocab_merge: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in vocab_merge.c.
#include "_prelude.metal"
#include "ilk_vocab_merge.h"

kernel void ilk_vocab_merge(constant ilk_vocab_merge_pc &pc [[buffer(0)]], uint2 gid [[thread_position_in_grid]]) {
  const int c = int(gid.x);
  if (c >= pc.n) return;
  float mx = pc.pz[c];
  int best = 0;
  for (int t = 1; t < pc.T; t++) { const float z = pc.pz[t * pc.ld + c]; if (z > mx) { mx = z; best = t; } }
  float s = 0.0f, comp = 0.0f;
  for (int t = 0; t < pc.T; t++) {
    const float e = exp_neg(pc.pz[t * pc.ld + c] - mx) / exp_neg(-pc.ls[t * pc.ld + c]);
    const float y = e - comp, u = s + y;
    comp = (u - s) - y;
    s = u;
  }
  pc.top[c] = pc.pi[best * pc.ld + c];
  pc.zl[c] = mx;
  pc.lse[c] = mx + log(s);
  pc.conf[c] = 1.0f / s;
}
