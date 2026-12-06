/* The model handle: dllm_open (map the weights, pack the matrices into panels, rope tables, the arena), dllm_close,
   dllm_poison, and the public calls of _dllm.h. Nothing here runs per step except the thin public wrappers.
   Weights: weights.f32 + weights.toml (proto/dllm/ref/spec.py --export). Names the Coder export is expected to add
   (optional here): layers.N.attn.bqkv.bias [(H + 2 KV) hd]; q_norm/k_norm absent means no q/k norm. */
#include "_prelude.h"
#include "ilk.h"
#include <fcntl.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/stat.h>

static char *slurp(const char *path) {
  FILE *f = fopen(path, "rb");
  if (!f) return NULL;
  fseek(f, 0, SEEK_END);
  long n = ftell(f);
  fseek(f, 0, SEEK_SET);
  char *s = malloc(n + 1);
  if (s && fread(s, 1, n, f) != (size_t)n) { free(s); s = NULL; }
  if (s) s[n] = 0;
  fclose(f);
  return s;
}

/* `key = value` in the [config] table (or at top level) */
static int toml_num(const char *t, const char *key, double *out) {
  size_t k = strlen(key);
  for (const char *p = t; (p = strstr(p, key)); p += k) {
    if ((p == t || p[-1] == '\n') && (p[k] == ' ' || p[k] == '=')) {
      const char *q = p + k;
      while (*q == ' ' || *q == '=') q++;
      if (!strncmp(q, "true", 4)) { *out = 1; return 1; }
      if (!strncmp(q, "false", 5)) { *out = 0; return 1; }
      char *e; *out = strtod(q, &e);
      return e != q;
    }
  }
  return 0;
}

/* "name" = { offset = N, shape = [a, b] } -> offset and element count; 0 when absent */
static int toml_tensor(const char *t, const char *name, size_t *off, size_t *n, long shape[2]) {
  char pat[160];
  snprintf(pat, sizeof pat, "\n\"%s\" = {", name);
  const char *p = strstr(t, pat);
  if (!p) return 0;
  const char *o = strstr(p, "offset ="), *s = strstr(p, "shape = [");
  if (!o || !s) return 0;
  *off = strtoull(o + 8, NULL, 10);
  char *e; long a = strtol(s + 9, &e, 10), b = 1;
  if (*e == ',') b = strtol(e + 1, &e, 10);
  shape[0] = a; shape[1] = b; *n = (size_t)a * b;
  return 1;
}

static float *take(float **cur, size_t n) { float *p = *cur; *cur += (n + 31) & ~(size_t)31; return p; }

/* a row-major [K][N] matrix (in, out) becomes N/32 contiguous panels [K][32] (gemm: ldq 32, qb 32 K); the first
   ncs columns are multiplied by cs */
static void pack(float *dst, const float *src, long K, long N, long ncs, float cs) {
  for (long b = 0; b < N / 32; b++)
    for (long k = 0; k < K; k++)
      for (long t = 0; t < 32; t++) {
        const long j = b * 32 + t;
        const float v = src[k * N + j];
        dst[(b * K + k) * 32 + t] = j < ncs ? v * cs : v;
      }
}

void dllm_close(dllm_model *m) {
  if (!m) return;
  dllm_pool_stop(m);
  if (m->map) munmap(m->map, m->map_bytes);
  free(m->packed); free(m->ws); free(m->rope_cos); free(m);
}

dllm_model *dllm_open(const char *path) {
  char idx[4096];
  size_t pl = strlen(path);
  if (pl < 4 || pl + 8 > sizeof idx || strcmp(path + pl - 4, ".f32")) return NULL;
  memcpy(idx, path, pl - 4); strcpy(idx + pl - 4, ".toml");
  char *t = slurp(idx);
  if (!t) return NULL;
  dllm_model *m = calloc(1, sizeof *m);
  if (!m) { free(t); return NULL; }
  double v, floats = 0;
  #define CFG(f, key) do { if (!toml_num(t, key, &v)) goto bad; m->f = (long)v; } while (0)
  CFG(d, "d"); CFG(layers, "layers"); CFG(heads, "heads"); CFG(kv_heads, "kv_heads"); CFG(head_dim, "head_dim");
  CFG(ff, "ff"); CFG(vocab, "vocab"); CFG(mask_id, "mask_id"); CFG(eos_id, "eos_id"); CFG(pad_id, "pad_id");
  #undef CFG
  if (!toml_num(t, "rms_eps", &m->rms_eps) || !toml_num(t, "rope_theta", &m->rope_theta) ||
      !toml_num(t, "floats", &floats)) goto bad;
  if (toml_num(t, "block_diffusion", &v)) m->block_diffusion = v != 0;     /* BD3LM weights (spec.py --bd3lm) */
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, NQKV = (H + 2 * KV) * hd;
  if (m->layers < 1 || m->layers > DLLM_MAXLAYERS || D % 32 || F % 32 || hd % 32 || H % KV || NQKV % 32 ||
      fabs(m->rms_eps - 1e-6) > 1e-12) goto bad;          /* rmsnorm and qknorm hold eps = 1e-6 */
  {
    int fd = open(path, O_RDONLY);
    if (fd < 0) goto bad;
    struct stat st;
    if (fstat(fd, &st) || (size_t)st.st_size != (size_t)floats * 4) { close(fd); goto bad; }
    m->map_bytes = st.st_size;
    m->map = mmap(NULL, m->map_bytes, PROT_READ, MAP_PRIVATE, fd, 0);
    close(fd);
    if (m->map == MAP_FAILED) { m->map = NULL; goto bad; }
  }
  const float *W = m->map;
  size_t off, n; long sh[2];
  #define TENSOR(name, want) (toml_tensor(t, name, &off, &n, sh) && n == (size_t)(want) && off + n <= (size_t)floats)
  if (!TENSOR("embed_tokens.weight", m->vocab * D) || !(sh[0] == m->vocab && sh[1] == D)) goto bad;
  m->emb = W + off;
  if (!TENSOR("final_norm.weight", D)) goto bad;
  m->final_norm = W + off;
  /* one allocation for every packed matrix, scaled norm and bias */
  const size_t per = ((size_t)D * NQKV + 31) + (NQKV + 31) + 2 * (hd + 31) + ((size_t)H * hd * D + 31) +
                     ((size_t)D * 2 * F + 31) + ((size_t)F * D + 31);
  m->packed_floats = per * m->layers + 64;
  if (posix_memalign((void **)&m->packed, 128, m->packed_floats * sizeof(float))) { m->packed = NULL; goto bad; }
  float *cur = m->packed;
  const float qs = (float)(1.0 / sqrt((double)hd));
  for (long l = 0; l < m->layers; l++) {
    dllm_layer *Ly = &m->layer[l];
    char nm[128];
    #define NAME(s) (snprintf(nm, sizeof nm, "layers.%ld.%s", l, s), nm)
    if (!TENSOR(NAME("attn_norm.weight"), D)) goto bad;
    Ly->attn_norm = W + off;
    if (!TENSOR(NAME("mlp_norm.weight"), D)) goto bad;
    Ly->mlp_norm = W + off;
    int has_qn = toml_tensor(t, NAME("attn.q_norm.weight"), &off, &n, sh);
    if (has_qn) {
      if (n != (size_t)hd) goto bad;
      Ly->qn = take(&cur, hd);
      for (long i = 0; i < hd; i++) Ly->qn[i] = W[off + i] * qs;
      if (!TENSOR(NAME("attn.k_norm.weight"), hd)) goto bad;
      Ly->kn = take(&cur, hd);
      memcpy(Ly->kn, W + off, hd * sizeof(float));
    }
    const long ncs = has_qn ? 0 : H * hd;                /* no q norm: fold 1/sqrt(hd) into the q weights */
    if (toml_tensor(t, NAME("attn.bqkv.bias"), &off, &n, sh)) {
      if (n != (size_t)NQKV) goto bad;
      Ly->bqkv = take(&cur, NQKV);
      for (long i = 0; i < NQKV; i++) Ly->bqkv[i] = i < ncs ? W[off + i] * qs : W[off + i];
    }
    if (!TENSOR(NAME("attn.Wqkv.weight"), (size_t)D * NQKV)) goto bad;
    Ly->wqkv = take(&cur, (size_t)D * NQKV);
    pack(Ly->wqkv, W + off, D, NQKV, ncs, qs);
    madvise((char *)m->map + (off * 4 & ~(size_t)4095), n * 4, MADV_DONTNEED);
    if (!TENSOR(NAME("attn.Wo.weight"), (size_t)H * hd * D)) goto bad;
    Ly->wo = take(&cur, (size_t)H * hd * D);
    pack(Ly->wo, W + off, H * hd, D, 0, 1);
    madvise((char *)m->map + (off * 4 & ~(size_t)4095), n * 4, MADV_DONTNEED);
    if (!TENSOR(NAME("mlp.Wi.weight"), (size_t)D * 2 * F)) goto bad;
    Ly->wi = take(&cur, (size_t)D * 2 * F);
    pack(Ly->wi, W + off, D, 2 * F, 0, 1);
    madvise((char *)m->map + (off * 4 & ~(size_t)4095), n * 4, MADV_DONTNEED);
    if (!TENSOR(NAME("mlp.Wo.weight"), (size_t)F * D)) goto bad;
    Ly->wmo = take(&cur, (size_t)F * D);
    pack(Ly->wmo, W + off, F, D, 0, 1);
    madvise((char *)m->map + (off * 4 & ~(size_t)4095), n * 4, MADV_DONTNEED);
    #undef NAME
  }
  #undef TENSOR
  if ((size_t)(cur - m->packed) > m->packed_floats) abort();
  free(t); t = NULL;
  /* rope tables [MAXP][hd/2]: angles and cos/sin in double, as the oracle, then rounded once */
  const long h2 = hd / 2;
  m->rope_cos = malloc(2 * (size_t)DLLM_MAXP * h2 * sizeof(float));
  if (!m->rope_cos) goto bad;
  m->rope_sin = m->rope_cos + (size_t)DLLM_MAXP * h2;
  for (long j = 0; j < h2; j++) {
    const double inv = pow(m->rope_theta, -(double)(2 * j) / (double)hd);
    for (long p = 0; p < DLLM_MAXP; p++) {
      const double ang = (double)p * inv;
      m->rope_cos[p * h2 + j] = (float)cos(ang);
      m->rope_sin[p * h2 + j] = (float)sin(ang);
    }
  }
  dllm_pool_start(m);                     /* before the arena: its size depends on the thread count */
  /* the arena: denoise's layout at the longest row, then generate's state (top and conf of one block); for BD3LM
     weights the layout covers a block encode's [ceil16(L)][Lp] scores and the finished-block K/V cache follows */
  m->gen_off = dllm_layout(m, m->block_diffusion ? DLLM_MAXL + 32 : DLLM_MAXL).end;
  m->ws_floats = m->gen_off + 2 * (size_t)DLLM_MAXL + 64;
  if (m->block_diffusion) {
    m->kv_off = (m->ws_floats + 31) & ~(size_t)31;
    m->ws_floats = m->kv_off + (size_t)m->layers * 2 * KV * hd * DLLM_MAXC;
    m->kv_on = 1;
  }
  if (posix_memalign((void **)&m->ws, 128, m->ws_floats * sizeof(float))) { m->ws = NULL; goto bad; }
  memset(m->ws, 0, m->ws_floats * sizeof(float));
  return m;
bad:
  free(t); dllm_close(m); return NULL;
}

void dllm_poison(dllm_model *m) { for (size_t i = 0; i < m->ws_floats; i++) m->ws[i] = NAN; m->kv_n = 0; }

long dllm_set(dllm_model *m, const char *key, long value) {
  long old;
  if (!strcmp(key, "block_diffusion")) { old = m->block_diffusion; m->block_diffusion = value != 0; return old; }
  if (!strcmp(key, "kv_cache")) {
    if (value && !m->kv_off) return -1;                 /* no cache memory: the weights were not opened as BD3LM */
    old = m->kv_on; m->kv_on = value != 0; m->kv_n = 0; return old;
  }
  return -1;
}

long dllm_info(const dllm_model *m, const char *key) {
  static const char *k[] = {"d", "layers", "heads", "kv_heads", "head_dim", "ff", "vocab", "mask_id", "eos_id",
                            "pad_id", "max_len", "block_diffusion", "kv_cache"};
  const long v[] = {m->d, m->layers, m->heads, m->kv_heads, m->head_dim, m->ff, m->vocab, m->mask_id, m->eos_id,
                    m->pad_id, DLLM_MAXL, m->block_diffusion, m->kv_on};
  for (unsigned i = 0; i < sizeof k / sizeof *k; i++) if (!strcmp(key, k[i])) return v[i];
  return -1;
}

long dllm_denoise(dllm_model *m, const int32_t *ids, long L, long lo, long hi, int32_t *top, float *conf) {
  return ilk_denoise(m, ids, top, conf, NULL, NULL, L, lo, hi, 0);
}

long dllm_generate(dllm_model *m, int32_t *x, long P, long max_new, long steps, long block, double temperature,
                   uint64_t seed, int32_t *at, dllm_step_fn on_step, void *ctx) {
  (void)seed;
  if (temperature != 0.0) return -5;
  const long L = P + max_new;
  if (P < 0 || max_new < 1 || L > DLLM_MAXL || block < 1 || steps < 1) return -1;
  if (!m->block_diffusion && (max_new % block || steps % (max_new / block))) return -1;
  for (long p = P; p < L; p++) x[p] = (int32_t)m->mask_id;
  if (at) for (long p = 0; p < L; p++) at[p] = -1;
  const long total = m->block_diffusion ? dllm_bd3lm_steps(L, P, steps, block) : steps;
  if (total < 0) return -1;
  if (!on_step) return ilk_generate(m, x, at, L, P, steps, block, 0, total);
  for (long s = 0; s < total; s++) {
    long r = ilk_generate(m, x, at, L, P, steps, block, s, s + 1);
    if (r) return r;
    if (on_step(ctx, x, L, s, total)) break;
  }
  return 0;
}
