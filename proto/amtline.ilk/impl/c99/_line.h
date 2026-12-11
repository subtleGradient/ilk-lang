/* _line.h: the whole of column lrun, written once, for every tier. Binary64 throughout. The law is hooks.py's k_lrun (the live
   proto/amtflow/cavity/radial.py, class Line); read that first, this follows it line by line.

   Four runs travel together ("lanes"), as GNU vector types of four doubles: gcc and clang turn them into one 256-bit operation (AVX2:
   the x86_64_v3 tier), two 128-bit operations (SSE2 or NEON) or four scalar ones, whichever the build's target has. The operations are
   IEEE add, sub, mul, div, sqrt, compare and bit moves only, with no contraction (the build says -ffp-contract=off), and log, exp and expm1
   are written here instead of taken from libm; therefore every tier on every machine returns the same bits, and a run's bits do not depend
   on which runs share its group. The tiers differ only in speed.

   A lane that has finished, or died, or is padding has h = 0 and is left alone. Lanes do not read each other. Every array is [cell] of
   one vector. */
#ifndef AMTLINE_LINE_H
#define AMTLINE_LINE_H
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define VL 4
#define NFLD 16                                   /* fields per record, as hooks.py */
#define AI static inline __attribute__((always_inline))
typedef double v4 __attribute__((vector_size(32), may_alias));
typedef int64_t i4 __attribute__((vector_size(32), may_alias));
typedef uint64_t u4 __attribute__((vector_size(32), may_alias));

#pragma GCC diagnostic ignored "-Wpsabi"
AI v4 PICK(int c, v4 a, v4 b) { return c ? a : b; }
AI v4 K(double x) { return (v4){x, x, x, x}; }
AI v4 SEL(i4 m, v4 a, v4 b) { return (v4)(((i4)a & m) | ((i4)b & ~m)); }          /* m ? a : b, per lane */
AI v4 SQRT(v4 x) { return (v4){__builtin_sqrt(x[0]), __builtin_sqrt(x[1]), __builtin_sqrt(x[2]), __builtin_sqrt(x[3])}; }
AI v4 MIN(v4 a, v4 b) { return SEL(a < b, a, b); }
AI v4 MAX(v4 a, v4 b) { return SEL(a > b, a, b); }
AI v4 ABS(v4 a) { return (v4)((u4)a & 0x7FFFFFFFFFFFFFFFull); }

/* ---------------------------------------------------------------------------------------------- elementary functions */
#define LN2_HI 6.93147180369123816490e-01         /* fdlibm's split: n * LN2_HI is exact for |n| < 2^11 */
#define LN2_LO 1.90821492927058770002e-10
#define MAGIC 0x1.8p52

/* log of a positive normal double: x = m 2^e, m in [sqrt(1/2), sqrt 2); log m = 2 atanh((m-1)/(m+1)) by its series (|s| <= 0.1716).
   Better than 2 ulp. */
AI v4 LOG(v4 x)
{
  const u4 b = (u4)x;
  v4 e = __builtin_convertvector((i4)(b >> 52) - 1023, v4);
  v4 m = (v4)((b & 0x000FFFFFFFFFFFFFull) | 0x3FF0000000000000ull);
  const i4 big = m > 1.4142135623730951;
  m = SEL(big, m * 0.5, m);
  e = SEL(big, e + 1.0, e);
  const v4 s = (m - 1.0) / (m + 1.0), z = s * s;
  v4 p = K(1.0 / 25.0);
  p = p * z + 1.0 / 23.0; p = p * z + 1.0 / 21.0; p = p * z + 1.0 / 19.0; p = p * z + 1.0 / 17.0; p = p * z + 1.0 / 15.0;
  p = p * z + 1.0 / 13.0; p = p * z + 1.0 / 11.0; p = p * z + 1.0 / 9.0; p = p * z + 1.0 / 7.0; p = p * z + 1.0 / 5.0;
  p = p * z + 1.0 / 3.0; p = p * z + 1.0;
  return (e * LN2_HI + 2.0 * s * p) + e * LN2_LO;
}

/* exp of x in [-708, 709] (below -708 gives 0, above 709 is clamped): x = n ln2 + r, |r| <= ln2 / 2, Taylor to r^13, times 2^n put in by
   its exponent bits */
AI v4 EXP(v4 x)
{
  const i4 gone = x < -708.0;
  const v4 xx = SEL(gone, K(-708.0), MIN(x, K(709.0)));
  const v4 n = (xx * 1.4426950408889634 + MAGIC) - MAGIC;
  const v4 r = (xx - n * LN2_HI) - n * LN2_LO;
  v4 p = K(1.0 / 6227020800.0);
  p = p * r + 1.0 / 479001600.0; p = p * r + 1.0 / 39916800.0; p = p * r + 1.0 / 3628800.0; p = p * r + 1.0 / 362880.0;
  p = p * r + 1.0 / 40320.0; p = p * r + 1.0 / 5040.0; p = p * r + 1.0 / 720.0; p = p * r + 1.0 / 120.0; p = p * r + 1.0 / 24.0;
  p = p * r + 1.0 / 6.0; p = p * r + 0.5; p = p * r + 1.0; p = p * r + 1.0;
  const v4 res = p * (v4)(((u4)(n + MAGIC) + 1023ull) << 52);
  return SEL(gone, K(0.0), res);
}

/* expm1 of x >= 0, written here because libm's differ in the last bit between platforms (the grid is built from it, so a last-bit difference
   would make the same run different bits on x86-64 and arm64): the series where x is small, exp - 1 otherwise. One lane at a time (the
   grid is built once per run). */
AI double EXPM1(double x)
{
  if (x < 0.35) {
    double p = 1.0;
    for (int k = 22; k >= 2; k--) p = 1.0 + (x / (double)k) * p;
    return x * p;
  }
  return EXP(K(x))[0] - 1.0;
}

/* ---------------------------------------------------------------------------------------------------------- the group */
enum { LAW_K, LAW_T, LAW_S, LAW_Q, LAW_I, LAW_Y, LAW_N };
enum { HOLD_SPIN, HOLD_CURV, HOLD_FIXED };

typedef struct {
  long N; int law, hold, alm, driven, face;
  v4 a0, mu, tr, vs, nu, c, pout, pin, uw, cfl;
  v4 *mf, *dm, *mc, *idm;                                 /* the shells [N+1], [N], [N], [N] (idm = 1/dm) */
  long M;                                                 /* cells in a state block: a, q, L[N], Crr[N+1], Crt[N+1], Ctt[N+1] */
  v4 *y, *ya, *k1, *k2, *k3, *k4;                         /* state and RK4 stages, [M] */
  v4 *rf, *rc, *x, *w, *af, *ac, *muf, *g, *T, *t1;       /* scratch [N+1] */
  v4 lost, W, out, E0, tt;
} grp;

#define Y_A(y) (y)
#define Y_Q(y) ((y) + 1)
#define Y_L(y) ((y) + 2)
#define Y_CRR(S, y) ((y) + 2 + (S)->N)
#define Y_CRT(S, y) ((y) + 3 + 2 * (S)->N)
#define Y_CTT(S, y) ((y) + 4 + 3 * (S)->N)

AI int needs_af(const grp *S) { return S->law == LAW_T || S->law == LAW_S || S->law == LAW_Q || S->law == LAW_Y || S->law == LAW_N; }
AI int want_ac(const grp *S) { return S->law == LAW_I || (needs_af(S) && S->face != 0); }

/* the geometry of a state: radii of faces and cells, x = mean of 1/r^2 per cell, the faces' stress weights, alpha_s */
AI void geometry(const grp *S, const v4 *y, int wac, int waf)
{
  const long N = S->N;
  const v4 a = *Y_A(y), q = *Y_Q(y), *L = Y_L(y);
  v4 *rf = S->rf, *rc = S->rc, *x = S->x, *w = S->w, *af = S->af, *ac = S->ac;
  const v4 a2 = a * a;
  for (long i = 0; i <= N; i++) rf[i] = SQRT(a2 + 2.0 * S->mf[i]);
  for (long i = 0; i < N; i++) rc[i] = SQRT(a2 + 2.0 * S->mc[i]);
  for (long i = 0; i < N; i++) x[i] = LOG(rf[i + 1] / rf[i]) * S->idm[i];
  w[0] = S->dm[0] / 2.0;
  w[N] = S->dm[N - 1] / 2.0;
  for (long i = 1; i < N; i++) { const v4 r2 = rf[i] * rf[i]; w[i] = -(r2 * r2) * (x[i] - x[i - 1]) / 2.0; }
  const int full = wac || (waf && S->face != 0);
  if (full || waf)
    for (long i = 0; i < N; i += (full ? 1 : (N > 1 ? N - 1 : 1))) {
      const v4 u = L[i] / rc[i] / S->vs, v = q / rc[i] / S->c;
      const v4 s = 1.0 - u * u - v * v;
      ac[i] = SQRT(SEL(s < 0.0, K(0.0), s));
    }
  if (waf) {
    for (long i = 1; i < N; i++) {
      v4 r;
      if (S->face == 0) {
        const v4 u = (L[i] + L[i - 1]) / 2.0 / rf[i] / S->vs, v = q / rf[i] / S->c;
        const v4 s = 1.0 - u * u - v * v;
        r = SQRT(SEL(s < 0.0, K(0.0), s));
      } else r = PICK(S->face == 1, MIN(ac[i], ac[i - 1]), MAX(ac[i], ac[i - 1]));
      af[i] = r;
    }
    af[0] = ac[0];
    af[N] = ac[N - 1];
  }
}

/* mu on faces from alpha_s (mu_f) */
AI void mu_faces(const grp *S, v4 *muf)
{
  const long N = S->N;
  for (long i = 0; i <= N; i++) {
    const v4 af = S->af[i];
    v4 m = S->mu;
    if (S->law == LAW_T || S->law == LAW_Y) m = SEL(af > 0.0, S->mu, K(0.0));
    else if (S->law == LAW_S) m = S->mu * af;
    else if (S->law == LAW_Q) m = S->mu * af * af;
    muf[i] = m;
  }
}

/* the rates of a state; geometry() has been called for it, with ac (law I) and af (laws T S Q Y N) */
AI void rates(const grp *S, const v4 *y, v4 *k)
{
  const long N = S->N;
  const v4 a = *Y_A(y), q = *Y_Q(y), *L = Y_L(y), *Crr = Y_CRR(S, y), *Crt = Y_CRT(S, y), *Ctt = Y_CTT(S, y);
  v4 *dL = Y_L(k), *dCrr = Y_CRR(S, k), *dCrt = Y_CRT(S, k), *dCtt = Y_CTT(S, k);
  const v4 *rf = S->rf, *x = S->x, *idm = S->idm, *ac = S->ac, *af = S->af, *w = S->w;
  v4 *muf = S->muf, *g = S->g, *T = S->T;
  mu_faces(S, muf);
  /* g = r d(L/r^2)/dr = -2 r^-2 d(L x)/dx on faces */
  for (long i = 1; i < N; i++) g[i] = -2.0 * ((L[i] * x[i] - L[i - 1] * x[i - 1]) / (x[i] - x[i - 1])) / (rf[i] * rf[i]);
  g[N] = -2.0 * L[N - 1] / (rf[N] * rf[N]);
  if (S->driven) {
    const v4 x0 = 1.0 / (rf[0] * rf[0]);
    g[0] = -2.0 * (L[0] * x[0] - S->uw * rf[0] * x0) / (x[0] - x0) * x0;
  } else g[0] = K(0.0);
  /* the stress and the swirl */
  for (long i = 0; i <= N; i++) {
    const v4 s = PICK(S->alm, -muf[i] * Crt[i], muf[i] * Crt[i]);
    T[i] = rf[i] * rf[i] * s;
  }
  if (!S->driven) T[0] = K(0.0);
  for (long i = 0; i < N; i++) {
    v4 d = (T[i + 1] - T[i]) * idm[i];
    if (S->law == LAW_I) d = d * ac[i];
    dL[i] = d;
  }
  for (long i = 0; i <= N; i++) {
    const v4 e = q / (rf[i] * rf[i]), gg = g[i];
    const v4 rr = Crr[i], rt = Crt[i], tt = Ctt[i];
    if (S->alm) { dCrr[i] = 2.0 * e * rr - 2.0 * gg * rt; dCrt[i] = -gg * tt; dCtt[i] = -2.0 * e * tt; }
    else { dCrr[i] = -2.0 * e * rr; dCrt[i] = gg * rr; dCtt[i] = 2.0 * e * tt + 2.0 * gg * rt; }
  }
  *Y_A(k) = q / a;
  if (S->hold == HOLD_FIXED) { *Y_Q(k) = K(0.0); return; }
  v4 s1 = K(0.0), s2 = K(0.0);
  for (long i = 0; i < N; i++) {
    const v4 r0 = rf[i], r1 = rf[i + 1];
    s1 += L[i] * L[i] * (1.0 / (r0 * r0) - 1.0 / (r1 * r1));
  }
  for (long i = 0; i <= N; i++) {
    const v4 m = muf[i], r = rf[i];
    v4 n = PICK(S->alm, m * (Ctt[i] - Crr[i]), m * (Crr[i] - Ctt[i]));
    if (S->law == LAW_N) n = n - 4.0 * S->nu * af[i] * (q / (r * r));
    s2 += n * w[i] / (r * r);
  }
  v4 p4 = S->a0 / a;
  p4 = p4 * p4; p4 = p4 * p4;
  const v4 pin = S->pin * PICK(S->hold == HOLD_CURV, p4, K(1.0));
  const v4 lr = LOG(rf[N]) - LOG(rf[0]);
  const v4 I = s1 / 2.0 + s2;
  *Y_Q(k) = (q * q / 2.0 * (1.0 / (a * a) - 1.0 / (rf[N] * rf[N])) + I + pin - S->pout) / lr;
}

/* elastic energy per length from muf, C and the weights; geometry (w, af) and muf must be current */
AI v4 elastic_sum(const grp *S, const v4 *y)
{
  const v4 *Crr = Y_CRR(S, y), *Ctt = Y_CTT(S, y);
  v4 E = K(0.0);
  for (long i = 0; i <= S->N; i++) E += (S->muf[i] / 2.0 * (Crr[i] + Ctt[i] - 2.0)) * S->w[i];
  return SEL(S->mu != 0.0, 2.0 * 3.14159265358979323846 * E, K(0.0));
}

/* relax(h): the Maxwell relaxation over h, with the elastic energy it removes added to `lost` (laws T, Y: by alpha_s; N: none).
   geometry(y) with af and w has been called. */
AI void relax(grp *S, v4 *y, v4 h)
{
  if (S->law == LAW_N) return;
  const long N = S->N;
  mu_faces(S, S->muf);
  const v4 Eb = elastic_sum(S, y);
  v4 *Crr = Y_CRR(S, y), *Crt = Y_CRT(S, y), *Ctt = Y_CTT(S, y);
  const v4 fl = EXP(-h / S->tr);
  for (long i = 0; i <= N; i++) {
    v4 f = fl;
    if (S->law == LAW_T) { const v4 af = S->af[i]; f = SEL(af > 0.0, EXP(-h / (S->tr * MAX(af, K(1e-12)))), K(0.0)); }
    else if (S->law == LAW_Y) f = SEL(S->af[i] > 0.0, fl, K(0.0));
    Crr[i] = 1.0 + (Crr[i] - 1.0) * f;
    Ctt[i] = 1.0 + (Ctt[i] - 1.0) * f;
    Crt[i] = Crt[i] * f;
  }
  S->lost += Eb - elastic_sum(S, y);
}

/* law N: dL/dt = d(r^2 nu g)/dm over h, two-stage second order L-stable; two tridiagonal solves with one factorisation */
AI void viscous(grp *S, v4 *y, v4 h, v4 *work)
{
  const long N = S->N, W1 = N + 1;
  v4 *L = Y_L(y);
  const double G = 1.0 - 1.0 / sqrt(2.0);
  const v4 *xc = S->x;
  v4 *lo = work, *di = work + W1, *up = work + 2 * W1, *b = work + 3 * W1, *mm = work + 4 * W1, *cc = work + 5 * W1;
  v4 *r1 = work + 6 * W1, *k1 = work + 7 * W1, *k2 = work + 8 * W1, *kf = S->t1;
  const v4 *dm = S->dm, *af = S->af, *rf = S->rf;
  for (long i = 1; i < N; i++) kf[i] = -2.0 * S->nu * af[i] / (xc[i] - xc[i - 1]);
  for (long j = 0; j < N; j++) { lo[j] = K(0.0); di[j] = K(0.0); up[j] = K(0.0); b[j] = K(0.0); }
  for (long j = 1; j < N; j++) lo[j] = kf[j] * xc[j - 1] / dm[j];
  for (long j = 0; j < N - 1; j++) up[j] = kf[j + 1] * xc[j + 1] / dm[j];
  for (long j = 1; j < N; j++) di[j] -= kf[j] * xc[j] / dm[j];
  for (long j = 0; j < N - 1; j++) di[j] -= kf[j + 1] * xc[j] / dm[j];
  di[N - 1] -= 2.0 * S->nu * af[N] / dm[N - 1];
  if (S->driven) {
    const v4 x0 = 1.0 / (rf[0] * rf[0]), kw = -2.0 * S->nu * af[0] / (xc[0] - x0);
    di[0] -= kw * xc[0] / dm[0];
    b[0] = kw * S->uw * rf[0] * x0 / dm[0];
  }
  /* factor M = I - G h A: sub -G h lo[j], diag 1 - G h di[j], super -G h up[j] */
  mm[0] = 1.0 - G * h * di[0];
  cc[0] = (-G * h * up[0]) / mm[0];
  for (long j = 1; j < N; j++) {
    const v4 sub = -G * h * lo[j], dg = 1.0 - G * h * di[j];
    mm[j] = dg - sub * cc[j - 1];
    cc[j] = PICK(j < N - 1, (-G * h * up[j]) / mm[j], K(0.0));
  }
  for (int pass = 0; pass < 2; pass++) {
    v4 *rhs = r1, *sol = pass ? k2 : k1;
    for (long j = 0; j < N; j++) {
      const v4 Lj = PICK(pass, L[j] + (1.0 - G) * h * k1[j], L[j]);
      v4 f = di[j] * Lj;
      if (j > 0) f = f + lo[j] * PICK(pass, L[j - 1] + (1.0 - G) * h * k1[j - 1], L[j - 1]);
      if (j < N - 1) f = f + up[j] * PICK(pass, L[j + 1] + (1.0 - G) * h * k1[j + 1], L[j + 1]);
      rhs[j] = f + b[j];
    }
    rhs[0] = rhs[0] / mm[0];
    for (long j = 1; j < N; j++) rhs[j] = (rhs[j] - (-G * h * lo[j]) * rhs[j - 1]) / mm[j];
    for (long j = N - 1; j >= 0; j--) sol[j] = PICK(j == N - 1, rhs[j], rhs[j] - cc[j] * sol[(j + 1 < N) ? j + 1 : j]);
  }
  for (long j = 0; j < N; j++) L[j] = L[j] + h * ((1.0 - G) * k1[j] + G * k2[j]);
}

/* the time step of each lane: dt(cfl) of Line, from the current state (needs rf) */
AI v4 step_size(const grp *S, const v4 *y)
{
  const long N = S->N;
  const v4 a = *Y_A(y), q = *Y_Q(y), *L = Y_L(y), *C = S->alm ? Y_CTT(S, y) : Y_CRR(S, y);
  v4 dr = S->rf[1] - S->rf[0], cm = C[0];
  for (long i = 1; i < N; i++) dr = MIN(S->rf[i + 1] - S->rf[i], dr);
  for (long i = 1; i <= N; i++) cm = MAX(C[i], cm);
  const v4 v = SQRT(S->mu * cm) + 1e-12;
  v4 h = SEL(S->mu != 0.0, S->cfl * dr / v, K(1e9));
  if (S->hold != HOLD_FIXED) {
    v4 p4 = S->a0 / a;
    p4 = p4 * p4; p4 = p4 * p4;
    v4 pm = S->pout;
    const v4 pi = PICK(S->hold == HOLD_CURV, S->pin * p4, K(0.0));
    pm = MAX(pi, pm);
    pm = MAX(K(1e-12), pm);
    v4 sp = ABS(q / a);
    sp = MAX(ABS(L[0] / a), sp);
    sp = MAX(SQRT(2.0 * pm), sp);
    h = MIN(0.01 * a / sp, h);
  }
  h = MIN(0.05 * S->tr, h);
  if (S->law == LAW_N) h = MIN(K(0.05), h);
  return h;
}

AI void stage(grp *S, const v4 *y, v4 *k)
{
  geometry(S, y, want_ac(S), needs_af(S));
  rates(S, y, k);
}

/* one step of each lane by h (0 leaves the lane alone) */
AI void step(grp *S, v4 h, v4 *work)
{
  const long M = S->M, N = S->N;
  const v4 hh = h / 2.0;
  /* the geometry of S->y is current: the last call of the previous step, or the first call of the group */
  if (S->law != LAW_N) relax(S, S->y, hh); else viscous(S, S->y, hh, work);
  stage(S, S->y, S->k1);
  for (long i = 0; i < M; i++) S->ya[i] = S->y[i] + (h / 2.0) * S->k1[i];
  stage(S, S->ya, S->k2);
  for (long i = 0; i < M; i++) S->ya[i] = S->y[i] + (h / 2.0) * S->k2[i];
  stage(S, S->ya, S->k3);
  for (long i = 0; i < M; i++) S->ya[i] = S->y[i] + h * S->k3[i];
  stage(S, S->ya, S->k4);
  for (long i = 0; i < M; i++) S->y[i] = S->y[i] + h / 6.0 * (S->k1[i] + 2.0 * S->k2[i] + 2.0 * S->k3[i] + S->k4[i]);
  if (S->law == LAW_N) { geometry(S, S->y, want_ac(S), 1); viscous(S, S->y, hh, work); }
  /* the geometry of the new state: relax, the driven wall's work, the work out through the far boundary */
  geometry(S, S->y, want_ac(S), needs_af(S));
  if (S->law != LAW_N) relax(S, S->y, hh);
  const v4 a = *Y_A(S->y), *L = Y_L(S->y), *Crt = Y_CRT(S, S->y);
  mu_faces(S, S->muf);
  if (S->driven) {
    v4 tq;
    if (S->law == LAW_N) {
      const v4 x0 = 1.0 / (S->rf[0] * S->rf[0]);
      const v4 g0 = -2.0 * (L[0] * S->x[0] - S->uw * S->rf[0] * x0) / (S->x[0] - x0) * x0;
      tq = -2.0 * 3.14159265358979323846 * S->rf[0] * S->rf[0] * S->nu * S->af[0] * g0;
    } else {
      const v4 s = S->muf[0] * (PICK(S->alm, -Crt[0], Crt[0]));
      tq = -2.0 * 3.14159265358979323846 * a * a * s;
    }
    S->W += h * tq * S->uw / a;
  }
  S->out -= h * 2.0 * 3.14159265358979323846 * L[N - 1] * SEL(S->mu != 0.0, S->mu * (PICK(S->alm, -Crt[N], Crt[N])), K(0.0));
}

#endif
