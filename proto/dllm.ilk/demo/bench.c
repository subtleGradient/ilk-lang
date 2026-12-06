/* bench: dllm (Qwen3-0.6B MDLM) without Python in the way. `ilk build` compiles it against each platform's
   libraries into bin/<platform>/bench; the runner (bin/dllm) calls `bench selftest` to admit a folder. Every engine
   is reached through the folder's manifest beside this program, read by the routing resolver below and nowhere
   else. The engines come in two driver families (ilk.drivers): denoise (cpu, <engine>) and generate (generate,
   generate_<engine>); the manifest's `column` says which. Linux and macOS.

     bench selftest [ENGINE]     a denoise engine: one golden step (golden row prose-32: L 32, the last token masked;
                                 top-1 22708, conf 0.2987) at the engine's tolerance. A generate engine: the first
                                 step of golden generation prose-short (position 17 takes 264). Exit 0 if it matches;
                                 prints tier=<the tier that ran it>
     bench route ENGINE          the engine's route: tier, library, driver, handle kind (exit 2: none here)
     bench step [ENGINE] [L...]  warm denoising steps (default L 128 512; 64 masks at the tail): median / min ms of 5
     bench gen [ENGINE] [N]      a temperature-0 generation of N new tokens (default 128; steps N, block 64) after the
                                 prose-short prompt: total s, ms/step, tokens/s

   The Coder weights (Qwen2.5-Coder-0.5B MDLM, mask id 151665) are recognised by their mask id: the self-test then
   uses their own golden data (golden/coder: row prose-32, top-1 220, conf 0.0947; generation code-python, whose
   step 0 puts 262 at position 13), and step/gen use the code-python prompt.

   Weights: $DLLM_WEIGHTS (the runner resolves and exports it; proto/dllm/dllm_paths.py has the full order), with
   weights.toml beside it. Each mode opens the model once (dllm_open packs about 1.8 GB). */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <limits.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#ifdef __APPLE__
#include <mach-o/dyld.h>
#endif

typedef struct dllm_model dllm_model;     /* the model handle (impl/c99/_model.c, the public API _dllm.h) */
dllm_model *dllm_open(const char *weights_f32);
void dllm_close(dllm_model *m);
long dllm_info(const dllm_model *m, const char *key);

/* the two families' drivers; a device engine's takes its handle after the model */
typedef long den_plain(void *m, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse, long L, long lo,
                       long hi, long bs);
typedef long den_handle(void *m, void *h, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse, long L,
                        long lo, long hi, long bs);
typedef long gen_plain(void *m, int32_t *x, int32_t *at, long L, long P, long steps, long bs, long s0, long s1);
typedef long gen_handle(void *m, void *h, int32_t *x, int32_t *at, long L, long P, long steps, long bs, long s0, long s1);

typedef struct {                          /* one engine's route, as the manifest gives it, and what it reached */
  char name[32], column[32], tier[64], lib[256], driver[128], handle[32], open[128], close[128];
  double tol;
  void *fn;
  void *(*open_fn)(dllm_model *);
  void (*close_fn)(void *);
} route;

static char dir[PATH_MAX];                /* this program's folder, with a trailing slash */

static int exe_dir(void) {
#ifdef __APPLE__
  uint32_t size = sizeof dir;
  char raw[PATH_MAX];
  if (_NSGetExecutablePath(raw, &size) || !realpath(raw, dir)) return -1;
#else
  ssize_t len = readlink("/proc/self/exe", dir, sizeof dir - 1);
  if (len <= 0) return -1;
  dir[len] = 0;
#endif
  strrchr(dir, '/')[1] = 0;
  return 0;
}

/* ---- ROUTING RESOLVER: the only code here that reads platform.toml or names a library, driver or handle call.
   The manifest is TOML in the subset `ilk build` writes: [table] headers, then one-line `key = value`s. */
static int manifest_get(const char *table, const char *key, char *out, size_t n) {
  char path[PATH_MAX + 32], line[1024], cur[128] = "";
  snprintf(path, sizeof path, "%splatform.toml", dir);
  FILE *f = fopen(path, "r");
  if (!f) return -1;
  int found = 0;
  while (!found && fgets(line, sizeof line, f)) {
    char *s = line + strspn(line, " \t");
    s[strcspn(s, "\r\n")] = 0;
    if (*s == '#' || !*s) continue;
    if (*s == '[') { snprintf(cur, sizeof cur, "%.*s", (int)strcspn(s + 1, "]"), s + 1); continue; }
    char *eq = strchr(s, '=');
    if (!eq || strcmp(cur, table)) continue;
    size_t kl = strcspn(s, " \t=");
    if (kl != strlen(key) || strncmp(s, key, kl)) continue;
    char *v = eq + 1 + strspn(eq + 1, " \t");
    size_t vl = strlen(v);
    if (vl >= 2 && v[0] == '"') { v++; vl -= 2; }
    snprintf(out, n, "%.*s", (int)vl, v);
    found = 1;
  }
  fclose(f);
  return found ? 0 : -1;
}

static int defined_in(void *sym, const char *lib) {  /* is sym defined in lib itself, not a library it links? */
  Dl_info info;
  char a[PATH_MAX], b[PATH_MAX];
  return dladdr(sym, &info) && info.dli_fname && realpath(info.dli_fname, a) && realpath(lib, b) && !strcmp(a, b);
}

/* resolve an engine: refuse (message, exit 2) rather than reach anything the manifest does not name */
static void resolve(const char *engine, route *r) {
  char t[64], path[PATH_MAX + 256], v[64];
  memset(r, 0, sizeof *r);
  snprintf(r->name, sizeof r->name, "%s", engine);
  snprintf(t, sizeof t, "engine.%s", engine);
  if (manifest_get(t, "driver", r->driver, sizeof r->driver) || manifest_get(t, "lib", r->lib, sizeof r->lib)) {
    fprintf(stderr, "bench: no engine %s in %splatform.toml\n", engine, dir);
    exit(2);
  }
  manifest_get(t, "tier", r->tier, sizeof r->tier);
  if (manifest_get(t, "column", r->column, sizeof r->column))       /* the driver is ilk_<column> */
    snprintf(r->column, sizeof r->column, "%s", r->driver + (strncmp(r->driver, "ilk_", 4) ? 0 : 4));
  manifest_get(t, "handle", r->handle, sizeof r->handle);
  manifest_get(t, "open", r->open, sizeof r->open);
  manifest_get(t, "close", r->close, sizeof r->close);
  r->tol = manifest_get(t, "tol", v, sizeof v) ? 1e-3 : strtod(v, NULL);
  snprintf(path, sizeof path, "%s%s", dir, r->lib);
  void *h = dlopen(path, RTLD_NOW);
  if (!h) { fprintf(stderr, "bench: engine %s: cannot load %s: %s\n", engine, path, dlerror()); exit(2); }
  r->fn = dlsym(h, r->driver);
  if (!r->fn || !defined_in(r->fn, path)) {
    fprintf(stderr, "bench: engine %s: %s is not defined in %s\n", engine, r->driver, path);
    exit(2);
  }
  if (r->handle[0]) {
    r->open_fn = (void *(*)(dllm_model *))dlsym(h, r->open);
    r->close_fn = (void (*)(void *))dlsym(h, r->close);
    if (!r->open_fn || !defined_in((void *)r->open_fn, path)) {
      fprintf(stderr, "bench: engine %s: its handle call %s is not defined in %s\n", engine, r->open, path);
      exit(2);
    }
  }
}
/* ---- END ROUTING RESOLVER */

static int is_gen(const route *r) { return !strncmp(r->column, "generate", 8); }

static long denoise(const route *r, void *m, void *h, const int32_t *ids, int32_t *top, float *conf, long L, long lo,
                    long hi) {
  if (r->handle[0]) return ((den_handle *)r->fn)(m, h, ids, top, conf, NULL, NULL, L, lo, hi, 0);
  return ((den_plain *)r->fn)(m, ids, top, conf, NULL, NULL, L, lo, hi, 0);
}

static long generate(const route *r, void *m, void *h, int32_t *x, int32_t *at, long L, long P, long steps, long bs,
                     long s0, long s1) {
  if (r->handle[0]) return ((gen_handle *)r->fn)(m, h, x, at, L, P, steps, bs, s0, s1);
  return ((gen_plain *)r->fn)(m, x, at, L, P, steps, bs, s0, s1);
}

static double now(void) {
  struct timespec ts;
  clock_gettime(CLOCK_MONOTONIC, &ts);
  return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static int cmpd(const void *a, const void *b) {
  double x = *(const double *)a, y = *(const double *)b;
  return (x > y) - (x < y);
}

/* golden/rows.jsonl prose-32 and golden/generations.jsonl prose-short (the prompt, and step 0 of its trace) */
static const int32_t ROW[32] = {785, 326, 57909, 53416, 44419, 279, 41097, 31149, 1449, 11458, 518, 92885, 11, 15331,
                                264, 2613, 27962, 323, 264, 37166, 13, 5542, 279, 1909, 566, 1410, 1490, 279, 4361,
                                22708, 25, 151669};
static const int32_t ROW_TOP = 22708;
static const double ROW_CONF = 0.29868407596938995;
static const int32_t PROMPT[16] = {785, 18484, 3493, 572, 35492, 553, 54105, 51586, 2163, 220, 16, 19, 19, 15, 13, 1084};
static const long STEP0_POS = 17;
static const int32_t STEP0_TOK = 264;
/* the same for the Coder weights: golden/coder rows.jsonl prose-32 (the same text; its mask is 151665) and
   generations.jsonl code-python */
#define CODER_MASK 151665
static const int32_t CODER_TOP = 220;
static const double CODER_CONF = 0.09468805901460009;
static const int32_t CODER_PROMPT[13] = {750, 75698, 1445, 982, 262, 4210, 5598, 279, 308, 7563, 79683, 1372, 14442};
static const long CODER_STEP0_POS = 13;
static const int32_t CODER_STEP0_TOK = 262;

int main(int argc, char **argv) {
  const char *mode = argc > 1 ? argv[1] : "selftest";
  if (exe_dir()) { fprintf(stderr, "bench: cannot find my own folder\n"); return 2; }
  const char *engine = "cpu";
  int ai = 2;
  if (argc > 2 && (argv[2][0] < '0' || argv[2][0] > '9')) { engine = argv[2]; ai = 3; }
  if (!strcmp(mode, "route")) {
    if (argc < 3) { fprintf(stderr, "bench route ENGINE\n"); return 2; }
    route r;
    resolve(engine, &r);
    printf("%s %s %s %s\n", r.tier, r.lib, r.driver, r.handle[0] ? r.handle : "-");
    return 0;
  }
  if (strcmp(mode, "selftest") && strcmp(mode, "step") && strcmp(mode, "gen")) {
    fprintf(stderr, "bench: unknown mode %s (selftest, route, step, gen)\n", mode);
    return 2;
  }
  route r;
  resolve(engine, &r);
  const char *w = getenv("DLLM_WEIGHTS");
  if (!w || !*w) { fprintf(stderr, "bench: set DLLM_WEIGHTS to the packed weights.f32 (bin/dllm does)\n"); return 2; }
  double t0 = now();
  dllm_model *m = dllm_open(w);
  if (!m) { fprintf(stderr, "bench: dllm_open(%s) failed (weights.toml beside it?)\n", w); return 2; }
  double t_open = now() - t0;
  void *h = r.open_fn ? r.open_fn(m) : NULL;
  if (r.handle[0] && !h) { fprintf(stderr, "bench: engine %s: %s failed\n", engine, r.open); return 2; }
  const int32_t MASK = (int32_t)dllm_info(m, "mask_id");
  const int coder = MASK == CODER_MASK;
  int32_t row[32];
  for (int i = 0; i < 32; i++) row[i] = i == 31 ? MASK : ROW[i];
  const int32_t row_top = coder ? CODER_TOP : ROW_TOP, step0_tok = coder ? CODER_STEP0_TOK : STEP0_TOK;
  const double row_conf = coder ? CODER_CONF : ROW_CONF;
  const int32_t *prompt = coder ? CODER_PROMPT : PROMPT;
  const long NP = coder ? 13 : 16, step0_pos = coder ? CODER_STEP0_POS : STEP0_POS;
  int rc = 0;

  if (!strcmp(mode, "selftest")) {
    if (!is_gen(&r)) {
      int32_t top[1] = {-7};
      float conf[1] = {NAN};
      long n = denoise(&r, m, h, row, top, conf, 32, 31, 32);
      double d = fabs(conf[0] - row_conf);
      rc = !(n == 1 && top[0] == row_top && d <= r.tol);
      printf("selftest %s: engine=%s tier=%s top=%d conf=%.6f (golden %d %.6f, tol %g) open %.1f s\n",
             rc ? "FAIL" : "ok", engine, r.tier, top[0], conf[0], row_top, row_conf, r.tol, t_open);
    } else {
      long P = NP, L = P + 128;
      int32_t x[16 + 128], at[16 + 128];
      for (long i = 0; i < L; i++) x[i] = i < P ? prompt[i] : MASK;
      long g = generate(&r, m, h, x, at, L, P, 128, 64, 0, 1);
      long changed = 0;
      for (long i = P; i < L; i++) changed += x[i] != MASK;
      rc = !(g >= 0 && changed == 1 && x[step0_pos] == step0_tok);
      printf("selftest %s: engine=%s tier=%s step 0 committed %ld (x[%ld] = %d; golden 1, %d) open %.1f s\n",
             rc ? "FAIL" : "ok", engine, r.tier, changed, step0_pos, x[step0_pos], step0_tok, t_open);
    }
  } else if (!strcmp(mode, "step")) {
    if (is_gen(&r)) { fprintf(stderr, "bench step: %s is a generate engine; name a denoise engine\n", engine); return 2; }
    long Ls[16], nL = 0;
    for (int i = ai; i < argc && nL < 16; i++) Ls[nL++] = atol(argv[i]);
    if (!nL) { Ls[0] = 128; Ls[1] = 512; nL = 2; }
    printf("engine %s on %s; open %.1f s\n", engine, r.tier, t_open);
    for (long k = 0; k < nL; k++) {
      long L = Ls[k], nm = L < 64 ? L : 64;
      int32_t *ids = malloc(L * sizeof *ids), *top = malloc(nm * sizeof *top);
      float *conf = malloc(nm * sizeof *conf);
      for (long i = 0; i < L; i++) ids[i] = i >= L - nm ? MASK : prompt[i % NP];
      double t[6];
      for (int it = 0; it < 6; it++) {
        double a = now();
        if (denoise(&r, m, h, ids, top, conf, L, L - nm, L) < 0) { fprintf(stderr, "bench: denoise failed at L %ld\n", L); return 1; }
        t[it] = now() - a;
      }
      qsort(t + 1, 5, sizeof *t, cmpd);   /* the first call is the warm-up */
      printf("L %4ld (%ld masked): median %.1f ms, min %.1f ms (first call %.1f ms)\n", L, nm, t[3] * 1e3, t[1] * 1e3,
             t[0] * 1e3);
      free(ids); free(top); free(conf);
    }
  } else {
    if (!is_gen(&r)) { fprintf(stderr, "bench gen: name a generate engine (generate, generate_<engine>)\n"); return 2; }
    long N = ai < argc ? atol(argv[ai]) : 128, P = NP, L = P + N, bs = N < 64 ? N : 64;
    int32_t *x = malloc(L * sizeof *x);
    for (long i = 0; i < L; i++) x[i] = i < P ? prompt[i] : MASK;
    double a = now();
    long g = generate(&r, m, h, x, NULL, L, P, N, bs, 0, N);
    double s = now() - a;
    if (g < 0) { fprintf(stderr, "bench: generate returned %ld\n", g); return 1; }
    printf("engine %s on %s: %ld tokens (steps %ld, block %ld) in %.2f s: %.1f ms/step, %.2f tokens/s; open %.1f s\n",
           engine, r.tier, N, N, bs, s, s / N * 1e3, N / s, t_open);
    free(x);
  }
  if (h && r.close_fn) r.close_fn(h);
  dllm_close(m);
  return rc;
}
