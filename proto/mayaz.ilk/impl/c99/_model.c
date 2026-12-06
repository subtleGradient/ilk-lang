#include "_prelude.h"
#include "ilk.h"

/* Load: one read of the f32 blob, one aligned arena, data-side edits (q pre-scaled by 1/8, biases broadcast,
   rope tables). Nothing here runs per decision. Order and shapes follow golden/weights.toml. */
static float *take(float **cur, long n) { float *p = *cur; *cur += (n + 31) & ~31L; return p; }
void mayaz_close(mayaz_model *m) { if (m) { free(m->packed); free(m->ws); free(m); } }
mayaz_model *mayaz_open(const char *path) {
  FILE *f = fopen(path, "rb");
  if (!f) return NULL;
  mayaz_model *m = calloc(1, sizeof *m);
  const long n_total = 17684480L;
  m->packed_floats = n_total + 64 * 32 + 2 * 512 * 32 + 256 * 96 + 4096;
  if (posix_memalign((void **)&m->packed, 128, m->packed_floats * sizeof(float))) { fclose(f); free(m); return NULL; }
  memset(m->packed, 0, m->packed_floats * sizeof(float));
  float *cur = m->packed;
  #define RD(dst, n) do { dst = take(&cur, (n)); if (fread(dst, sizeof(float), (n), f) != (size_t)(n)) goto bad; } while (0)
  /* a matrix [K][N] (in, out) becomes N/32 contiguous panels [K][32]: the stream gemm reads, in order */
  float *tmp = malloc(512 * 768 * sizeof(float));
  if (!tmp) goto bad;
  #define RDM(dst, K, N, qscale) do { if (fread(tmp, sizeof(float), (long)(K) * (N), f) != (size_t)((K) * (N))) goto bad; \
    if (qscale) for (long k = 0; k < (K); k++) for (long j = 0; j < 256; j++) tmp[k * (N) + j] *= 0.125f;  /* exact: 2^-3 */ \
    dst = take(&cur, (long)(K) * (N)); \
    for (long b = 0; b < (N) / 32; b++) for (long k = 0; k < (K); k++) for (long t = 0; t < 32; t++) \
      dst[(b * (K) + k) * 32 + t] = tmp[k * (N) + b * 32 + t]; } while (0)
  RD(m->emb, (long)NV * 256); RD(m->emb_norm, 256);
  for (int l = 0; l < 8; l++) {
    layer_w *W = &m->layer[l];
    if (l) RD(W->attn_norm, 256);
    RDM(W->wqkv, 256, 768, 1); RDM(W->wo, 256, 256, 0); RD(W->mlp_norm, 256); RDM(W->wi, 256, 768, 0); RDM(W->wmo, 384, 256, 0);
    if (l == 6) RD(m->final_norm, 256);
  }
  float *pqb, *pvb;
  RD(m->head_norm, 256); RD(m->head_norm_b, 256); RDM(m->proj_q, 512, 256, 0); RD(pqb, 256);
  RD(m->norm_q, 256); RD(m->norm_q_b, 256); RDM(m->proj_v, 512, 256, 0); RD(pvb, 256); RD(m->norm_v, 256);
  RDM(m->bil, 256, 256, 0);
  if (fgetc(f) != EOF) goto bad;
  fclose(f); free(tmp); tmp = NULL;
  m->pq_bias = take(&cur, 256 * 32); m->pv_bias = take(&cur, 256 * 64);
  for (long k = 0; k < 256; k++) { for (int c = 0; c < 32; c++) m->pq_bias[k * 32 + c] = pqb[k];
                                   for (int c = 0; c < 64; c++) m->pv_bias[k * 64 + c] = pvb[k]; }
  m->rope_cos = take(&cur, MAXP * 32); m->rope_sin = take(&cur, MAXP * 32);
  for (int p = 0; p < MAXP; p++) for (int j = 0; j < 32; j++) {
    const float ang = (float)p * INV_FREQ[j];             /* fp32 product, as in the graph */
    m->rope_cos[p * 32 + j] = (float)cos((double)ang); m->rope_sin[p * 32 + j] = (float)sin((double)ang);
  }
  const long Lp = MAXL;
  m->ws_floats = 256 * Lp * 4 + 512 * Lp + Lp * 256 + 768 * Lp + 384 * Lp + 3 * Lp * Lp + 64 * Lp
                 + 512 * 32 + 512 * 64 + 256 * 32 * 3 + 256 * 64 * 2 + 4096;
  if (posix_memalign((void **)&m->ws, 128, m->ws_floats * sizeof(float))) { mayaz_close(m); return NULL; }
  memset(m->ws, 0, m->ws_floats * sizeof(float));
  return m;
bad:
  fclose(f); free(tmp); mayaz_close(m); return NULL;
  #undef RD
  #undef RDM
}
/* evidence hook: fill the arena with NaN, so a decision that reads stale values cannot pass */
void mayaz_poison(mayaz_model *m) { for (size_t i = 0; i < m->ws_floats; i++) m->ws[i] = NAN; }
/* logits, then probabilities at the calibrated temperature (softmax in double) */
long mayaz_decide_ids(mayaz_model *m, const int32_t *ids, const int32_t *pos, const int32_t *seg, long L,
                      long qs, long qe, const int32_t *os, const int32_t *oe, long K, double temperature,
                      float *logits, double *probs) {
  if (!(temperature > 0) || !isfinite(temperature)) return -4;   /* counsel F20 */
  long r = ilk_decide(m, ids, pos, seg, os, oe, logits, L, qs, qe, K);
  if (r || !probs) return r;
  double mx = -INFINITY, s = 0;
  for (long k = 0; k < K; k++) if (logits[k] > mx) mx = logits[k];
  for (long k = 0; k < K; k++) s += probs[k] = exp((logits[k] - mx) / temperature);
  for (long k = 0; k < K; k++) probs[k] /= s;
  return 0;
}
