/* m04core: shared, width-independent code of the M04 Full-K GCM kernels.
 *
 * Ports slater_ie_covariant, delta_t_box_unified, delta_t_gordon_perp and r2_ilam_cov of
 * Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py (upstream 03af72a, B. T. Bair-Mosheh), and both forms of q2_slater_batch
 * (03af72a: q2; 22b2b43: q2cov). The physics is
 * the author's; these files only re-arrange the arithmetic. This header holds the argument struct, complex linear
 * algebra, the per-call plan (pair points and pair-point pairs) and the per-rotation geometry and minors. _vec.h
 * holds the four kernels, instantiated once per vector width.
 *
 * The vector exp (_vexp.h) and the thread pool (_par.h) are common.ilk's.
 *
 * All arrays are C-contiguous binary64; complex numbers are (re, im) pairs, NumPy's complex128.
 */
#ifndef M04_COMMON_H
#define M04_COMMON_H

#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#include "_par.h"

#define M04_MAXN 8                  /* protons or neutrons per side; the author's largest block is 14C, N = 8 */
#define M04_MAXPT (4 * M04_MAXN * M04_MAXN)
#define M04_NG 28                   /* two-body Gaussians */
#define M04_NG5 8                   /* the five al5 Gaussians, padded to a vector multiple */
#define M04_NW28 19                 /* slater's 28-Gaussian weight vectors */
#define M04_NW (M04_NW28 + 3)       /* ... plus the three spin-orbit vectors over al5 */
#define M04_MAXGAM 64               /* Gordon quadrature Gaussians (5 x 10), padded */
#define M04_TRI(n) ((n) * ((n) - 1) / 2)
#define M04_MAXP2 M04_TRI(M04_MAXN) /* 28 mode or packet pairs */
#define M04_MAXP3 56                /* mode triples */

typedef struct { double re, im; } cd;

static inline cd cmk(double a, double b) { cd z = {a, b}; return z; }
static inline cd cadd(cd a, cd b) { return cmk(a.re + b.re, a.im + b.im); }
static inline cd csub(cd a, cd b) { return cmk(a.re - b.re, a.im - b.im); }
static inline cd cmul(cd a, cd b) { return cmk(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re); }
static inline cd cjg(cd a) { return cmk(a.re, -a.im); }
static inline cd cjmul(cd a, cd b) { return cmk(a.re * b.re + a.im * b.im, a.re * b.im - a.im * b.re); } /* conj(a) b */
static inline cd cscl(cd a, double s) { return cmk(a.re * s, a.im * s); }
static inline cd cimul(cd a) { return cmk(-a.im, a.re); }              /* i a */
static inline double cabs2(cd a) { return a.re * a.re + a.im * a.im; }
static inline void cacc(cd *s, cd a) { s->re += a.re; s->im += a.im; }
static inline void cmac(cd *s, cd a, cd b) {
    s->re += a.re * b.re - a.im * b.im;
    s->im += a.re * b.im + a.im * b.re;
}
static inline cd cinv(cd a) { double d = 1.0 / cabs2(a); return cmk(a.re * d, -a.im * d); }
static inline cd cexpz(cd a) { double e = exp(a.re); return cmk(e * cos(a.im), e * sin(a.im)); }
static inline cd dot3(const cd *a, const cd *b) { return cadd(cadd(cmul(a[0], b[0]), cmul(a[1], b[1])), cmul(a[2], b[2])); }

/* ---------------------------------------------------------------- the argument struct ----------------------- */

typedef struct {
    int64_t np, nn, nrot, nthreads;       /* nthreads <= 0: one per online CPU */
    int64_t flags;                        /* slater: need_c3 · box: include_tan · gordon: rot_only */
    int64_t nc;                           /* box: gated packets · gordon: number of quadrature Gaussians */
    /* bra: z [n,3]c, b [n], spin [n,2]c, orthonormalizer [n,n]c */
    const double *zp_u, *bp_u, *sp_u, *cp_u, *zn_u, *bn_u, *sn_u, *cn_u;
    /* ket, unrotated: z [n,3]c, b [n], orthonormalizer [n,n]c */
    const double *zp_v0, *bp_v, *cp_v, *zn_v0, *bn_v, *cn_v;
    /* ket, rotated by the upstream batch_euler_states: z [nrot,n,3]c, spin [nrot,n,2]c */
    const double *zp_v, *sp_v, *zn_v, *sn_v;
    const double *m[8];                   /* [n,n]c matrices · slater: fp_u fn_u fp_v fn_v
                                             box: dr_pu dr_nu dr_pv dr_nv dt_pu dt_nu dt_pv dt_nv
                                             q2cov: dwh_u dwh_v dwf_u dwf_v (all np x np) */
    const double *tab;                    /* real engine table, layout per kernel */
    double x[8];                          /* real scalars, per kernel */
    double *out;                          /* [nout][nrot] c */
    int64_t stats[8];                     /* points, pairs, centres, third points, threads, vector width */
} m04_job;

/* ---------------------------------------------------------------- complex linear algebra -------------------- */

/* c = a b, a [n,m], b [m,k] */
static void m04_mm(int n, int m, int k, const cd *a, const cd *b, cd *c) {
    for (int i = 0; i < n; i++) {
        cd *ci = c + i * k;
        for (int j = 0; j < k; j++) ci[j] = cmk(0.0, 0.0);
        for (int q = 0; q < m; q++) {
            cd x = a[i * m + q];
            for (int j = 0; j < k; j++) cmac(&ci[j], x, b[q * k + j]);
        }
    }
}

/* out = x^† m y (n x n) */
static void m04_hcong(int n, const cd *x, const cd *m, const cd *y, cd *out) {
    cd t[M04_MAXN * M04_MAXN];
    m04_mm(n, n, n, m, y, t);
    for (int a = 0; a < n; a++)
        for (int c = 0; c < n; c++) {
            cd s = cmk(0.0, 0.0);
            for (int i = 0; i < n; i++) cacc(&s, cjmul(x[i * n + a], t[i * n + c]));
            out[a * n + c] = s;
        }
}

/* out = l^T m r (n x n) */
static void m04_tcong(int n, const cd *l, const cd *m, const cd *r, cd *out) {
    cd t[M04_MAXN * M04_MAXN];
    m04_mm(n, n, n, m, r, t);
    for (int a = 0; a < n; a++)
        for (int c = 0; c < n; c++) {
            cd s = cmk(0.0, 0.0);
            for (int i = 0; i < n; i++) cmac(&s, l[i * n + a], t[i * n + c]);
            out[a * n + c] = s;
        }
}

static cd m04_det(int n, const cd *a_in) {
    cd a[M04_MAXN * M04_MAXN], det = {1.0, 0.0};
    memcpy(a, a_in, sizeof(cd) * (size_t)(n * n));
    for (int k = 0; k < n; k++) {
        int piv = k;
        for (int i = k + 1; i < n; i++)
            if (cabs2(a[i * n + k]) > cabs2(a[piv * n + k])) piv = i;
        if (cabs2(a[piv * n + k]) == 0.0) return cmk(0.0, 0.0);
        if (piv != k) {
            for (int j = k; j < n; j++) {
                cd t = a[k * n + j];
                a[k * n + j] = a[piv * n + j];
                a[piv * n + j] = t;
            }
            det = cscl(det, -1.0);
        }
        det = cmul(det, a[k * n + k]);
        cd inv = cinv(a[k * n + k]);
        for (int i = k + 1; i < n; i++) {
            cd f = cmul(a[i * n + k], inv);
            for (int j = k + 1; j < n; j++) a[i * n + j] = csub(a[i * n + j], cmul(f, a[k * n + j]));
        }
    }
    return det;
}

/* Singular value decomposition b = U diag(s) V^† of an n x n complex matrix (row-major), U and V unitary, s
 * descending. One-sided (Hestenes) Jacobi; the columns of U are then re-orthonormalized in order of decreasing s,
 * which completes the basis when b is singular. A column below 1e-15 of the matrix norm is noise and is left
 * alone: rotating it would underflow, and a phase computed there is not of unit length, so V would lose
 * unitarity (column csvd's rank-deficient cases). */
static void m04_svd(int n, const cd *b, cd *u, double *s, cd *v) {
    cd w[M04_MAXN * M04_MAXN], z[M04_MAXN * M04_MAXN]; /* column j at [j*n] */
    for (int j = 0; j < n; j++)
        for (int i = 0; i < n; i++) {
            w[j * n + i] = b[i * n + j];
            z[j * n + i] = cmk(i == j, 0.0);
        }
    double norm2 = 0.0;
    for (int i = 0; i < n * n; i++) norm2 += cabs2(w[i]);
    const double tiny2 = 1e-30 * norm2;
    for (int sweep = 0; sweep < 60; sweep++) {
        int rotated = 0;
        for (int p = 0; p < n - 1; p++)
            for (int q = p + 1; q < n; q++) {
                cd *wp = w + p * n, *wq = w + q * n;
                double app = 0.0, aqq = 0.0;
                cd apq = {0.0, 0.0};
                for (int i = 0; i < n; i++) {
                    app += cabs2(wp[i]);
                    aqq += cabs2(wq[i]);
                    cacc(&apq, cjmul(wp[i], wq[i]));
                }
                if (!(app > tiny2) || !(aqq > tiny2)) continue;
                double mag = sqrt(cabs2(apq));
                if (!(mag > 1e-15 * sqrt(app) * sqrt(aqq))) continue;
                rotated = 1;
                cd ph = cmk(apq.re / mag, -apq.im / mag); /* conj of the phase */
                double zeta = (aqq - app) / (2.0 * mag);
                double t = (zeta >= 0.0 ? 1.0 : -1.0) / (fabs(zeta) + sqrt(1.0 + zeta * zeta));
                double cs = 1.0 / sqrt(1.0 + t * t), sn = cs * t;
                for (int i = 0; i < n; i++) {
                    cd x = wp[i], y = cmul(wq[i], ph);
                    wp[i] = csub(cscl(x, cs), cscl(y, sn));
                    wq[i] = cadd(cscl(x, sn), cscl(y, cs));
                }
                cd *zp = z + p * n, *zq = z + q * n;
                for (int i = 0; i < n; i++) {
                    cd x = zp[i], y = cmul(zq[i], ph);
                    zp[i] = csub(cscl(x, cs), cscl(y, sn));
                    zq[i] = cadd(cscl(x, sn), cscl(y, cs));
                }
            }
        if (!rotated) break;
    }
    double nrm[M04_MAXN];
    int ord[M04_MAXN];
    for (int j = 0; j < n; j++) {
        double ss = 0.0;
        for (int i = 0; i < n; i++) ss += cabs2(w[j * n + i]);
        nrm[j] = sqrt(ss);
        int k = j - 1;
        while (k >= 0 && nrm[ord[k]] < nrm[j]) ord[k + 1] = ord[k], k--;
        ord[k + 1] = j;
    }
    cd uc[M04_MAXN * M04_MAXN]; /* orthonormal columns of U, column j at [j*n] */
    for (int j = 0; j < n; j++) {
        int o = ord[j];
        s[j] = nrm[o];
        for (int i = 0; i < n; i++) v[i * n + j] = z[o * n + i];
        cd *uj = uc + j * n;
        int seed = -1; /* -1: the Jacobi column; else unit vector e_seed */
        if (!(s[j] > 1e-280)) seed = 0;
        for (;;) {
            for (int i = 0; i < n; i++) uj[i] = seed < 0 ? cscl(w[o * n + i], 1.0 / s[j]) : cmk(i == seed, 0.0);
            for (int pass = 0; pass < 2; pass++)
                for (int k = 0; k < j; k++) {
                    cd pr = {0.0, 0.0};
                    for (int i = 0; i < n; i++) cacc(&pr, cjmul(uc[k * n + i], uj[i]));
                    for (int i = 0; i < n; i++) uj[i] = csub(uj[i], cmul(pr, uc[k * n + i]));
                }
            double ss = 0.0;
            for (int i = 0; i < n; i++) ss += cabs2(uj[i]);
            if (ss > (seed < 0 ? 0.25 : 0.5 / n)) {
                double inv = 1.0 / sqrt(ss);
                for (int i = 0; i < n; i++) uj[i] = cscl(uj[i], inv);
                break;
            }
            seed++; /* the column lay in the span of the earlier ones: complete with a unit vector */
        }
        for (int i = 0; i < n; i++) u[i * n + j] = uj[i];
    }
}

/* ---------------------------------------------------------------- the per-call plan ------------------------- */

/* A pair point is one (bra position-and-width, ket position-and-width): everything spatial about a packet pair. */
typedef struct {
    int na;                 /* packets of the species */
    const double *b_u, *b_v;
    const cd *z_u, *cu, *cv;
    const double *sp_u;
} m04_species;

typedef struct {
    int np, nn, npt;
    m04_species sp[2];                    /* 0 protons, 1 neutrons */
    int cls_u[2][M04_MAXN], cls_v[2][M04_MAXN];
    int ncu, ncv;
    int rep_u[2 * M04_MAXN][2], rep_v[2 * M04_MAXN][2]; /* (species, packet) of each class */
    /* pair tables [bra species][ket species][i][k] -> point */
    int pt[2][2][M04_MAXN][M04_MAXN];
    int cu[M04_MAXPT], cv[M04_MAXPT];
    double S[M04_MAXPT], sig[M04_MAXPT], pref[M04_MAXPT];
    /* pairs of points (unordered) */
    int32_t *pair_of;                     /* [npt*npt] -> pair index or -1 */
    int npair, cap;
    int *pa, *pb;                         /* [npair] */
    int *sclass;                          /* [npair] -> class of sigma_a + sigma_b */
    int nsc;
    double *scv;                          /* [nsc] sigma_a + sigma_b */
} m04_plan;

static int m04_same(const double *a, const double *b, int n) { return !memcmp(a, b, sizeof(double) * (size_t)n); }

static int m04_plan_init(m04_plan *p, const m04_job *j) {
    p->np = (int)j->np;
    p->nn = (int)j->nn;
    p->sp[0] = (m04_species){p->np, j->bp_u, j->bp_v, (const cd *)j->zp_u, (const cd *)j->cp_u, (const cd *)j->cp_v, j->sp_u};
    p->sp[1] = (m04_species){p->nn, j->bn_u, j->bn_v, (const cd *)j->zn_u, (const cd *)j->cn_u, (const cd *)j->cn_v, j->sn_u};
    const double *zv0[2] = {j->zp_v0, j->zn_v0};
    p->ncu = p->ncv = 0;
    for (int s = 0; s < 2; s++)
        for (int i = 0; i < p->sp[s].na; i++) {
            int c;
            for (c = 0; c < p->ncu; c++) {
                int t = p->rep_u[c][0], k = p->rep_u[c][1];
                if (p->sp[t].b_u[k] == p->sp[s].b_u[i] &&
                    m04_same((const double *)(p->sp[t].z_u + 3 * k), (const double *)(p->sp[s].z_u + 3 * i), 6))
                    break;
            }
            if (c == p->ncu) p->rep_u[c][0] = s, p->rep_u[c][1] = i, p->ncu++;
            p->cls_u[s][i] = c;
            for (c = 0; c < p->ncv; c++) {
                int t = p->rep_v[c][0], k = p->rep_v[c][1];
                if (p->sp[t].b_v[k] == p->sp[s].b_v[i] && m04_same(zv0[t] + 6 * k, zv0[s] + 6 * i, 6)) break;
            }
            if (c == p->ncv) p->rep_v[c][0] = s, p->rep_v[c][1] = i, p->ncv++;
            p->cls_v[s][i] = c;
        }
    int map[2 * M04_MAXN][2 * M04_MAXN];
    memset(map, -1, sizeof map);
    p->npt = 0;
    for (int s = 0; s < 2; s++)     /* same-species tables first: their points are the three-body third points */
        for (int i = 0; i < p->sp[s].na; i++)
            for (int k = 0; k < p->sp[s].na; k++) {
                int a = p->cls_u[s][i], b = p->cls_v[s][k];
                if (map[a][b] < 0) {
                    map[a][b] = p->npt;
                    p->cu[p->npt] = a, p->cv[p->npt] = b, p->npt++;
                }
                p->pt[s][s][i][k] = map[a][b];
            }
    int n_same = p->npt;
    for (int s = 0; s < 2; s++)
        for (int i = 0; i < p->sp[s].na; i++)
            for (int k = 0; k < p->sp[1 - s].na; k++) {
                int a = p->cls_u[s][i], b = p->cls_v[1 - s][k];
                if (map[a][b] < 0) {
                    map[a][b] = p->npt;
                    p->cu[p->npt] = a, p->cv[p->npt] = b, p->npt++;
                }
                p->pt[s][1 - s][i][k] = map[a][b];
            }
    for (int q = 0; q < p->npt; q++) {
        int su = p->rep_u[p->cu[q]][0], iu = p->rep_u[p->cu[q]][1];
        int sv = p->rep_v[p->cv[q]][0], iv = p->rep_v[p->cv[q]][1];
        double bu = p->sp[su].b_u[iu], bv = p->sp[sv].b_v[iv];
        p->S[q] = bu * bu + bv * bv;
        p->pref[q] = pow((2.0 * bu * bv) / p->S[q], 1.5);
        p->sig[q] = (2.0 * (bu * bu) * (bv * bv)) / p->S[q];
    }
    p->npair = p->nsc = p->cap = 0;
    p->pa = p->pb = p->sclass = NULL;
    p->scv = NULL;
    p->pair_of = (int32_t *)malloc(sizeof(int32_t) * (size_t)p->npt * p->npt);
    if (!p->pair_of) return -1;
    for (long i = 0; i < (long)p->npt * p->npt; i++) p->pair_of[i] = -1;
    return n_same;
}

/* The index of the unordered pair {a,b}; created on first use. -1 on allocation failure. */
static int m04_pair(m04_plan *p, int a, int b) {
    int32_t *slot = &p->pair_of[(long)a * p->npt + b];
    if (*slot >= 0) return *slot;
    if (p->npair == p->cap) {
        int cap = p->cap ? 2 * p->cap : 256;
        int *x = (int *)realloc(p->pa, sizeof(int) * cap), *y, *z;
        double *w;
        if (!x) return -1;
        p->pa = x;
        if (!(y = (int *)realloc(p->pb, sizeof(int) * cap))) return -1;
        p->pb = y;
        if (!(z = (int *)realloc(p->sclass, sizeof(int) * cap))) return -1;
        p->sclass = z;
        if (!(w = (double *)realloc(p->scv, sizeof(double) * cap))) return -1;
        p->scv = w;
        p->cap = cap;
    }
    int n = p->npair++;
    p->pa[n] = a, p->pb[n] = b;
    double s = p->sig[a] + p->sig[b];
    int c;
    for (c = 0; c < p->nsc; c++)
        if (p->scv[c] == s) break;
    if (c == p->nsc) p->scv[p->nsc++] = s;
    p->sclass[n] = c;
    *slot = n;
    p->pair_of[(long)b * p->npt + a] = n;
    return n;
}

static void m04_plan_free(m04_plan *p) {
    free(p->pair_of);
    free(p->pa);
    free(p->pb);
    free(p->sclass);
    free(p->scv);
}

/* ---------------------------------------------------------------- per-rotation geometry and minors ---------- */

typedef struct {
    cd d[M04_MAXPT][3];   /* conj(z_u) - z_v */
    cd m[M04_MAXPT][3];   /* (b_v^2 conj(z_u) + b_u^2 z_v) / S */
    cd g[M04_MAXPT][3];   /* d / S */
    cd d2[M04_MAXPT];
    cd ov[M04_MAXPT];     /* spatial overlap */
} m04_points;

static void m04_points_eval(const m04_plan *p, const m04_job *j, long e, m04_points *o) {
    const cd *zv[2] = {(const cd *)j->zp_v + (size_t)e * p->np * 3, (const cd *)j->zn_v + (size_t)e * p->nn * 3};
    for (int q = 0; q < p->npt; q++) {
        int su = p->rep_u[p->cu[q]][0], iu = p->rep_u[p->cu[q]][1];
        int sv = p->rep_v[p->cv[q]][0], iv = p->rep_v[p->cv[q]][1];
        double bu = p->sp[su].b_u[iu], bv = p->sp[sv].b_v[iv], S = p->S[q];
        const cd *zu = p->sp[su].z_u + 3 * iu, *z = zv[sv] + 3 * iv;
        cd d2 = {0.0, 0.0};
        for (int m = 0; m < 3; m++) {
            cd zc = cjg(zu[m]);
            o->d[q][m] = csub(zc, z[m]);
            cmac(&d2, o->d[q][m], o->d[q][m]);
            o->m[q][m] = cscl(cadd(cscl(zc, bv * bv), cscl(z[m], bu * bu)), 1.0 / S);
            o->g[q][m] = cscl(o->d[q][m], 1.0 / S);
        }
        o->d2[q] = d2;
        o->ov[q] = cscl(cexpz(cscl(d2, -1.0 / (2.0 * S))), p->pref[q]);
    }
}

/* <u_i|v_k> and <u_i|sigma|v_k> of one species at rotation e */
static void m04_spins(int na, const double *su_, const double *sv_, long e, cd *o, cd (*sig)[3]) {
    const cd *su = (const cd *)su_, *sv = (const cd *)sv_ + (size_t)e * na * 2;
    for (int i = 0; i < na; i++)
        for (int k = 0; k < na; k++) {
            cd uu = cjmul(su[2 * i], sv[2 * k]), ud = cjmul(su[2 * i], sv[2 * k + 1]);
            cd du = cjmul(su[2 * i + 1], sv[2 * k]), dd = cjmul(su[2 * i + 1], sv[2 * k + 1]);
            o[i * na + k] = cadd(uu, dd);
            if (sig) {
                sig[i * na + k][0] = cadd(ud, du);
                sig[i * na + k][1] = cimul(csub(du, ud));
                sig[i * na + k][2] = csub(uu, dd);
            }
        }
}

/* One species' overlap matrix and its minors, in the singular-vector basis: b_orb = U diag(s) V^†,
 * L = conj(cu U), R = cv V (packet x mode), eta = det U det V^†. */
typedef struct {
    int n;
    cd braw[M04_MAXN * M04_MAXN];       /* <u_i|v_k> times the spatial overlap */
    cd u[M04_MAXN * M04_MAXN], v[M04_MAXN * M04_MAXN];
    cd L[M04_MAXN * M04_MAXN], R[M04_MAXN * M04_MAXN];
    cd eta, det;
    double s[M04_MAXN];
    double p1[M04_MAXN];                /* product of the s but one */
    double p2[M04_MAXN * M04_MAXN];     /* ... but two (0 on the diagonal) */
    cd c1[M04_MAXN * M04_MAXN];         /* packet one-body cofactor, sum conj(cu) C1 cv */
} m04_minors;

static void m04_minors_eval(const m04_plan *p, const m04_points *pts, int sp, const cd *o, m04_minors *m) {
    int n = p->sp[sp].na;
    m->n = n;
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++) m->braw[i * n + k] = cmul(o[i * n + k], pts->ov[p->pt[sp][sp][i][k]]);
    cd orb[M04_MAXN * M04_MAXN], vh[M04_MAXN * M04_MAXN];
    m04_hcong(n, p->sp[sp].cu, m->braw, p->sp[sp].cv, orb);
    m04_svd(n, orb, m->u, m->s, m->v);
    for (int a = 0; a < n; a++)
        for (int c = 0; c < n; c++) vh[a * n + c] = cjg(m->v[c * n + a]);
    m->eta = cmul(m04_det(n, m->u), m04_det(n, vh));
    double prod = 1.0;
    for (int r = 0; r < n; r++) prod *= m->s[r];
    m->det = cscl(m->eta, prod);
    for (int a = 0; a < n; a++) {
        double x = 1.0;
        for (int r = 0; r < n; r++)
            if (r != a) x *= m->s[r];
        m->p1[a] = x;
        for (int b = 0; b < n; b++) {
            double y = a != b;
            for (int r = 0; r < n; r++)
                if (r != a && r != b) y *= m->s[r];
            m->p2[a * n + b] = y;
        }
    }
    cd cuU[M04_MAXN * M04_MAXN];
    m04_mm(n, n, n, p->sp[sp].cu, m->u, cuU);
    for (int i = 0; i < n * n; i++) m->L[i] = cjg(cuU[i]);
    m04_mm(n, n, n, p->sp[sp].cv, m->v, m->R);
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++) {
            cd s = {0.0, 0.0};
            for (int a = 0; a < n; a++) cacc(&s, cscl(cmul(m->L[i * n + a], m->R[k * n + a]), m->p1[a]));
            m->c1[i * n + k] = cmul(m->eta, s);
        }
}

/* Packet two-body cofactor p2[i j k l] (bra i j, ket k l), antisymmetric in each pair. */
static void m04_cof2(const m04_minors *m, cd *p2) {
    int n = m->n, np2 = M04_TRI(n);
    cd lam[M04_MAXP2 * M04_MAXP2], rho[M04_MAXP2 * M04_MAXP2];
    memset(p2, 0, sizeof(cd) * (size_t)n * n * n * n);
    int I = 0;
    for (int i = 0; i < n; i++)
        for (int jj = i + 1; jj < n; jj++, I++) {
            int A = 0;
            for (int a = 0; a < n; a++)
                for (int b = a + 1; b < n; b++, A++) {
                    lam[I * np2 + A] = csub(cmul(m->L[i * n + a], m->L[jj * n + b]), cmul(m->L[i * n + b], m->L[jj * n + a]));
                    cd r = csub(cmul(m->R[i * n + a], m->R[jj * n + b]), cmul(m->R[i * n + b], m->R[jj * n + a]));
                    rho[I * np2 + A] = cmul(m->eta, cscl(r, m->p2[a * n + b]));
                }
        }
    I = 0;
    for (int i = 0; i < n; i++)
        for (int jj = i + 1; jj < n; jj++, I++) {
            int K = 0;
            for (int k = 0; k < n; k++)
                for (int l = k + 1; l < n; l++, K++) {
                    cd s = {0.0, 0.0};
                    for (int A = 0; A < np2; A++) cmac(&s, lam[I * np2 + A], rho[K * np2 + A]);
                    cd ms = cscl(s, -1.0);
                    p2[((i * n + jj) * n + k) * n + l] = s;
                    p2[((jj * n + i) * n + k) * n + l] = ms;
                    p2[((i * n + jj) * n + l) * n + k] = ms;
                    p2[((jj * n + i) * n + l) * n + k] = s;
                }
        }
}

/* mode-basis contraction of the one-body cofactor with an orbital operator already in modes: C1 : X */
static cd m04_c1_dot(const m04_minors *m, const cd *x) {
    cd s = {0.0, 0.0};
    for (int a = 0; a < m->n; a++) cacc(&s, cscl(x[a * m->n + a], m->p1[a]));
    return cmul(m->eta, s);
}

/* sum C2_abcd X_ac Y_bd for X, Y in the mode basis */
static cd m04_c2_dot(const m04_minors *m, const cd *x, const cd *y) {
    int n = m->n;
    cd s = {0.0, 0.0};
    for (int a = 0; a < n; a++)
        for (int b = 0; b < n; b++) {
            if (a == b) continue;
            cd t = csub(cmul(x[a * n + a], y[b * n + b]), cmul(x[a * n + b], y[b * n + a]));
            cacc(&s, cscl(t, m->p2[a * n + b]));
        }
    return cmul(m->eta, s);
}

/* orbital-basis matrix f (given in orbitals) taken to modes: W^† f W */
static void m04_to_modes(int n, const cd *w, const cd *f, cd *out) { m04_hcong(n, w, f, w, out); }

/* 0.5 (Fu K + K Fv) */
static void m04_symm(int n, const cd *fu, const cd *k, const cd *fv, cd *out) {
    cd a[M04_MAXN * M04_MAXN], b[M04_MAXN * M04_MAXN];
    m04_mm(n, n, n, fu, k, a);
    m04_mm(n, n, n, k, fv, b);
    for (int i = 0; i < n * n; i++) out[i] = cscl(cadd(a[i], b[i]), 0.5);
}

/* ---------------------------------------------------------------- driver ------------------------------------ */

static int m04_check(const m04_job *j) {
    if (j->np < 1 || j->nn < 1 || j->np > M04_MAXN || j->nn > M04_MAXN || j->nrot < 1) return 1;
    return 0;
}

/* Rotations are independent items; each writes only its own outputs, so results do not depend on the thread count.
 * `work` is a rough size of one item: a call gets one thread per M04_THREAD_WORK of it, since a thread given too little
 * costs more than it saves. 1e5 until 2026-12-07; 2000 makes a full main() 16 to 20% faster on cake and tosh
 * (nuclear/theory/results/ilk-shared-pool.md). */
#define M04_THREAD_WORK 2000
static int m04_each_rotation(m04_job *j, par_item_fn fn, void *ctx, size_t scratch, long work) {
    long nth = par_threads((long)j->nthreads);
    long worth = 1 + work * (long)j->nrot / M04_THREAD_WORK;
    if (nth > worth) nth = worth;
    j->stats[4] = nth < j->nrot ? nth : j->nrot;
    return par_run(nth, (long)j->nrot, 1, scratch, fn, ctx) ? 2 : 0;
}

#endif
