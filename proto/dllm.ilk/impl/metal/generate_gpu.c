/* generate_gpu: host code of the metal tier (the README sampler on the GPU). The contract (signature, law,
   evidence, cage) is in ../../spec.ilk. The canvas and the step stamps go up once per call and come back once;
   in between every step is maskcols, the encoder, the head and commit, on the device. The host knows each
   step's count of masked positions from the schedule (the block's count at the call's canvas, less what each
   step commits), so it records the whole run without reading anything back. Steps are submitted in groups of
   STEPS_PER_SUBMIT (a long block in one submit could meet a driver's watchdog); nothing is read between them.
   The vulkan and agx tiers' generate_gpu.c are this file with their own names. */
#include "_gpu.h"
#include "ilk.h"

#define STEPS_PER_SUBMIT 8

long ilk_generate_gpu__metal(void *mm, void *ag, int32_t *x, int32_t *at, long L, long P, long steps, long bs,
                              long s0, long s1)
{
  dllm_model *m = (dllm_model *)mm;
  dllm_gpu *G = (dllm_gpu *)ag;
  if (!G || G->m != m || G->host_w != m->packed) return -5;
  const long N = L - P;
  if (m->block_diffusion) return -6;      /* BD3LM weights: the block schedule is CPU-only for now (generate) */
  if (L > DLLM_MAXL || P < 0 || N < 1 || bs < 1 || N % bs || steps < 1 || steps % (N / bs)) return -1;
  if (s0 < 0 || s0 > s1 || s1 > steps) return -3;
  for (long i = 0; i < L; i++) if (x[i] < 0 || x[i] >= m->vocab) return -2;
  if (s0 == s1) return 0;
  const long spb = steps / (N / bs), base = bs / spb, rem = bs % spb, Lq = (L + 15) & ~15L;
  const int masked = Lq > L;
  int32_t kq[DLLM_MAXL];
  dllm_cmd *k = dllm_cmd_start(G);
  if (!k) return -10;
  dllm_io_put(G, k, IO_X, x, L);
  if (at) dllm_io_put(G, k, IO_AT, at, L);
  if (masked) {
    for (long i = 0; i < Lq; i++) kq[i] = i < L ? 0 : (int32_t)1 << 30;
    dllm_io_put(G, k, IO_KB, kq, Lq);
    dllm_io_put(G, k, IO_QB, kq, Lq);
  }
  dllm_barrier(k);
  long n = 0, recorded = 0;
  for (long step = s0; step < s1; step++) {
    const long b = step / spb, i = step % spb, lo = P + b * bs, hi = lo + bs, kc = base + (i < rem);
    if (step == s0 || i == 0) {           /* a block this call has not touched: count its masks on the host */
      n = 0;
      for (long p = lo; p < hi; p++) n += x[p] == m->mask_id;
    }
    if (!n) continue;                     /* nothing left to commit: the step would change nothing */
    if (recorded == STEPS_PER_SUBMIT) {
      if (dllm_cmd_submit(G, k) || !(k = dllm_cmd_start(G))) return -10;
      recorded = 0;
    }
    ilk_rec_maskcols(k, dllm_io_addr(G, IO_COLS), dllm_io_addr(G, IO_X), L, lo, hi, m->mask_id, DLLM_MAXL);
    dllm_rec_encoder(G, k, dllm_io_addr(G, IO_X), L, masked);
    dllm_rec_head(G, k, dllm_io_addr(G, IO_COLS), L, n);
    ilk_rec_commit(k, dllm_io_addr(G, IO_X), dllm_io_addr(G, IO_AT), dllm_io_addr(G, IO_COLS), dllm_io_addr(G, IO_TOP),
                   dllm_io_addr(G, IO_CONF), L, n, kc, step);
    dllm_barrier(k);
    n -= kc < n ? kc : n;
    recorded++;
  }
  dllm_io_back(G, k, IO_X, L);
  if (at) dllm_io_back(G, k, IO_AT, L);
  if (dllm_cmd_submit(G, k)) return -10;
  dllm_io_get(G, IO_X, x, L);
  if (at) dllm_io_get(G, IO_AT, at, L);
  return 0;
}
