/* _line.h: the whole of column lrun, written once, for every tier. Binary64 throughout. The law is hooks.py's k_lrun (the live
   proto/amtflow/cavity/radial.py, class Line); read that first, this follows it line by line.

   Four runs travel together ("lanes"). Every array is [cell][lane], so one loop over the lane index is one vector operation, and the
   same source compiled for AVX2 (x86_64_v3) or NEON (aarch64) is the same arithmetic as the portable build: IEEE add, mul, div and
   sqrt only, no contraction (the build says -ffp-contract=off), and log and exp written here instead of libm. Therefore every tier
   returns the same bits, and a run's bits do not depend on which runs share its group. The tiers differ only in speed.

   A lane that has finished, or died, or is padding has h = 0 and is left alone. Lanes do not read each other. */
#ifndef AMTLINE_LINE_H
#define AMTLINE_LINE_H
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define VL 4
#define NFLD 16                                   /* fields per record, as hooks.py */
#define AI static inline __attribute__((always_inline))
#define LANES for (int l = 0; l < VL; l++)

/* ---------------------------------------------------------------------------------------------- elementary functions */
AI uint64_t u64(double x) { uint64_t u; memcpy(&u, &x, 8); return u; }
AI double f64(uint64_t u) { double x; memcpy(&x, &u, 8); return x; }

#define LN2_HI 6.93147180369123816490e-01         /* fdlibm's split: n * LN2_HI is exact for |n| < 2^11 */
#define LN2_LO 1.90821492927058770002e-10
#define MAGIC 0x1.8p52

/* log of a positive normal double: x = m 2^e, m in [sqrt(1/2), sqrt 2); log m = 2 atanh((m-1)/(m+1)) by its series (|s| <= 0.1716).
   Better than 2 ulp. */
AI double LOG(double x)
{
  const uint64_t b = u64(x);
  double e = (double)(int32_t)((b >> 52) - 1023);
  double m = f64((b & 0x000FFFFFFFFFFFFFull) | 0x3FF0000000000000ull);
  const int big = m > 1.4142135623730951;
  m = big ? m * 0.5 : m;
  e = big ? e + 1.0 : e;
  const double s = (m - 1.0) / (m + 1.0), z = s * s;
  double p = 1.0 / 25.0;
  p = p * z + 1.0 / 23.0; p = p * z + 1.0 / 21.0; p = p * z + 1.0 / 19.0; p = p * z + 1.0 / 17.0; p = p * z + 1.0 / 15.0;
  p = p * z + 1.0 / 13.0; p = p * z + 1.0 / 11.0; p = p * z + 1.0 / 9.0; p = p * z + 1.0 / 7.0; p = p * z + 1.0 / 5.0;
  p = p * z + 1.0 / 3.0; p = p * z + 1.0;
  return (e * LN2_HI + 2.0 * s * p) + e * LN2_LO;
}

/* exp of x in [-708, 709] (below -708 gives 0, above 709 is clamped): x = n ln2 + r, |r| <= ln2 / 2, Taylor to r^13, times 2^n put in by its exponent bits */
AI double EXP(double x)
{
  const int gone = x < -708.0;
  const double xx = gone ? -708.0 : (x > 709.0 ? 709.0 : x);
  const double n = (xx * 1.4426950408889634 + MAGIC) - MAGIC;
  const double r = (xx - n * LN2_HI) - n * LN2_LO;
  double p = 1.0 / 6227020800.0;
  p = p * r + 1.0 / 479001600.0; p = p * r + 1.0 / 39916800.0; p = p * r + 1.0 / 3628800.0; p = p * r + 1.0 / 362880.0;
  p = p * r + 1.0 / 40320.0; p = p * r + 1.0 / 5040.0; p = p * r + 1.0 / 720.0; p = p * r + 1.0 / 120.0; p = p * r + 1.0 / 24.0;
  p = p * r + 1.0 / 6.0; p = p * r + 0.5; p = p * r + 1.0; p = p * r + 1.0;
  const double res = p * f64((u64(n + MAGIC) + 1023ull) << 52);
  return gone ? 0.0 : res;
}

/* expm1 of x >= 0, written here because libm's differ in the last bit between platforms (the grid is built from it, so a last-bit difference
   would make the same run different bits on x86-64 and arm64): the series where x is small, exp - 1 otherwise */
AI double EXPM1(double x)
{
  if (x < 0.35) {
    double p = 1.0;
    for (int k = 22; k >= 2; k--) p = 1.0 + (x / (double)k) * p;
    return x * p;
  }
  return EXP(x) - 1.0;
}

/* ---------------------------------------------------------------------------------------------------------- the group */
enum { LAW_K, LAW_T, LAW_S, LAW_Q, LAW_I, LAW_Y, LAW_N };
enum { HOLD_SPIN, HOLD_CURV, HOLD_FIXED };

typedef struct {
  long N; int law, hold, alm, driven, face;
  double a0[VL], mu[VL], tr[VL], vs[VL], nu[VL], c[VL], pout[VL], pin[VL], uw[VL], cfl[VL];
  double *mf, *dm, *mc;                                   /* the shells [N+1], [N], [N] */
  long M;                                                 /* cells in a state block: a, q, L[N], Crr[N+1], Crt[N+1], Ctt[N+1] */
  double *y, *ya, *k1, *k2, *k3, *k4;                     /* state and RK4 stages, [M][VL] */
  double *rf, *rc, *x, *w, *af, *ac, *muf, *g, *T, *t1, *t2, *t3, *t4; /* scratch [N+1][VL] */
  double lost[VL], W[VL], out[VL], E0[VL], tt[VL];
} grp;

#define Y_A(y) (y)
#define Y_Q(y) ((y) + VL)
#define Y_L(y) ((y) + 2 * VL)
#define Y_CRR(S, y) ((y) + (2 + (S)->N) * VL)
#define Y_CRT(S, y) ((y) + (3 + (S)->N * 2 + 0) * VL)
#define Y_CTT(S, y) ((y) + (4 + (S)->N * 3 + 0) * VL)

AI int want_ac(const grp *S);
AI int needs_af(const grp *S) { return S->law == LAW_T || S->law == LAW_S || S->law == LAW_Q || S->law == LAW_Y || S->law == LAW_N; }

/* the geometry of a state: radii of faces and cells, x = mean of 1/r^2 per cell, the faces' stress weights, alpha_s */
AI void geometry(const grp *S, const double *y, int want_ac, int want_af)
{
  const long N = S->N;
  const double *a = Y_A(y), *q = Y_Q(y), *L = Y_L(y);
  double *rf = S->rf, *rc = S->rc, *x = S->x, *w = S->w, *af = S->af, *ac = S->ac;
  for (long i = 0; i <= N; i++) LANES rf[i * VL + l] = sqrt(a[l] * a[l] + 2.0 * S->mf[i * VL + l]);
  for (long i = 0; i < N; i++) LANES rc[i * VL + l] = sqrt(a[l] * a[l] + 2.0 * S->mc[i * VL + l]);
  for (long i = 0; i < N; i++) LANES x[i * VL + l] = LOG(rf[(i + 1) * VL + l] / rf[i * VL + l]) / S->dm[i * VL + l];
  LANES w[l] = S->dm[l] / 2.0;
  LANES w[N * VL + l] = S->dm[(N - 1) * VL + l] / 2.0;
  for (long i = 1; i < N; i++)
    LANES { const double r2 = rf[i * VL + l] * rf[i * VL + l]; w[i * VL + l] = -(r2 * r2) * (x[i * VL + l] - x[(i - 1) * VL + l]) / 2.0; }
  const int full = want_ac || (want_af && S->face != 0);
  if (full || want_af)
    for (long i = 0; i < N; i += (full ? 1 : (N > 1 ? N - 1 : 1)))
      LANES {
        const double u = L[i * VL + l] / rc[i * VL + l] / S->vs[l], v = q[l] / rc[i * VL + l] / S->c[l];
        const double s = 1.0 - u * u - v * v;
        ac[i * VL + l] = sqrt(s < 0.0 ? 0.0 : s);
      }
  if (want_af) {
    for (long i = 1; i < N; i++)
      LANES {
        double r;
        if (S->face == 0) {
          const double u = (L[i * VL + l] + L[(i - 1) * VL + l]) / 2.0 / rf[i * VL + l] / S->vs[l], v = q[l] / rf[i * VL + l] / S->c[l];
          const double s = 1.0 - u * u - v * v;
          r = sqrt(s < 0.0 ? 0.0 : s);
        } else {
          const double p = ac[i * VL + l], m = ac[(i - 1) * VL + l];
          r = S->face == 1 ? (p < m ? p : m) : (p > m ? p : m);
        }
        af[i * VL + l] = r;
      }
    LANES { af[l] = ac[l]; af[N * VL + l] = ac[(N - 1) * VL + l]; }
  }
}

/* mu on faces from alpha_s (mu_f) */
AI void mu_faces(const grp *S, double *muf)
{
  const long N = S->N;
  for (long i = 0; i <= N; i++)
    LANES {
      const double af = S->af[i * VL + l], mu = S->mu[l];
      double m = mu;
      if (S->law == LAW_T || S->law == LAW_Y) m = af > 0.0 ? mu : 0.0;
      else if (S->law == LAW_S) m = mu * af;
      else if (S->law == LAW_Q) m = mu * af * af;
      muf[i * VL + l] = m;
    }
}

/* the rates of a state; geometry() has been called for it, with ac (law I) and af (laws T S Q Y N) */
AI void rates(const grp *S, const double *y, double *k)
{
  const long N = S->N;
  const double *a = Y_A(y), *q = Y_Q(y), *L = Y_L(y), *Crr = Y_CRR(S, y), *Crt = Y_CRT(S, y), *Ctt = Y_CTT(S, y);
  double *dL = Y_L(k), *dCrr = Y_CRR(S, k), *dCrt = Y_CRT(S, k), *dCtt = Y_CTT(S, k);
  const double *rf = S->rf, *x = S->x, *dm = S->dm, *ac = S->ac, *af = S->af, *w = S->w;
  double *muf = S->muf, *g = S->g, *T = S->T;
  mu_faces(S, muf);
  /* g = r d(L/r^2)/dr = -2 r^-2 d(L x)/dx on faces */
  for (long i = 1; i < N; i++)
    LANES g[i * VL + l] = -2.0 * ((L[i * VL + l] * x[i * VL + l] - L[(i - 1) * VL + l] * x[(i - 1) * VL + l]) / (x[i * VL + l] - x[(i - 1) * VL + l])) /
                          (rf[i * VL + l] * rf[i * VL + l]);
  LANES g[N * VL + l] = -2.0 * L[(N - 1) * VL + l] / (rf[N * VL + l] * rf[N * VL + l]);
  LANES {
    if (S->driven) {
      const double x0 = 1.0 / (rf[l] * rf[l]);
      g[l] = -2.0 * (L[l] * x[l] - S->uw[l] * rf[l] * x0) / (x[l] - x0) * x0;
    } else g[l] = 0.0;
  }
  /* the stress and the swirl */
  for (long i = 0; i <= N; i++)
    LANES {
      const double s = S->alm ? -muf[i * VL + l] * Crt[i * VL + l] : muf[i * VL + l] * Crt[i * VL + l];
      T[i * VL + l] = rf[i * VL + l] * rf[i * VL + l] * s;
    }
  if (!S->driven) LANES T[l] = 0.0;
  for (long i = 0; i < N; i++)
    LANES {
      double d = (T[(i + 1) * VL + l] - T[i * VL + l]) / dm[i * VL + l];
      if (S->law == LAW_I) d = d * ac[i * VL + l];
      dL[i * VL + l] = d;
    }
  for (long i = 0; i <= N; i++)
    LANES {
      const double e = q[l] / (rf[i * VL + l] * rf[i * VL + l]), gg = g[i * VL + l];
      const double rr = Crr[i * VL + l], rt = Crt[i * VL + l], tt = Ctt[i * VL + l];
      if (S->alm) { dCrr[i * VL + l] = 2.0 * e * rr - 2.0 * gg * rt; dCrt[i * VL + l] = -gg * tt; dCtt[i * VL + l] = -2.0 * e * tt; }
      else { dCrr[i * VL + l] = -2.0 * e * rr; dCrt[i * VL + l] = gg * rr; dCtt[i * VL + l] = 2.0 * e * tt + 2.0 * gg * rt; }
    }
  double *da = Y_A(k), *dq = Y_Q(k);
  LANES da[l] = q[l] / a[l];
  if (S->hold == HOLD_FIXED) { LANES dq[l] = 0.0; return; }
  double s1[VL], s2[VL];
  LANES { s1[l] = 0.0; s2[l] = 0.0; }
  for (long i = 0; i < N; i++)
    LANES {
      const double r0 = rf[i * VL + l], r1 = rf[(i + 1) * VL + l];
      s1[l] += L[i * VL + l] * L[i * VL + l] * (1.0 / (r0 * r0) - 1.0 / (r1 * r1));
    }
  for (long i = 0; i <= N; i++)
    LANES {
      const double m = muf[i * VL + l], r = rf[i * VL + l];
      double n = S->alm ? m * (Ctt[i * VL + l] - Crr[i * VL + l]) : m * (Crr[i * VL + l] - Ctt[i * VL + l]);
      if (S->law == LAW_N) n = n - 4.0 * S->nu[l] * af[i * VL + l] * (q[l] / (r * r));
      s2[l] += n * w[i * VL + l] / (r * r);
    }
  LANES {
    double ar = a[l], p4 = S->a0[l] / ar;
    p4 = p4 * p4; p4 = p4 * p4;
    const double pin = S->pin[l] * (S->hold == HOLD_CURV ? p4 : 1.0);
    const double lr = LOG(rf[N * VL + l]) - LOG(rf[l]);
    const double I = s1[l] / 2.0 + s2[l];
    dq[l] = (q[l] * q[l] / 2.0 * (1.0 / (ar * ar) - 1.0 / (rf[N * VL + l] * rf[N * VL + l])) + I + pin - S->pout[l]) / lr;
  }
}

/* elastic energy per length from muf, C and the weights; geometry (w, af) and muf must be current */
AI void elastic_sum(const grp *S, const double *y, double *E)
{
  const double *Crr = Y_CRR(S, y), *Ctt = Y_CTT(S, y);
  LANES E[l] = 0.0;
  for (long i = 0; i <= S->N; i++)
    LANES E[l] += (S->muf[i * VL + l] / 2.0 * (Crr[i * VL + l] + Ctt[i * VL + l] - 2.0)) * S->w[i * VL + l];
  LANES E[l] = (S->mu[l] != 0.0) ? 2.0 * 3.14159265358979323846 * E[l] : 0.0;
}

/* relax(h): the Maxwell relaxation over h, with the elastic energy it removes added to `lost` (laws T, Y: by alpha_s; N: none).
   geometry(y) with af and w has been called. */
AI void relax(grp *S, double *y, const double *h)
{
  if (S->law == LAW_N) return;
  const long N = S->N;
  double Eb[VL], Ea[VL];
  mu_faces(S, S->muf);
  elastic_sum(S, y, Eb);
  double *Crr = Y_CRR(S, y), *Crt = Y_CRT(S, y), *Ctt = Y_CTT(S, y);
  double fl[VL];
  LANES fl[l] = EXP(-h[l] / S->tr[l]);
  for (long i = 0; i <= N; i++)
    LANES {
      double f = fl[l];
      if (S->law == LAW_T) { const double af = S->af[i * VL + l]; f = af > 0.0 ? EXP(-h[l] / (S->tr[l] * (af > 1e-12 ? af : 1e-12))) : 0.0; }
      else if (S->law == LAW_Y) f = S->af[i * VL + l] > 0.0 ? fl[l] : 0.0;
      Crr[i * VL + l] = 1.0 + (Crr[i * VL + l] - 1.0) * f;
      Ctt[i * VL + l] = 1.0 + (Ctt[i * VL + l] - 1.0) * f;
      Crt[i * VL + l] = Crt[i * VL + l] * f;
    }
  elastic_sum(S, y, Ea);
  LANES S->lost[l] += Eb[l] - Ea[l];
}

/* law N: dL/dt = d(r^2 nu g)/dm over h, two-stage second order L-stable; two tridiagonal solves with one factorisation */
AI void viscous(grp *S, double *y, const double *h, double *work)
{
  const long N = S->N;
  double *L = Y_L(y);
  const double G = 1.0 - 1.0 / sqrt(2.0);
  double *xc = S->x, *lo = work, *di = work + (N + 1) * VL, *up = work + 2 * (N + 1) * VL, *b = work + 3 * (N + 1) * VL;
  double *mm = work + 4 * (N + 1) * VL, *cc = work + 5 * (N + 1) * VL, *r1 = work + 6 * (N + 1) * VL, *k1 = work + 7 * (N + 1) * VL, *k2 = work + 8 * (N + 1) * VL;
  double *kf = S->t1;
  const double *dm = S->dm, *af = S->af, *rf = S->rf;
  for (long i = 1; i < N; i++) LANES kf[i * VL + l] = -2.0 * S->nu[l] * af[i * VL + l] / (xc[i * VL + l] - xc[(i - 1) * VL + l]);
  for (long j = 0; j < N; j++) LANES { lo[j * VL + l] = 0.0; di[j * VL + l] = 0.0; up[j * VL + l] = 0.0; b[j * VL + l] = 0.0; }
  for (long j = 1; j < N; j++) LANES lo[j * VL + l] = kf[j * VL + l] * xc[(j - 1) * VL + l] / dm[j * VL + l];
  for (long j = 0; j < N - 1; j++) LANES up[j * VL + l] = kf[(j + 1) * VL + l] * xc[(j + 1) * VL + l] / dm[j * VL + l];
  for (long j = 1; j < N; j++) LANES di[j * VL + l] -= kf[j * VL + l] * xc[j * VL + l] / dm[j * VL + l];
  for (long j = 0; j < N - 1; j++) LANES di[j * VL + l] -= kf[(j + 1) * VL + l] * xc[j * VL + l] / dm[j * VL + l];
  LANES di[(N - 1) * VL + l] -= 2.0 * S->nu[l] * af[N * VL + l] / dm[(N - 1) * VL + l];
  if (S->driven)
    LANES {
      const double x0 = 1.0 / (rf[l] * rf[l]), kw = -2.0 * S->nu[l] * af[l] / (xc[l] - x0);
      di[l] -= kw * xc[l] / dm[l];
      b[l] = kw * S->uw[l] * rf[l] * x0 / dm[l];
    }
  /* factor M = I - G h A: sub -G h lo[j], diag 1 - G h di[j], super -G h up[j] */
  LANES { mm[l] = 1.0 - G * h[l] * di[l]; cc[l] = (-G * h[l] * up[l]) / mm[l]; }
  for (long j = 1; j < N; j++)
    LANES {
      const double sub = -G * h[l] * lo[j * VL + l], dg = 1.0 - G * h[l] * di[j * VL + l];
      mm[j * VL + l] = dg - sub * cc[(j - 1) * VL + l];
      cc[j * VL + l] = j < N - 1 ? (-G * h[l] * up[j * VL + l]) / mm[j * VL + l] : 0.0;
    }
  for (int pass = 0; pass < 2; pass++) {
    double *rhs = r1, *sol = pass ? k2 : k1;
    for (long j = 0; j < N; j++)
      LANES {
        const double Lj = (pass ? (L[j * VL + l] + (1.0 - G) * h[l] * k1[j * VL + l]) : L[j * VL + l]);
        double f = di[j * VL + l] * Lj;
        if (j > 0) f = f + lo[j * VL + l] * (pass ? (L[(j - 1) * VL + l] + (1.0 - G) * h[l] * k1[(j - 1) * VL + l]) : L[(j - 1) * VL + l]);
        if (j < N - 1) f = f + up[j * VL + l] * (pass ? (L[(j + 1) * VL + l] + (1.0 - G) * h[l] * k1[(j + 1) * VL + l]) : L[(j + 1) * VL + l]);
        rhs[j * VL + l] = f + b[j * VL + l];
      }
    LANES rhs[l] = rhs[l] / mm[l];
    for (long j = 1; j < N; j++) LANES rhs[j * VL + l] = (rhs[j * VL + l] - (-G * h[l] * lo[j * VL + l]) * rhs[(j - 1) * VL + l]) / mm[j * VL + l];
    for (long j = N - 1; j >= 0; j--) LANES sol[j * VL + l] = j == N - 1 ? rhs[j * VL + l] : rhs[j * VL + l] - cc[j * VL + l] * sol[(j + 1) * VL + l];
  }
  for (long j = 0; j < N; j++) LANES L[j * VL + l] = L[j * VL + l] + h[l] * ((1.0 - G) * k1[j * VL + l] + G * k2[j * VL + l]);
}

/* the time step of each lane: dt(cfl) of Line, from the current state (needs rf) */
AI void step_size(const grp *S, const double *y, double *dt)
{
  const long N = S->N;
  const double *a = Y_A(y), *q = Y_Q(y), *L = Y_L(y), *C = S->alm ? Y_CTT(S, y) : Y_CRR(S, y);
  double dr[VL], cm[VL];
  LANES { dr[l] = S->rf[VL + l] - S->rf[l]; cm[l] = C[l]; }
  for (long i = 1; i < N; i++) LANES { const double d = S->rf[(i + 1) * VL + l] - S->rf[i * VL + l]; dr[l] = d < dr[l] ? d : dr[l]; }
  for (long i = 1; i <= N; i++) LANES cm[l] = C[i * VL + l] > cm[l] ? C[i * VL + l] : cm[l];
  LANES {
    const double v = sqrt(S->mu[l] * cm[l]) + 1e-12;
    double h = S->mu[l] != 0.0 ? S->cfl[l] * dr[l] / v : 1e9;
    if (S->hold != HOLD_FIXED) {
      double p4 = S->a0[l] / a[l];
      p4 = p4 * p4; p4 = p4 * p4;
      double pm = S->pout[l];
      const double pi = S->hold == HOLD_CURV ? S->pin[l] * p4 : 0.0;
      pm = pi > pm ? pi : pm;
      pm = 1e-12 > pm ? 1e-12 : pm;
      double sp = fabs(q[l] / a[l]), sl = fabs(L[l] / a[l]);
      sp = sl > sp ? sl : sp;
      const double sq = sqrt(2.0 * pm);
      sp = sq > sp ? sq : sp;
      const double hh = 0.01 * a[l] / sp;
      h = hh < h ? hh : h;
    }
    h = 0.05 * S->tr[l] < h ? 0.05 * S->tr[l] : h;
    if (S->law == LAW_N) h = 0.05 < h ? 0.05 : h;
    dt[l] = h;
  }
}

AI int want_ac(const grp *S) { return S->law == LAW_I || (needs_af(S) && S->face != 0); }

AI void stage(grp *S, const double *y, double *k)
{
  geometry(S, y, want_ac(S), needs_af(S));
  rates(S, y, k);
}

/* one step of each lane by h[lane] (0 leaves the lane alone) */
AI void step(grp *S, const double *h, double *work)
{
  const long M = S->M, N = S->N;
  double hh[VL];
  LANES hh[l] = h[l] / 2.0;
  /* the geometry of S->y is current: the last call of the previous step, or the first call of the group */
  if (S->law != LAW_N) relax(S, S->y, hh); else viscous(S, S->y, hh, work);
  stage(S, S->y, S->k1);
  for (long i = 0; i < M; i++) LANES S->ya[i * VL + l] = S->y[i * VL + l] + (h[l] / 2.0) * S->k1[i * VL + l];
  stage(S, S->ya, S->k2);
  for (long i = 0; i < M; i++) LANES S->ya[i * VL + l] = S->y[i * VL + l] + (h[l] / 2.0) * S->k2[i * VL + l];
  stage(S, S->ya, S->k3);
  for (long i = 0; i < M; i++) LANES S->ya[i * VL + l] = S->y[i * VL + l] + h[l] * S->k3[i * VL + l];
  stage(S, S->ya, S->k4);
  for (long i = 0; i < M; i++)
    LANES S->y[i * VL + l] = S->y[i * VL + l] + h[l] / 6.0 * (S->k1[i * VL + l] + 2.0 * S->k2[i * VL + l] + 2.0 * S->k3[i * VL + l] + S->k4[i * VL + l]);
  if (S->law == LAW_N) { geometry(S, S->y, want_ac(S), 1); viscous(S, S->y, hh, work); }
  /* the geometry of the new state: relax, the driven wall's work, the work out through the far boundary */
  geometry(S, S->y, want_ac(S), needs_af(S));
  if (S->law != LAW_N) relax(S, S->y, hh);
  const double *a = Y_A(S->y), *L = Y_L(S->y), *Crt = Y_CRT(S, S->y);
  mu_faces(S, S->muf);
  if (S->driven) {
    LANES {
      double tq;
      if (S->law == LAW_N) {
        const double x0 = 1.0 / (S->rf[l] * S->rf[l]);
        const double g0 = -2.0 * (L[l] * S->x[l] - S->uw[l] * S->rf[l] * x0) / (S->x[l] - x0) * x0;
        tq = -2.0 * 3.14159265358979323846 * S->rf[l] * S->rf[l] * S->nu[l] * S->af[l] * g0;
      } else {
        const double s = S->muf[l] * (S->alm ? -Crt[l] : Crt[l]);
        tq = -2.0 * 3.14159265358979323846 * a[l] * a[l] * s;
      }
      S->W[l] += h[l] * tq * S->uw[l] / a[l];
    }
  }
  LANES S->out[l] -= h[l] * 2.0 * 3.14159265358979323846 * L[(N - 1) * VL + l] *
                     (S->mu[l] != 0.0 ? S->mu[l] * (S->alm ? -Crt[N * VL + l] : Crt[N * VL + l]) : 0.0);
}

#endif
