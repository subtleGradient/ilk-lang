/* gemm_peak: GFLOP/s of a libdllm's bound gemm (ilk_gemm) on dllm's shapes and on cache-resident shapes, to tell
   the AMX block's own ceiling from memory effects. Prototype (task-dllm-max-tokens-per-second), not evidence.
     cc -O2 -o gemm_peak gemm_peak.c -ldl && ./gemm_peak LIB [REPS]
   Layout as dllm's denoise calls it: P [K][Lp] activations (pb 32), Q packed 32-wide panels (ldq 32, qb 32·K),
   C [J][Lp]. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

typedef void gemm_fn(float *C, const float *Z0, const float *P, const float *Q, long I, long J, long K, long ldc,
                     long ldz, long ldp, long ldq, long pb, long qb);

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }

static float *buf(size_t n)
{
  float *p;
  if (posix_memalign((void **)&p, 128, n * sizeof *p)) exit(1);
  for (size_t i = 0; i < n; i++) p[i] = (float)((i * 2654435761u) % 1000) / 1000.0f - 0.5f;
  return p;
}

int main(int argc, char **argv)
{
  void *h = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
  if (!h) { fprintf(stderr, "%s\n", dlerror()); return 1; }
  gemm_fn *g = (gemm_fn *)dlsym(h, "ilk_gemm");
  int reps = argc > 2 ? atoi(argv[2]) : 20;
  struct { const char *name; long I, J, K; } sh[] = {
    {"resident 256x256x1024", 256, 256, 1024},
    {"resident 64x64x1024", 64, 64, 1024},
    {"qkv   304x4096x1024", 304, 4096, 1024},
    {"o     304x1024x2048", 304, 1024, 2048},
    {"gu    304x6144x1024", 304, 6144, 1024},
    {"down  304x1024x3072", 304, 1024, 3072},
    {"gu L64  64x6144x1024", 64, 6144, 1024},
    {"gu L1024 1024x6144x1024", 1024, 6144, 1024},
  };
  for (unsigned s = 0; s < sizeof sh / sizeof *sh; s++) {
    const long I = sh[s].I, J = sh[s].J, K = sh[s].K, Lp = (I + 31) & ~31L;
    float *P = buf((size_t)K * Lp), *Q = buf((size_t)J * K), *C = buf((size_t)J * Lp);
    g(C, NULL, P, Q, I, J, K, Lp, Lp, Lp, 32, 32, 32 * K);
    double best = 1e9, tot = 0;
    for (int r = 0; r < reps; r++) {
      double t = now();
      g(C, NULL, P, Q, I, J, K, Lp, Lp, Lp, 32, 32, 32 * K);
      t = now() - t; tot += t; if (t < best) best = t;
    }
    const double fl = 2.0 * I * J * K;
    printf("%-26s best %7.2f ms  %6.0f GFLOP/s   mean %6.0f GFLOP/s\n", sh[s].name, 1e3 * best, fl / best / 1e9,
           fl / (tot / reps) / 1e9);
    free(P); free(Q); free(C);
  }
  return 0;
}
