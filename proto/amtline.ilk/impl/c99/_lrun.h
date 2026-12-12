/* _lrun.h: column lrun's body: Line.__init__, run, look and energy (proto/amtflow/cavity/radial.py) for B runs, four at a time. */
#ifndef AMTLINE_LRUN_H
#define AMTLINE_LRUN_H
#include "_line.h"

#define PI 3.14159265358979323846

/* the energies of lane l from the current geometry (muf, w, x, rf valid): swirl, elastic, radial, pressure */
AI void energies(const grp *S, int l, double E[4])
{
  const long N = S->N;
  const v4 *L = Y_L(S->y), *Crr = Y_CRR(S, S->y), *Ctt = Y_CTT(S, S->y);
  const double a = (*Y_A(S->y))[l], q = (*Y_Q(S->y))[l];
  double sw = 0.0, el = 0.0;
  for (long i = 0; i < N; i++) sw += L[i][l] * L[i][l] * S->x[i][l] * S->dm[i][l];
  for (long i = 0; i <= N; i++) el += (S->muf[i][l] / 2.0 * (Crr[i][l] + Ctt[i][l] - 2.0)) * S->w[i][l];
  E[0] = PI * sw;
  E[1] = S->mu[l] != 0.0 ? 2.0 * PI * el : 0.0;
  E[2] = E[3] = 0.0;
  if (S->hold != HOLD_FIXED) {
    E[2] = PI * q * q * LOG(K(S->rf[N][l] / S->rf[0][l]))[0];
    double a4 = S->a0[l] * S->a0[l];
    a4 = a4 * a4;
    E[3] = PI * a * a * (S->pout[l] - (S->hold == HOLD_SPIN ? S->pin[l] : 0.0)) + (S->hold == HOLD_CURV ? PI * S->pin[l] * a4 / (a * a) : 0.0);
  }
}

AI void put(int32_t *rec, long at, double v) { memcpy(rec + 2 * at, &v, 8); }

/* look(): one record of lane l; the geometry must be of the current state with ac, and af where the law needs it */
AI void look(grp *S, int l, int32_t *rec, long base, double E0out[1], int first)
{
  const long N = S->N;
  const v4 *L = Y_L(S->y), *Crt = Y_CRT(S, S->y);
  double E[4];
  mu_faces(S, S->muf);
  energies(S, l, E);
  const double a = (*Y_A(S->y))[l], q = (*Y_Q(S->y))[l];
  double ry = 0.0, J = 0.0;
  for (long i = 0; i < N; i++) if (S->ac[i][l] <= 0.0) ry = S->rf[i + 1][l];
  for (long i = 0; i < N; i++) J += L[i][l] * S->dm[i][l];
  double tq = 0.0;
  if (S->driven) {
    if (S->law == LAW_N) {
      const double x0 = 1.0 / (S->rf[0][l] * S->rf[0][l]);
      const double g0 = -2.0 * (L[0][l] * S->x[0][l] - S->uw[l] * S->rf[0][l] * x0) / (S->x[0][l] - x0) * x0;
      tq = -2.0 * PI * S->rf[0][l] * S->rf[0][l] * S->nu[l] * S->af[0][l] * g0;
    } else {
      const double s = S->muf[0][l] * (S->alm ? -Crt[0][l] : Crt[0][l]);
      tq = -2.0 * PI * a * a * s;
    }
  }
  put(rec, base + 0, S->tt[l]); put(rec, base + 1, a); put(rec, base + 2, a != 0.0 ? q / a : 0.0); put(rec, base + 3, L[0][l]);
  put(rec, base + 4, L[0][l] / S->rc[0][l]); put(rec, base + 5, ry); put(rec, base + 6, S->out[l]); put(rec, base + 7, 2.0 * PI * J);
  put(rec, base + 8, tq); put(rec, base + 9, S->W[l]); put(rec, base + 10, S->lost[l]);
  put(rec, base + 11, E[0]); put(rec, base + 12, E[1]); put(rec, base + 13, E[2]); put(rec, base + 14, E[3]); put(rec, base + 15, 0.0);
  if (first) E0out[0] = ((E[0] + E[1]) + E[2]) + E[3];
}

AI void lrun_body(int32_t *rec, const double *phys, const double *drv, const double *cflv, const double *tm, const double *ro, long B, long N, long n0, long R,
                  long law, long hold, long kind, long wall, long face, long prof, long maxsteps)
{
  const long M = 4 * N + 5, W1 = N + 1;
  const size_t bytes = (sizeof(v4) * (6 * M + 14 * W1 + 9 * W1 + 8) + 63) / 64 * 64;       /* aligned_alloc wants a multiple of the alignment (macOS refuses otherwise) */
  v4 *mem = (v4 *)aligned_alloc(64, bytes);
  if (!mem) return;
  grp S;
  memset(&S, 0, sizeof S);
  S.N = N; S.law = (int)law; S.hold = (int)hold; S.alm = kind == 0; S.driven = wall == 1; S.face = (int)face; S.M = M;
  v4 *p = mem;
  S.y = p; p += M; S.ya = p; p += M; S.k1 = p; p += M; S.k2 = p; p += M; S.k3 = p; p += M; S.k4 = p; p += M;
  S.mf = p; p += W1; S.dm = p; p += W1; S.mc = p; p += W1; S.idm = p; p += W1;
  S.rf = p; p += W1; S.rc = p; p += W1; S.x = p; p += W1; S.w = p; p += W1; S.af = p; p += W1; S.ac = p; p += W1; S.muf = p; p += W1; S.g = p; p += W1;
  S.T = p; p += W1; S.t1 = p; p += W1;
  v4 *work = p;
  memset(mem, 0, bytes);            /* no stale NaN in a lane's unused cells */

  /* the lanes: each holds one run at a time and takes the next unstarted run when it finishes, so that runs of very different lengths keep all
     four lanes busy. A lane's arithmetic reads only its own lane, so a run's bits do not depend on which lane or which companions it had. */
  long rb[VL], nrec[VL], nmax[VL], steps[VL], dead[VL], icount[VL], next = 0;
  double every[VL], E0[VL], stop_t[VL];
  int act[VL], pend[VL];
  for (int l = 0; l < VL; l++) { rb[l] = -1; act[l] = pend[l] = 0; nrec[l] = nmax[l] = steps[l] = dead[l] = icount[l] = 0; every[l] = E0[l] = stop_t[l] = 0.0; }
  S.lost = S.W = S.out = S.tt = S.E0 = K(0.0);
#define START_LANE(l)                                                                                                                                     \
  do {                                                                                                                                                    \
    if (next >= B) { rb[l] = -1; act[l] = 0; break; }                                                                                                     \
    const long b = next++;                                                                                                                                \
    rb[l] = b; pend[l] = 1;                                                                                                                               \
    memset(rec + 2 * b * (R + 1) * NFLD, 0, sizeof(int32_t) * 2 * (R + 1) * NFLD);                                                                       \
    const double *P = phys + 8 * b;                                                                                                                        \
    const double a0 = P[0], G = P[1], Rs = P[2];                                                                                                          \
    S.a0[l] = a0; S.mu[l] = law == LAW_N ? 0.0 : (double)P[3]; S.tr[l] = P[4]; S.vs[l] = P[5]; S.nu[l] = P[6]; S.c[l] = P[7];                            \
    S.pout[l] = drv[3 * b]; S.pin[l] = drv[3 * b + 1]; S.uw[l] = drv[3 * b + 2]; S.cfl[l] = cflv[b];                                                      \
    const double rout = ro[b], h = a0 / (double)n0;                                                                                                       \
    double lo = 1e-9, hi = 1.0, k = 0.0;                                                                                                                  \
    for (int it = 0; it < 200; it++) {                                                                                                                    \
      k = (lo + hi) / 2.0;                                                                                                                                \
      const double kn = k * (double)N;                                                                                                                    \
      const double v = h * EXPM1(kn < 700.0 ? kn : 700.0) / EXPM1(k);                                                                                    \
      if (v < rout - a0) lo = k; else hi = k;                                                                                                             \
    }                                                                                                                                                     \
    const double den = EXPM1(k);                                                                                                                          \
    for (long i = 0; i <= N; i++) {                                                                                                                       \
      const double r = a0 + h * EXPM1(k * (double)i) / den;                                                                                               \
      S.mf[i][l] = (r * r - a0 * a0) / 2.0;                                                                                                               \
    }                                                                                                                                                     \
    for (long i = 0; i < N; i++) {                                                                                                                        \
      S.dm[i][l] = S.mf[i + 1][l] - S.mf[i][l];                                                                                                           \
      S.idm[i][l] = 1.0 / S.dm[i][l];                                                                                                                     \
      S.mc[i][l] = (S.mf[i + 1][l] + S.mf[i][l]) / 2.0;                                                                                                   \
      const double r = __builtin_sqrt(a0 * a0 + 2.0 * S.mc[i][l]);                                                                                        \
      double r4 = r / Rs; r4 = r4 * r4; r4 = r4 * r4;                                                                                                     \
      Y_L(S.y)[i][l] = prof ? G / (1.0 + r4) : G;                                                                                                         \
    }                                                                                                                                                     \
    for (long i = 0; i <= N; i++) { Y_CRR(&S, S.y)[i][l] = 1.0; Y_CRT(&S, S.y)[i][l] = 0.0; Y_CTT(&S, S.y)[i][l] = 1.0; }                                 \
    (*Y_A(S.y))[l] = a0; (*Y_Q(S.y))[l] = 0.0;                                                                                                            \
    const double te = tm[2 * b], ev = tm[2 * b + 1];                                                                                                      \
    every[l] = ev;                                                                                                                                        \
    long n = (long)nearbyint(te / ev);                                                                                                                    \
    if (n > R - 1) n = R - 1;                                                                                                                             \
    if (n < 0) n = 0;                                                                                                                                     \
    nmax[l] = n; icount[l] = 1; steps[l] = 0; dead[l] = 0; nrec[l] = 0; E0[l] = 0.0; stop_t[l] = ev;                                                      \
    act[l] = n >= 1;                                                                                                                                      \
    S.lost[l] = 0.0; S.W[l] = 0.0; S.out[l] = 0.0; S.tt[l] = 0.0;                                                                                         \
  } while (0)
#define FINISH_LANE(l)                                                                                                                                    \
  do {                                                                                                                                                    \
    const long base = (rb[l] * (R + 1) + R) * NFLD;                                                                                                       \
    for (int f = 0; f < NFLD; f++) put(rec, base + f, 0.0);                                                                                               \
    put(rec, base, (double)steps[l]); put(rec, base + 1, (double)dead[l]); put(rec, base + 2, E0[l]); put(rec, base + 3, (double)(nrec[l] < R ? nrec[l] : R)); \
    rb[l] = -1; act[l] = 0;                                                                                                                               \
  } while (0)

  for (int l = 0; l < VL; l++) START_LANE(l);
  /* a lane left without a run keeps a copy of the first run's data, finite, and h = 0 */
  for (int l = 0; l < VL; l++)
    if (rb[l] < 0 && B > 0) {
      for (long i = 0; i <= N; i++) { S.mf[i][l] = S.mf[i][0]; S.dm[i][l] = S.dm[i][0]; S.idm[i][l] = S.idm[i][0]; S.mc[i][l] = S.mc[i][0]; }
      for (long i = 0; i < M; i++) S.y[i][l] = S.y[i][0];
      S.a0[l] = S.a0[0]; S.mu[l] = S.mu[0]; S.tr[l] = S.tr[0]; S.vs[l] = S.vs[0]; S.nu[l] = S.nu[0]; S.c[l] = S.c[0];
      S.pout[l] = S.pout[0]; S.pin[l] = S.pin[0]; S.uw[l] = S.uw[0]; S.cfl[l] = S.cfl[0];
    }
  for (;;) {
    int again;
    do {                                                       /* lanes just started: their first record, and the runs that end there */
      again = 0;
      int any = 0;
      for (int l = 0; l < VL; l++) any |= pend[l];
      if (!any) break;
      geometry(&S, S.y, 1, needs_af(&S));
      for (int l = 0; l < VL; l++)
        if (pend[l]) {
          double e0;
          look(&S, l, rec, rb[l] * (R + 1) * NFLD, &e0, 1);
          E0[l] = e0; S.E0[l] = e0; nrec[l] = 1; pend[l] = 0;
          if (!act[l]) { FINISH_LANE(l); START_LANE(l); again = 1; }
        }
    } while (again);
    int any = 0;
    for (int l = 0; l < VL; l++) any |= act[l];
    if (!any) break;
    const v4 dt = step_size(&S, S.y);
    v4 h;
    for (int l = 0; l < VL; l++) {
      const double rem = stop_t[l] - S.tt[l];
      h[l] = act[l] ? (dt[l] < rem ? dt[l] : rem) : 0.0;
    }
    step(&S, h, work);
    for (int l = 0; l < VL; l++) {
      if (!act[l]) continue;
      S.tt[l] += h[l];
      steps[l]++;
      const long b = rb[l];
      const double a = (*Y_A(S.y))[l], q = (*Y_Q(S.y))[l], L0 = Y_L(S.y)[0][l];
      const int bad = !(a >= 0.0 && isfinite(q) && isfinite(L0)), closed = a < 1e-2 * S.a0[l];
      int stop = 0;
      if (bad || closed) { dead[l] = closed ? 1 : 2; stop = 1; }
      else if ((S.law == LAW_S || S.law == LAW_Q) && steps[l] % 500 == 0 && E0[l] != 0.0) {
        double E[4];
        mu_faces(&S, S.muf);
        energies(&S, l, E);
        if (((E[0] + E[1]) + E[2]) + E[3] > 10.0 * (E0[l] < 0 ? -E0[l] : E0[l])) { dead[l] = 3; stop = 1; }
      }
      if (!stop && steps[l] > maxsteps) { dead[l] = 4; stop = 1; }
      if (stop) {
        geometry(&S, S.y, 1, needs_af(&S));
        look(&S, l, rec, (b * (R + 1) + nrec[l]) * NFLD, NULL, 0);
        nrec[l]++;
        FINISH_LANE(l); START_LANE(l);
        continue;
      }
      if (!(S.tt[l] < stop_t[l] - 1e-12 * stop_t[l])) {
        geometry(&S, S.y, 1, needs_af(&S));
        look(&S, l, rec, (b * (R + 1) + nrec[l]) * NFLD, NULL, 0);
        nrec[l]++;
        if (icount[l] >= nmax[l]) { FINISH_LANE(l); START_LANE(l); }
        else { icount[l]++; stop_t[l] = (double)icount[l] * every[l]; }
      }
    }
  }
  free(mem);
}
#undef START_LANE
#undef FINISH_LANE
#endif
