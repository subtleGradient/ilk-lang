/* decide_gpu: host code of the metal tier (the whole decision on the GPU, through Metal). The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "_runtime.h"
#include "ilk.h"
#include "ilk_metal.h"

long ilk_decide_gpu__metal(void *m, void *ag, const int32_t *ids, const int32_t *pos, const int32_t *seg,
                         const int32_t *os, const int32_t *oe, float *z, long L, long qs, long qe, long K)
{
  mayaz_model *M = (mayaz_model *)m;
  mayaz_gpu *G = (mayaz_gpu *)ag;
  if (!G || G->host_w != M->packed) return -5;     /* ag must be opened from this m (review C5) */
  if (L < 1 || L > MAXL || K < 1 || K > MAXK || qs < 0 || qe > L || qs > qe) return -1;
  for (long i = 0; i < L; i++) if (ids[i] < 0 || ids[i] >= NV || pos[i] < 0 || pos[i] >= MAXP) return -2;
  for (long o = 0; o < K; o++) if (os[o] < 0 || os[o] >= L || oe[o] < 0 || oe[o] >= L) return -3;
  const long Lp = (L + 31) & ~31L, Lq = (L + 15) & ~15L;
  /* addresses: weights map 1:1 from the CPU packing; the arena is carved like the CPU's, plus 4 score buffers */
  #define W(ptr) (G->w.addr + 4 * (uint64_t)((const float *)(ptr) - G->host_w))
  uint64_t at = G->a.addr;
  #define TAKE(n) (at += 4 * (uint64_t)(n), at - 4 * (uint64_t)(n))
  uint64_t xT = TAKE(256 * Lp), aT = TAKE(256 * Lp), qk = TAKE(512 * Lp), v = TAKE(Lp * 256), oT = TAKE(256 * Lp);
  uint64_t gu = TAKE(768 * Lp), g = TAKE(384 * Lp), bg = TAKE(Lp * Lp), bl = TAKE(Lp * Lp), cs = TAKE(32 * Lp), sn = TAKE(32 * Lp);
  uint64_t sh[4], rh[4];
  for (int h = 0; h < 4; h++) { sh[h] = TAKE(Lp * Lp); rh[h] = TAKE(Lp); }
  uint64_t qv = TAKE(512 * 32), ov = TAKE(512 * 64), qp = TAKE(256 * 32), qn = TAKE(256 * 32), vp = TAKE(256 * 64);
  uint64_t vn = TAKE(256 * 64), u = TAKE(256 * 32);
  /* inputs and logits through the mapped tail of the arena (unified memory: no copies by the GPU) */
  const size_t io = G->a_floats - 3 * METAL_IO;
  int32_t *hio = (int32_t *)G->a.host + io;
  memcpy(hio, ids, L * 4); memcpy(hio + MAXL, pos, L * 4); memcpy(hio + 2 * MAXL, seg, L * 4);
  memcpy(hio + 3 * MAXL, os, K * 4); memcpy(hio + 3 * MAXL + 64, oe, K * 4);
  const uint64_t a_io = G->a.addr + 4 * io, a_ids = a_io, a_pos = a_io + 4 * MAXL, a_seg = a_io + 8 * MAXL;
  const uint64_t a_os = a_io + 12 * MAXL, a_oe = a_os + 4 * 64, a_z = a_oe + 4 * 64;
  metal_cmd *k = metal_begin(G->g);
  if (!k) return -10;
  ilk_rec_embed(k, xT, W(M->emb), W(M->emb_norm), a_ids, L, Lp, NV);
  ilk_rec_rope_gather(k, cs, sn, W(M->rope_cos), W(M->rope_sin), a_pos, L, Lp);
  ilk_rec_bias(k, bg, bl, a_pos, a_seg, L, Lq, Lp);
  metal_barrier(k);
  for (int l = 0; l < 8; l++) {
    const layer_w *Wl = &M->layer[l];
    const uint64_t mask = (l == 1 || l == 2 || l == 4 || l == 5) ? bl : bg;
    uint64_t a = xT;
    if (l) { ilk_rec_ln(k, aT, xT, W(Wl->attn_norm), 0, Lq, Lp); metal_barrier(k); a = aT; }
    ilk_rec_gemm(k, qk, 0, a, W(Wl->wqkv), Lq, 512, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
    ilk_rec_gemm(k, v, 0, W(Wl->wqkv + 16 * 256 * 32), a, 256, Lq, 256, 256, 256, 32, Lp, 256 * 32, 32);
    metal_barrier(k);
    ilk_rec_rope(k, qk, cs, sn, Lq, Lp);
    metal_barrier(k);
    for (int h = 0; h < 4; h++)
      ilk_rec_gemm(k, sh[h], mask, qk + 4 * (uint64_t)(h * 64 * Lp), qk + 4 * (uint64_t)((256 + h * 64) * Lp), Lq, Lq, 64, Lp, Lp, Lp, Lp, 32, 32);
    metal_barrier(k);
    for (int h = 0; h < 4; h++) ilk_rec_softmax(k, sh[h], rh[h], Lq, Lq, Lp);
    metal_barrier(k);
    for (int h = 0; h < 4; h++)
      ilk_rec_gemm(k, oT + 4 * (uint64_t)(h * 64 * Lp), 0, sh[h], v + 4 * (uint64_t)(h * 64), Lq, 64, Lq, Lp, Lp, Lp, 256, 32, 32);
    metal_barrier(k);
    for (int h = 0; h < 4; h++) ilk_rec_colscale(k, oT + 4 * (uint64_t)(h * 64 * Lp), rh[h], 64, Lq, Lp);
    metal_barrier(k);
    ilk_rec_gemm(k, xT, xT, oT, W(Wl->wo), Lq, 256, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
    metal_barrier(k);
    ilk_rec_ln(k, aT, xT, W(Wl->mlp_norm), 0, Lq, Lp);
    metal_barrier(k);
    ilk_rec_gemm(k, gu, 0, aT, W(Wl->wi), Lq, 768, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
    metal_barrier(k);
    ilk_rec_geglu(k, g, gu, Lq, Lp);
    metal_barrier(k);
    ilk_rec_gemm(k, xT, xT, g, W(Wl->wmo), Lq, 256, 384, Lp, Lp, Lp, 32, 32, 384 * 32);
    metal_barrier(k);
    if (l == 6) { ilk_rec_ln(k, aT, xT, W(M->final_norm), 0, Lq, Lp); metal_barrier(k); uint64_t t = xT; xT = aT; aT = t; }
  }
  ilk_rec_ln(k, aT, xT, W(M->head_norm), W(M->head_norm_b), Lq, Lp);
  metal_barrier(k);
  ilk_rec_pool(k, qv, ov, aT, a_os, a_oe, qs, qe, K, Lp, 64);
  metal_barrier(k);
  ilk_rec_gemm(k, qp, W(M->pq_bias), qv, W(M->proj_q), 32, 256, 512, 32, 32, 32, 32, 32, 512 * 32);
  ilk_rec_gemm(k, vp, W(M->pv_bias), ov, W(M->proj_v), 64, 256, 512, 64, 64, 64, 32, 32, 512 * 32);
  metal_barrier(k);
  ilk_rec_ln(k, qn, qp, W(M->norm_q), W(M->norm_q_b), 1, 32);
  ilk_rec_ln(k, vn, vp, W(M->norm_v), 0, K, 64);
  metal_barrier(k);
  ilk_rec_gemm(k, u, 0, qn, W(M->bil), 32, 256, 256, 32, 32, 32, 32, 32, 256 * 32);
  metal_barrier(k);
  ilk_rec_bilin(k, a_z, vn, u, K, 64, 32);
  if (metal_submit_wait(k)) return -10;                /* a kernel failed to compile, or the GPU failed */
  memcpy(z, (const float *)((const unsigned char *)G->a.host + (a_z - G->a.addr)), K * 4);
  #undef W
  #undef TAKE
  return 0;
}
