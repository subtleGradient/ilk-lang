/* relax: the c99 tier's driver. Every phase of every step is split over up to 64 threads by point ranges of the
   flattened (configuration, point) index; per-configuration energies are summed in binary64 per thread, then
   across threads in thread order (so the result depends on the thread count, as the cage says). The contract is in
   ../../spec.ilk. */
#include <pthread.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include "_amt.h"
#include "ilk.h"

#define MAXT 64

/* a reusable barrier from a mutex and a condition variable: macOS has no POSIX barriers (added 2026-12-08 so the
   tier builds on cake). Each wait ends a phase; the phase counter tells woken threads their phase has ended. */
typedef struct { pthread_mutex_t m; pthread_cond_t c; int n, count; unsigned long phase; } barrier;

static void bar_init(barrier *b, int n)
{
  pthread_mutex_init(&b->m, NULL); pthread_cond_init(&b->c, NULL); b->n = n; b->count = 0; b->phase = 0;
}

static void bar_wait(barrier *b)
{
  pthread_mutex_lock(&b->m);
  const unsigned long ph = b->phase;
  if (++b->count == b->n) { b->count = 0; b->phase++; pthread_cond_broadcast(&b->c); }
  else while (ph == b->phase) pthread_cond_wait(&b->c, &b->m);
  pthread_mutex_unlock(&b->m);
}

static void bar_destroy(barrier *b) { pthread_mutex_destroy(&b->m); pthread_cond_destroy(&b->c); }

typedef struct {
  float *n, *v, *na, *ga, *st, *E, *e, *p, *g;
  const float *prm;
  long B, N, V, steps;
  float h;
  int T;
  double *part;                     /* [T][B] */
  barrier bar;
} job;

typedef struct { job *J; int t; } arg;

static void *work(void *x)
{
  arg *A = (arg *)x;
  job *J = A->J;
  const int t = A->t, T = J->T;
  const long V = J->V, total = J->B * V, lo = total * t / T, hi = total * (t + 1) / T;
  const double h3 = (double)J->h * J->h * J->h;
  for (long s = 0; s < J->steps; s++) {
    double *my = J->part + (size_t)t * J->B;
    for (long b = 0; b < J->B; b++) my[b] = 0.0;
    for (long i = lo; i < hi; i++) {                         /* cell */
      const long b = i / V, v = i % V;
      float P[9] = {0}, ee = 0.0f;
      if (amt_is_cell(v, J->N)) ee = amt_cell_at(J->n + b * 3 * V, V, J->N, v, J->h, J->prm[4 * b], J->prm[4 * b + 1], J->prm[4 * b + 3], P);
      J->e[i] = ee;
      my[b] += ee;
      for (int k = 0; k < 9; k++) J->p[(b * 9 + k) * V + v] = P[k];
    }
    bar_wait(&J->bar);
    for (long i = lo; i < hi; i++) {                         /* force */
      const long b = i / V, v = i % V;
      float G[3];
      amt_force_at(J->p + b * 9 * V, J->n + b * 3 * V, V, J->N, v, J->h, G);
      for (int k = 0; k < 3; k++) J->g[(b * 3 + k) * V + v] = G[k];
    }
    if (t == 0)                                              /* esum, arrest */
      for (long b = 0; b < J->B; b++) {
        double sum = 0.0;
        for (int u = 0; u < T; u++) sum += J->part[(size_t)u * J->B + b];
        J->E[b] = (float)(sum * h3);
      }
    bar_wait(&J->bar);
    if (t == 0)
      for (long b = 0; b < J->B; b++) amt_arrest_one(J->st + 4 * b, J->E[b], J->prm[4 * b + 2], J->h);
    bar_wait(&J->bar);
    for (long i = lo; i < hi; i++) {                         /* move */
      const long b = i / V, x = i % V;
      amt_move_at(J->n + b * 3 * V, J->v + b * 3 * V, J->na + b * 3 * V, J->ga + b * 3 * V, J->g + b * 3 * V, V, J->N,
                  x, J->st[4 * b + 1], J->st[4 * b + 2], J->prm[4 * b + 2]);
    }
    bar_wait(&J->bar);
  }
  return NULL;
}

long ilk_relax__c99(float *n, float *v, float *na, float *ga, float *st, const float *prm, float *E, long B, long N,
                    long hq, long steps)
{
  if (B < 1 || N < 2 || steps < 0) return 1;
  job J = {.n = n, .v = v, .na = na, .ga = ga, .st = st, .E = E, .prm = prm, .B = B, .N = N, .V = N * N * N,
           .steps = steps, .h = (float)hq / 1024.0f};
  long T = sysconf(_SC_NPROCESSORS_ONLN);
  const char *env = getenv("CLEBSCH_THREADS");
  if (env && atol(env) > 0) T = atol(env);
  if (T < 1) T = 1;
  if (T > MAXT) T = MAXT;
  if (T > B * J.V) T = B * J.V;
  J.T = (int)T;
  const size_t BV = (size_t)B * J.V;
  J.e = malloc(BV * 4); J.p = malloc(BV * 9 * 4); J.g = malloc(BV * 3 * 4);
  J.part = malloc((size_t)T * B * sizeof(double));
  if (!J.e || !J.p || !J.g || !J.part) { free(J.e); free(J.p); free(J.g); free(J.part); return 2; }
  for (long b = 0; b < B; b++) E[b] = 0.0f;
  bar_init(&J.bar, (int)T);
  pthread_t th[MAXT];
  arg A[MAXT];
  for (int t = 0; t < T; t++) {
    A[t].J = &J; A[t].t = t;
    if (t) pthread_create(&th[t], NULL, work, &A[t]);
  }
  work(&A[0]);
  for (int t = 1; t < T; t++) pthread_join(th[t], NULL);
  bar_destroy(&J.bar);
  free(J.e); free(J.p); free(J.g); free(J.part);
  return 0;
}
