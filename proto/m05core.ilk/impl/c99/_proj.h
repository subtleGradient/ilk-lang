/* m05core: shared, width-independent code of the M05 Stage 2 O(3) projection kernel.
 *
 * Ports su4_proj_alphasq of Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py (upstream 03af72a,
 * B. T. Bair-Mosheh). The physics is the author's; this file only re-arranges the arithmetic. This header holds
 * the argument struct, the small linear algebra, the rotation screen and deduplication, and the thread pool.
 * _vec.h holds the per-rotation Hamiltonian kernel, instantiated once per vector width.
 *
 * All arrays are C-contiguous binary64. Matrices are na x na unless noted. Self-contained: needs only libc,
 * libm and pthreads, so a binding can compile one cell file without ilk.
 */
#ifndef M05_PROJ_COMMON_H
#define M05_PROJ_COMMON_H

#include <math.h>
#include <pthread.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define M05_NG 28     /* Gaussians of the two-body expansion (eng.betas) */
#define M05_NA5 5     /* Gaussians of the pocket-depth expansion (eng.al5) */
#define M05_MAX_NA 32 /* alpha clusters; the author's largest core has 14 */

/* bits of 2^(j/64), j = 0..63, correctly rounded (generated with 40-digit decimal arithmetic) */
static const uint64_t m05_exp2_64[64] = {
    0x3ff0000000000000ull, 0x3ff02c9a3e778061ull, 0x3ff059b0d3158574ull, 0x3ff0874518759bc8ull,
    0x3ff0b5586cf9890full, 0x3ff0e3ec32d3d1a2ull, 0x3ff11301d0125b51ull, 0x3ff1429aaea92de0ull,
    0x3ff172b83c7d517bull, 0x3ff1a35beb6fcb75ull, 0x3ff1d4873168b9aaull, 0x3ff2063b88628cd6ull,
    0x3ff2387a6e756238ull, 0x3ff26b4565e27cddull, 0x3ff29e9df51fdee1ull, 0x3ff2d285a6e4030bull,
    0x3ff306fe0a31b715ull, 0x3ff33c08b26416ffull, 0x3ff371a7373aa9cbull, 0x3ff3a7db34e59ff7ull,
    0x3ff3dea64c123422ull, 0x3ff4160a21f72e2aull, 0x3ff44e086061892dull, 0x3ff486a2b5c13cd0ull,
    0x3ff4bfdad5362a27ull, 0x3ff4f9b2769d2ca7ull, 0x3ff5342b569d4f82ull, 0x3ff56f4736b527daull,
    0x3ff5ab07dd485429ull, 0x3ff5e76f15ad2148ull, 0x3ff6247eb03a5585ull, 0x3ff6623882552225ull,
    0x3ff6a09e667f3bcdull, 0x3ff6dfb23c651a2full, 0x3ff71f75e8ec5f74ull, 0x3ff75feb564267c9ull,
    0x3ff7a11473eb0187ull, 0x3ff7e2f336cf4e62ull, 0x3ff82589994cce13ull, 0x3ff868d99b4492edull,
    0x3ff8ace5422aa0dbull, 0x3ff8f1ae99157736ull, 0x3ff93737b0cdc5e5ull, 0x3ff97d829fde4e50ull,
    0x3ff9c49182a3f090ull, 0x3ffa0c667b5de565ull, 0x3ffa5503b23e255dull, 0x3ffa9e6b5579fdbfull,
    0x3ffae89f995ad3adull, 0x3ffb33a2b84f15fbull, 0x3ffb7f76f2fb5e47ull, 0x3ffbcc1e904bc1d2ull,
    0x3ffc199bdd85529cull, 0x3ffc67f12e57d14bull, 0x3ffcb720dcef9069ull, 0x3ffd072d4a07897cull,
    0x3ffd5818dcfba487ull, 0x3ffda9e603db3285ull, 0x3ffdfc97337b9b5full, 0x3ffe502ee78b3ff6ull,
    0x3ffea4afa2a490daull, 0x3ffefa1bee615a27ull, 0x3fff50765b6e4540ull, 0x3fffa7c1819e90d8ull,
};

/* One side (bra u or ket v) of a configuration: the fields of prep_su4_cfg the kernel reads. */
typedef struct {
    const double *pts;          /* [na,3] */
    const double *c;            /* [na,na] orthonormalizer */
    const double *fp, *fn;      /* [na,na] */
    const double *dfp, *dfn;    /* [na,na] */
    const double *dtp, *dtn;    /* [na,na] */
    const double *ptan;         /* [na,3,3] */
} m05_side;

typedef struct {
    int64_t na, nrot, nthreads; /* nthreads <= 0: one per online CPU */
    m05_side u, v;
    double b_w;
    const double *rm;           /* [nrot,3,3] */
    const double *w0;           /* [nrot] */
    /* engine bank */
    const double *al5;          /* [5] */
    const double *s_pn, *s_pp, *s_nn;                 /* [5] */
    const double *betas;        /* [28] */
    const double *vcoul;        /* [28] */
    const double *v0_pp, *v0_nn, *v0_c1, *v0_c0;      /* [28] */
    const double *dv_pp, *dv_nn, *dv_c1, *dv_c0;      /* [28] */
    const double *v1pp_od, *v1nn_od, *vc_od, *v0_od;  /* [28] */
    const double *poly_vc, *poly_v0;                  /* [5,28], ascending powers */
    double coul_3b, w3_mid, s_pp_4, s_pn_4;
    double hbar_c, hb2_2m0, m_p, m_n;
    /* results */
    double out[4];              /* n_acc, h_c3_acc, h_locv_acc, r_acc */
    int64_t stats[8];           /* nrot, active, representatives, centres, rows, centre lanes, vector width, threads */
} m05_job;

/* ---------------------------------------------------------------- thread pool ------------------------------- */

typedef void (*m05_item_fn)(void *ctx, long item, void *scratch);

typedef struct {
    m05_item_fn fn;
    void *ctx;
    long n, grain;
    long next;
    size_t scratch_bytes;
    int failed;
} m05_pool;

static void *m05_worker(void *arg) {
    m05_pool *p = (m05_pool *)arg;
    void *scratch = NULL;
    if (p->scratch_bytes && posix_memalign(&scratch, 64, p->scratch_bytes)) {
        __atomic_store_n(&p->failed, 1, __ATOMIC_RELAXED);
        return NULL;
    }
    for (;;) {
        long i0 = __atomic_fetch_add(&p->next, p->grain, __ATOMIC_RELAXED);
        if (i0 >= p->n) break;
        long i1 = i0 + p->grain < p->n ? i0 + p->grain : p->n;
        for (long i = i0; i < i1; i++) p->fn(p->ctx, i, scratch);
    }
    free(scratch);
    return NULL;
}

/* Run fn(ctx, i) for i in [0,n). Every item writes only its own slot, so results do not depend on the thread
 * count or the schedule. Returns 0, or 1 on allocation failure. */
static int m05_parallel(long nthreads, long n, long grain, size_t scratch_bytes, m05_item_fn fn, void *ctx) {
    m05_pool p = {fn, ctx, n, grain, 0, scratch_bytes, 0};
    pthread_t tid[256];
    long started = 0;
    if (nthreads > 256) nthreads = 256;
    if (nthreads > (n + grain - 1) / grain) nthreads = (n + grain - 1) / grain;
    for (long t = 1; t < nthreads; t++)
        if (pthread_create(&tid[started], NULL, m05_worker, &p) == 0) started++;
    m05_worker(&p);
    for (long t = 0; t < started; t++) pthread_join(tid[t], NULL);
    return p.failed || (p.next < n);
}

static long m05_threads(long requested) {
    if (requested > 0) return requested > 256 ? 256 : requested;
    long n = sysconf(_SC_NPROCESSORS_ONLN);
    return n > 0 ? (n > 256 ? 256 : n) : 1;
}

/* ---------------------------------------------------------------- small linear algebra ---------------------- */

/* c = a b (n x n) */
static void m05_matmul(int n, const double *a, const double *b, double *c) {
    for (int i = 0; i < n; i++) {
        double *ci = c + (size_t)i * n;
        for (int j = 0; j < n; j++) ci[j] = 0.0;
        for (int k = 0; k < n; k++) {
            double aik = a[i * n + k];
            for (int j = 0; j < n; j++) ci[j] += aik * b[k * n + j];
        }
    }
}

/* out = cu^T m cv */
static void m05_congruence(int n, const double *cu, const double *m, const double *cv, double *out, double *tmp) {
    m05_matmul(n, m, cv, tmp);
    for (int a = 0; a < n; a++)
        for (int c = 0; c < n; c++) {
            double s = 0.0;
            for (int i = 0; i < n; i++) s += cu[i * n + a] * tmp[i * n + c];
            out[a * n + c] = s;
        }
}

/* |det| by LU with partial pivoting; a is destroyed. */
static double m05_absdet(int n, double *a) {
    double det = 1.0;
    for (int k = 0; k < n; k++) {
        int piv = k;
        for (int i = k + 1; i < n; i++)
            if (fabs(a[i * n + k]) > fabs(a[piv * n + k])) piv = i;
        if (a[piv * n + k] == 0.0) return 0.0;
        if (piv != k)
            for (int j = k; j < n; j++) {
                double t = a[k * n + j];
                a[k * n + j] = a[piv * n + j];
                a[piv * n + j] = t;
            }
        det *= fabs(a[k * n + k]);
        double inv = 1.0 / a[k * n + k];
        for (int i = k + 1; i < n; i++) {
            double f = a[i * n + k] * inv;
            for (int j = k + 1; j < n; j++) a[i * n + j] -= f * a[k * n + j];
        }
    }
    return det;
}

/* One-sided (Hestenes) Jacobi SVD of the n x n matrix a (row-major). On return w[j*n+i] holds column j of
 * a V = U S, v[j*n+i] column j of V (if v != NULL), and s[j] its singular value (unsorted). */
static void m05_jacobi(int n, const double *a, double *w, double *v, double *s) {
    for (int j = 0; j < n; j++)
        for (int i = 0; i < n; i++) w[j * n + i] = a[i * n + j];
    if (v)
        for (int j = 0; j < n; j++)
            for (int i = 0; i < n; i++) v[j * n + i] = (i == j);
    for (int sweep = 0; sweep < 60; sweep++) {
        int rotated = 0;
        for (int p = 0; p < n - 1; p++)
            for (int q = p + 1; q < n; q++) {
                double *wp = w + p * n, *wq = w + q * n;
                double app = 0.0, aqq = 0.0, apq = 0.0;
                for (int i = 0; i < n; i++) {
                    app += wp[i] * wp[i];
                    aqq += wq[i] * wq[i];
                    apq += wp[i] * wq[i];
                }
                if (!(fabs(apq) > 1e-15 * sqrt(app * aqq))) continue;
                rotated = 1;
                double zeta = (aqq - app) / (2.0 * apq);
                double t = (zeta >= 0.0 ? 1.0 : -1.0) / (fabs(zeta) + sqrt(1.0 + zeta * zeta));
                double cs = 1.0 / sqrt(1.0 + t * t), sn = cs * t;
                for (int i = 0; i < n; i++) {
                    double x = wp[i], y = wq[i];
                    wp[i] = cs * x - sn * y;
                    wq[i] = sn * x + cs * y;
                }
                if (v) {
                    double *vp = v + p * n, *vq = v + q * n;
                    for (int i = 0; i < n; i++) {
                        double x = vp[i], y = vq[i];
                        vp[i] = cs * x - sn * y;
                        vq[i] = sn * x + cs * y;
                    }
                }
            }
        if (!rotated) break;
    }
    for (int j = 0; j < n; j++) {
        double ss = 0.0;
        for (int i = 0; i < n; i++) ss += w[j * n + i] * w[j * n + i];
        s[j] = sqrt(ss);
    }
}

/* ---------------------------------------------------------------- rotation screen and deduplication --------- */

typedef struct {
    int64_t k[4];
} m05_key;

typedef struct {
    const m05_job *job;
    double *wdet;     /* [nrot] w0 * det^4 */
    double *det4;     /* [nrot] */
    unsigned char *ok; /* [nrot] passes both thresholds */
    m05_key *key;     /* [nrot] */
    double wmax;
} m05_screen;

/* Rotated ket points, squared distances and raw overlaps of rotation e. */
static void m05_geometry(const m05_job *j, long e, double *ptsv, double *d2, double *b) {
    int na = (int)j->na;
    const double *rm = j->rm + 9 * e;
    double b2 = j->b_w * j->b_w;
    for (int i = 0; i < na; i++)
        for (int m = 0; m < 3; m++) {
            double s = 0.0;
            for (int c = 0; c < 3; c++) s += j->v.pts[i * 3 + c] * rm[m * 3 + c];
            ptsv[i * 3 + m] = s;
        }
    for (int i = 0; i < na; i++)
        for (int k = 0; k < na; k++) {
            double s = 0.0;
            for (int m = 0; m < 3; m++) {
                double z = j->u.pts[i * 3 + m] - ptsv[k * 3 + m];
                s += z * z;
            }
            d2[i * na + k] = s;
            b[i * na + k] = exp(-s / (4.0 * b2));
        }
}

static void m05_screen_det(void *ctx, long e, void *scratch) {
    (void)scratch;
    m05_screen *sc = (m05_screen *)ctx;
    const m05_job *j = sc->job;
    int na = (int)j->na;
    double ptsv[3 * M05_MAX_NA], d2[M05_MAX_NA * M05_MAX_NA], b[M05_MAX_NA * M05_MAX_NA];
    double orb[M05_MAX_NA * M05_MAX_NA], tmp[M05_MAX_NA * M05_MAX_NA];
    m05_geometry(j, e, ptsv, d2, b);
    m05_congruence(na, j->u.c, b, j->v.c, orb, tmp);
    double det = m05_absdet(na, orb);
    double d4 = (det * det) * (det * det);
    sc->det4[e] = d4;
    sc->wdet[e] = j->w0[e] * d4;
}

static void m05_screen_key(void *ctx, long e, void *scratch) {
    (void)scratch;
    m05_screen *sc = (m05_screen *)ctx;
    const m05_job *j = sc->job;
    int na = (int)j->na;
    sc->ok[e] = 0;
    if (!(sc->wdet[e] > 1e-6 * sc->wmax)) return;
    double ptsv[3 * M05_MAX_NA], d2[M05_MAX_NA * M05_MAX_NA], b[M05_MAX_NA * M05_MAX_NA];
    double orb[M05_MAX_NA * M05_MAX_NA], tmp[M05_MAX_NA * M05_MAX_NA];
    double w[M05_MAX_NA * M05_MAX_NA], s[M05_MAX_NA];
    m05_geometry(j, e, ptsv, d2, b);
    m05_congruence(na, j->u.c, b, j->v.c, orb, tmp);
    m05_jacobi(na, orb, w, NULL, s);
    double smin = s[0], ssum = 0.0;
    for (int i = 0; i < na; i++) {
        if (s[i] < smin) smin = s[i];
        ssum += s[i];
    }
    if (!(smin > 1e-11)) return;
    double s2 = 0.0, s3 = 0.0, sm = 0.0;
    for (int i = 0; i < na; i++)
        for (int k = 0; k < na; k++) {
            double x = b[i * na + k], m2 = 0.0;
            for (int m = 0; m < 3; m++) {
                double c = 0.5 * (j->u.pts[i * 3 + m] + ptsv[k * 3 + m]);
                m2 += c * c;
            }
            s2 += x * x;
            s3 += x * x * x;
            sm += x * m2;
        }
    /* the author's key: each sum rounded to 7 decimals */
    sc->key[e].k[0] = llrint(s2 * 1e7);
    sc->key[e].k[1] = llrint(s3 * 1e7);
    sc->key[e].k[2] = llrint(sm * 1e7);
    sc->key[e].k[3] = llrint(ssum * 1e7);
    sc->ok[e] = 1;
}

static uint64_t m05_hash(const m05_key *k) {
    uint64_t h = 1469598103934665603ull;
    for (int i = 0; i < 4; i++) {
        h ^= (uint64_t)k->k[i];
        h *= 1099511628211ull;
        h ^= h >> 29;
    }
    return h;
}

/* Representatives in first-occurrence order, each with the summed quadrature weight of its class.
 * rep_e and rep_w hold nrot entries. Returns the number of representatives, or -1 (allocation). */
static long m05_representatives(const m05_job *j, long nth, long *rep_e, double *rep_w, double *det4,
                                long *n_active) {
    long n = j->nrot, nrep = -1;
    m05_screen sc = {j, NULL, det4, NULL, NULL, 0.0};
    sc.wdet = (double *)malloc((size_t)n * sizeof(double));
    sc.ok = (unsigned char *)malloc((size_t)n);
    sc.key = (m05_key *)malloc((size_t)n * sizeof(m05_key));
    size_t cap = 16;
    while (cap < 2 * (size_t)n) cap *= 2;
    long *slot = (long *)malloc(cap * sizeof(long));
    if (!sc.wdet || !sc.ok || !sc.key || !slot) goto done;
    if (m05_parallel(nth, n, 64, 0, m05_screen_det, &sc)) goto done;
    sc.wmax = sc.wdet[0];
    for (long e = 1; e < n; e++)
        if (sc.wdet[e] > sc.wmax) sc.wmax = sc.wdet[e];
    if (m05_parallel(nth, n, 64, 0, m05_screen_key, &sc)) goto done;
    for (size_t i = 0; i < cap; i++) slot[i] = -1;
    nrep = 0;
    *n_active = 0;
    for (long e = 0; e < n; e++) {
        if (!sc.ok[e]) continue;
        ++*n_active;
        size_t h = (size_t)m05_hash(&sc.key[e]) & (cap - 1);
        for (;;) {
            long r = slot[h];
            if (r < 0) {
                slot[h] = nrep;
                rep_e[nrep] = e;
                rep_w[nrep] = j->w0[e];
                nrep++;
                break;
            }
            if (!memcmp(&sc.key[rep_e[r]], &sc.key[e], sizeof(m05_key))) {
                rep_w[r] += j->w0[e];
                break;
            }
            h = (h + 1) & (cap - 1);
        }
    }
done:
    free(sc.wdet);
    free(sc.ok);
    free(sc.key);
    free(slot);
    return nrep;
}

/* ---------------------------------------------------------------- per-job constants ------------------------- */

#define M05_NJ 11 /* J functionals: even, odd, dvpp+dvnn, coul, dvpp, dvnn, dv_c, pn1..pn4 */

typedef struct {
    double jw[M05_NJ][M05_NG] __attribute__((aligned(32))); /* den28^-1.5 * weight */
    double jrate[M05_NG] __attribute__((aligned(32)));      /* -beta/den28 */
    double chan[M05_NA5][3];   /* pref3 * (s_pn, s_pp, s_nn) */
    double rate3[M05_NA5];     /* -b_eff3 */
    double f_bar, df_cm, dt_cm, r_sig_pn;
    double m_tot, b2, den_co_pref, co_rate;
    long stride_lanes;         /* na rounded up to the vector width */
} m05_consts;

static void m05_constants(const m05_job *j, long vw, m05_consts *k) {
    int na = (int)j->na;
    double b2 = j->b_w * j->b_w;
    k->b2 = b2;
    k->m_tot = 2.0 * (double)na * (j->m_p + j->m_n);
    for (int g = 0; g < M05_NG; g++) {
        double den = 1.0 + (2.0 * b2) * j->betas[g];
        double pref = pow(den, -1.5), vc = j->vcoul[g];
        double pn[5];
        for (int d = 0; d < 5; d++) pn[d] = 3.0 * j->poly_vc[d * M05_NG + g] + 1.0 * j->poly_v0[d * M05_NG + g];
        k->jrate[g] = -(j->betas[g] / den);
        k->jw[0][g] = pref * ((j->v0_pp[g] - vc) + vc + j->v0_nn[g] + 3.0 * j->v0_c1[g] + 1.0 * j->v0_c0[g]);
        k->jw[1][g] = pref * (3.0 * (j->v1pp_od[g] - vc) + 3.0 * vc + 3.0 * j->v1nn_od[g] + 3.0 * j->vc_od[g] +
                              1.0 * j->v0_od[g]);
        k->jw[2][g] = pref * (j->dv_pp[g] + j->dv_nn[g]);
        k->jw[3][g] = pref * vc;
        k->jw[4][g] = pref * j->dv_pp[g];
        k->jw[5][g] = pref * j->dv_nn[g];
        k->jw[6][g] = pref * (3.0 * j->dv_c1[g] + 1.0 * j->dv_c0[g]);
        for (int d = 1; d < 5; d++) k->jw[6 + d][g] = pref * pn[d];
    }
    for (int a = 0; a < M05_NA5; a++) {
        double den = 1.0 + 1.5 * b2 * j->al5[a];
        double pref = pow(den, -1.5);
        k->rate3[a] = -(j->al5[a] / den);
        k->chan[a][0] = pref * j->s_pn[a];
        k->chan[a][1] = pref * j->s_pp[a];
        k->chan[a][2] = pref * j->s_nn[a];
    }
    double fb = 0.0, df = 0.0, dt = 0.0;
    const double *dg[3][4] = {{j->u.fp, j->u.fn, j->v.fp, j->v.fn},
                              {j->u.dfp, j->u.dfn, j->v.dfp, j->v.dfn},
                              {j->u.dtp, j->u.dtn, j->v.dtp, j->v.dtn}};
    double *acc[3] = {&fb, &df, &dt};
    for (int t = 0; t < 3; t++)
        for (int q = 0; q < 4; q++) {
            double s = 0.0;
            for (int i = 0; i < na; i++) s += dg[t][q][i * na + i];
            *acc[t] += s / na;
        }
    k->f_bar = 0.25 * fb;
    k->df_cm = na > 1 ? 0.25 * df : 0.0;
    k->dt_cm = na > 1 ? 0.25 * dt : 0.0;
    k->r_sig_pn = (j->s_pp_4 + j->s_pn_4) / j->w3_mid;
    k->den_co_pref = pow(2.0, -1.5);
    k->co_rate = -((1.0 / (2.0 * b2)) / 2.0);
    k->stride_lanes = ((na + vw - 1) / vw) * vw;
}

typedef struct {
    const m05_job *job;
    const m05_consts *k;
    const long *rep_e;
    const double *det4;
    double (*res)[4];  /* [nrep] n_eff, h_c3, h_locv, r2 term (unweighted) */
    int64_t centres, rows;
} m05_repctx;

typedef int (*m05_kernel_fn)(m05_item_fn rep_fn, size_t scratch, m05_job *j, long vw);

/* The whole projection, for one instantiation of the per-representative kernel. 0 ok, 1 bad size, 2 memory. */
static int m05_run(m05_job *j, long vw, m05_item_fn rep_fn) {
    long na = (long)j->na, nrot = (long)j->nrot;
    if (na < 2 || na > M05_MAX_NA || nrot < 1) return 1;
    long nth = m05_threads((long)j->nthreads);
    m05_consts k __attribute__((aligned(32)));
    m05_constants(j, vw, &k);
    long *rep_e = (long *)malloc((size_t)nrot * sizeof(long));
    double *rep_w = (double *)malloc((size_t)nrot * sizeof(double));
    double *det4 = (double *)malloc((size_t)nrot * sizeof(double));
    double(*res)[4] = NULL;
    long nrep, n_active = 0;
    int rc = 2;
    if (!rep_e || !rep_w || !det4) goto done;
    nrep = m05_representatives(j, nth, rep_e, rep_w, det4, &n_active);
    if (nrep < 0) goto done;
    res = malloc((size_t)(nrep ? nrep : 1) * sizeof *res);
    if (!res) goto done;
    m05_repctx ctx = {j, &k, rep_e, det4, res, 0, 0};
    long ls = k.stride_lanes;
    /* scratch: mx,my,mz,B,G_lanes,T0,T1,T2 (na*ls each), Gcol (na*ls), K (3*na*ls), small matrices */
    size_t scratch = sizeof(double) * ((size_t)12 * na * ls + (size_t)40 * na * na + (size_t)64 * na + 64);
    if (m05_parallel(nth, nrep, 1, scratch, rep_fn, &ctx)) goto done;
    double acc[4] = {0, 0, 0, 0};
    for (long r = 0; r < nrep; r++) {
        double wn = rep_w[r] * res[r][0];
        acc[0] += wn;
        acc[1] += wn * res[r][1];
        acc[2] += wn * res[r][2];
        acc[3] += wn * res[r][3];
    }
    memcpy(j->out, acc, sizeof acc);
    j->stats[0] = nrot;
    j->stats[1] = n_active;
    j->stats[2] = nrep;
    j->stats[3] = ctx.centres;
    j->stats[4] = ctx.rows;
    j->stats[5] = ctx.centres * na * ls;
    j->stats[6] = vw;
    j->stats[7] = nth;
    rc = 0;
done:
    free(rep_e);
    free(rep_w);
    free(det4);
    free(res);
    return rc;
}

#endif
