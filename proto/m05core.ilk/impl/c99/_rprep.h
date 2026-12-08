/* m05core column rprep: the part of M05's prep_su4_cfg (upstream 03af72a, B. T. Bair-Mosheh) that the radius reads:
 * the centred points, the orbital matrix c, and the means of the eigenvalues of the proton and neutron pocket
 * matrices sp_orb, sn_orb. The formulas are the author's; the arrangement is ours.
 *
 * A mean eigenvalue is a trace over na, so no eigendecomposition of the pocket matrices and no 4-index transform is
 * needed. With B the self overlaps, P = c c^T, and K_ch(u,v) the Gaussian kernel between the midpoints u={i,k},
 * v={j,l} contracted with the channel's five weights:
 *     tr j_dir = sum P_ik P_jl B_ik B_jl K(ik,jl)     = w^T K w over the na(na+1)/2 distinct midpoints
 *     tr j_exc = sum P_il P_jk B_ik B_jl K(ik,jl)
 *     mean_p   = (2 tr j_dir[pp] - tr j_exc[pp] + 2 tr j_dir[pn]) / na, and n likewise with nn.
 * c = V / sqrt(max(ev, 1e-10)) as in the Python, with (ev, V) from the one-sided Jacobi of the symmetric B. The
 * columns' order, signs and bases within degenerate eigenvalues differ from LAPACK's; c c^T does not, and the radius
 * depends on c only through quantities invariant under c -> c Q.
 */
#ifndef M05_RPREP_H
#define M05_RPREP_H

#include "_proj.h"

typedef struct {
    int64_t na;
    const double *centres;                          /* [na,3], not centred */
    double b_w;
    const double *al5, *s_pp, *s_nn, *s_pn;         /* [5] */
    double *pts, *c;                                /* out [na,3], [na,na] */
    double sig_p, sig_n;                            /* out: prep_su4_cfg fields 11 and 12 */
} m05_pjob;

/* K[ch][u*stride + v] for ch = pp, nn, pn; mx, my, mz hold the midpoints, padded to stride (a multiple of the width) */
typedef void (*m05_ptable_fn)(const double *mx, const double *my, const double *mz, long nu, long stride,
                              const double *rate, const double (*chan)[3], double *k);

static int m05_prep(m05_pjob *p, m05_ptable_fn table) {
    long na = (long)p->na;
    if (na < 2 || na > M05_MAX_NA) return 1;
    int n = (int)na;
    double b2 = p->b_w * p->b_w;
    double *pts = p->pts, *c = p->c;
    for (int m = 0; m < 3; m++) {
        double s = 0.0;
        for (int i = 0; i < n; i++) s += p->centres[i * 3 + m];
        s /= (double)n;
        for (int i = 0; i < n; i++) pts[i * 3 + m] = p->centres[i * 3 + m] - s;
    }
    double b[M05_MAX_NA * M05_MAX_NA], pm[M05_MAX_NA * M05_MAX_NA];
    double w[M05_MAX_NA * M05_MAX_NA], v[M05_MAX_NA * M05_MAX_NA], ev[M05_MAX_NA];
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++) {
            double s = 0.0;
            for (int m = 0; m < 3; m++) {
                double z = pts[i * 3 + m] - pts[k * 3 + m];
                s += z * z;
            }
            b[i * n + k] = exp(-s / (4.0 * b2));
        }
    m05_jacobi(n, b, w, v, ev);
    for (int q = 0; q < n; q++) {
        double sc = 1.0 / sqrt(ev[q] > 1e-10 ? ev[q] : 1e-10);
        for (int i = 0; i < n; i++) c[i * n + q] = v[q * n + i] * sc;
    }
    for (int i = 0; i < n; i++)
        for (int k = 0; k <= i; k++) {
            double s = 0.0;
            for (int q = 0; q < n; q++) s += c[i * n + q] * c[k * n + q];
            pm[i * n + k] = pm[k * n + i] = s;
        }

    long nu = na * (na + 1) / 2, stride = (nu + 3) / 4 * 4;
    size_t bytes = sizeof(double) * (size_t)(3 * nu * stride + 4 * stride);
    double *mem;
    if (posix_memalign((void **)&mem, 64, bytes)) return 2;
    double *mx = mem, *my = mx + stride, *mz = my + stride, *wu = mz + stride, *k = wu + stride;
    int idx[M05_MAX_NA * M05_MAX_NA];
    long u = 0;
    for (int i = 0; i < n; i++)
        for (int q = i; q < n; q++, u++) {
            idx[i * n + q] = idx[q * n + i] = (int)u;
            mx[u] = 0.5 * (pts[i * 3 + 0] + pts[q * 3 + 0]);
            my[u] = 0.5 * (pts[i * 3 + 1] + pts[q * 3 + 1]);
            mz[u] = 0.5 * (pts[i * 3 + 2] + pts[q * 3 + 2]);
            wu[u] = (i == q ? 1.0 : 2.0) * pm[i * n + q] * b[i * n + q];
        }
    for (; u < stride; u++) mx[u] = my[u] = mz[u] = wu[u] = 0.0;

    double rate[M05_NA5], chan[M05_NA5][3];
    for (int a = 0; a < M05_NA5; a++) {
        double den = 1.0 + (2.0 * b2) * p->al5[a];
        double pref = pow(den, -1.5);
        rate[a] = -(p->al5[a] / den);
        chan[a][0] = pref * p->s_pp[a];
        chan[a][1] = pref * p->s_nn[a];
        chan[a][2] = pref * p->s_pn[a];
    }
    table(mx, my, mz, nu, stride, rate, chan, k);

    double dir[3], exc[3] = {0.0, 0.0, 0.0};
    for (int ch = 0; ch < 3; ch++) {
        const double *kc = k + (size_t)ch * nu * stride;
        double s = 0.0;
        for (long a = 0; a < nu; a++) {
            double t = 0.0;
            for (long q = 0; q < nu; q++) t += kc[a * stride + q] * wu[q];
            s += wu[a] * t;
        }
        dir[ch] = s;
    }
    const double *k0 = k, *k1 = k + (size_t)nu * stride;
    for (int i = 0; i < n; i++)
        for (int kk = 0; kk < n; kk++) {
            long row = (long)idx[i * n + kk] * stride;
            double t0 = 0.0, t1 = 0.0;
            for (int j = 0; j < n; j++) {
                double a0 = 0.0, a1 = 0.0;
                for (int l = 0; l < n; l++) {
                    double x = pm[i * n + l] * b[j * n + l];
                    long q = row + idx[j * n + l];
                    a0 += x * k0[q];
                    a1 += x * k1[q];
                }
                t0 += pm[j * n + kk] * a0;
                t1 += pm[j * n + kk] * a1;
            }
            exc[0] += b[i * n + kk] * t0;
            exc[1] += b[i * n + kk] * t1;
        }
    p->sig_p = ((2.0 * dir[0] - exc[0]) + 2.0 * dir[2]) / (double)n;
    p->sig_n = ((2.0 * dir[1] - exc[1]) + 2.0 * dir[2]) / (double)n;
    free(mem);
    return 0;
}

#endif
