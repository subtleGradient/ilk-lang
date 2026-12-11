/* probe_softmax: practice.py puts this in the place of impl/c99/softmax.c in a scratch copy of the package, and binds
   softmax to it. It runs the host's real cell (PROBE_REAL), looks at each column's input and at the cell's r, and in mode 1
   replaces r by one over the same weights added in double. So mode 0 is the shipped cell, and mode 1 differs from it in the sum alone.
   GCC and clang; several threads may call it at once. */
#include "_common.h"
#include "ilk.h"
#include <pthread.h>
#include <stdlib.h>
#include <string.h>

void PROBE_REAL(float *s, float *r, long M, long L, long ld);

enum { P_COLS, P_LONG, P_OVER, P_USED, P_USED_M, P_REL, P_REL_M, P_DRIFT, P_DRIFT_M, P_COH, P_COH_M, P_NEAR, P_NEAR_M, P_MAXM, P_REL_SUM, P_N };
static double pstat[P_N];
static int pmode;
static pthread_mutex_t plock = PTHREAD_MUTEX_INITIALIZER;

void probe_mode(int m) { pmode = m; }
void probe_read(double *out) { memcpy(out, pstat, sizeof pstat); memset(pstat, 0, sizeof pstat); }
static void pmax(double *st, int i, double v, long M) { if (v > st[i]) { st[i] = v; st[i + 1] = (double)M; } }

void ilk_softmax__c99(float *s, float *r, long M, long L, long ld)
{
  double *mx = malloc(sizeof(double) * 4 * (size_t)L), *want = mx + L, *sum = want + L, *near = sum + L, st[P_N] = {0};
  for (long l = 0; l < L; l++) { mx[l] = -INFINITY; want[l] = sum[l] = near[l] = 0; }
  for (long m = 0; m < M; m++) for (long l = 0; l < L; l++) if (s[m * ld + l] > mx[l]) mx[l] = s[m * ld + l];
  for (long m = 0; m < M; m++) for (long l = 0; l < L; l++) want[l] += exp(fmax(s[m * ld + l] - mx[l], -87.33654));
  PROBE_REAL(s, r, M, L, ld);
  for (long m = 0; m < M; m++)
    for (long l = 0; l < L; l++) {
      double e = s[m * ld + l], half = ldexp(1, ilogb(want[l]) - 24);       /* half an ulp of the column's sum */
      sum[l] += e;
      near[l] += e >= half / 2 && e <= half * 2;
    }
  for (long l = 0; l < L; l++) {
    const double w = 1 / want[l], err = fabs(r[l] - w), drift = fabs(1 / (double)r[l] - sum[l]) / sum[l];
    st[P_COLS]++;
    st[P_OVER] += err > 1e-7 + 3e-6 * w;
    st[P_REL_SUM] += err / w;
    pmax(st, P_USED, err / (1e-7 + 3e-6 * w), M);
    pmax(st, P_REL, err / w, M);
    pmax(st, P_DRIFT, drift, M);
    if (M >= 54) {                               /* shorter columns can't leave the tolerance */
      st[P_LONG]++;
      pmax(st, P_COH, drift / ((M - 1) * 0x1p-24), M);
      pmax(st, P_NEAR, near[l] / (double)(M - 1), M);
    }
    if (pmode) r[l] = (float)(1 / sum[l]);
  }
  st[P_MAXM] = M;
  free(mx);
  pthread_mutex_lock(&plock);
  pstat[P_COLS] += st[P_COLS]; pstat[P_LONG] += st[P_LONG]; pstat[P_OVER] += st[P_OVER]; pstat[P_REL_SUM] += st[P_REL_SUM];
  if (M > pstat[P_MAXM]) pstat[P_MAXM] = M;
  for (int i = P_USED; i < P_MAXM; i += 2) if (st[i] > pstat[i]) { pstat[i] = st[i]; pstat[i + 1] = st[i + 1]; }
  pthread_mutex_unlock(&plock);
}
