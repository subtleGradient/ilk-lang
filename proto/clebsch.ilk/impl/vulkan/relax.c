/* relax: host code of the vulkan tier: every step of every configuration on the GPU. The fields go up once, then
   chunks of CLEBSCH_CHUNK steps (default 64) are recorded as cell; esum, force; arrest; move with a barrier between
   phases, and each chunk is one submission (a display GPU's watchdog sees short ones); the fields come back once.
   Buffers are made on the default device per call. The contract is in ../../spec.ilk. Returns 0, -10 for no device
   or a GPU failure, 2 when a buffer cannot be made. */
#include <stdlib.h>
#include <string.h>
#include "_runtime.h"
#include "ilk.h"
#include "ilk_vulkan.h"

long ilk_relax__vulkan(float *n, float *v, float *na, float *ga, float *st, const float *prm, float *E, long B, long N,
                       long hq, long steps)
{
  if (B < 1 || N < 2 || steps < 0) return 1;
  vulkan_ctx *g = vulkan_default();
  if (!g) return -10;
  const size_t V = (size_t)N * N * N, F = 3 * B * V * 4, S4 = 4 * (size_t)B * 4;
  /* the device arena: n v na ga (F each), st prm (S4 each), E (4B), e (B V), p (9 B V), g (3 B V) */
  const size_t o_n = 0, o_v = F, o_na = 2 * F, o_ga = 3 * F, o_st = 4 * F, o_prm = o_st + S4, o_E = o_prm + S4;
  const size_t o_e = o_E + 4 * (size_t)B, o_p = o_e + 4 * B * V, o_g = o_p + 36 * B * V, total = o_g + 12 * B * V;
  const size_t io = o_e;                                       /* the staged part: everything before e */
  vulkan_buf d = {0}, s = {0};
  vulkan_cmd *k = NULL;
  long rc = 0;
  if (vulkan_alloc(g, &d, total, VULKAN_DEVICE) || vulkan_alloc(g, &s, io, VULKAN_STAGING) || !(k = vulkan_cmd_new(g))) {
    rc = 2;
    goto out;
  }
  memcpy(s.host + o_n, n, F); memcpy(s.host + o_v, v, F); memcpy(s.host + o_na, na, F); memcpy(s.host + o_ga, ga, F);
  memcpy(s.host + o_st, st, S4); memcpy(s.host + o_prm, prm, S4);
  memset(s.host + o_E, 0, 4 * (size_t)B);
  const uint64_t a = d.addr;
  long chunk = 64;
  const char *env = getenv("CLEBSCH_CHUNK");
  if (env && atol(env) > 0) chunk = atol(env);
  for (long done = 0, first = 1; first || done < steps; first = 0) {
    const long m = steps - done < chunk ? steps - done : chunk, last = done + m >= steps;
    if (vulkan_start(k)) { rc = -10; goto out; }
    if (first) { vulkan_copy(k, &s, 0, &d, 0, io); vulkan_barrier(k); }
    for (long i = 0; i < m; i++) {
      ilk_rec_cell(k, a + o_e, a + o_p, a + o_n, a + o_prm, B, N, hq);
      vulkan_barrier(k);
      ilk_rec_esum(k, a + o_E, a + o_e, B, N, hq);
      ilk_rec_force(k, a + o_g, a + o_p, a + o_n, B, N, hq);
      vulkan_barrier(k);
      ilk_rec_arrest(k, a + o_st, a + o_E, a + o_prm, B, hq);
      vulkan_barrier(k);
      ilk_rec_move(k, a + o_n, a + o_v, a + o_na, a + o_ga, a + o_g, a + o_st, a + o_prm, B, N);
      vulkan_barrier(k);
    }
    if (last) vulkan_copy(k, &d, 0, &s, 0, io);
    if (vulkan_submit_wait(k)) { rc = -10; goto out; }
    done += m;
  }
  memcpy(n, s.host + o_n, F); memcpy(v, s.host + o_v, F); memcpy(na, s.host + o_na, F); memcpy(ga, s.host + o_ga, F);
  memcpy(st, s.host + o_st, S4); memcpy(E, s.host + o_E, 4 * (size_t)B);
out:
  if (k) vulkan_cmd_free(k);
  if (s.buf) vulkan_release(g, &s);
  if (d.buf) vulkan_release(g, &d);
  return rc;
}
