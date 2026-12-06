// embed: the metal tier (an Apple GPU through Metal). The contract is in ../../spec.ilk; the dispatch is in
// embed.c. 32 tokens x 8 feature slices of 32 (the ln shape), reading each token's row of E;
// padding columns are zero.
#include "_prelude.metal"
#include "ilk_embed.h"


#define SRC(k) pc.E[row + (k)]

kernel void ilk_embed(constant ilk_embed_pc &pc [[buffer(0)]], uint2 lid [[thread_position_in_threadgroup]],
                      uint2 wg [[threadgroup_position_in_grid]]) {
  threadgroup float red[2][8][32];
  threadgroup float st[3][32];
  const int cx = int(lid.x), ry = int(lid.y);
  const int l = int(wg.x) * 32 + cx;
  const bool on = l < pc.L;
  const int row = on ? pc.ids[l] * 256 : 0;
  float s = 0.0f;
  if (on) for (int k = ry * 32; k < ry * 32 + 32; k++) s += SRC(k);
  red[0][ry][cx] = s;
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (ry == 0) { float t = 0.0f; for (int q = 0; q < 8; q++) t += red[0][q][cx]; st[0][cx] = t * (1.0f / 256.0f); }
  threadgroup_barrier(mem_flags::mem_threadgroup);
  const float m = st[0][cx];
  float c = 0.0f, q2 = 0.0f;
  if (on) for (int k = ry * 32; k < ry * 32 + 32; k++) { const float d = SRC(k) - m; c += d; q2 += d * d; }
  red[0][ry][cx] = c;
  red[1][ry][cx] = q2;
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (ry == 0) {
    float tc = 0.0f, tq = 0.0f;
    for (int q = 0; q < 8; q++) { tc += red[0][q][cx]; tq += red[1][q][cx]; }
    tc *= 1.0f / 256.0f;
    st[1][cx] = tc;
    st[2][cx] = 1.0f / sqrt(tq * (1.0f / 256.0f) - tc * tc + 1e-5f);
  }
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (l >= pc.ld) return;
  const float cc = st[1][cx], r = st[2][cx];
  for (int k = ry * 32; k < ry * 32 + 32; k++) pc.xT[k * pc.ld + l] = on ? ((SRC(k) - m) - cc) * r * pc.g[k] : 0.0f;
}
