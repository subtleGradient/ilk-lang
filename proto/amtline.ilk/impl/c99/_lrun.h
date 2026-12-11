/* _lrun.h: column lrun's body: Line.__init__, run, look and energy (proto/amtflow/cavity/radial.py) for B runs, four at a time. */
#ifndef AMTLINE_LRUN_H
#define AMTLINE_LRUN_H
#include "_line.h"

#define PI 3.14159265358979323846

/* the energies of lane l from the current geometry (muf, w, x, rf valid): swirl, elastic, radial, pressure */
AI void energies(const grp *S, int l, double E[4])
{
  const long N = S->N;
  const double *L = Y_L(S->y), *Crr = Y_CRR(S, S->y), *Ctt = Y_CTT(S, S->y);
  const double a = S->y[l], q = S->y[VL + l];
  double sw = 0.0, el = 0.0;
  for (long i = 0; i < N; i++) sw += L[i * VL + l] * L[i * VL + l] * S->x[i * VL + l] * S->dm[i * VL + l];
  for (long i = 0; i <= N; i++) el += (S->muf[i * VL + l] / 2.0 * (Crr[i * VL + l] + Ctt[i * VL + l] - 2.0)) * S->w[i * VL + l];
  E[0] = PI * sw;
  E[1] = S->mu[l] != 0.0 ? 2.0 * PI * el : 0.0;
  E[2] = E[3] = 0.0;
  if (S->hold != HOLD_FIXED) {
    E[2] = PI * q * q * LOG(S->rf[N * VL + l] / S->rf[l]);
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
  const double *L = Y_L(S->y), *Crt = Y_CRT(S, S->y);
  double E[4];
  mu_faces(S, S->muf);
  energies(S, l, E);
  const double a = S->y[l], q = S->y[VL + l];
  double ry = 0.0, J = 0.0;
  for (long i = 0; i < N; i++) if (S->ac[i * VL + l] <= 0.0) ry = S->rf[(i + 1) * VL + l];
  for (long i = 0; i < N; i++) J += L[i * VL + l] * S->dm[i * VL + l];
  double tq = 0.0;
  if (S->driven) {
    if (S->law == LAW_N) {
      const double x0 = 1.0 / (S->rf[l] * S->rf[l]);
      const double g0 = -2.0 * (L[l] * S->x[l] - S->uw[l] * S->rf[l] * x0) / (S->x[l] - x0) * x0;
      tq = -2.0 * PI * S->rf[l] * S->rf[l] * S->nu[l] * S->af[l] * g0;
    } else {
      const double s = S->muf[l] * (S->alm ? -Crt[l] : Crt[l]);
      tq = -2.0 * PI * a * a * s;
    }
  }
  put(rec, base + 0, S->tt[l]); put(rec, base + 1, a); put(rec, base + 2, a != 0.0 ? q / a : 0.0); put(rec, base + 3, L[l]);
  put(rec, base + 4, L[l] / S->rc[l]); put(rec, base + 5, ry); put(rec, base + 6, S->out[l]); put(rec, base + 7, 2.0 * PI * J);
  put(rec, base + 8, tq); put(rec, base + 9, S->W[l]); put(rec, base + 10, S->lost[l]);
  put(rec, base + 11, E[0]); put(rec, base + 12, E[1]); put(rec, base + 13, E[2]); put(rec, base + 14, E[3]); put(rec, base + 15, 0.0);
  if (first) E0out[0] = ((E[0] + E[1]) + E[2]) + E[3];
}

AI void lrun_body(int32_t *rec, const float *phys, const float *drv, const float *cflv, const float *tm, const float *ro, long B, long N, long n0, long R,
                  long law, long hold, long kind, long wall, long face, long prof, long maxsteps)
{
  const long M = 4 * N + 5, sz = (N + 1) * VL;
  double *mem = (double *)aligned_alloc(64, sizeof(double) * (6 * M * VL + 3 * sz + 14 * sz + 9 * sz + 64));
  if (!mem) return;
  grp S;
  memset(&S, 0, sizeof S);
  S.N = N; S.law = (int)law; S.hold = (int)hold; S.alm = kind == 0; S.driven = wall == 1; S.face = (int)face; S.M = M;
  double *p = mem;
  S.y = p; p += M * VL; S.ya = p; p += M * VL; S.k1 = p; p += M * VL; S.k2 = p; p += M * VL; S.k3 = p; p += M * VL; S.k4 = p; p += M * VL;
  S.mf = p; p += sz; S.dm = p; p += sz; S.mc = p; p += sz;
  S.rf = p; p += sz; S.rc = p; p += sz; S.x = p; p += sz; S.w = p; p += sz; S.af = p; p += sz; S.ac = p; p += sz; S.muf = p; p += sz; S.g = p; p += sz;
  S.T = p; p += sz; S.t1 = p; p += sz; S.t2 = p; p += sz; S.t3 = p; p += sz; S.t4 = p; p += sz;
  double *work = p;
  memset(S.af, 0, sizeof(double) * sz); memset(S.ac, 0, sizeof(double) * sz);

  for (long g0 = 0; g0 < B; g0 += VL) {
    const int nl = (int)(B - g0 < VL ? B - g0 : VL);
    long nrec[VL], nmax[VL], steps[VL], dead[VL], icount[VL];
    double sT[VL], every[VL], E0[VL], stop_t[VL];
    int act[VL];
    for (int l = 0; l < VL; l++) {
      const long b = g0 + (l < nl ? l : 0);
      const float *P = phys + 8 * b;
      const double a0 = P[0], G = P[1], Rs = P[2];
      S.a0[l] = a0; S.mu[l] = law == LAW_N ? 0.0 : (double)P[3]; S.tr[l] = P[4]; S.vs[l] = P[5]; S.nu[l] = P[6]; S.c[l] = P[7];
      S.pout[l] = drv[3 * b]; S.pin[l] = drv[3 * b + 1]; S.uw[l] = drv[3 * b + 2]; S.cfl[l] = cflv[b];
      const double rout = ro[b], h = a0 / (double)n0;
      double lo = 1e-9, hi = 1.0, k = 0.0;
      for (int it = 0; it < 200; it++) {
        k = (lo + hi) / 2.0;
        const double kn = k * (double)N;
        const double v = h * EXPM1(kn < 700.0 ? kn : 700.0) / EXPM1(k);
        if (v < rout - a0) lo = k; else hi = k;
      }
      const double den = EXPM1(k);
      double *mf = S.mf, *dm = S.dm, *mc = S.mc;
      double rfi[2];
      for (long i = 0; i <= N; i++) {
        const double r = a0 + h * EXPM1(k * (double)i) / den;
        mf[i * VL + l] = (r * r - a0 * a0) / 2.0;
      }
      (void)rfi;
      for (long i = 0; i < N; i++) {
        dm[i * VL + l] = mf[(i + 1) * VL + l] - mf[i * VL + l];
        mc[i * VL + l] = (mf[(i + 1) * VL + l] + mf[i * VL + l]) / 2.0;
        const double r = sqrt(a0 * a0 + 2.0 * mc[i * VL + l]);
        double r4 = r / Rs; r4 = r4 * r4; r4 = r4 * r4;
        Y_L(S.y)[i * VL + l] = prof ? G / (1.0 + r4) : G;
      }
      for (long i = 0; i <= N; i++) { Y_CRR(&S, S.y)[i * VL + l] = 1.0; Y_CRT(&S, S.y)[i * VL + l] = 0.0; Y_CTT(&S, S.y)[i * VL + l] = 1.0; }
      S.y[l] = a0; S.y[VL + l] = 0.0;
      const double te = tm[2 * b], ev = tm[2 * b + 1];
      every[l] = ev;
      long n = (long)nearbyint(te / ev);
      if (n > R - 1) n = R - 1;
      if (n < 0) n = 0;
      nmax[l] = n; icount[l] = 1; steps[l] = 0; dead[l] = 0; nrec[l] = 0; sT[l] = 0.0; E0[l] = 0.0; stop_t[l] = ev;
      act[l] = l < nl && n >= 1;
    }
    for (int l = 0; l < nl; l++) memset(rec + 2 * (g0 + l) * (R + 1) * NFLD, 0, sizeof(int32_t) * 2 * (R + 1) * NFLD);
    for (int l = 0; l < VL; l++) { S.lost[l] = 0.0; S.W[l] = 0.0; S.out[l] = 0.0; S.tt[l] = 0.0; }
    geometry(&S, S.y, 1, needs_af(&S));
    for (int l = 0; l < nl; l++) {
      double e0;
      look(&S, l, rec, (g0 + l) * (R + 1) * NFLD, &e0, 1);
      E0[l] = e0; S.E0[l] = e0; nrec[l] = 1;
    }
    for (;;) {
      int any = 0;
      for (int l = 0; l < VL; l++) any |= act[l];
      if (!any) break;
      double dt[VL], h[VL];
      step_size(&S, S.y, dt);
      for (int l = 0; l < VL; l++) {
        const double rem = stop_t[l] - S.tt[l];
        h[l] = act[l] ? (dt[l] < rem ? dt[l] : rem) : 0.0;
      }
      step(&S, h, work);
      for (int l = 0; l < VL; l++) {
        if (!act[l]) continue;
        S.tt[l] += h[l];
        steps[l]++;
        const long b = g0 + l;
        const double a = S.y[l], q = S.y[VL + l], L0 = Y_L(S.y)[l];
        const int bad = !(a >= 0.0 && isfinite(q) && isfinite(L0)), closed = a < 1e-2 * S.a0[l];
        int stop = 0;
        if (bad || closed) { dead[l] = closed ? 1 : 2; stop = 1; }
        else if ((S.law == LAW_S || S.law == LAW_Q) && steps[l] % 500 == 0 && E0[l] != 0.0) {
          double E[4];
          mu_faces(&S, S.muf);
          energies(&S, l, E);
          if (((E[0] + E[1]) + E[2]) + E[3] > 10.0 * fabs(E0[l])) { dead[l] = 3; stop = 1; }
        }
        if (!stop && steps[l] > maxsteps) { dead[l] = 4; stop = 1; }
        if (stop) {
          geometry(&S, S.y, 1, needs_af(&S));
          look(&S, l, rec, (b * (R + 1) + nrec[l]) * NFLD, NULL, 0);
          nrec[l]++; act[l] = 0;
          continue;
        }
        if (!(S.tt[l] < stop_t[l] - 1e-12 * stop_t[l])) {
          geometry(&S, S.y, 1, needs_af(&S));
          look(&S, l, rec, (b * (R + 1) + nrec[l]) * NFLD, NULL, 0);
          nrec[l]++;
          if (icount[l] >= nmax[l]) act[l] = 0;
          else { icount[l]++; stop_t[l] = (double)icount[l] * every[l]; }
        }
      }
    }
    for (int l = 0; l < nl; l++) {
      const long b = g0 + l, base = (b * (R + 1) + R) * NFLD;
      for (int f = 0; f < NFLD; f++) put(rec, base + f, 0.0);
      put(rec, base, (double)steps[l]); put(rec, base + 1, (double)dead[l]); put(rec, base + 2, E0[l]); put(rec, base + 3, (double)(nrec[l] < R ? nrec[l] : R));
    }
  }
  free(mem);
}
#endif
