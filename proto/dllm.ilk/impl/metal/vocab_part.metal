// vocab_part: the metal tier (the vulkan tier's kernel in Metal Shading Language: the same arithmetic in the same order).
// The contract is in ../../spec.ilk; the dispatch is in vocab_part.c.
#include "_prelude.metal"
#include "ilk_vocab_part.h"

// One chunk of 64 ids by 64 columns per threadgroup of 256: 4 ids x 4 columns per thread, D in steps of 16 through
// threadgroup memory; then one thread per column scans the chunk in id order. pre: C = 64.
kernel void ilk_vocab_part(constant ilk_vocab_part_pc &pc [[buffer(0)]], uint3 lid3 [[thread_position_in_threadgroup]],
                           uint3 wg [[threadgroup_position_in_grid]]) {
  threadgroup float se[16][68];
  threadgroup float sh[16][68];
  threadgroup float sz[64][65];
  const int t = int(lid3.x), tx = t & 15, ty = t >> 4;
  const int v0 = int(wg.x) * 64, c0 = int(wg.y) * 64;
  float4 a0 = 0.0f, a1 = 0.0f, a2 = 0.0f, a3 = 0.0f;
  for (int k0 = 0; k0 < pc.D; k0 += 16) {
    for (int r = 0; r < 4; r++) {
      const int e = t + 256 * r, row = e >> 4, kk = e & 15, cc = e & 63, kh = e >> 6;
      se[kk][row] = v0 + row < pc.V && k0 + kk < pc.D ? pc.E[(v0 + row) * pc.D + k0 + kk] : 0.0f;
      sh[kh][cc] = c0 + cc < pc.n && k0 + kh < pc.D ? pc.h[(k0 + kh) * pc.ld + c0 + cc] : 0.0f;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for (int kk = 0; kk < 16; kk++) {
      const float4 b = float4(sh[kk][4 * tx], sh[kk][4 * tx + 1], sh[kk][4 * tx + 2], sh[kk][4 * tx + 3]);
      a0 += se[kk][4 * ty] * b;
      a1 += se[kk][4 * ty + 1] * b;
      a2 += se[kk][4 * ty + 2] * b;
      a3 += se[kk][4 * ty + 3] * b;
    }
    threadgroup_barrier(mem_flags::mem_threadgroup);
  }
  for (int j = 0; j < 4; j++) {
    sz[4 * ty][4 * tx + j] = a0[j];
    sz[4 * ty + 1][4 * tx + j] = a1[j];
    sz[4 * ty + 2][4 * tx + j] = a2[j];
    sz[4 * ty + 3][4 * tx + j] = a3[j];
  }
  threadgroup_barrier(mem_flags::mem_threadgroup);
  const int c = c0 + t, nr = min(64, pc.V - v0);
  if (t >= 64 || c >= pc.n) return;
  float mx = sz[0][t];
  int arg = 0;
  for (int r = 1; r < nr; r++) if (sz[r][t] > mx) { mx = sz[r][t]; arg = r; }
  float s = 0.0f;
  for (int r = 0; r < nr; r++) s += exp_neg(sz[r][t] - mx);
  pc.pz[int(wg.x) * pc.ld + c] = mx;
  pc.pi[int(wg.x) * pc.ld + c] = v0 + arg;
  pc.ls[int(wg.x) * pc.ld + c] = log(s);
}
