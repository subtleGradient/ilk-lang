// commit: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in commit.c.
#include "_prelude.metal"
#include "ilk_commit.h"

kernel void ilk_commit(constant ilk_commit_pc &pc [[buffer(0)]], uint2 lid [[thread_position_in_threadgroup]]) {
  threadgroup int sel[1024];
  const int t = int(lid.x), kk = min(pc.k, pc.n);
  for (int j = t; j < pc.n; j += 64) {
    const float cj = pc.conf[j];
    int rank = 0;
    for (int i = 0; i < pc.n; i++) { const float ci = pc.conf[i]; rank += ci > cj || (ci == cj && i < j) ? 1 : 0; }
    if (rank < kk) sel[rank] = j;
  }
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (t != 0) return;
  for (int r = 0; r < kk; r++) {
    const int j = sel[r], p = pc.cols[j];
    pc.x[p] = pc.top[j];
    pc.at[p] = pc.step;
  }
}
