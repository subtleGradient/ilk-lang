/* _crun.h: column crun's run loop: shatter/sweep1d.py's work() for B runs, four lanes at a time, each lane taking the next run when it finishes. */
#ifndef AMTLINE_CRUN_H
#define AMTLINE_CRUN_H
#include "_core.h"

AI double s_log(double x) { return LOG(K(x))[0]; }
AI double s_exp(double x) { return EXP(K(x))[0]; }
AI long st_size(long N) { return 16 + 7 * (N + 1) + 2 * N; }

/* sets lane l of the arrays from a flat double vector (the layout of hooks.py's c_pack) and back */
AI void unpack(cst *S, int l, const double *x)
{
  const long N = S->N;
  S->t[l] = x[0]; S->steps[l] = x[1]; S->lost[l] = x[2]; S->lostq[l] = x[3]; S->wout[l] = x[4]; S->tout[l] = x[5]; S->Pout[l] = x[6]; S->uw[l] = x[7]; S->G0[l] = x[8];
  S->E0[l] = x[9]; S->Es0[l] = x[10]; S->E0n[l] = x[11]; S->J0n[l] = x[12];
  const double *p = x + 16;
  v4 *arr[9] = {S->r, S->v, S->last, S->C0, S->C1, S->C2, S->C3, S->l, S->m};
  const long len[9] = {N + 1, N + 1, N + 1, N + 1, N + 1, N + 1, N + 1, N, N};
  for (int a = 0; a < 9; a++) { for (long j = 0; j < len[a]; j++) arr[a][j][l] = p[j]; p += len[a]; }
}

AI void pack(const cst *S, int l, double *x, double dead, double nrec)
{
  const long N = S->N;
  if (dead == 1.0) {                                   /* a blown-up run's state is not defined: only where it stopped */
    memset(x, 0, sizeof(double) * st_size(N));
    x[0] = S->t[l]; x[1] = S->steps[l]; x[13] = dead; x[14] = nrec;
    return;
  }
  x[0] = S->t[l]; x[1] = S->steps[l]; x[2] = S->lost[l]; x[3] = S->lostq[l]; x[4] = S->wout[l]; x[5] = S->tout[l]; x[6] = S->Pout[l]; x[7] = S->uw[l]; x[8] = S->G0[l];
  x[9] = S->E0[l]; x[10] = S->Es0[l]; x[11] = S->E0n[l]; x[12] = S->J0n[l]; x[13] = dead; x[14] = nrec; x[15] = 0.0;
  double *p = x + 16;
  const v4 *arr[9] = {S->r, S->v, S->last, S->C0, S->C1, S->C2, S->C3, S->l, S->m};
  const long len[9] = {N + 1, N + 1, N + 1, N + 1, N + 1, N + 1, N + 1, N, N};
  for (int a = 0; a < 9; a++) { for (long j = 0; j < len[a]; j++) p[j] = arr[a][j][l]; p += len[a]; }
}

AI void near_lane(cst *S, int l, double R, double *E, double *J)
{
  double e = 0.0, jj = 0.0;
  for (long i = 0; i < S->N; i++) {
    const double r0 = S->r[i][l], r1 = S->r[i + 1][l];
    const double rc = __builtin_sqrt((r1 * r1 + r0 * r0) / 2.0);
    if (rc <= R) {
      const double X = s_log(r1 / r0) / (0.5 * (r1 * r1 - r0 * r0));
      e += S->m[i][l] * S->l[i][l] * S->l[i][l] * X;
      jj += S->m[i][l] * S->l[i][l];
    }
  }
  *E = 0.5 * e; *J = jj;
}

AI void record(cst *S, int l, int32_t *rec, long base, double o[18])
{
  double e, j;
  books(S, o, l, NULL);
  near_lane(S, l, 5.0 * S->a0[l], &e, &j);
  const double q[NC] = {o[0], o[1], o[2], o[3], o[4], o[5], o[6], o[7], o[8], o[9], o[10], o[11], o[12], o[13], o[14], o[15], o[16], o[17],
                        S->E0n[l] != 0.0 ? e / S->E0n[l] : 0.0, S->J0n[l] != 0.0 ? j / S->J0n[l] : 0.0, 0, 0, 0, 0};
  for (int f = 0; f < NC; f++) memcpy(rec + 2 * (base + f), &q[f], 8);
}

AI void crun_body(int32_t *rec, int32_t *st, const double *pcv, const double *law, const double *alp, const double *cl, const double *geo, const double *ro, const double *tmarks, long B, long N, long n0, long R,
                  long press, long load, long test, long broken, long mzero, long fresh, long maxsteps)
{
  const long W1 = N + 1, SZ = st_size(N);
  /* arrays: 9 state, 2 flags, 13 scratch, 21 for the three RK sets, 8 for the viscous solve: all [N + 1] cells of a vector */
  const long NARR = 9 + 2 + 13 + 21 + 8;
  const size_t bytes = (sizeof(v4) * (NARR * W1 + 8) + 63) / 64 * 64;
  v4 *mem = (v4 *)aligned_alloc(64, bytes);
  if (!mem) return;
  memset(mem, 0, bytes);
  cst S;
  memset(&S, 0, sizeof S);
  S.N = N; S.press = (int)press; S.load = (int)load; S.test = (int)test; S.broken = (int)broken;
  v4 *p = mem;
#define TAKE(x) do { x = p; p += W1; } while (0)
  TAKE(S.r); TAKE(S.v); TAKE(S.last); TAKE(S.C0); TAKE(S.C1); TAKE(S.C2); TAKE(S.C3); TAKE(S.l); TAKE(S.m);
  TAKE(S.brk); TAKE(S.a2);
  TAKE(S.A); TAKE(S.X); TAKE(S.g); TAKE(S.P); TAKE(S.q); TAKE(S.srr); TAKE(S.srp); TAKE(S.spp); TAKE(S.mu_f); TAKE(S.tr_f); TAKE(S.inert); TAKE(S.now); TAKE(S.lastn);
  for (int c = 0; c < 7; c++) TAKE(S.y0[c]);
  for (int c = 0; c < 7; c++) TAKE(S.ya[c]);
  for (int c = 0; c < 7; c++) TAKE(S.kk[c]);
  TAKE(S.w1); TAKE(S.w2); TAKE(S.w3); TAKE(S.w4); TAKE(S.w5); TAKE(S.w6); TAKE(S.w7); TAKE(S.w8);
#undef TAKE
  long rb[VL], nrec[VL], imark[VL], dead[VL], next = 0;
  double tol[VL], tt[VL];
  int act[VL], pend[VL];
  double deadin[VL];
  for (int l = 0; l < VL; l++) { deadin[l] = 0.0; rb[l] = -1; act[l] = pend[l] = 0; nrec[l] = imark[l] = dead[l] = 0; tol[l] = tt[l] = 0.0; }

#define LAW(l, b)                                                                                                                                         \
  do {                                                                                                                                                    \
    const double *Lw = law + 7 * (b), *Gg = geo + 2 * (b);                                                                                                \
    S.pc[l] = pcv[b]; S.de[l] = Lw[0]; S.tk[l] = Lw[1]; S.heal[l] = Lw[2]; S.tr[l] = Lw[3]; S.place[l] = Lw[4]; S.mu[l] = Lw[5]; S.alpha[l] = alp[b]; \
    S.cq[l] = Lw[6]; S.cl[l] = cl[b]; S.a0[l] = Gg[0]; S.mz[l] = (double)mzero;                                                                                  \
  } while (0)

#define START_LANE(l)                                                                                                                                     \
  do {                                                                                                                                                    \
    if (next >= B) { rb[l] = -1; act[l] = 0; break; }                                                                                                     \
    const long b = next++;                                                                                                                                \
    rb[l] = b; pend[l] = 1; dead[l] = 0; nrec[l] = 0; imark[l] = 1;                                                                                       \
    memset(rec + 2 * b * (R + 1) * NC, 0, sizeof(int32_t) * 2 * (R + 1) * NC);                                                                           \
    LAW(l, b);                                                                                                                                            \
    deadin[l] = 0.0;                                                                                                                                      \
    if (!fresh) { unpack(&S, l, (const double *)(st + 2 * b * SZ)); deadin[l] = ((const double *)(st + 2 * b * SZ))[13]; }                                 \
    else {                                                                                                                                                \
      const double a0 = geo[2 * b], gf = geo[2 * b + 1], rout = ro[b], pc = S.pc[l];                                                              \
      const double uw = press == 0 ? __builtin_sqrt(2.0 * EXPM1(pc)) : press == 1 ? __builtin_sqrt(-2.0 * s_log(1.0 - pc)) : __builtin_sqrt(2.0 * pc / (1.0 - pc)); \
      const double G0 = a0 * uw, h = a0 / (double)n0;                                                                                                     \
      double lo = 1e-9, hi = 1.0, k = 0.0;                                                                                                                \
      for (int it = 0; it < 200; it++) {                                                                                                                  \
        k = (lo + hi) / 2.0;                                                                                                                              \
        const double kn = k * (double)N;                                                                                                                  \
        const double v = h * EXPM1(kn < 700.0 ? kn : 700.0) / EXPM1(k);                                                                                  \
        if (v < (rout - 1.0) * a0) lo = k; else hi = k;                                                                                                   \
      }                                                                                                                                                   \
      const double den = EXPM1(k);                                                                                                                        \
      for (long i = 0; i <= N; i++) S.r[i][l] = a0 + h * EXPM1(k * (double)i) / den;                                                                      \
      double rho_last = 1.0;                                                                                                                              \
      for (long i = 0; i < N; i++) {                                                                                                                      \
        const double r0 = S.r[i][l], r1 = S.r[i + 1][l];                                                                                                  \
        const double u = G0 / __builtin_sqrt((r1 * r1 + r0 * r0) / 2.0);                                                                                  \
        double rho;                                                                                                                                       \
        if (press == 0) { rho = 1.0 / (1.0 + u * u / 2.0); rho = rho > s_exp(-pc) ? rho : 0.0; }                                                          \
        else if (press == 1) { rho = s_exp(-u * u / 2.0); rho = rho > 1.0 - pc ? rho : 0.0; }                                                             \
        else { const double n = 1.0 / pc, x = 1.0 - (n - 1.0) / (pc * n) * u * u / 2.0; rho = x > 0.0 ? s_exp(s_log(x) * (1.0 / (n - 1.0))) : 0.0; }       \
        rho = rho > 1e-12 ? rho : 1e-12;                                                                                                                  \
        S.m[i][l] = rho * 0.5 * (r1 * r1 - r0 * r0);                                                                                                      \
        S.l[i][l] = G0 * gf;                                                                                                                              \
        rho_last = rho;                                                                                                                                   \
      }                                                                                                                                                   \
      for (long j = 0; j <= N; j++) { S.v[j][l] = 0.0; S.C0[j][l] = 1.0; S.C1[j][l] = 0.0; S.C2[j][l] = 1.0; S.C3[j][l] = 1.0; S.last[j][l] = -1e300; S.brk[j][l] = 0.0; }  \
      S.t[l] = 0.0; S.steps[l] = 0.0; S.lost[l] = 0.0; S.lostq[l] = 0.0; S.wout[l] = 0.0; S.tout[l] = 0.0; S.uw[l] = uw; S.G0[l] = G0;                      \
      S.Pout[l] = pressure(&S, K(rho_last))[l];                                                                                                           \
      double o[18];                                                                                                                                       \
      books(&S, o, l, NULL);                                                                                                                              \
      S.E0[l] = o[17]; S.Es0[l] = o[13] > 1e-300 ? o[13] : 1e-300;                                                                                        \
      { double ne, nj; near_lane(&S, l, 5.0 * a0, &ne, &nj); S.E0n[l] = ne; S.J0n[l] = nj; }                                                              \
    }                                                                                                                                                     \
    tol[l] = 1e-12 * (2.0 * PI * S.a0[l] / S.uw[l]);                                                                                                      \
    act[l] = R >= 2 && deadin[l] == 0.0;                                                                                                                  \
    tt[l] = R >= 2 ? (double)tmarks[b * R + 1] : 0.0;                                                                                                     \
  } while (0)

#define FINISH_LANE(l, code)                                                                                                                              \
  do {                                                                                                                                                    \
    const long b = rb[l];                                                                                                                                 \
    const long base = (b * (R + 1) + R) * NC;                                                                                                             \
    for (int f = 0; f < NC; f++) { const double z = 0.0; memcpy(rec + 2 * (base + f), &z, 8); }                                                           \
    const double tr0[4] = {S.steps[l], (double)(code), (double)nrec[l], S.t[l]};                                                                          \
    for (int f = 0; f < 4; f++) memcpy(rec + 2 * (base + f), &tr0[f], 8);                                                                                 \
    pack(&S, l, (double *)(st + 2 * b * SZ), (double)(code), (double)nrec[l]);                                                                            \
    rb[l] = -1; act[l] = 0;                                                                                                                               \
  } while (0)

  for (int l = 0; l < VL; l++) START_LANE(l);
  for (int l = 0; l < VL; l++)                                  /* a lane left without a run keeps lane 0's data, finite, and never steps */
    if (rb[l] < 0 && B > 0) {
      v4 *src[9] = {S.r, S.v, S.last, S.C0, S.C1, S.C2, S.C3, S.l, S.m};
      for (int a = 0; a < 9; a++) for (long j = 0; j <= N; j++) src[a][j][l] = src[a][j][0];
      S.pc[l] = S.pc[0]; S.de[l] = S.de[0]; S.tk[l] = S.tk[0]; S.heal[l] = S.heal[0]; S.tr[l] = S.tr[0]; S.place[l] = S.place[0]; S.mu[l] = S.mu[0]; S.alpha[l] = S.alpha[0];
      S.cq[l] = S.cq[0]; S.cl[l] = S.cl[0]; S.a0[l] = S.a0[0]; S.mz[l] = S.mz[0]; S.Pout[l] = S.Pout[0]; S.uw[l] = S.uw[0]; S.G0[l] = S.G0[0]; S.E0[l] = S.E0[0]; S.Es0[l] = S.Es0[0];
      S.E0n[l] = S.E0n[0]; S.J0n[l] = S.J0n[0]; S.t[l] = S.t[0];
    }
  for (;;) {
    /* lanes just started: the first record of a fresh run, then any marks already reached */
    int again;
    do {
      again = 0;
      for (int l = 0; l < VL; l++) {
        if (!pend[l]) continue;
        pend[l] = 0;
        if (fresh) { double o[18]; record(&S, l, rec, rb[l] * (R + 1) * NC, o); nrec[l] = 1; }
        if (!act[l]) { FINISH_LANE(l, deadin[l]); START_LANE(l); again = 1; }
      }
    } while (again);
    int any = 0;
    for (int l = 0; l < VL; l++) any |= act[l];
    if (!any) break;
    v4 hmax;
    for (int l = 0; l < VL; l++) hmax[l] = act[l] ? tt[l] - S.t[l] : 0.0;
    i4 bad;
    step_c(&S, hmax, &bad);
    for (int l = 0; l < VL; l++) {
      if (!act[l]) continue;
      if (bad[l]) { FINISH_LANE(l, 1); START_LANE(l); continue; }
      int stop = S.r[0][l] < 1e-2 * S.a0[l], limit = !stop && S.steps[l] > (double)maxsteps;
      for (;;) {                                                /* marks reached or a reason to stop: record, check, and go on to the next mark */
        if (!(stop || limit || S.t[l] >= tt[l] - tol[l])) break;
        const long b = rb[l], i = imark[l];
        double o[18];
        record(&S, l, rec, (b * (R + 1) + i) * NC, o);
        nrec[l] = i + 1;
        int code = 0;
        if (limit) code = 5;
        else if (S.r[0][l] < 1e-2 * S.a0[l]) code = 2;
        else if (S.mz[l] == 0.0 && o[2] < 0.5) code = 3;
        else if ((o[9] < 0 ? -o[9] : o[9]) > 0.01) code = 4;
        if (code) { FINISH_LANE(l, code); START_LANE(l); break; }
        imark[l] = i + 1;
        if (imark[l] >= R) { FINISH_LANE(l, 0); START_LANE(l); break; }
        tt[l] = (double)tmarks[b * R + imark[l]];
        stop = limit = 0;
      }
    }
  }
  free(mem);
}
#undef START_LANE
#undef FINISH_LANE
#undef LAW
#endif
