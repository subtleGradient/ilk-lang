/* _core.h: column crun's body: proto/amtflow/shatter/core1d.py (class Run: the compressible 1D medium with swirl, his Maxwell stress, a breaking test
   and the void as a pressure cut-off) and the run loop of shatter/sweep1d.py's work(), for B runs, four at a time, as _lrun.h does for Line.
   Read core1d.py first; this follows it function by function. Same rules as _line.h: IEEE operations only, own log and exp, a lane reads only itself,
   and a finished lane takes the next run. Powers x^y of positive x are exp(y log x). */
#ifndef AMTLINE_CORE_H
#define AMTLINE_CORE_H
#include "_vec.h"

#define NC 24                                     /* fields per record, as hooks.py */
#define PI 3.14159265358979323846
enum { BR_Y, BR_T, BR_Q, BR_N, BR_I, BR_H14, BR_K };

typedef struct {
  long N; int press, load, test, broken;
  v4 pc, de, tk, heal, tr, place, mu, alpha, cq, cl, mz, a0, Pout, uw, G0, E0, Es0, E0n, J0n;
  v4 t, steps, lost, lostq, wout, tout;
  v4 *r, *v, *last, *C0, *C1, *C2, *C3, *l, *m;                                        /* the state: faces [N+1], cells [N] */
  v4 *brk, *a2;                                                                         /* of the last coefficients(update): flags as masks, alpha_s^2 */
  v4 *A, *X, *g, *P, *q, *srr, *srp, *spp, *mu_f, *tr_f, *inert, *now, *lastn;          /* scratch */
  v4 *y0[7], *ya[7], *kk[7];                                                            /* r, v, l, C0..C3 */
  v4 *w1, *w2, *w3, *w4, *w5, *w6, *w7, *w8;                                            /* the viscous solve's */
} cst;

#ifdef AMT_TIMING                                       /* compile-time instrumentation for proto/amtline/timing_core.c; not part of any build */
extern unsigned long long amt_cyc[16];
#define TIC() unsigned long long tic_ = __builtin_ia32_rdtsc()
#define TOC(k) amt_cyc[k] += __builtin_ia32_rdtsc() - tic_
#else
#define TIC()
#define TOC(k)
#endif
#define DET(c0, c1, c2, c3) (((c0) * (c2) - (c1) * (c1)) * (c3))
AI v4 POW(v4 x, v4 y) { return EXP(y * LOG(x)); }
/* det^(-1/3). Where all four lanes have det in (0.7, 1.4), as in every state that is not on its way to blow-up (det = 1 at rest), Newton's iteration
   f <- f (4 - det f^3) / 3 from the quadratic guess 1 - d/3 + 2 d^2 / 9 (d = det - 1, error under 1.2e-2, so under 1e-26 after four steps): a third of the work of
   exp(-log(det) / 3), which is what the other lanes' case takes. Both are IEEE arithmetic only, so every tier still returns the same bits. */
AI v4 CBRTI(v4 det)
{
  const i4 ok = (det > 0.7) & (det < 1.4);
  const v4 d = det - 1.0;
  v4 f = 1.0 + d * (-1.0 / 3.0 + d * (2.0 / 9.0));
  f = f * (4.0 - det * f * f * f) * (1.0 / 3.0);
  f = f * (4.0 - det * f * f * f) * (1.0 / 3.0);
  f = f * (4.0 - det * f * f * f) * (1.0 / 3.0);
  f = f * (4.0 - det * f * f * f) * (1.0 / 3.0);
  if (!(ok[0] & ok[1] & ok[2] & ok[3])) f = SEL(ok, f, EXP(-1.0 / 3.0 * LOG(det)));      /* chosen lane by lane: a lane's bits never depend on the others */
  return f;
}

AI v4 pressure(const cst *S, v4 rho)
{
  if (S->press == 0) return MAX(S->pc + LOG(MAX(rho, K(1e-300))), K(0.0));
  if (S->press == 1) return MAX(S->pc + rho - 1.0, K(0.0));
  return S->pc * POW(rho, 1.0 / S->pc);
}

AI v4 sound2(const cst *S, v4 rho)
{
  if (S->press == 0) return SEL(S->pc + LOG(MAX(rho, K(1e-300))) > 0.0, 1.0 / rho, K(0.0));
  if (S->press == 1) return SEL(S->pc + rho - 1.0 > 0.0, K(1.0), K(0.0));
  return POW(rho, 1.0 / S->pc - 1.0);
}

/* pressure(rho) and sound2(rho) together: for press K both start from pc + log rho; for Q, P = pc rho c2 where c2 = rho^(1/pc - 1) */
AI v4 pressure_sound2(const cst *S, v4 rho, v4 *c2)
{
  if (S->press == 0) {
    const v4 u = S->pc + LOG(MAX(rho, K(1e-300)));
    *c2 = SEL(u > 0.0, 1.0 / rho, K(0.0));
    return MAX(u, K(0.0));
  }
  if (S->press == 1) {
    const v4 u = S->pc + rho - 1.0;
    *c2 = SEL(u > 0.0, K(1.0), K(0.0));
    return MAX(u, K(0.0));
  }
  *c2 = POW(rho, 1.0 / S->pc - 1.0);
  return S->pc * rho * *c2;
}

AI v4 energy(const cst *S, v4 rho)
{
  if (S->press == 0) {
    const v4 x = MAX(rho, EXP(-S->pc));
    return S->pc * (1.0 - 1.0 / x) + 1.0 - (LOG(x) + 1.0) / x;
  }
  if (S->press == 1) {
    const v4 x = MAX(rho, 1.0 - S->pc);
    return (S->pc - 1.0) * (1.0 - 1.0 / x) + LOG(x);
  }
  const v4 n = 1.0 / S->pc;
  return S->pc * (POW(rho, n - 1.0) - 1.0) / (n - 1.0);
}

/* geometry(r, m, l): A, X cells; g faces */
AI void geometry_c(cst *S, const v4 *r, const v4 *l)
{
  const long N = S->N;
  for (long i = 0; i < N; i++) {
    S->A[i] = 0.5 * (r[i + 1] * r[i + 1] - r[i] * r[i]);
    S->X[i] = LOG(r[i + 1] / r[i]) / S->A[i];
  }
  S->g[0] = K(0.0);
  for (long j = 1; j < N; j++) S->g[j] = -2.0 / (r[j] * r[j]) * (l[j] * S->X[j] - l[j - 1] * S->X[j - 1]) / (S->X[j] - S->X[j - 1]);
  S->g[N] = -2.0 * l[N - 1] / (r[N] * r[N]);
}

/* the rates of (r, v, l, C) into out[0..6] = dr, dv, dl, dC0..dC3, with S's mu_f, inert; returns the three powers */
AI void rhs(cst *S, const v4 *r, const v4 *v, const v4 *l, const v4 *C0, const v4 *C1, const v4 *C2, const v4 *C3, v4 **out, v4 pw[3])
{
  const long N = S->N;
  v4 *dr = out[0], *dv = out[1], *dl = out[2], *dC0 = out[3], *dC1 = out[4], *dC2 = out[5], *dC3 = out[6];
  geometry_c(S, r, l);
  const v4 *A = S->A, *X = S->X, *g = S->g, *m = S->m, *mu = S->mu_f;
  v4 *P = S->P, *q = S->q, *srr = S->srr, *srp = S->srp, *spp = S->spp;
  for (long i = 0; i < N; i++) {
    const v4 rho = m[i] / A[i];
    v4 c2;
    P[i] = pressure_sound2(S, rho, &c2);                                                 /* one log (or one power) for both */
    const v4 dvv = v[i + 1] - v[i];
    q[i] = SEL(dvv < 0.0, S->cq * rho * dvv * dvv + S->cl * rho * SQRT(c2) * ABS(dvv), K(0.0));
  }
  for (long j = 0; j <= N; j++) {
    v4 a;
    if (j == 0) a = (v[1] - v[0]) / (r[1] - r[0]);
    else if (j == N) a = (v[N] - v[N - 1]) / (r[N] - r[N - 1]);
    else a = (v[j + 1] - v[j - 1]) / (r[j + 1] - r[j - 1]);
    const v4 b = v[j] / r[j];
    const v4 crr = C0[j], crt = C1[j], ctt = C2[j], czz = C3[j];
    const v4 f = CBRTI(DET(crr, crt, ctt, czz));
    const v4 tr3 = f * (crr + ctt + czz) / 3.0;
    srr[j] = -mu[j] * (f * crr - tr3); srp[j] = -mu[j] * f * crt; spp[j] = -mu[j] * (f * ctt - tr3);
    const v4 gj = j > 0 ? g[j] : K(0.0);
    dC0[j] = -2.0 * (a * crr + gj * crt);
    dC1[j] = -(crt * b + a * crt + gj * ctt);
    dC2[j] = -2.0 * b * ctt;
    dC3[j] = K(0.0);
  }
  for (long i = 0; i < N; i++) {
    const v4 Tin = i == 0 ? K(0.0) : r[i] * r[i] * srp[i];
    dl[i] = (r[i + 1] * r[i + 1] * srp[i + 1] - Tin) / m[i] * S->inert[i];
  }
  v4 pq = K(0.0);
  for (long i = 0; i < N; i++) pq += q[i] * (r[i + 1] * v[i + 1] - r[i] * v[i]);
  for (long j = 0; j <= N; j++) {
    const v4 Pl = j == 0 ? K(0.0) : P[j - 1] + q[j - 1];
    const v4 Pr = j == N ? S->Pout : P[j] + q[j];
    v4 F = r[j] * (Pl - Pr);
    const v4 sl = j == 0 ? K(0.0) : 0.5 * (srr[j - 1] + srr[j]);
    const v4 sr = j == N ? srr[N] : 0.5 * (srr[j] + srr[j + 1]);
    F += r[j] * (sr - sl);
    v4 M = K(0.0);
    if (j > 0) {
      F -= 0.5 * (0.5 * (spp[j - 1] + spp[j]) - sl) * (r[j] - r[j - 1]);
      F -= 0.5 * m[j - 1] * l[j - 1] * l[j - 1] * (1.0 / r[j] - X[j - 1] * r[j]) / A[j - 1];
      M += 0.5 * m[j - 1];
    }
    if (j < N) {
      F -= 0.5 * (0.5 * (spp[j] + spp[j + 1]) - sr) * (r[j + 1] - r[j]);
      F -= 0.5 * m[j] * l[j] * l[j] * (-1.0 / r[j] + X[j] * r[j]) / A[j];
      M += 0.5 * m[j];
    }
    dv[j] = F / M;
    dr[j] = v[j];
  }
  pw[0] = S->Pout * r[N] * v[N];
  pw[1] = -(r[N] * r[N]) * srp[N] * l[N - 1] / (r[N] * r[N]);
  pw[2] = -pq;
}

/* faces_state + coefficients(update): fills a2, now (mask), then last, brk, mu_f, tr_f, inert; update=0 leaves the run's own last, a2 and brk alone */
AI void coefficients(cst *S, int update)
{
  const long N = S->N;
  const v4 *r = S->r, *v = S->v, *l = S->l, *m = S->m;
  geometry_c(S, r, l);
  const v4 *A = S->A, *g = S->g;
  const v4 vs2 = S->alpha;
  v4 *a2 = update ? S->a2 : S->w1, *now = S->now;
  for (long j = 0; j <= N; j++) {
    const long il = j - 1 > 0 ? j - 1 : 0, ir = j < N - 1 ? j : N - 1;
    v4 P = K(0.0);                                                                      /* only the load P reads it */
    if (S->load == 0 && j > 0) {
      if (j < N) P = 0.5 * (pressure(S, m[il] / A[il]) + pressure(S, m[ir] / A[ir]));
      else P = pressure(S, m[ir] / A[ir]);
    }
    const v4 lj = (j > 0 && j < N) ? 0.5 * (l[il] + l[ir]) : (j == 0 ? l[0] : l[N - 1]);
    const v4 u = lj / r[j], vr = v[j];
    v4 x;
    if (S->load == 0) x = P / S->pc;
    else if (S->load == 1) x = 1.0 - u * u / vs2 - vr * vr;
    else if (S->load == 2) x = 1.0 - u * u - vr * vr;
    else {
      v4 om = K(0.0);
      if (j > 0 && j < N) {
        const v4 dd = 0.5 * (r[j + 1] * r[j + 1] - r[j - 1] * r[j - 1]);
        om = (l[ir] - l[il]) / MAX(dd, K(1e-300));
      }
      const v4 ur = 0.5 * r[j] * om;
      x = 1.0 - ur * ur / vs2 - (u * u - ur * ur + vr * vr);
    }
    a2[j] = x;
    i4 f;
    if (S->test == 0) { const v4 th = S->alpha / S->de; f = x <= th * th; }
    else if (S->test == 1) f = x <= 0.0;
    else if (S->test == 2) f = S->tr * ABS(g[j]) >= S->de;
    else if (S->test == 3) {
      const v4 fct = CBRTI(DET(S->C0[j], S->C1[j], S->C2[j], S->C3[j]));
      f = S->alpha * fct * ABS(S->C1[j]) >= S->tk * S->alpha * S->pc;
    } else f = (i4){0, 0, 0, 0};
    now[j] = (v4)f;
  }
  v4 *lastn = S->lastn;
  for (long j = 0; j <= N; j++) lastn[j] = SEL((i4)now[j], S->t, S->last[j]);
  if (update) for (long j = 0; j <= N; j++) S->last[j] = lastn[j];
  v4 *brk = update ? S->brk : S->w2;
  for (long j = 0; j <= N; j++) {
    const i4 h0 = S->heal >= 0.0;
    const i4 hc = (h0 & (S->t - lastn[j] <= S->heal)) | (~h0 & (lastn[j] > -1e299));
    brk[j] = (v4)((i4)now[j] | hc);
  }
  const int br = S->broken;
  const v4 mu0 = SEL(S->mz != 0.0, K(0.0), br == BR_N ? K(0.0) : S->alpha * S->mu);
  for (long j = 0; j <= N; j++) {
    const v4 s = SQRT(MIN(MAX(a2[j], K(0.0)), K(1.0)));
    v4 mu = mu0, tr = S->tr;
    tr = SEL(S->place > 0.0 & r[j] < S->place, K(INFINITY), tr);
    if (br == BR_Y || br == BR_T || br == BR_Q) mu = SEL((i4)brk[j], K(0.0), mu);
    if (br == BR_T) tr = tr * MAX(s, K(1e-12));
    if (br == BR_Q) mu = mu * s * s;
    if (br == BR_H14) tr = tr / MAX(s, K(1e-12));
    S->mu_f[j] = mu; S->tr_f[j] = tr;
  }
  for (long i = 0; i < N; i++) {
    if (br == BR_I) {
      const v4 s1 = SQRT(MIN(MAX(a2[i + 1], K(0.0)), K(1.0))), s0 = SQRT(MIN(MAX(a2[i], K(0.0)), K(1.0)));
      S->inert[i] = 0.5 * (s1 + s0);
    } else S->inert[i] = K(1.0);
  }
}

/* sum of 0.5 mu (f (C0 + C2 + C3) - 3) w, w the cell halves, for the given mu per face */
AI v4 elastic(const cst *S, const v4 *mu)
{
  const long N = S->N;
  v4 E = K(0.0);
  for (long j = 0; j <= N; j++) {
    const v4 f = CBRTI(DET(S->C0[j], S->C1[j], S->C2[j], S->C3[j]));
    v4 w = K(0.0);
    if (j > 0) w = w + 0.5 * (S->r[j] * S->r[j] - S->r[j - 1] * S->r[j - 1]) / 2.0;
    if (j < N) w = w + 0.5 * (S->r[j + 1] * S->r[j + 1] - S->r[j] * S->r[j]) / 2.0;
    E += (0.5 * mu[j] * (f * (S->C0[j] + S->C2[j] + S->C3[j]) - 3.0)) * w;
  }
  return E;
}

AI v4 swirl(cst *S)
{
  geometry_c(S, S->r, S->l);
  v4 s = K(0.0);
  for (long i = 0; i < S->N; i++) s += S->m[i] * S->l[i] * S->l[i] * S->X[i];
  return 0.5 * s;
}

AI void c_relax(cst *S, v4 h)
{
  const long N = S->N;
  const v4 E = elastic(S, S->mu_f);
  for (long j = 0; j <= N; j++) {
    const v4 f = EXP(-h / S->tr_f[j]);
    S->C0[j] = 1.0 + (S->C0[j] - 1.0) * f; S->C2[j] = 1.0 + (S->C2[j] - 1.0) * f; S->C3[j] = 1.0 + (S->C3[j] - 1.0) * f; S->C1[j] = S->C1[j] * f;
  }
  if (S->broken == BR_Y || S->broken == BR_T || S->broken == BR_Q)
    for (long j = 0; j <= N; j++) {
      const i4 b = (i4)S->brk[j];
      S->C0[j] = SEL(b, K(1.0), S->C0[j]); S->C1[j] = SEL(b, K(0.0), S->C1[j]); S->C2[j] = SEL(b, K(1.0), S->C2[j]); S->C3[j] = SEL(b, K(1.0), S->C3[j]);
    }
  S->lost += E - elastic(S, S->mu_f);
}

/* law N: swirl torque from eta = rho alpha_s alpha t_r, two-stage L-stable, tridiagonal */
AI void c_viscous(cst *S, v4 h)
{
  const long N = S->N;
  geometry_c(S, S->r, S->l);
  const v4 *A = S->A, *X = S->X;
  v4 *lo = S->w3, *di = S->w4, *up = S->w5, *mm = S->w6, *cc = S->w7, *rr = S->w8, *k1 = S->kk[0], *k2 = S->kk[1], *eta = S->srr;
  const double G = 1.0 - 1.0 / sqrt(2.0);
  v4 *Es0v = S->w1;
  const v4 Es = swirl(S);
  (void)Es0v;
  for (long j = 0; j <= N; j++) {
    const v4 rho_l = j > 0 ? S->m[j - 1] / A[j - 1] : K(0.0), rho_r = j < N ? S->m[j] / A[j] : K(0.0);
    const v4 rf = (j > 0 && j < N) ? 0.5 * (rho_r + rho_l) : (j == 0 ? rho_r : rho_l);
    eta[j] = rf * SQRT(MIN(MAX(S->a2[j], K(0.0)), K(1.0))) * S->alpha * S->tr;
  }
  v4 *kf = S->P;
  for (long j = 1; j < N; j++) kf[j] = -2.0 * eta[j] / (X[j] - X[j - 1]);               /* k[j-1] of the numpy */
  for (long j = 0; j < N; j++) { lo[j] = K(0.0); di[j] = K(0.0); up[j] = K(0.0); }
  for (long j = 1; j < N; j++) lo[j] = -kf[j] * X[j - 1] / S->m[j];
  for (long j = 0; j < N - 1; j++) up[j] = -kf[j + 1] * X[j + 1] / S->m[j];
  for (long j = 1; j < N; j++) di[j] += kf[j] * X[j] / S->m[j];
  for (long j = 0; j < N - 1; j++) di[j] += kf[j + 1] * X[j] / S->m[j];
  mm[0] = 1.0 - G * h * di[0];
  cc[0] = (-G * h * up[0]) / mm[0];
  for (long j = 1; j < N; j++) {
    const v4 sub = -G * h * lo[j], dg = 1.0 - G * h * di[j];
    mm[j] = dg - sub * cc[j - 1];
    cc[j] = j < N - 1 ? (-G * h * up[j]) / mm[j] : K(0.0);
  }
  v4 *L = S->l;
  for (int pass = 0; pass < 2; pass++) {
    v4 *sol = pass ? k2 : k1;
    for (long j = 0; j < N; j++) {
      const v4 Lj = pass ? L[j] + (1.0 - G) * h * k1[j] : L[j];
      v4 f = di[j] * Lj;
      if (j > 0) f = f + lo[j] * (pass ? L[j - 1] + (1.0 - G) * h * k1[j - 1] : L[j - 1]);
      if (j < N - 1) f = f + up[j] * (pass ? L[j + 1] + (1.0 - G) * h * k1[j + 1] : L[j + 1]);
      rr[j] = f;
    }
    rr[0] = rr[0] / mm[0];
    for (long j = 1; j < N; j++) rr[j] = (rr[j] - (-G * h * lo[j]) * rr[j - 1]) / mm[j];
    for (long j = N - 1; j >= 0; j--) sol[j] = j == N - 1 ? rr[j] : rr[j] - cc[j] * sol[j + 1];
  }
  for (long j = 0; j < N; j++) L[j] = L[j] + h * ((1.0 - G) * k1[j] + G * k2[j]);
  S->lost += Es - swirl(S);
}

AI v4 dt_c(cst *S, double cfl)
{
  const long N = S->N;
  v4 h = K(1e300);
  const v4 cmu = SQRT(S->alpha * S->mu * 3.0);
  for (long i = 0; i < N; i++) {
    const v4 A = 0.5 * (S->r[i + 1] * S->r[i + 1] - S->r[i] * S->r[i]);
    const v4 rho = S->m[i] / A;
    const v4 cs = SQRT(sound2(S, rho));
    const v4 dv = ABS(S->v[i + 1] - S->v[i]);
    h = MIN(h, (S->r[i + 1] - S->r[i]) / (cs + 4.0 * S->cq * dv + cmu + 1e-12));
  }
  /* Run.dt: the step cap is dtmax t_r (dtmax = 0.25 since core1d.py d9985c6) where t_r is finite, none where it is not */
  const v4 hh = cfl * h;
  return SEL((S->tr - S->tr) == 0.0, MIN(hh, 0.25 * S->tr), hh);
}

/* one step of each lane by at most hmax (0: leave alone); the lane's t advances by the step it took */
AI void step_c(cst *S, v4 hmax, i4 *bad)
{
  const long N = S->N;
  { TIC(); coefficients(S, 1); TOC(0); }
  v4 h;
  { TIC(); h = MIN(dt_c(S, 0.4), hmax); TOC(1); }
  h = SEL(hmax <= 0.0, K(0.0), h);
  { TIC(); c_relax(S, h / 2.0); TOC(2); }
  if (S->broken == BR_N) c_viscous(S, h / 2.0);
  /* the state as arrays: r, v, l, C0, C1, C2, C3 */
  v4 *cur[7] = {S->r, S->v, S->l, S->C0, S->C1, S->C2, S->C3};
  const long len[7] = {N + 1, N + 1, N, N + 1, N + 1, N + 1, N + 1};
  for (int c = 0; c < 7; c++) for (long j = 0; j < len[c]; j++) S->y0[c][j] = cur[c][j];
  v4 p1[3], p2[3], p3[3];
  v4 *ya = (v4 *)0;
  (void)ya;
  /* stage 1: k1 = f(y0); y1 = y0 + h k1 */
  { TIC(); rhs(S, S->y0[0], S->y0[1], S->y0[2], S->y0[3], S->y0[4], S->y0[5], S->y0[6], S->kk, p1); TOC(3); }
  for (int c = 0; c < 7; c++) for (long j = 0; j < len[c]; j++) S->ya[c][j] = S->y0[c][j] + h * S->kk[c][j];
  /* stage 2: k2 = f(y1); y2 = 0.75 y0 + 0.25 (y1 + h k2) */
  { TIC(); rhs(S, S->ya[0], S->ya[1], S->ya[2], S->ya[3], S->ya[4], S->ya[5], S->ya[6], S->kk, p2); TOC(3); }
  for (int c = 0; c < 7; c++) for (long j = 0; j < len[c]; j++) S->ya[c][j] = 0.75 * S->y0[c][j] + 0.25 * (S->ya[c][j] + h * S->kk[c][j]);
  /* stage 3: k3 = f(y2); y3 = y0/3 + 2/3 (y2 + h k3) */
  { TIC(); rhs(S, S->ya[0], S->ya[1], S->ya[2], S->ya[3], S->ya[4], S->ya[5], S->ya[6], S->kk, p3); TOC(3); }
  for (int c = 0; c < 7; c++) for (long j = 0; j < len[c]; j++) cur[c][j] = S->y0[c][j] / 3.0 + 2.0 / 3.0 * (S->ya[c][j] + h * S->kk[c][j]);
  const v4 pw0 = h * (p1[0] / 6.0 + p2[0] / 6.0 + 2.0 * p3[0] / 3.0), pw1 = h * (p1[1] / 6.0 + p2[1] / 6.0 + 2.0 * p3[1] / 3.0), pw2 = h * (p1[2] / 6.0 + p2[2] / 6.0 + 2.0 * p3[2] / 3.0);
  S->wout += pw0; S->tout += pw1; S->lostq += pw2;
  if (S->broken == BR_N) c_viscous(S, h / 2.0);
  S->t += h; S->steps += SEL(h > 0.0, K(1.0), K(0.0));
  { TIC(); coefficients(S, 1); TOC(0); }
  { TIC(); c_relax(S, h / 2.0); TOC(2); }
  i4 b = (i4){0, 0, 0, 0};
  for (long j = 0; j <= N; j++) b |= ((S->v[j] - S->v[j]) != 0.0);
  for (long j = 0; j < N; j++) b |= ((S->l[j] - S->l[j]) != 0.0);
  b |= ~(S->r[0] > 0.0);
  *bad = b;
}

/* books() and look() fields of lane l, into rec[base .. base + 17] (t, a, G, u_wall, rho_wall, r_broken, n_broken, voids, J, books, lost, lostq, E_radial,
   E_swirl, E_internal, E_elastic, E_outer, E_total); needs a current brk (the last coefficients(update)) and the elastic of the current state */
AI void books(cst *S, double out[18], int l, v4 *Eel_cache)
{
  const long N = S->N;
  geometry_c(S, S->r, S->l);
  coefficients(S, 0);                                                   /* mu of the state as it is now, without touching the run */
  const v4 Eel = elastic(S, S->mu_f);
  (void)Eel_cache;
  v4 rad = K(0.0), sw = K(0.0), inter = K(0.0), J = K(0.0), nb = K(0.0), voids = K(0.0);
  for (long j = 0; j <= N; j++) {
    v4 M = K(0.0);
    if (j > 0) M = M + 0.5 * S->m[j - 1];
    if (j < N) M = M + 0.5 * S->m[j];
    rad += M * S->v[j] * S->v[j];
  }
  for (long i = 0; i < N; i++) {
    const v4 rho = S->m[i] / S->A[i];
    sw += S->m[i] * S->l[i] * S->l[i] * S->X[i];
    inter += S->m[i] * energy(S, rho);
    J += S->m[i] * S->l[i];
  }
  const double rho0 = (S->m[0] / S->A[0])[l];
  double rb = 0.0, nbr = 0.0, nv = 0.0;
  for (long j = 0; j <= N; j++) if (((i4)S->brk[j])[l]) { rb = S->r[j][l]; nbr += 1.0; }
  for (long i = 1; i < N; i++) if (sound2(S, S->m[i] / S->A[i])[l] == 0.0) nv += 1.0;
  (void)nb; (void)voids;
  const double radial = 0.5 * rad[l], swirl_ = 0.5 * sw[l], internal = inter[l], el = Eel[l], outer = S->Pout[l] * 0.5 * S->r[N][l] * S->r[N][l];
  const double total = radial + swirl_ + internal + el + outer;
  out[0] = S->t[l]; out[1] = S->r[0][l]; out[2] = S->l[0][l] / S->G0[l]; out[3] = S->l[0][l] / S->r[0][l]; out[4] = rho0; out[5] = rb; out[6] = nbr; out[7] = nv; out[8] = J[l];
  out[9] = (total + S->lost[l] + S->lostq[l] + S->tout[l] - S->E0[l]) / S->Es0[l];
  out[10] = S->lost[l]; out[11] = S->lostq[l]; out[12] = radial; out[13] = swirl_; out[14] = internal; out[15] = el; out[16] = outer; out[17] = total;
}
#endif
