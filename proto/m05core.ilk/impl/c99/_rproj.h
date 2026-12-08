/* m05core column rproj: the radius-only part of M05's O(3) projection (upstream 03af72a, su4_proj_alphasq; the
 * physics and formulas are B. T. Bair-Mosheh's). It forms n_acc and r_acc and no Hamiltonian term.
 *
 * Two arrangements, chosen by job->dedup:
 *   0 (default)  every rotation is summed, and nothing is decomposed. With B the raw overlaps of one rotation,
 *                gp_e = c_u (c_u^T B c_v)^-T c_v^T = B^-T, so r2_1b = tr(B^-1 (B o W)), W_ik = |m_ik|^2 + 1.5 b^2,
 *                and |det b_orb| = |det c_u| |det c_v| |det B|. Rotations run ILK_VW at a time, one per lane
 *                (_rvec.h). The author's screen is kept exactly: w0 det^4 > 1e-6 max, and sigma_min > 1e-11.
 *                sigma_min is certified by det alone, since sigma_min >= |det| / sigma_max^(na-1) and sigma_max <= L
 *                (L from the two configurations' own orbital Gram matrices, 1 when c orthonormalizes); a Jacobi SVD
 *                runs only for a rotation that this bound does not certify.
 *   1            the author's arrangement: _proj.h's screen, deduplication and gp_e, one representative at a time.
 *                (n_acc, r_acc) equal column proj's bit for bit. Kept as the comparison: its screen needs a Jacobi
 *                SVD per rotation, which costs more than the radius it saves.
 */
#ifndef M05_RPROJ_H
#define M05_RPROJ_H

#include "_proj.h"

typedef struct {
    int64_t na, nrot, nthreads, dedup;
    const double *u_pts, *u_c, *v_pts, *v_c; /* [na,3], [na,na] */
    double b_w;
    const double *rm, *w0;                   /* [nrot,3,3], [nrot] */
    double sig_p, sig_n;                     /* the bra's mean pocket eigenvalues, prep_su4_cfg fields 11 and 12 */
    double out[3];                           /* n_acc, r_acc, sig_m */
    int64_t stats[8];                        /* nrot, active, representatives, solved, svd fallbacks, 0, width, threads */
} m05_rjob;

#define M05_RBLOCK 64 /* rotations per work item; a multiple of every vector width */

typedef struct {
    const m05_rjob *job;
    double *det4, *r2; /* [nrot]; r2 is NaN where it was not needed */
    double dcuv;       /* |det c_u| |det c_v| */
    double certify;    /* |det b_orb| above this proves sigma_min > 1e-11 */
    uint64_t wmax;     /* bits of the running max of w0 det^4: a lower bound of the final one, so skipping is safe */
} m05_rctx;

static double m05_rmax_read(const m05_rctx *c) {
    uint64_t u = __atomic_load_n(&c->wmax, __ATOMIC_RELAXED);
    double d;
    memcpy(&d, &u, sizeof d);
    return d;
}

static void m05_rmax_raise(m05_rctx *c, double x) {
    uint64_t old = __atomic_load_n(&c->wmax, __ATOMIC_RELAXED), neu;
    memcpy(&neu, &x, sizeof neu);
    for (;;) {
        double d;
        memcpy(&d, &old, sizeof d);
        if (!(x > d)) return;
        if (__atomic_compare_exchange_n(&c->wmax, &old, neu, 1, __ATOMIC_RELAXED, __ATOMIC_RELAXED)) return;
    }
}

/* L >= sigma_max of c^T B(pts,pts) c: its largest absolute row sum (symmetric matrix). 1 up to roundoff. */
static double m05_gram_norm(int na, const double *pts, const double *c, double b2) {
    double b[M05_MAX_NA * M05_MAX_NA], g[M05_MAX_NA * M05_MAX_NA], tmp[M05_MAX_NA * M05_MAX_NA];
    for (int i = 0; i < na; i++)
        for (int k = 0; k < na; k++) {
            double s = 0.0;
            for (int m = 0; m < 3; m++) {
                double z = pts[i * 3 + m] - pts[k * 3 + m];
                s += z * z;
            }
            b[i * na + k] = exp(-s / (4.0 * b2));
        }
    m05_congruence(na, c, b, c, g, tmp);
    double top = 0.0;
    for (int i = 0; i < na; i++) {
        double s = 0.0;
        for (int k = 0; k < na; k++) s += fabs(g[i * na + k]);
        if (s > top) top = s;
    }
    return top;
}

/* The job as the part of m05_job that _proj.h's geometry, screen and gp_e read. */
static m05_job m05_rview(const m05_rjob *r) {
    m05_job j;
    memset(&j, 0, sizeof j);
    j.na = r->na, j.nrot = r->nrot, j.nthreads = r->nthreads;
    j.u.pts = r->u_pts, j.u.c = r->u_c, j.v.pts = r->v_pts, j.v.c = r->v_c;
    j.b_w = r->b_w, j.rm = r->rm, j.w0 = r->w0;
    return j;
}

typedef struct {
    const m05_job *job;
    const long *rep_e;
    double *r2; /* [nrep] */
} m05_rrep;

/* dedup=1: the r^2 term of one representative, the same operations as _vec.h's. */
static void m05_rrep_fn(void *vctx, long item, void *scratch) {
    (void)scratch;
    m05_rrep *c = (m05_rrep *)vctx;
    const m05_job *j = c->job;
    int na = (int)j->na;
    double ptsv[3 * M05_MAX_NA], d2[M05_MAX_NA * M05_MAX_NA], b[M05_MAX_NA * M05_MAX_NA];
    double orb[M05_MAX_NA * M05_MAX_NA], tmp[M05_MAX_NA * M05_MAX_NA], w[M05_MAX_NA * M05_MAX_NA];
    double vv[M05_MAX_NA * M05_MAX_NA], s[M05_MAX_NA], ginv[M05_MAX_NA * M05_MAX_NA], g[M05_MAX_NA * M05_MAX_NA];
    double b2 = j->b_w * j->b_w;
    m05_geometry(j, c->rep_e[item], ptsv, d2, b);
    m05_gp(j, b, orb, tmp, w, vv, s, ginv, g);
    double r2_1b = 0.0;
    for (int i = 0; i < na; i++)
        for (int k = 0; k < na; k++) {
            double mm[3];
            for (int m = 0; m < 3; m++) mm[m] = 0.5 * (j->u.pts[i * 3 + m] + ptsv[k * 3 + m]);
            r2_1b += g[i * na + k] * b[i * na + k] * (mm[0] * mm[0] + mm[1] * mm[1] + mm[2] * mm[2] + 1.5 * b2);
        }
    c->r2[item] = (r2_1b / (double)na) - ((1.5 * b2) / (double)(4 * na));
}

static int m05_rrun_dedup(m05_rjob *r, long nth) {
    long nrot = (long)r->nrot, n_active = 0, nrep = 0;
    m05_job j = m05_rview(r);
    long *rep_e = (long *)malloc((size_t)nrot * sizeof(long));
    double *rep_w = (double *)malloc((size_t)nrot * sizeof(double));
    double *det4 = (double *)malloc((size_t)nrot * sizeof(double));
    double *r2 = (double *)malloc((size_t)nrot * sizeof(double));
    int rc = 2;
    if (!rep_e || !rep_w || !det4 || !r2) goto done;
    nrep = m05_representatives(&j, nth, rep_e, rep_w, det4, &n_active);
    if (nrep < 0) goto done;
    m05_rrep ctx = {&j, rep_e, r2};
    if (par_run(nth, nrep, 4, 0, m05_rrep_fn, &ctx)) goto done;
    double n_acc = 0.0, r_acc = 0.0;
    for (long i = 0; i < nrep; i++) {
        double wn = rep_w[i] * det4[rep_e[i]];
        n_acc += wn;
        r_acc += wn * r2[i];
    }
    r->out[0] = n_acc, r->out[1] = r_acc;
    r->stats[1] = n_active, r->stats[2] = nrep, r->stats[3] = nrep, r->stats[4] = n_active;
    rc = 0;
done:
    free(rep_e);
    free(rep_w);
    free(det4);
    free(r2);
    return rc;
}

static int m05_rrun_all(m05_rjob *r, long nth, par_item_fn block_fn, size_t scratch) {
    long na = (long)r->na, nrot = (long)r->nrot;
    int n = (int)na;
    double tmp[M05_MAX_NA * M05_MAX_NA];
    m05_rctx c = {r, NULL, NULL, 0.0, 0.0, 0};
    memcpy(tmp, r->u_c, (size_t)(n * n) * sizeof(double));
    c.dcuv = m05_absdet(n, tmp);
    memcpy(tmp, r->v_c, (size_t)(n * n) * sizeof(double));
    c.dcuv *= m05_absdet(n, tmp);
    double lu = m05_gram_norm(n, r->u_pts, r->u_c, r->b_w * r->b_w);
    double lv = m05_gram_norm(n, r->v_pts, r->v_c, r->b_w * r->b_w);
    double top = sqrt(lu * lv);
    c.certify = 2e-11 * pow(top > 1.0 ? top : 1.0, (double)(n - 1)); /* factor 2: margin for det's roundoff */
    c.det4 = (double *)malloc((size_t)nrot * sizeof(double));
    c.r2 = (double *)malloc((size_t)nrot * sizeof(double));
    int rc = 2;
    long solved = 0, fallbacks = 0, active = 0;
    if (!c.det4 || !c.r2) goto done;
    if (par_run(nth, (nrot + M05_RBLOCK - 1) / M05_RBLOCK, 1, scratch, block_fn, &c)) goto done;
    double wmax = r->w0[0] * c.det4[0];
    for (long e = 1; e < nrot; e++)
        if (r->w0[e] * c.det4[e] > wmax) wmax = r->w0[e] * c.det4[e];
    m05_job j = m05_rview(r);
    double n_acc = 0.0, r_acc = 0.0;
    for (long e = 0; e < nrot; e++) {
        double wn = r->w0[e] * c.det4[e];
        if (c.r2[e] == c.r2[e]) solved++;
        if (!(wn > 1e-6 * wmax)) continue;
        double det = sqrt(sqrt(c.det4[e]));
        if (!(det > c.certify)) {
            double ptsv[3 * M05_MAX_NA], d2[M05_MAX_NA * M05_MAX_NA], b[M05_MAX_NA * M05_MAX_NA];
            double orb[M05_MAX_NA * M05_MAX_NA], w[M05_MAX_NA * M05_MAX_NA], s[M05_MAX_NA];
            m05_geometry(&j, e, ptsv, d2, b);
            m05_congruence(n, r->u_c, b, r->v_c, orb, tmp);
            m05_jacobi(n, orb, w, NULL, s);
            double smin = s[0];
            for (int i = 1; i < n; i++)
                if (s[i] < smin) smin = s[i];
            fallbacks++;
            if (!(smin > 1e-11)) continue;
        }
        active++;
        n_acc += wn;
        r_acc += wn * c.r2[e];
    }
    r->out[0] = n_acc, r->out[1] = r_acc;
    r->stats[1] = active, r->stats[2] = active, r->stats[3] = solved, r->stats[4] = fallbacks;
    rc = 0;
done:
    free(c.det4);
    free(c.r2);
    return rc;
}

/* The column, for one instantiation of the block kernel. 0 ok, 1 bad size, 2 memory. */
static int m05_rrun(m05_rjob *r, long vw, par_item_fn block_fn, size_t scratch) {
    long na = (long)r->na, nrot = (long)r->nrot;
    if (na < 2 || na > M05_MAX_NA || nrot < 1) return 1;
    long nth = par_threads((long)r->nthreads);
    memset(r->stats, 0, sizeof r->stats);
    int rc = r->dedup ? m05_rrun_dedup(r, nth) : m05_rrun_all(r, nth, block_fn, scratch);
    r->out[2] = 0.5 * (r->sig_p + r->sig_n);
    r->stats[0] = nrot;
    r->stats[6] = r->dedup ? 1 : vw;
    r->stats[7] = nth;
    return rc;
}

#endif
