/* Where the cycles of crun go: the body compiled standalone with rdtsc around coefficients, dt, relax and rhs. gcc -O3 -mavx2 -ffp-contract=off timing_core.c -lm */
#define AMT_TIMING
#include <stdio.h>
#include "../amtline.ilk/impl/c99/_crun.h"
unsigned long long amt_cyc[16];
int main(int argc, char **argv)
{
  const long B = 8, N = argc > 1 ? atol(argv[1]) : 600, R = 3;
  float pc[8], law[8 * 7], alp[8], cl[8], geo[16], ro[8], tm[24];
  for (int b = 0; b < B; b++) {
    pc[b] = 0.5; const float L[7] = {1.0f, 1.0f, 0.0f, 1.0f, 0.0f, 1.0f, 1.0f}; for (int i = 0; i < 7; i++) law[7 * b + i] = L[i];
    alp[b] = 1.0f / 137.036f; cl[b] = 0.1f; geo[2 * b] = 3.0f; geo[2 * b + 1] = 1.0f; ro[b] = 1000.0f;
    tm[3 * b] = 0.0f; tm[3 * b + 1] = 0.5f; tm[3 * b + 2] = 1.0f;
  }
  const long SZ = 16 + 7 * (N + 1) + 2 * N;
  int32_t *rec = calloc(B * (R + 1) * NC * 2, 4), *st = calloc(B * SZ * 2, 4);
  unsigned long long t0 = __builtin_ia32_rdtsc();
  crun_body(rec, st, pc, law, alp, cl, geo, ro, tm, B, N, N / 15, R, 0, 0, 0, 1, 0, 1, 1000000);
  unsigned long long tot = __builtin_ia32_rdtsc() - t0;
  double steps = 0; for (int b = 0; b < B; b++) { double x; memcpy(&x, rec + 2 * ((b * (R + 1) + R) * NC), 8); steps += x; }
  const char *nm[] = {"coefficients", "dt", "relax", "rhs (3 stages)"};
  printf("N=%ld: %.0f run-steps, %.0f cycles per run-step in all\n", N, steps, tot / steps);
  for (int k = 0; k < 4; k++) printf("  %-16s %5.1f %%   %.0f cycles per cell and run-step\n", nm[k], 100.0 * amt_cyc[k] / tot, (double)amt_cyc[k] / steps / N);
  printf("  rest (RK combinations, viscous, finite checks, records): %.1f %%\n", 100.0 * (tot - amt_cyc[0] - amt_cyc[1] - amt_cyc[2] - amt_cyc[3]) / tot);
  return 0;
}
