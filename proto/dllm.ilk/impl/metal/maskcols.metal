// maskcols: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in maskcols.c.
#include "_prelude.metal"
#include "ilk_maskcols.h"

kernel void ilk_maskcols(constant ilk_maskcols_pc &pc [[buffer(0)]], uint2 lid [[thread_position_in_threadgroup]]) {
  threadgroup int fl[64];
  const int t = int(lid.x);
  int base = 0;
  for (int p0 = pc.lo; p0 < pc.hi; p0 += 64) {
    const int p = p0 + t, f = p < pc.hi && pc.x[p] == pc.mask ? 1 : 0;
    fl[t] = f;
    threadgroup_barrier(mem_flags::mem_threadgroup);
    int pre = 0, tot = 0;
    for (int i = 0; i < 64; i++) { pre += i < t ? fl[i] : 0; tot += fl[i]; }
    if (f != 0) pc.cols[base + pre] = p;
    threadgroup_barrier(mem_flags::mem_threadgroup);
    base += tot;
  }
  for (int j = base + t; j < pc.hi - pc.lo; j += 64) pc.cols[j] = -1;
}
