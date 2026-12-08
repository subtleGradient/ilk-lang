/* m04core: the vector part, a template. Include it after defining
 *   ILK_VW    lanes per vector (2: NEON / SSE2; 4: AVX2)
 *   ILK_F(x)  the instantiation's name for x
 *   ILK_ATTR  a function attribute (the target ISA), or empty
 * (common.ilk's names: include its _vexp2.h or _vexp4.h first, for the vector types, exp, load, store, dot).
 * GNU C vector extensions; built with -ffp-contract=off.
 *
 * Where it differs from the Python (same sums, different arrangement):
 *   - cofactors are used in the singular-vector basis; no cofactor tensor of order three is ever formed whole;
 *   - packet pairs with the same bra and ket (position, width) share one "pair point". The four-centre integrals
 *     and the three-body Gaussians are computed once per unordered pair of points (protons and neutrons share
 *     them when their packets coincide);
 *   - the like-particle terms use the (i,k) <-> (j,l) symmetry;
 *   - Gaussian sums are contracted with their weight vectors before use;
 *   - the Gordon term is two weighted exponential sums per pair of points: (m x u).(m x v) is expanded as
 *     (m.m)(u.v) - (m.v)(u.m), so no quadrature node needs a cross product.
 */
#include "_m04.h"

#define VD ILK_F(vd)
#define VI ILK_F(vi)
#define M04_INL static inline __attribute__((always_inline)) ILK_ATTR
#define M04_FN static __attribute__((noinline)) ILK_ATTR
#define M04_PAD(n) ((((n) + ILK_VW - 1) / ILK_VW) * ILK_VW)

/* sin and cos. x = k pi/2 + r, |r| <= pi/4, with the fdlibm minimax polynomials; libm beyond |x| = 1e5. */
M04_INL void ILK_F(sincos)(VD x, VD *sn, VD *cs) {
    const double shift = 6755399441055744.0, invpio2 = 6.36619772367581382433e-01;
    const double pio2_1 = 1.57079632673412561417e+00, pio2_1t = 6.07710050650619224932e-11;
    const VD shv = ILK_F(set1)(shift);
    VD t = x * invpio2 + shift;
    VD kd = t - shift;
    VI q = ((VI)t - (VI)shv) & 3;
    VD r = (x - kd * pio2_1) - kd * pio2_1t;
    VD z = r * r;
    VD ps = -1.66666666666666324348e-01 +
            z * (8.33333333332248946124e-03 +
                 z * (-1.98412698298579493134e-04 +
                      z * (2.75573137070700676789e-06 +
                           z * (-2.50507602534068634195e-08 + z * 1.58969099521155010221e-10))));
    VD pc = 4.16666666666666019037e-02 +
            z * (-1.38888888888741095749e-03 +
                 z * (2.48015872894767294178e-05 +
                      z * (-2.75573143513906633035e-07 +
                           z * (2.08757232129817482790e-09 + z * -1.13596475577881948265e-11))));
    VD s = r + (r * z) * ps;
    VD hz = 0.5 * z;
    VD w = 1.0 - hz;
    VD c = w + (((1.0 - w) - hz) + z * (z * pc));
    VI swap = -(q & 1);
    VD a = (VD)(((VI)c & swap) | ((VI)s & ~swap));
    VD b = (VD)(((VI)s & swap) | ((VI)c & ~swap));
    *sn = (VD)((VI)a ^ ((q & 2) << 62));
    *cs = (VD)((VI)b ^ (((q + 1) & 2) << 62));
    VI big = (VI)((x > ILK_F(set1)(1e5)) | (x < ILK_F(set1)(-1e5)));
    int64_t any = 0;
    for (int l = 0; l < ILK_VW; l++) any |= big[l];
    if (__builtin_expect(any != 0, 0))
        for (int l = 0; l < ILK_VW; l++)
            if (big[l]) (*sn)[l] = sin(x[l]), (*cs)[l] = cos(x[l]);
}

/* sin then cos of n floats widened to double (column vsincos) */
static ILK_ATTR void ILK_F(sincos_array)(double *out, const float *x, long n) {
    for (long i = 0; i < n; i += ILK_VW) {
        VD v = ILK_F(set1)(0.0), s, c;
        for (int l = 0; l < ILK_VW && i + l < n; l++) v[l] = (double)x[i + l];
        ILK_F(sincos)(v, &s, &c);
        for (int l = 0; l < ILK_VW && i + l < n; l++) out[i + l] = s[l], out[n + i + l] = c[l];
    }
}

/* er + i ei = exp(-(d2r + i d2i) rate); `real` says d2i is zero */
M04_INL void ILK_F(cexp)(VD d2r, VD d2i, VD rate, int real, VD *er, VD *ei) {
    VD e = ILK_F(exp)(-(d2r * rate));
    if (real) {
        *er = e;
        *ei = ILK_F(set1)(0.0);
        return;
    }
    VD s, c;
    ILK_F(sincos)(-(d2i * rate), &s, &c);
    *er = e * c;
    *ei = e * s;
}

/* out[w] = sum_g W[w][g] exp(-dm2 rate[g]) for w in [0,nw), ng a multiple of the width */
M04_INL void ILK_F(expsum)(cd dm2, int real, int ng, const double *rate, const double *W, int stride, int nw,
                           cd *out) {
    double er[M04_MAXGAM] __attribute__((aligned(32))), ei[M04_MAXGAM] __attribute__((aligned(32)));
    VD xr = ILK_F(set1)(dm2.re), xi = ILK_F(set1)(dm2.im);
    for (int g = 0; g < ng; g += ILK_VW) {
        VD a, b;
        ILK_F(cexp)(xr, xi, ILK_F(load)(rate + g), real, &a, &b);
        ILK_F(store)(er + g, a);
        ILK_F(store)(ei + g, b);
    }
    for (int w = 0; w < nw; w++) {
        const double *v = W + (size_t)w * stride;
        out[w].re = ILK_F(dot)(v, er, ng);
        out[w].im = real ? 0.0 : ILK_F(dot)(v, ei, ng);
    }
}

/* sum (kr + i ki)(dr + i di) over n lanes */
M04_INL cd ILK_F(cdot)(const double *kr, const double *ki, const double *dr, const double *di, int n) {
    VD sr = ILK_F(set1)(0.0), si = sr;
    for (int q = 0; q < n; q += ILK_VW) {
        VD a = ILK_F(load)(kr + q), b = ILK_F(load)(ki + q), c = ILK_F(load)(dr + q), d = ILK_F(load)(di + q);
        sr += a * c - b * d;
        si += a * d + b * c;
    }
    return cmk(ILK_F(hsum)(sr), ILK_F(hsum)(si));
}

static int ILK_F(allreal)(const m04_job *j) {
    const double *z[4] = {j->zp_u, j->zn_u, j->zp_v, j->zn_v};
    long n[4] = {j->np * 3, j->nn * 3, j->nrot * j->np * 3, j->nrot * j->nn * 3};
    for (int a = 0; a < 4; a++)
        for (long i = 0; i < n[a]; i++)
            if (z[a][2 * i + 1] != 0.0) return 0;
    return 1;
}

/* ================================================================ slater ==================================== */

typedef struct {
    int type, i, jj, k, l, x; /* type 0 pp, 1 nn, 2 pn; x: the exchange pair (pn) */
} ILK_F(quad);

typedef struct {
    const m04_job *job;
    m04_plan plan;
    int n_same, nq, real, need_c3;
    /* tables per class of sigma_a + sigma_b: rate[28], w[19][28], rate5[8], wls[3][8] */
    double *tj;
    /* three-body centre tables per class of the centre width: rate[5][nq], pref[5][nq] */
    double *t3;
    int *c3class; /* [npair] */
    ILK_F(quad) *quads;
    int *qstart; /* [npair+1] */
    size_t scratch;
    int64_t centres;
} ILK_F(slater_ctx);

#define M04_TJ (M04_NG + M04_NW28 * M04_NG + M04_NG5 + 3 * M04_NG5)

M04_FN void ILK_F(slater_rot)(void *vctx, long e, void *scratch) {
    ILK_F(slater_ctx) *c = (ILK_F(slater_ctx) *)vctx;
    const m04_job *j = c->job;
    const m04_plan *p = &c->plan;
    const int np = p->np, nn = p->nn, nq = c->nq, real = c->real;
    const int nsp[2] = {np, nn};

    char *sp_ = (char *)scratch;
#define M04_TAKE(T, name, count) \
    T *name = (T *)sp_;          \
    sp_ += ((sizeof(T) * (size_t)(count) + 63) / 64) * 64
    M04_TAKE(m04_points, pts, 1);
    M04_TAKE(m04_minors, mn, 2);
    M04_TAKE(cd, o_, 2 * M04_MAXN * M04_MAXN);
    M04_TAKE(cd, sg_, 2 * M04_MAXN * M04_MAXN * 3);
    M04_TAKE(cd, p2_, 2 * 4096);
    M04_TAKE(cd, J, (size_t)p->npair * M04_NW);
    M04_TAKE(double, qm, 6 * nq);
    M04_TAKE(double, Dr, 2 * 2 * nq);                      /* [species][re,im][nq] */
    M04_TAKE(double, Qd, 2 * M04_MAXN * M04_MAXN * 2 * nq); /* [species][ik][re,im][nq] */
    M04_TAKE(double, T3, 2 * (size_t)M04_MAXP2 * M04_MAXP2 * 2 * nq);
    M04_TAKE(double, K, 5 * 2 * nq);                       /* pp, nn, pn, hp, hn */
    M04_TAKE(cd, lam_, (size_t)M04_MAXP2 * M04_MAXP3 * 3);
    M04_TAKE(cd, rho_, (size_t)M04_MAXP2 * M04_MAXP3 * 3);
#undef M04_TAKE
    cd *o[2] = {o_, o_ + M04_MAXN * M04_MAXN};
    cd(*sg[2])[3] = {(cd(*)[3])sg_, (cd(*)[3])(sg_ + M04_MAXN * M04_MAXN * 3)};
    cd *p2[2] = {p2_, p2_ + 4096};

    m04_points_eval(p, j, e, pts);
    for (int q = 0; q < nq; q++)                           /* the three-body third points */
        for (int m = 0; m < 3; m++) {
            cd v = q < c->n_same ? pts->m[q][m] : cmk(0.0, 0.0);
            qm[2 * m * nq + q] = v.re;
            qm[(2 * m + 1) * nq + q] = v.im;
        }
    m04_spins(np, j->sp_u, j->sp_v, e, o[0], sg[0]);
    m04_spins(nn, j->sn_u, j->sn_v, e, o[1], sg[1]);
    for (int s = 0; s < 2; s++) {
        m04_minors_eval(p, pts, s, o[s], &mn[s]);
        m04_cof2(&mn[s], p2[s]);
    }
    const m04_minors *mp = &mn[0], *mm = &mn[1];
    const cd det_p = mp->det, det_n = mm->det;
    const double coul3 = j->x[0], hbar_c = j->x[1], M_P = j->x[2], M_N = j->x[3];
    const double *tab = j->tab; /* al5[5], betas[28], w28[19][28], wls[3][5], fits[3][5] */
    const double *fit = tab + 5 + 28 + M04_NW28 * 28 + 15;

    /* ---- kinetic energy */
    double m_tot = np * M_P + nn * M_N;
    cd kdot[2], pf[2][3], po[2][3], c2pp[2];
    for (int s = 0; s < 2; s++) {
        int n = nsp[s];
        cd raw[M04_MAXN * M04_MAXN], x[M04_MAXN * M04_MAXN], fu[M04_MAXN * M04_MAXN], fv[M04_MAXN * M04_MAXN];
        cd y[M04_MAXN * M04_MAXN], yf[M04_MAXN * M04_MAXN];
        m04_to_modes(n, mn[s].u, (const cd *)j->m[s], fu);
        m04_to_modes(n, mn[s].v, (const cd *)j->m[2 + s], fv);
        for (int i = 0; i < n; i++)
            for (int k = 0; k < n; k++) {
                int q = p->pt[s][s][i][k];
                double S = p->S[q];
                raw[i * n + k] = cmul(mn[s].braw[i * n + k], csub(cmk(3.0 / S, 0.0), cscl(pts->d2[q], 1.0 / (S * S))));
            }
        m04_tcong(n, mn[s].L, raw, mn[s].R, x);
        m04_symm(n, fu, x, fv, yf);
        kdot[s] = m04_c1_dot(&mn[s], yf);
        c2pp[s] = cmk(0.0, 0.0);
        for (int m = 0; m < 3; m++) {
            for (int i = 0; i < n; i++)
                for (int k = 0; k < n; k++) {
                    int q = p->pt[s][s][i][k];
                    raw[i * n + k] = cmul(cscl(cimul(pts->d[q][m]), 1.0 / p->S[q]), mn[s].braw[i * n + k]);
                }
            m04_tcong(n, mn[s].L, raw, mn[s].R, y);
            m04_symm(n, fu, y, fv, yf);
            po[s][m] = m04_c1_dot(&mn[s], y);
            pf[s][m] = m04_c1_dot(&mn[s], yf);
            cacc(&c2pp[s], m04_c2_dot(&mn[s], yf, y));
        }
    }
    double hc2 = hbar_c * hbar_c;
    cd cross_pn = {0.0, 0.0};
    for (int m = 0; m < 3; m++) cacc(&cross_pn, cmul(pf[0][m], po[1][m]));
    for (int m = 0; m < 3; m++) cacc(&cross_pn, cmul(po[0][m], pf[1][m]));
    cd inner = cadd(cadd(cmul(det_n, c2pp[0]), cmul(det_p, c2pp[1])), cross_pn);
    cd t_cov = csub(cadd(cscl(cmul(det_n, kdot[0]), hc2 * (1.0 / (2.0 * M_P) - 1.0 / (2.0 * m_tot))),
                         cscl(cmul(det_p, kdot[1]), hc2 * (1.0 / (2.0 * M_N) - 1.0 / (2.0 * m_tot)))),
                    cscl(inner, hc2 / (2.0 * m_tot)));

    /* ---- the four-centre integrals of every pair of points, contracted with their weights */
    for (int q = 0; q < p->npair; q++) {
        int a = p->pa[q], b = p->pb[q];
        const double *tj = c->tj + (size_t)p->sclass[q] * M04_TJ;
        cd dm2 = {0.0, 0.0};
        for (int m = 0; m < 3; m++) {
            cd d = csub(pts->m[a][m], pts->m[b][m]);
            cmac(&dm2, d, d);
        }
        cd ov = cmul(pts->ov[a], pts->ov[b]);
        cd *out = J + (size_t)q * M04_NW;
        ILK_F(expsum)(dm2, real, M04_NG, tj, tj + M04_NG, M04_NG, M04_NW28, out);
        const double *r5 = tj + M04_NG + M04_NW28 * M04_NG;
        ILK_F(expsum)(dm2, real, M04_NG5, r5, r5 + M04_NG5, M04_NG5, 3, out + M04_NW28);
        for (int w = 0; w < M04_NW; w++) out[w] = cmul(ov, out[w]);
    }

    /* ---- transition densities on the third points */
    memset(Dr, 0, sizeof(double) * 4 * nq);
    for (int s = 0; s < 2; s++) {
        int n = nsp[s];
        const m04_minors *m = &mn[s];
        double *dr = Dr + (size_t)s * 2 * nq;
        for (int r = 0; r < n; r++)
            for (int ss = 0; ss < n; ss++) {
                int q = p->pt[s][s][r][ss];
                cd v = cmul(m->braw[r * n + ss], m->c1[r * n + ss]);
                dr[q] += v.re, dr[nq + q] += v.im;
            }
        for (int i = 0; i < n; i++)
            for (int k = 0; k < n; k++) {
                double *qd = Qd + ((size_t)(s * M04_MAXN * M04_MAXN + i * n + k)) * 2 * nq;
                memset(qd, 0, sizeof(double) * 2 * nq);
                for (int r = 0; r < n; r++)
                    for (int ss = 0; ss < n; ss++) {
                        int q = p->pt[s][s][r][ss];
                        cd v = cmul(p2[s][((i * n + r) * n + k) * n + ss], m->braw[r * n + ss]);
                        qd[q] += v.re, qd[nq + q] += v.im;
                    }
            }
        if (!c->need_c3 || n < 3) continue;
        /* third-order cofactor with two packet pairs fixed:
         * P3[ij m; kl n] = sum_gd L[m,g] G[g,d] R[n,d], G summed over the mode triples that hold g and d */
        int tri[M04_MAXP3][3], rest[M04_MAXP3][3], nt = 0, pi_[M04_MAXN][M04_MAXN], np2 = 0;
        for (int a = 0; a < n; a++)
            for (int b = a + 1; b < n; b++) pi_[a][b] = np2++;
        double p3[M04_MAXP3];
        for (int a = 0; a < n; a++)
            for (int b = a + 1; b < n; b++)
                for (int d = b + 1; d < n; d++, nt++) {
                    tri[nt][0] = a, tri[nt][1] = b, tri[nt][2] = d;
                    rest[nt][0] = pi_[b][d], rest[nt][1] = pi_[a][d], rest[nt][2] = pi_[a][b];
                    double x = 1.0;
                    for (int r = 0; r < n; r++)
                        if (r != a && r != b && r != d) x *= m->s[r];
                    p3[nt] = x;
                }
        cd(*lam)[M04_MAXP3 * 3] = (cd(*)[M04_MAXP3 * 3])lam_, (*rho)[M04_MAXP3 * 3] = (cd(*)[M04_MAXP3 * 3])rho_;
        {
            int I = 0;
            for (int i = 0; i < n; i++)
                for (int jj = i + 1; jj < n; jj++, I++) {
                    cd l2[M04_MAXP2], r2_[M04_MAXP2];
                    int A = 0;
                    for (int a = 0; a < n; a++)
                        for (int b = a + 1; b < n; b++, A++) {
                            l2[A] = csub(cmul(m->L[i * n + a], m->L[jj * n + b]), cmul(m->L[i * n + b], m->L[jj * n + a]));
                            r2_[A] = csub(cmul(m->R[i * n + a], m->R[jj * n + b]), cmul(m->R[i * n + b], m->R[jj * n + a]));
                        }
                    for (int t = 0; t < nt; t++)
                        for (int g = 0; g < 3; g++) {
                            double sign = g == 1 ? -1.0 : 1.0;
                            lam[I][t * 3 + g] = cscl(l2[rest[t][g]], sign);
                            rho[I][t * 3 + g] = cmul(m->eta, cscl(r2_[rest[t][g]], sign * p3[t]));
                        }
                }
        }
        /* modes-by-packets in split, padded layout */
        enum { NL = M04_MAXN };
        double Rr[NL][NL] __attribute__((aligned(32))), Ri[NL][NL] __attribute__((aligned(32)));
        double Br[NL * NL], Bi[NL * NL];
        int nl = M04_PAD(n);
        for (int d = 0; d < n; d++)
            for (int k = 0; k < NL; k++) {
                Rr[d][k] = k < n ? m->R[k * n + d].re : 0.0;
                Ri[d][k] = k < n ? m->R[k * n + d].im : 0.0;
            }
        for (int q = 0; q < n * n; q++) Br[q] = m->braw[q].re, Bi[q] = m->braw[q].im;
        double *t3 = T3 + (size_t)s * M04_MAXP2 * M04_MAXP2 * 2 * nq;
        for (int I = 0; I < np2; I++)
            for (int Kp = 0; Kp < np2; Kp++) {
                cd G[NL][NL];
                memset(G, 0, sizeof G);
                for (int t = 0; t < nt; t++)
                    for (int g = 0; g < 3; g++) {
                        cd lv = lam[I][t * 3 + g];
                        cd *row = G[tri[t][g]];
                        const cd *rv = rho[Kp] + t * 3;
                        cmac(&row[tri[t][0]], lv, rv[0]);
                        cmac(&row[tri[t][1]], lv, rv[1]);
                        cmac(&row[tri[t][2]], lv, rv[2]);
                    }
                double *td = t3 + (size_t)(I * M04_MAXP2 + Kp) * 2 * nq;
                memset(td, 0, sizeof(double) * 2 * nq);
                /* H[g, n] = sum_d G[g,d] R[n,d], then P3[m,n] = sum_g L[m,g] H[g,n] */
                double Hr[NL][NL] __attribute__((aligned(32))), Hi[NL][NL] __attribute__((aligned(32)));
                for (int g = 0; g < n; g++) {
                    for (int w = 0; w < nl; w += ILK_VW) {
                        VD sr = ILK_F(set1)(0.0), si = sr;
                        for (int d = 0; d < n; d++) {
                            VD rr = ILK_F(load)(Rr[d] + w), ri = ILK_F(load)(Ri[d] + w);
                            double gr = G[g][d].re, gi = G[g][d].im;
                            sr += rr * gr - ri * gi;
                            si += ri * gr + rr * gi;
                        }
                        ILK_F(store)(Hr[g] + w, sr);
                        ILK_F(store)(Hi[g] + w, si);
                    }
                }
                for (int mm_ = 0; mm_ < n; mm_++) {
                    double Pr[NL] __attribute__((aligned(32))), Pi[NL] __attribute__((aligned(32)));
                    for (int w = 0; w < nl; w += ILK_VW) {
                        VD sr = ILK_F(set1)(0.0), si = sr;
                        for (int g = 0; g < n; g++) {
                            VD hr = ILK_F(load)(Hr[g] + w), hi = ILK_F(load)(Hi[g] + w);
                            double lr = m->L[mm_ * n + g].re, li = m->L[mm_ * n + g].im;
                            sr += hr * lr - hi * li;
                            si += hi * lr + hr * li;
                        }
                        ILK_F(store)(Pr + w, sr);
                        ILK_F(store)(Pi + w, si);
                    }
                    for (int k = 0; k < n; k++) {
                        int q = p->pt[s][s][mm_][k], at = mm_ * n + k;
                        td[q] += Pr[k] * Br[at] - Pi[k] * Bi[at];
                        td[nq + q] += Pr[k] * Bi[at] + Pi[k] * Br[at];
                    }
                }
            }
    }

    /* ---- the quadruples, grouped by their pair of points */
    cd vppc = {0, 0}, vppc3 = {0, 0}, vnn = {0, 0}, vnn3 = {0, 0}, v2b = {0, 0}, vsec = {0, 0}, vie = {0, 0};
    cd vls_like[2] = {{0, 0}, {0, 0}}, vls_pn = {0, 0}, vsame[2] = {{0, 0}, {0, 0}};
    for (int q = 0; q < p->npair; q++) {
        if (c->qstart[q] == c->qstart[q + 1]) continue;
        int a = p->pa[q], b = p->pb[q];
        /* three-body Gaussians from this centre to every third point */
        cd M[3];
        {
            double sa = p->sig[a], sb = p->sig[b];
            for (int m = 0; m < 3; m++)
                M[m] = cscl(cadd(cscl(pts->m[a][m], sb), cscl(pts->m[b][m], sa)), 1.0 / (sa + sb));
        }
        const double *t3 = c->t3 + (size_t)c->c3class[q] * 10 * nq;
        for (int w = 0; w < nq; w += ILK_VW) {
            VD d2r = ILK_F(set1)(0.0), d2i = d2r;
            for (int m = 0; m < 3; m++) {
                VD dr = ILK_F(set1)(M[m].re) - ILK_F(load)(qm + 2 * m * nq + w);
                VD di = ILK_F(set1)(M[m].im) - ILK_F(load)(qm + (2 * m + 1) * nq + w);
                d2r += dr * dr - di * di;
                d2i += 2.0 * (dr * di);
            }
            VD k0r = ILK_F(set1)(0.0), k0i = k0r, k1r = k0r, k1i = k0r, k2r = k0r, k2i = k0r;
            for (int g = 0; g < 5; g++) {
                VD er, ei;
                ILK_F(cexp)(d2r, d2i, ILK_F(load)(t3 + g * nq + w), real, &er, &ei);
                VD pr = ILK_F(load)(t3 + (5 + g) * nq + w);
                er *= pr;
                ei *= pr;
                k0r += er * fit[0 * 5 + g], k0i += ei * fit[0 * 5 + g];
                k1r += er * fit[1 * 5 + g], k1i += ei * fit[1 * 5 + g];
                k2r += er * fit[2 * 5 + g], k2i += ei * fit[2 * 5 + g];
            }
            ILK_F(store)(K + 0 * nq + w, k0r), ILK_F(store)(K + 1 * nq + w, k0i);
            ILK_F(store)(K + 2 * nq + w, k1r), ILK_F(store)(K + 3 * nq + w, k1i);
            ILK_F(store)(K + 4 * nq + w, k2r), ILK_F(store)(K + 5 * nq + w, k2i);
            ILK_F(store)(K + 6 * nq + w, 0.5 * (k0r + k2r)), ILK_F(store)(K + 7 * nq + w, 0.5 * (k0i + k2i));
            ILK_F(store)(K + 8 * nq + w, 0.5 * (k1r + k2r)), ILK_F(store)(K + 9 * nq + w, 0.5 * (k1i + k2i));
        }
        int have_w = 0;
        cd wpn[2]; /* [0]: pp centre with neutron density, [1]: nn centre with proton density */
        const cd *Jd = J + (size_t)q * M04_NW;
        cd dm[3], dg[3], dm2 = {0.0, 0.0};
        for (int m = 0; m < 3; m++) {
            dm[m] = csub(pts->m[a][m], pts->m[b][m]);
            dg[m] = csub(pts->g[a][m], pts->g[b][m]);
            cmac(&dm2, dm[m], dm[m]);
        }
        cd cr[3] = {csub(cmul(dm[1], dg[2]), cmul(dm[2], dg[1])), csub(cmul(dm[2], dg[0]), cmul(dm[0], dg[2])),
                    csub(cmul(dm[0], dg[1]), cmul(dm[1], dg[0]))};
        for (int u = c->qstart[q]; u < c->qstart[q + 1]; u++) {
            const ILK_F(quad) *z = &c->quads[u];
            int i = z->i, jj = z->jj, k = z->k, l = z->l;
            if (z->type < 2) {
                int s = z->type, n = nsp[s];
                /* dm and dg run from the (i,k) point to the (j,l) point; the pair is stored unordered, and
                 * the cross product does not depend on that order */
                if (!have_w) {
                    wpn[0] = ILK_F(cdot)(K + 4 * nq, K + 5 * nq, Dr + 2 * nq, Dr + 3 * nq, nq);
                    wpn[1] = ILK_F(cdot)(K + 4 * nq, K + 5 * nq, Dr, Dr + nq, nq);
                    have_w = 1;
                }
                cd oik = o[s][i * n + k], ojl = o[s][jj * n + l];
                const cd *si = sg[s][i * n + k], *sj = sg[s][jj * n + l];
                cd id = cmul(oik, ojl), sd = dot3(si, sj);
                cd pj1 = cscl(cadd(cscl(id, 3.0), sd), 0.25), pj0 = cscl(csub(id, sd), 0.25);
                cd c2 = p2[s][((i * n + jj) * n + k) * n + l];
                cd raw = cmul(s ? det_p : det_n, c2);
                cd two, op2, op3;
                if (s == 0) {
                    two = cadd(cmul(pj0, Jd[0]), cmul(pj1, Jd[1]));
                    cd coul = cmul(id, Jd[3]);
                    op2 = cadd(cmul(pj0, Jd[2]), cscl(coul, coul3));
                    op3 = cadd(cmul(pj0, Jd[2]), cscl(coul, 0.5 * coul3));
                    cmac(&vppc, raw, two);
                    cmac(&vppc3, cmul(c2, wpn[0]), op2);
                } else {
                    two = cadd(cmul(pj0, Jd[4]), cmul(pj1, Jd[5]));
                    op2 = op3 = cmul(pj0, Jd[6]);
                    cmac(&vnn, raw, two);
                    cmac(&vnn3, cmul(c2, wpn[1]), op2);
                }
                cd st[3];
                for (int m = 0; m < 3; m++) st[m] = cscl(cadd(cmul(si[m], ojl), cmul(oik, sj[m])), 0.5);
                cmac(&vls_like[s], raw, cmul(cimul(dot3(cr, st)), Jd[M04_NW28 + s]));
                if (c->need_c3 && n >= 3) {
                    int I = i * n - i * (i + 1) / 2 + (jj - i - 1);
                    int lo = k < l ? k : l, hi = k < l ? l : k;
                    int Kp = lo * n - lo * (lo + 1) / 2 + (hi - lo - 1);
                    const double *td = T3 + ((size_t)s * M04_MAXP2 * M04_MAXP2 + I * M04_MAXP2 + Kp) * 2 * nq;
                    cd t = ILK_F(cdot)(K + 2 * s * nq, K + (2 * s + 1) * nq, td, td + nq, nq);
                    if (k > l) t = cscl(t, -1.0);
                    cmac(&vsame[s], op3, t);
                }
            } else {
                const cd *Jx = J + (size_t)z->x * M04_NW;
                int xa = p->pt[0][1][i][l], xb = p->pt[1][0][jj][k];
                cd oik = o[0][i * np + k], ojl = o[1][jj * nn + l];
                const cd *si = sg[0][i * np + k], *sj = sg[1][jj * nn + l];
                cd id = cmul(oik, ojl), sd = dot3(si, sj);
                cd pj1 = cscl(cadd(cscl(id, 3.0), sd), 0.25), pj0 = cscl(csub(id, sd), 0.25);
                cd c1p = mp->c1[i * np + k], c1n = mm->c1[jj * nn + l];
                cd raw = cmul(c1p, c1n);
                cd dx[3], dx2 = {0.0, 0.0};
                for (int m = 0; m < 3; m++) {
                    dx[m] = csub(pts->m[xa][m], pts->m[xb][m]);
                    cmac(&dx2, dx[m], dx[m]);
                }
                cd qd = csub(cscl(cmul(dot3(dm, si), dot3(dm, sj)), 3.0), cmul(dm2, sd));
                cd qx = csub(cscl(cmul(dot3(dx, si), dot3(dx, sj)), 3.0), cmul(dx2, sd));
#define EV(w) cscl(cadd(Jd[w], Jx[w]), 0.5)
#define OD(w) cscl(csub(Jd[w], Jx[w]), 0.5)
                cd ten = cadd(cscl(cadd(cmul(qd, Jd[11]), cmul(qx, Jx[11])), 0.5),
                              cscl(csub(cmul(qd, Jd[12]), cmul(qx, Jx[12])), 0.5));
                cd two = cadd(cadd(cmul(pj1, cadd(EV(7), OD(8))), cmul(pj0, cadd(EV(9), OD(10)))), ten);
                cmac(&v2b, raw, two);
                cd hp = {0.0, 0.0}, hn = {0.0, 0.0};
                const double *qp = Qd + (size_t)(i * np + k) * 2 * nq;
                const double *qn = Qd + (size_t)(M04_MAXN * M04_MAXN + jj * nn + l) * 2 * nq;
                hp = ILK_F(cdot)(K + 6 * nq, K + 7 * nq, qp, qp + nq, nq);
                hn = ILK_F(cdot)(K + 8 * nq, K + 9 * nq, qn, qn + nq, nq);
                cd cof3 = cadd(cmul(hp, c1n), cmul(c1p, hn));
                cd cof4 = cmul(hp, hn);
                cmac(&vsec, cof3, cadd(cmul(pj1, EV(13)), cmul(pj0, EV(14))));
                cmac(&vie, cof3, cadd(cmul(pj1, EV(15)), cmul(pj0, EV(16))));
                cmac(&vie, cof4, cadd(cmul(pj1, EV(17)), cmul(pj0, EV(18))));
#undef EV
#undef OD
                cd st[3];
                for (int m = 0; m < 3; m++) st[m] = cscl(cadd(cmul(si[m], ojl), cmul(oik, sj[m])), 0.5);
                cmac(&vls_pn, raw, cmul(cimul(dot3(cr, st)), Jd[M04_NW28 + 2]));
            }
        }
    }

    /* like-particle quadruples were taken once of each (i<j) couple: 0.5 * 2 */
    cd v_ppc = cadd(vppc, vppc3), v_nn = cadd(vnn, vnn3);
    cd v_same = cadd(cmul(det_n, vsame[0]), cmul(det_p, vsame[1]));
    cd base = cadd(cadd(t_cov, v_ppc), v_nn);
    cd pn_sec = cadd(v2b, vsec), pn_ie = cadd(v2b, vie);
    cd *out = (cd *)j->out;
    long E = j->nrot;
    out[e] = cmul(det_p, det_n);
    out[E + e] = cadd(cadd(base, pn_sec), v_same);
    out[2 * E + e] = cadd(cadd(base, pn_ie), v_same);
    out[3 * E + e] = cadd(cadd(vls_like[0], vls_like[1]), vls_pn);
}

static ILK_ATTR int ILK_F(slater)(m04_job *j) {
    if (m04_check(j)) return 1;
    ILK_F(slater_ctx) c;
    memset(&c, 0, sizeof c);
    c.job = j;
    c.n_same = m04_plan_init(&c.plan, j);
    if (c.n_same < 0) return 2;
    m04_plan *p = &c.plan;
    const int np = p->np, nn = p->nn;
    c.nq = M04_PAD(c.n_same);
    c.real = ILK_F(allreal)(j);
    c.need_c3 = j->flags != 0;
    int rc = 2;
    long nquad = (long)M04_TRI(np) * np * (np - 1) + (long)M04_TRI(nn) * nn * (nn - 1) + (long)np * nn * np * nn;
    ILK_F(quad) *tmp = (ILK_F(quad) *)malloc(sizeof(ILK_F(quad)) * (size_t)nquad);
    int *own = (int *)malloc(sizeof(int) * (size_t)nquad);
    double *c3v = NULL;
    c.quads = (ILK_F(quad) *)malloc(sizeof(ILK_F(quad)) * (size_t)nquad);
    if (!tmp || !own || !c.quads) goto done;
    long nu = 0;
    for (int s = 0; s < 2; s++) {
        int n = s ? nn : np;
        for (int i = 0; i < n; i++)
            for (int jj = i + 1; jj < n; jj++)
                for (int k = 0; k < n; k++)
                    for (int l = 0; l < n; l++) {
                        if (k == l) continue;
                        int q = m04_pair(p, p->pt[s][s][i][k], p->pt[s][s][jj][l]);
                        if (q < 0) goto done;
                        tmp[nu] = (ILK_F(quad)){s, i, jj, k, l, 0};
                        own[nu++] = q;
                    }
    }
    for (int i = 0; i < np; i++)
        for (int jj = 0; jj < nn; jj++)
            for (int k = 0; k < np; k++)
                for (int l = 0; l < nn; l++) {
                    int q = m04_pair(p, p->pt[0][0][i][k], p->pt[1][1][jj][l]);
                    int x = m04_pair(p, p->pt[0][1][i][l], p->pt[1][0][jj][k]);
                    if (q < 0 || x < 0) goto done;
                    tmp[nu] = (ILK_F(quad)){2, i, jj, k, l, x};
                    own[nu++] = q;
                }
    /* counting sort by pair */
    c.qstart = (int *)calloc((size_t)p->npair + 1, sizeof(int));
    int *fill = (int *)calloc((size_t)p->npair + 1, sizeof(int));
    if (!c.qstart || !fill) {
        free(fill);
        goto done;
    }
    for (long u = 0; u < nu; u++) c.qstart[own[u] + 1]++;
    for (int q = 0; q < p->npair; q++) c.qstart[q + 1] += c.qstart[q];
    for (long u = 0; u < nu; u++) c.quads[c.qstart[own[u]] + fill[own[u]]++] = tmp[u];
    free(fill);

    const double *tab = j->tab;
    const double *al5 = tab, *betas = tab + 5, *w28 = tab + 33, *wls = tab + 33 + M04_NW28 * 28;
    c.tj = NULL;
    if (posix_memalign((void **)&c.tj, 64, sizeof(double) * (size_t)p->nsc * M04_TJ)) goto done;
    for (int s = 0; s < p->nsc; s++) {
        double *tj = c.tj + (size_t)s * M04_TJ;
        double *rate = tj, *w = tj + M04_NG, *r5 = w + M04_NW28 * M04_NG, *w5 = r5 + M04_NG5;
        double sig = p->scv[s];
        for (int g = 0; g < M04_NG; g++) {
            double den = 1.0 + sig * betas[g], pref = pow(den, -1.5);
            rate[g] = betas[g] / den;
            for (int v = 0; v < M04_NW28; v++) {
                double x = pref * w28[v * 28 + g];
                if (v == 11 || v == 12) x /= den * den;
                w[v * M04_NG + g] = x;
            }
        }
        for (int g = 0; g < M04_NG5; g++) {
            double den = g < 5 ? 1.0 + sig * al5[g] : 1.0;
            r5[g] = g < 5 ? al5[g] / den : 0.0;
            for (int v = 0; v < 3; v++) w5[v * M04_NG5 + g] = g < 5 ? pow(den, -2.5) * wls[v * 5 + g] : 0.0;
        }
    }
    /* centre classes of the three-body Gaussians */
    c.c3class = (int *)malloc(sizeof(int) * (size_t)p->npair);
    c3v = (double *)malloc(sizeof(double) * (size_t)p->npair);
    if (!c.c3class || !c3v) goto done;
    int n3 = 0;
    c.centres = 0;
    for (int q = 0; q < p->npair; q++) {
        double sa = p->sig[p->pa[q]], sb = p->sig[p->pb[q]];
        double s = (sa * sb) / (sa + sb);
        int v;
        for (v = 0; v < n3; v++)
            if (c3v[v] == s) break;
        if (v == n3) c3v[n3++] = s;
        c.c3class[q] = v;
        if (c.qstart[q] != c.qstart[q + 1]) c.centres++;
    }
    if (posix_memalign((void **)&c.t3, 64, sizeof(double) * (size_t)n3 * 10 * c.nq)) goto done;
    for (int v = 0; v < n3; v++)
        for (int g = 0; g < 5; g++)
            for (int q = 0; q < c.nq; q++) {
                double den = 1.0 + (c3v[v] + (q < c.n_same ? p->sig[q] : 1.0)) * al5[g];
                c.t3[((size_t)v * 10 + g) * c.nq + q] = al5[g] / den;
                c.t3[((size_t)v * 10 + 5 + g) * c.nq + q] = q < c.n_same ? pow(den, -1.5) : 0.0;
            }
#define M04_SIZE(T, count) (((sizeof(T) * (size_t)(count) + 63) / 64) * 64)
    size_t nq = (size_t)c.nq;
    c.scratch = M04_SIZE(m04_points, 1) + M04_SIZE(m04_minors, 2) + M04_SIZE(cd, 2 * M04_MAXN * M04_MAXN) +
                M04_SIZE(cd, 2 * M04_MAXN * M04_MAXN * 3) + M04_SIZE(cd, 2 * 4096) +
                M04_SIZE(cd, (size_t)p->npair * M04_NW) + M04_SIZE(double, 6 * nq) + M04_SIZE(double, 4 * nq) +
                M04_SIZE(double, 2 * M04_MAXN * M04_MAXN * 2 * nq) +
                M04_SIZE(double, 2 * (size_t)M04_MAXP2 * M04_MAXP2 * 2 * nq) + M04_SIZE(double, 10 * nq) +
                2 * M04_SIZE(cd, (size_t)M04_MAXP2 * M04_MAXP3 * 3);
#undef M04_SIZE
    j->stats[0] = p->npt;
    j->stats[1] = p->npair;
    j->stats[2] = c.centres;
    j->stats[3] = c.n_same;
    j->stats[5] = ILK_VW;
    rc = m04_each_rotation(j, ILK_F(slater_rot), &c, c.scratch, (long)p->npair * 40);
done:
    free(tmp);
    free(own);
    free(c3v);
    free(c.quads);
    free(c.qstart);
    free(c.tj);
    free(c.t3);
    free(c.c3class);
    m04_plan_free(p);
    return rc;
}

/* ================================================================ box, Gordon, r^2 ========================== */

/* the like-particle quadruples (i<j, k != l; each stands for two) and the proton-neutron ones */
typedef struct {
    int type, i, jj, k, l, pair;
} ILK_F(q4);

typedef struct {
    const m04_job *job;
    m04_plan plan;
    int real, ng;
    ILK_F(q4) *quads;
    long nquad;
    double *tj;       /* per class of sigma_a + sigma_b */
    int tjn;          /* doubles per class */
    double *w4;       /* box: radial and tangential weights per quadruple's gates [nquad] */
    double pu[2][M04_MAXN][9]; /* box: bra tangential projectors */
} ILK_F(ctx);

typedef struct {
    m04_points pts;
    m04_minors mn[2];
    cd o[2][M04_MAXN * M04_MAXN];
    cd p2[2][4096];
} ILK_F(base);

static ILK_ATTR void ILK_F(base_eval)(const ILK_F(ctx) *c, long e, ILK_F(base) *b) {
    const m04_job *j = c->job;
    const m04_plan *p = &c->plan;
    m04_points_eval(p, j, e, &b->pts);
    m04_spins(p->np, j->sp_u, j->sp_v, e, b->o[0], NULL);
    m04_spins(p->nn, j->sn_u, j->sn_v, e, b->o[1], NULL);
    for (int s = 0; s < 2; s++) {
        m04_minors_eval(p, &b->pts, s, b->o[s], &b->mn[s]);
        m04_cof2(&b->mn[s], b->p2[s]);
    }
}

/* raw two-body density of a quadruple: like pairs carry the other species' determinant */
M04_INL cd ILK_F(raw)(const ILK_F(base) *b, const ILK_F(q4) *z) {
    int s = z->type;
    if (s < 2) {
        int n = b->mn[s].n;
        return cmul(b->mn[1 - s].det, b->p2[s][((z->i * n + z->jj) * n + z->k) * n + z->l]);
    }
    return cmul(b->mn[0].c1[z->i * b->mn[0].n + z->k], b->mn[1].c1[z->jj * b->mn[1].n + z->l]);
}

/* all quadruples, with the pair of points of each; want_pairs registers the pairs in the plan */
static int ILK_F(quads)(ILK_F(ctx) *c, int want_pairs) {
    m04_plan *p = &c->plan;
    int np = p->np, nn = p->nn;
    long n = (long)M04_TRI(np) * np * (np - 1) + (long)M04_TRI(nn) * nn * (nn - 1) + (long)np * nn * np * nn;
    c->quads = (ILK_F(q4) *)malloc(sizeof(ILK_F(q4)) * (size_t)n);
    if (!c->quads) return -1;
    long u = 0;
    for (int s = 0; s < 2; s++) {
        int m = s ? nn : np;
        for (int i = 0; i < m; i++)
            for (int jj = i + 1; jj < m; jj++)
                for (int k = 0; k < m; k++)
                    for (int l = 0; l < m; l++) {
                        if (k == l) continue;
                        int q = want_pairs ? m04_pair(p, p->pt[s][s][i][k], p->pt[s][s][jj][l]) : 0;
                        if (q < 0) return -1;
                        c->quads[u++] = (ILK_F(q4)){s, i, jj, k, l, q};
                    }
    }
    for (int i = 0; i < np; i++)
        for (int jj = 0; jj < nn; jj++)
            for (int k = 0; k < np; k++)
                for (int l = 0; l < nn; l++) {
                    int q = want_pairs ? m04_pair(p, p->pt[0][0][i][k], p->pt[1][1][jj][l]) : 0;
                    if (q < 0) return -1;
                    c->quads[u++] = (ILK_F(q4)){2, i, jj, k, l, q};
                }
    c->nquad = u;
    return 0;
}

/* ---- delta_t_box_unified */

static void ILK_F(tanproj)(const double *r, double *P) { /* |u|^2 I - u u^T of the unit vector of r */
    double nrm = sqrt(r[0] * r[0] + r[1] * r[1] + r[2] * r[2]);
    double u[3] = {0, 0, 0};
    if (nrm > 1e-12)
        for (int m = 0; m < 3; m++) u[m] = r[m] / (nrm > 1e-12 ? nrm : 1e-12);
    double uu = u[0] * u[0] + u[1] * u[1] + u[2] * u[2];
    for (int a = 0; a < 3; a++)
        for (int b = 0; b < 3; b++) P[a * 3 + b] = (a == b ? uu : 0.0) - u[a] * u[b];
}

/* z: [n,3] complex; out[i] = projector about the mean of the first nc real parts */
static void ILK_F(projectors)(int n, const double *z, int nc, double (*out)[9]) {
    int m = n < nc ? n : nc;
    double cm[3] = {0, 0, 0};
    for (int i = 0; i < m; i++)
        for (int a = 0; a < 3; a++) cm[a] += z[(i * 3 + a) * 2];
    for (int a = 0; a < 3; a++) cm[a] /= m;
    for (int i = 0; i < n; i++) {
        double r[3];
        for (int a = 0; a < 3; a++) r[a] = z[(i * 3 + a) * 2] - cm[a];
        ILK_F(tanproj)(r, out[i]);
    }
}

M04_FN void ILK_F(box_rot)(void *vctx, long e, void *scratch) {
    ILK_F(ctx) *c = (ILK_F(ctx) *)vctx;
    const m04_job *j = c->job;
    const m04_plan *p = &c->plan;
    ILK_F(base) *b = (ILK_F(base) *)scratch;
    ILK_F(base_eval)(c, e, b);
    const int tan = j->flags != 0, nc = (int)j->nc;
    const double M[2] = {j->x[0], j->x[1]}, hc2 = j->x[2] * j->x[2], sc[2] = {j->x[4], j->x[5]};
    const double m_tot = p->np * M[0] + p->nn * M[1];
    cd pi[2][M04_MAXN * M04_MAXN][3];
    double P[2][M04_MAXN * M04_MAXN][9];
    cd A[2][M04_MAXN * M04_MAXN][3];
    double pv[2][M04_MAXN][9];
    if (tan) {
        ILK_F(projectors)(p->np, j->zp_v + (size_t)e * p->np * 6, nc, pv[0]);
        ILK_F(projectors)(p->nn, j->zn_v + (size_t)e * p->nn * 6, nc, pv[1]);
    }
    for (int s = 0; s < 2; s++) {
        int n = p->sp[s].na;
        for (int i = 0; i < n; i++)
            for (int k = 0; k < n; k++) {
                int q = p->pt[s][s][i][k], at = i * n + k;
                for (int m = 0; m < 3; m++) pi[s][at][m] = cscl(cimul(b->pts.d[q][m]), 1.0 / p->S[q]);
                if (tan) {
                    for (int m = 0; m < 9; m++) P[s][at][m] = 0.5 * (c->pu[s][i][m] + pv[s][k][m]);
                    for (int m = 0; m < 3; m++) {
                        cd t = {0, 0};
                        for (int r = 0; r < 3; r++) cacc(&t, cscl(pi[s][at][r], P[s][at][m * 3 + r]));
                        A[s][at][m] = t;
                    }
                }
            }
    }
    cd total = {0.0, 0.0};
    for (int part = 0; part <= tan; part++) {
        cd one = {0.0, 0.0};
        for (int s = 0; s < 2; s++) {
            int n = p->sp[s].na;
            cd raw[M04_MAXN * M04_MAXN], x[M04_MAXN * M04_MAXN], y[M04_MAXN * M04_MAXN];
            cd fu[M04_MAXN * M04_MAXN], fv[M04_MAXN * M04_MAXN];
            double wp1 = hc2 * (0.25 - M[s] / m_tot) / (2.0 * M[s]);
            for (int i = 0; i < n; i++)
                for (int k = 0; k < n; k++) {
                    int q = p->pt[s][s][i][k], at = i * n + k;
                    double S = p->S[q], gate = (i < nc) && (k < nc);
                    cd f;
                    if (part == 0) {
                        f = csub(cmk(3.0 / S, 0.0), cscl(b->pts.d2[q], 1.0 / (S * S)));
                    } else {
                        const double *Q = P[s][at];
                        double tr = Q[0] + Q[4] + Q[8];
                        cd dPd = {0, 0};
                        for (int m = 0; m < 3; m++) {
                            cd t = {0, 0};
                            for (int r = 0; r < 3; r++) cacc(&t, cscl(b->pts.d[q][r], Q[m * 3 + r]));
                            cmac(&dPd, b->pts.d[q][m], t);
                        }
                        f = csub(cmk(tr / S, 0.0), cscl(dPd, 1.0 / (S * S)));
                    }
                    raw[at] = cmul(cscl(b->mn[s].braw[at], gate * wp1), f);
                }
            m04_tcong(n, b->mn[s].L, raw, b->mn[s].R, x);
            m04_to_modes(n, b->mn[s].u, (const cd *)j->m[4 * part + s], fu);
            m04_to_modes(n, b->mn[s].v, (const cd *)j->m[4 * part + 2 + s], fv);
            m04_symm(n, fu, x, fv, y);
            cacc(&one, cmul(b->mn[1 - s].det, m04_c1_dot(&b->mn[s], y)));
        }
        cd t2 = {0.0, 0.0};
        for (long u = 0; u < c->nquad; u++) {
            const ILK_F(q4) *z = &c->quads[u];
            double w = c->w4[u];
            if (w == 0.0) continue;
            int sa = z->type == 1, sb = z->type != 0;
            int na = p->sp[sa].na, nb = p->sp[sb].na;
            int at = z->i * na + z->k, bt = z->jj * nb + z->l;
            cd pdot;
            if (part == 0)
                pdot = dot3(pi[sa][at], pi[sb][bt]);
            else
                pdot = cscl(cadd(dot3(A[sa][at], pi[sb][bt]), dot3(pi[sa][at], A[sb][bt])), 0.5);
            cd bb = cscl(cmul(b->mn[sa].braw[at], b->mn[sb].braw[bt]), w);
            cmac(&t2, ILK_F(raw)(b, z), cmul(pdot, bb));
        }
        cacc(&total, cadd(one, cscl(t2, sc[part])));
    }
    ((cd *)j->out)[e] = total;
}

static ILK_ATTR int ILK_F(box)(m04_job *j) {
    if (m04_check(j) || j->nc < 1) return 1;
    ILK_F(ctx) *c = (ILK_F(ctx) *)calloc(1, sizeof *c);
    if (!c) return 2;
    c->job = j;
    int rc = 2;
    if (m04_plan_init(&c->plan, j) < 0) goto done;
    m04_plan *p = &c->plan;
    if (ILK_F(quads)(c, 0)) goto done;
    c->w4 = (double *)malloc(sizeof(double) * (size_t)c->nquad);
    if (!c->w4) goto done;
    const int nc = (int)j->nc;
    const double M[2] = {j->x[0], j->x[1]}, hc2 = j->x[2] * j->x[2], bc2 = j->x[3];
    const double m_tot = p->np * M[0] + p->nn * M[1];
    const double *zu[2] = {j->zp_u, j->zn_u}, *zv0[2] = {j->zp_v0, j->zn_v0};
    for (long u = 0; u < c->nquad; u++) {
        const ILK_F(q4) *z = &c->quads[u];
        int sa = z->type == 1, sb = z->type != 0;
        double g4 = (double)(z->i < nc && z->k < nc && z->jj < nc && z->l < nc);
        double du = 0.0, dv = 0.0;
        for (int a = 0; a < 3; a++) {
            double x = zu[sa][(z->i * 3 + a) * 2] - zu[sb][(z->jj * 3 + a) * 2];
            double y = zv0[sa][(z->k * 3 + a) * 2] - zv0[sb][(z->l * 3 + a) * 2];
            du += x * x;
            dv += y * y;
        }
        /* the gates multiply into the co-motion mask too; outside the gate the weight is zero anyway */
        double mu = g4 * exp(-du / bc2), mv = g4 * exp(-dv / bc2);
        double m = sqrt(mu * mv);
        double w;
        if (z->type < 2) /* upstream sums every like quadruple (no 1/2 here), so each of ours counts twice */
            w = 2.0 * g4 * hc2 * (0.25 * m - M[z->type] / m_tot) / (2.0 * M[z->type]);
        else
            w = g4 * hc2 * ((0.25 * m - M[1] / m_tot) / (2.0 * M[1]) + (0.25 * m - M[0] / m_tot) / (2.0 * M[0]));
        c->w4[u] = w;
    }
    if (j->flags) {
        ILK_F(projectors)(p->np, j->zp_u, nc, c->pu[0]);
        ILK_F(projectors)(p->nn, j->zn_u, nc, c->pu[1]);
    }
    j->stats[0] = p->npt;
    j->stats[5] = ILK_VW;
    rc = m04_each_rotation(j, ILK_F(box_rot), c, sizeof(ILK_F(base)), c->nquad / 8 + 20);
done:
    free(c->quads);
    free(c->w4);
    m04_plan_free(&c->plan);
    free(c);
    return rc;
}

/* ---- delta_t_gordon_perp (raw_g; the caller applies f_bar) and r2_ilam_cov */

M04_FN void ILK_F(gordon_rot)(void *vctx, long e, void *scratch) {
    ILK_F(ctx) *c = (ILK_F(ctx) *)vctx;
    const m04_job *j = c->job;
    const m04_plan *p = &c->plan;
    ILK_F(base) *b = (ILK_F(base) *)scratch;
    cd *S = (cd *)((char *)scratch + ((sizeof *b + 63) / 64) * 64); /* [npair][6] */
    ILK_F(base_eval)(c, e, b);
    const int rot_only = j->flags != 0;
    const double hb2 = j->x[0];
    for (int q = 0; q < p->npair; q++) {
        int x = p->pa[q], y = p->pb[q];
        const double *tj = c->tj + (size_t)p->sclass[q] * c->tjn;
        cd dm2 = {0.0, 0.0};
        for (int m = 0; m < 3; m++) {
            cd d = csub(b->pts.m[x][m], b->pts.m[y][m]);
            cmac(&dm2, d, d);
        }
        ILK_F(expsum)(dm2, c->real, c->ng, tj, tj + c->ng, c->ng, 6, S + 6 * (size_t)q);
    }
    cd like[2] = {{0, 0}, {0, 0}}, pn = {0, 0};
    const cd *zv[2] = {(const cd *)j->zp_v + (size_t)e * p->np * 3, (const cd *)j->zn_v + (size_t)e * p->nn * 3};
    for (long u = 0; u < c->nquad; u++) {
        const ILK_F(q4) *z = &c->quads[u];
        int sa = z->type == 1, sb = z->type != 0;
        int na = p->sp[sa].na, nb = p->sp[sb].na;
        int x = p->pt[sa][sa][z->i][z->k], y = p->pt[sb][sb][z->jj][z->l];
        cd U[3], V[3], dm[3], dm2 = {0.0, 0.0};
        for (int m = 0; m < 3; m++) {
            U[m] = csub(cjg(p->sp[sa].z_u[3 * z->i + m]), cjg(p->sp[sb].z_u[3 * z->jj + m]));
            V[m] = csub(zv[sa][3 * z->k + m], zv[sb][3 * z->l + m]);
            if (rot_only) U[m].im = 0.0, V[m].im = 0.0;
            dm[m] = csub(b->pts.m[x][m], b->pts.m[y][m]);
            cmac(&dm2, dm[m], dm[m]);
        }
        cd uv = dot3(U, V);
        cd rot = csub(cmul(dm2, uv), cmul(dot3(dm, V), dot3(U, dm)));
        const cd *s = S + 6 * (size_t)z->pair;
        int w = z->type;
        cd sum = cmul(rot, s[3 + w]);
        if (!rot_only) cacc(&sum, cmul(cscl(uv, p->sig[x] + p->sig[y]), s[w]));
        double bi = p->sp[sa].b_u[z->i], bj = p->sp[sb].b_u[z->jj];
        double bk = p->sp[sa].b_v[z->k], bl = p->sp[sb].b_v[z->l];
        double b4 = (0.5 * (bi * bi + bj * bj)) * (0.5 * (bk * bk + bl * bl));
        cd gt = cscl(cmul(cmul(b->pts.ov[x], b->pts.ov[y]), sum), hb2 / (2.0 * b4));
        cd id = cmul(b->o[sa][z->i * na + z->k], b->o[sb][z->jj * nb + z->l]);
        cd v = cmul(ILK_F(raw)(b, z), cmul(id, gt));
        if (z->type < 2)
            cacc(&like[z->type], v);
        else
            cacc(&pn, v);
    }
    ((cd *)j->out)[e] = cadd(cadd(like[0], like[1]), pn);
}

M04_FN void ILK_F(r2_rot)(void *vctx, long e, void *scratch) {
    ILK_F(ctx) *c = (ILK_F(ctx) *)vctx;
    const m04_job *j = c->job;
    const m04_plan *p = &c->plan;
    ILK_F(base) *b = (ILK_F(base) *)scratch;
    cd *L = (cd *)((char *)scratch + ((sizeof *b + 63) / 64) * 64); /* [npair][3] */
    ILK_F(base_eval)(c, e, b);
    const double MP = j->x[0], MN = j->x[1];
    for (int q = 0; q < p->npair; q++) {
        int x = p->pa[q], y = p->pb[q];
        const double *tj = c->tj + (size_t)p->sclass[q] * c->tjn;
        cd dm2 = {0.0, 0.0};
        for (int m = 0; m < 3; m++) {
            cd d = csub(b->pts.m[x][m], b->pts.m[y][m]);
            cmac(&dm2, d, d);
        }
        ILK_F(expsum)(dm2, c->real, M04_NG5, tj, tj + M04_NG5, M04_NG5, 3, L + 3 * (size_t)q);
    }
    cd sr[3] = {{0, 0}, {0, 0}, {0, 0}}, il[3] = {{0, 0}, {0, 0}, {0, 0}};
    for (long u = 0; u < c->nquad; u++) {
        const ILK_F(q4) *z = &c->quads[u];
        int sa = z->type == 1, sb = z->type != 0;
        int na = p->sp[sa].na, nb = p->sp[sb].na;
        int x = p->pt[sa][sa][z->i][z->k], y = p->pt[sb][sb][z->jj][z->l];
        cd dm2 = {0.0, 0.0};
        for (int m = 0; m < 3; m++) {
            cd d = csub(b->pts.m[x][m], b->pts.m[y][m]);
            cmac(&dm2, d, d);
        }
        cd ov = cmul(b->pts.ov[x], b->pts.ov[y]);
        cd id = cmul(b->o[sa][z->i * na + z->k], b->o[sb][z->jj * nb + z->l]);
        cd w = cmul(cmul(ILK_F(raw)(b, z), id), ov);
        int t = z->type;
        cmac(&sr[t], w, cadd(dm2, cmk(1.5 * (p->sig[x] + p->sig[y]), 0.0)));
        cmac(&il[t], w, L[3 * (size_t)z->pair + t]);
    }
    double n_p = p->np, m_tot = p->np * MP + p->nn * MN;
    cd num = cadd(cscl(sr[0], 2.0 * MP), cscl(sr[2], MN));
    cd cm = cadd(cadd(cscl(sr[0], MP * MP), cscl(sr[1], MN * MN)), cscl(sr[2], MP * MN));
    cd *out = (cd *)j->out;
    out[e] = csub(cscl(num, 1.0 / (n_p * m_tot)), cscl(cm, 1.0 / (m_tot * m_tot)));
    out[j->nrot + e] = cadd(cadd(il[0], il[1]), il[2]);
}

/* gordon: tab = gam[ng] wts[3][ng]; r2: tab = al5[5] l[3][5] */
static ILK_ATTR int ILK_F(gaussquads)(m04_job *j, int gordon) {
    if (m04_check(j) || (gordon && (j->nc < 1 || j->nc > M04_MAXGAM))) return 1;
    ILK_F(ctx) *c = (ILK_F(ctx) *)calloc(1, sizeof *c);
    if (!c) return 2;
    c->job = j;
    int rc = 2;
    if (m04_plan_init(&c->plan, j) < 0) goto done;
    m04_plan *p = &c->plan;
    if (ILK_F(quads)(c, 1)) goto done;
    c->real = ILK_F(allreal)(j);
    int nin = gordon ? (int)j->nc : 5;
    c->ng = gordon ? M04_PAD(nin) : M04_NG5;
    int nw = gordon ? 6 : 3;
    c->tjn = c->ng * (1 + nw);
    if (posix_memalign((void **)&c->tj, 64, sizeof(double) * (size_t)p->nsc * c->tjn)) goto done;
    const double *tab = j->tab;
    for (int s = 0; s < p->nsc; s++) {
        double *rate = c->tj + (size_t)s * c->tjn, *w = rate + c->ng, sig = p->scv[s];
        for (int g = 0; g < c->ng; g++) {
            double beta = g < nin ? tab[g] : 0.0;
            double den = 1.0 + sig * beta;
            rate[g] = beta / den;
            for (int v = 0; v < 3; v++) {
                double wt = g < nin ? tab[nin + v * nin + g] : 0.0;
                if (gordon) {
                    w[v * c->ng + g] = wt * pow(den, -2.5);
                    w[(3 + v) * c->ng + g] = wt * pow(den, -3.5);
                } else {
                    w[v * c->ng + g] = wt * pow(den, -1.5);
                }
            }
        }
    }
    j->stats[0] = p->npt;
    j->stats[1] = p->npair;
    j->stats[5] = ILK_VW;
    size_t scratch = ((sizeof(ILK_F(base)) + 63) / 64) * 64 + sizeof(cd) * (size_t)p->npair * nw;
    rc = m04_each_rotation(j, gordon ? ILK_F(gordon_rot) : ILK_F(r2_rot), c, scratch, p->npair + c->nquad / 8 + 20);
done:
    free(c->quads);
    free(c->tj);
    m04_plan_free(&c->plan);
    free(c);
    return rc;
}

/* ---- q2_slater_batch: flags = number of nu; tab = nu x C2 matrix [3,3]c, sig_u[np], sig_v[np] */

M04_FN void ILK_F(q2_rot)(void *vctx, long e, void *scratch) {
    ILK_F(ctx) *c = (ILK_F(ctx) *)vctx;
    const m04_job *j = c->job;
    const m04_plan *p = &c->plan;
    ILK_F(base) *b = (ILK_F(base) *)scratch;
    m04_points_eval(p, j, e, &b->pts);
    m04_spins(p->np, j->sp_u, j->sp_v, e, b->o[0], NULL);
    m04_spins(p->nn, j->sn_u, j->sn_v, e, b->o[1], NULL);
    for (int s = 0; s < 2; s++) m04_minors_eval(p, &b->pts, s, b->o[s], &b->mn[s]);
    const int nnu = (int)j->flags;
    const cd *cmats = (const cd *)j->tab;
    const double *sig_u = j->tab + (size_t)nnu * 18, *sig_v = sig_u + p->np;
    cd r[2][3][M04_MAXN * M04_MAXN], dip[2][3]; /* position operator in modes, and C1 : it */
    cd c1o[M04_MAXN * M04_MAXN];                /* protons' orbital cofactor */
    cd raw[M04_MAXN * M04_MAXN];
    for (int s = 0; s < 2; s++) {
        int n = p->sp[s].na;
        for (int m = 0; m < 3; m++) {
            for (int i = 0; i < n; i++)
                for (int k = 0; k < n; k++)
                    raw[i * n + k] = cmul(b->mn[s].braw[i * n + k], b->pts.m[p->pt[s][s][i][k]][m]);
            m04_tcong(n, b->mn[s].L, raw, b->mn[s].R, r[s][m]);
            dip[s][m] = m04_c1_dot(&b->mn[s], r[s][m]);
        }
    }
    {
        const m04_minors *mp = &b->mn[0];
        int n = p->np;
        for (int a = 0; a < n; a++)
            for (int k = 0; k < n; k++) {
                cd s = {0.0, 0.0};
                for (int m = 0; m < n; m++) cacc(&s, cscl(cmul(cjg(mp->u[a * n + m]), mp->v[k * n + m]), mp->p1[m]));
                c1o[a * n + k] = cmul(mp->eta, s);
            }
    }
    cd c2rr[2][9];
    for (int s = 0; s < 2; s++)
        for (int m = 0; m < 3; m++)
            for (int q = 0; q < 3; q++) c2rr[s][m * 3 + q] = m04_c2_dot(&b->mn[s], r[s][m], r[s][q]);
    const double al_p = j->x[0], al_n = j->x[1], bt_pp = j->x[2], bt_nn = j->x[3], bt_pn = j->x[4];
    cd *out = (cd *)j->out;
    for (int v = 0; v < nnu; v++) {
        const cd *cm = cmats + 9 * v;
        cd one[2], orb[M04_MAXN * M04_MAXN], dh = {0.0, 0.0}, df = {0.0, 0.0};
        for (int s = 0; s < 2; s++) {
            int n = p->sp[s].na;
            for (int i = 0; i < n; i++)
                for (int k = 0; k < n; k++) {
                    const cd *mm = b->pts.m[p->pt[s][s][i][k]];
                    cd y = {0.0, 0.0};
                    for (int m = 0; m < 3; m++)
                        for (int q = 0; q < 3; q++) cmac(&y, cmul(mm[m], cm[m * 3 + q]), mm[q]);
                    raw[i * n + k] = cmul(b->mn[s].braw[i * n + k], y);
                }
            m04_hcong(n, p->sp[s].cu, raw, p->sp[s].cv, orb);
            cd tm[M04_MAXN * M04_MAXN];
            m04_hcong(n, b->mn[s].u, orb, b->mn[s].v, tm);
            one[s] = cmul(b->mn[1 - s].det, m04_c1_dot(&b->mn[s], tm));
            if (s == 0)
                for (int a = 0; a < n; a++)
                    for (int k = 0; k < n; k++) {
                        double w = 1.0 + 0.5 * (sig_u[a] + sig_v[k]);
                        cd t = cmul(c1o[a * n + k], orb[a * n + k]);
                        cacc(&dh, cscl(t, sqrt(w) - 1.0));
                        cacc(&df, cscl(t, w - 1.0));
                    }
        }
        cd qpp = {0.0, 0.0}, qnn = {0.0, 0.0}, qpn = {0.0, 0.0};
        for (int m = 0; m < 3; m++)
            for (int q = 0; q < 3; q++) {
                cmac(&qpp, cm[m * 3 + q], c2rr[0][m * 3 + q]);
                cmac(&qnn, cm[m * 3 + q], c2rr[1][m * 3 + q]);
                cmac(&qpn, cm[m * 3 + q], cmul(dip[0][m], dip[1][q]));
            }
        qpp = cmul(b->mn[1].det, qpp);
        qnn = cmul(b->mn[0].det, qnn);
        cd bare = cadd(cadd(cscl(one[0], al_p), cscl(one[1], al_n)),
                       cadd(cadd(cscl(qpp, bt_pp), cscl(qnn, bt_nn)), cscl(qpn, bt_pn)));
        long E = j->nrot;
        out[(3 * v) * E + e] = bare;
        out[(3 * v + 1) * E + e] = cadd(bare, cmul(b->mn[1].det, dh));
        out[(3 * v + 2) * E + e] = cadd(bare, cmul(b->mn[1].det, df));
    }
}

static ILK_ATTR int ILK_F(q2)(m04_job *j) {
    if (m04_check(j) || j->flags < 1 || j->flags > 5) return 1;
    ILK_F(ctx) *c = (ILK_F(ctx) *)calloc(1, sizeof *c);
    if (!c) return 2;
    c->job = j;
    int rc = 2;
    if (m04_plan_init(&c->plan, j) >= 0) {
        j->stats[0] = c->plan.npt;
        j->stats[5] = ILK_VW;
        rc = m04_each_rotation(j, ILK_F(q2_rot), c, sizeof(ILK_F(base)), 60);
    }
    m04_plan_free(&c->plan);
    free(c);
    return rc;
}

/* ---- q2cov: q2_slater_batch of upstream 22b2b43 (GitHub #115), the covariant AMT weighting. A second kernel beside
 * q2 (03af72a), which stays as it was. tab = nu x C2 matrix [3,3]c; x = M_P, M_N; the proton weight matrices in the
 * orbital basis: m[0] dwh_u, m[1] dwh_v, m[2] dwf_u, m[3] dwf_v (all np x np). A weighted operator is the Jordan
 * product 0.5 (dW_u X + X dW_v) of an orbital operator X; in the mode basis, where the minors live, that is the same
 * product of U^+ dW_u U, U^+ X V and V^+ dW_v V. */

M04_FN void ILK_F(q2cov_rot)(void *vctx, long e, void *scratch) {
    ILK_F(ctx) *c = (ILK_F(ctx) *)vctx;
    const m04_job *j = c->job;
    const m04_plan *p = &c->plan;
    ILK_F(base) *b = (ILK_F(base) *)scratch;
    m04_points_eval(p, j, e, &b->pts);
    m04_spins(p->np, j->sp_u, j->sp_v, e, b->o[0], NULL);
    m04_spins(p->nn, j->sn_u, j->sn_v, e, b->o[1], NULL);
    for (int s = 0; s < 2; s++) m04_minors_eval(p, &b->pts, s, b->o[s], &b->mn[s]);
    const int nnu = (int)j->flags, np = p->np;
    const cd *cmats = (const cd *)j->tab;
    cd r[2][3][M04_MAXN * M04_MAXN], dip[2][3]; /* position operator in modes, and C1 : it */
    cd raw[M04_MAXN * M04_MAXN];
    for (int s = 0; s < 2; s++) {
        int n = p->sp[s].na;
        for (int m = 0; m < 3; m++) {
            for (int i = 0; i < n; i++)
                for (int k = 0; k < n; k++)
                    raw[i * n + k] = cmul(b->mn[s].braw[i * n + k], b->pts.m[p->pt[s][s][i][k]][m]);
            m04_tcong(n, b->mn[s].L, raw, b->mn[s].R, r[s][m]);
            dip[s][m] = m04_c1_dot(&b->mn[s], r[s][m]);
        }
    }
    cd c2rr[2][9];
    for (int s = 0; s < 2; s++)
        for (int m = 0; m < 3; m++)
            for (int q = 0; q < 3; q++) c2rr[s][m * 3 + q] = m04_c2_dot(&b->mn[s], r[s][m], r[s][q]);
    /* the two weights (half, full): dW in modes, the weighted proton position, and its two-body contractions */
    cd fu[2][M04_MAXN * M04_MAXN], fv[2][M04_MAXN * M04_MAXN], diph[2][3], c2h[2][9];
    double tr[2];
    for (int w = 0; w < 2; w++) {
        const cd *wu = (const cd *)j->m[2 * w], *wv = (const cd *)j->m[2 * w + 1];
        m04_to_modes(np, b->mn[0].u, wu, fu[w]);
        m04_to_modes(np, b->mn[0].v, wv, fv[w]);
        double t = 0.0;
        for (int i = 0; i < np; i++) t += wu[i * np + i].re;
        double tv = 0.0;
        for (int i = 0; i < np; i++) tv += wv[i * np + i].re;
        tr[w] = 0.5 * (t + tv);
        for (int m = 0; m < 3; m++) {
            cd rh[M04_MAXN * M04_MAXN];
            m04_symm(np, fu[w], r[0][m], fv[w], rh);
            diph[w][m] = m04_c1_dot(&b->mn[0], rh);
            for (int q = 0; q < 3; q++) c2h[w][m * 3 + q] = m04_c2_dot(&b->mn[0], rh, r[0][q]);
        }
    }
    const double MP = j->x[0], MN = j->x[1], m_tot = p->np * MP + p->nn * MN;
    const double c_1p = 1.0 - 2.0 * MP / m_tot, c_pp = -2.0 * MP / m_tot, c_pn = -2.0 * MN / m_tot;
    const double k_p = (MP * MP) / (m_tot * m_tot), k_n = (MN * MN) / (m_tot * m_tot);
    const double k_pn = 2.0 * MP * MN / (m_tot * m_tot);
    cd *out = (cd *)j->out;
    for (int v = 0; v < nnu; v++) {
        const cd *cm = cmats + 9 * v;
        cd one[2], tmp[M04_MAXN * M04_MAXN] /* the protons' r.C2.r operator in modes */;
        for (int s = 0; s < 2; s++) {
            int n = p->sp[s].na;
            for (int i = 0; i < n; i++)
                for (int k = 0; k < n; k++) {
                    const cd *mm = b->pts.m[p->pt[s][s][i][k]];
                    cd y = {0.0, 0.0};
                    for (int m = 0; m < 3; m++)
                        for (int q = 0; q < 3; q++) cmac(&y, cmul(mm[m], cm[m * 3 + q]), mm[q]);
                    raw[i * n + k] = cmul(b->mn[s].braw[i * n + k], y);
                }
            cd orb[M04_MAXN * M04_MAXN], tm[M04_MAXN * M04_MAXN];
            m04_hcong(n, p->sp[s].cu, raw, p->sp[s].cv, orb);
            m04_hcong(n, b->mn[s].u, orb, b->mn[s].v, s == 0 ? tmp : tm);
            one[s] = cmul(b->mn[1 - s].det, m04_c1_dot(&b->mn[s], s == 0 ? tmp : tm));
        }
        cd qpp = {0.0, 0.0}, qnn = {0.0, 0.0}, qpn = {0.0, 0.0};
        for (int m = 0; m < 3; m++)
            for (int q = 0; q < 3; q++) {
                cmac(&qpp, cm[m * 3 + q], c2rr[0][m * 3 + q]);
                cmac(&qnn, cm[m * 3 + q], c2rr[1][m * 3 + q]);
                cmac(&qpn, cm[m * 3 + q], cmul(dip[0][m], dip[1][q]));
            }
        qpp = cmul(b->mn[1].det, qpp);
        qnn = cmul(b->mn[0].det, qnn);
        cd rcm2 = cadd(cadd(cscl(cadd(one[0], qpp), k_p), cscl(cadd(one[1], qnn), k_n)), cscl(qpn, k_pn));
        cd bare = cadd(cadd(cscl(one[0], c_1p), cscl(qpp, c_pp)), cadd(cscl(qpn, c_pn), cscl(rcm2, (double)p->np)));
        long E = j->nrot;
        out[(3 * v) * E + e] = bare;
        for (int w = 0; w < 2; w++) {
            cd yh[M04_MAXN * M04_MAXN];
            m04_symm(np, fu[w], tmp, fv[w], yh);
            cd d1 = cmul(b->mn[1].det, m04_c1_dot(&b->mn[0], yh));
            cd dpp = {0.0, 0.0}, dpn = {0.0, 0.0};
            for (int m = 0; m < 3; m++)
                for (int q = 0; q < 3; q++) {
                    cmac(&dpp, cm[m * 3 + q], c2h[w][m * 3 + q]);
                    cmac(&dpn, cm[m * 3 + q], cmul(diph[w][m], dip[1][q]));
                }
            dpp = cmul(b->mn[1].det, dpp);
            cd dq = cadd(cadd(cscl(d1, c_1p), cscl(dpp, c_pp)), cadd(cscl(dpn, c_pn), cscl(rcm2, tr[w])));
            out[(3 * v + 1 + w) * E + e] = cadd(bare, dq);
        }
    }
}

static ILK_ATTR int ILK_F(q2cov)(m04_job *j) {
    if (m04_check(j) || j->flags < 1 || j->flags > 5) return 1;
    ILK_F(ctx) *c = (ILK_F(ctx) *)calloc(1, sizeof *c);
    if (!c) return 2;
    c->job = j;
    int rc = 2;
    if (m04_plan_init(&c->plan, j) >= 0) {
        j->stats[0] = c->plan.npt;
        j->stats[5] = ILK_VW;
        rc = m04_each_rotation(j, ILK_F(q2cov_rot), c, sizeof(ILK_F(base)), 90);
    }
    m04_plan_free(&c->plan);
    free(c);
    return rc;
}

#undef VD
#undef VI
