/* m05core rproj: the vector part of the dedup=0 path. A template with the same three macros as _vec.h
 * (ILK_VW, ILK_F, ILK_ATTR), included after common.ilk's _vexp2.h or _vexp4.h.
 * Each lane is one rotation, so every lane runs the same operations in the same order at every width, with no
 * fused multiply-add: the 2- and 4-lane builds give the same bits. Only the pivot search and row swaps are per lane.
 */
#include "_rproj.h"

#define VD ILK_F(vd)
#define VI ILK_F(vi)

/* scratch of one block: B (LU in place) and H, na^2 vectors each, 32 vectors for pivots and 3 na for points */
#define M05_RSCRATCH ((size_t)(2 * M05_MAX_NA * M05_MAX_NA + 5 * M05_MAX_NA) * 32)

static ILK_ATTR void ILK_F(rblock)(void *vctx, long item, void *scratch) {
    m05_rctx *ctx = (m05_rctx *)vctx;
    const m05_rjob *j = ctx->job;
    const int na = (int)j->na;
    const double b2 = j->b_w * j->b_w, rate = -1.0 / (4.0 * b2), self = 1.5 * b2;
    const double *pu = j->u_pts, *pv = j->v_pts;
    VD *a = (VD *)scratch;      /* B, then its LU factors */
    VD *h = a + na * na;        /* B o W, then the solve in place */
    VD *rpv = h + na * na;      /* rotated ket points [na][3] */
    VD *inv = rpv + 3 * na;     /* 1 / pivot */
    int perm[M05_MAX_NA][ILK_VW];

    const long e0 = item * M05_RBLOCK;
    const long e1 = e0 + M05_RBLOCK < j->nrot ? e0 + M05_RBLOCK : (long)j->nrot;
    for (long e = e0; e < e1; e += ILK_VW) {
        long id[ILK_VW];
        for (int l = 0; l < ILK_VW; l++) id[l] = e + l < e1 ? e + l : e1 - 1; /* pad with a repeat */
        VD rm[9];
        for (int q = 0; q < 9; q++)
            for (int l = 0; l < ILK_VW; l++) rm[q][l] = j->rm[9 * id[l] + q];
        for (int k = 0; k < na; k++)
            for (int m = 0; m < 3; m++)
                rpv[k * 3 + m] = pv[k * 3 + 0] * rm[m * 3 + 0] + pv[k * 3 + 1] * rm[m * 3 + 1] +
                                 pv[k * 3 + 2] * rm[m * 3 + 2];
        for (int i = 0; i < na; i++) {
            VD ux = ILK_F(set1)(pu[i * 3]), uy = ILK_F(set1)(pu[i * 3 + 1]), uz = ILK_F(set1)(pu[i * 3 + 2]);
            for (int k = 0; k < na; k++) {
                VD zx = ux - rpv[k * 3], zy = uy - rpv[k * 3 + 1], zz = uz - rpv[k * 3 + 2];
                VD b = ILK_F(exp)((zx * zx + zy * zy + zz * zz) * rate);
                VD mx = 0.5 * (ux + rpv[k * 3]), my = 0.5 * (uy + rpv[k * 3 + 1]), mz = 0.5 * (uz + rpv[k * 3 + 2]);
                a[i * na + k] = b;
                h[i * na + k] = b * (mx * mx + my * my + mz * mz + self);
            }
        }
        /* LU with partial pivoting, per lane; |det B| is the product of the pivots */
        VD det = ILK_F(set1)(1.0);
        for (int i = 0; i < na; i++)
            for (int l = 0; l < ILK_VW; l++) perm[i][l] = i;
        for (int k = 0; k < na; k++) {
            for (int l = 0; l < ILK_VW; l++) {
                int piv = k;
                double best = fabs(a[k * na + k][l]);
                for (int i = k + 1; i < na; i++) {
                    double x = fabs(a[i * na + k][l]);
                    if (x > best) best = x, piv = i;
                }
                if (piv != k) {
                    for (int c = 0; c < na; c++) {
                        double t = a[k * na + c][l];
                        a[k * na + c][l] = a[piv * na + c][l];
                        a[piv * na + c][l] = t;
                    }
                    int t = perm[k][l];
                    perm[k][l] = perm[piv][l];
                    perm[piv][l] = t;
                }
            }
            VD p = a[k * na + k];
            VD ap = (VD)((VI)p & (INT64_MAX));
            det *= ap;
            VI nz = (VI)(p != ILK_F(set1)(0.0));
            VD iv = (VD)((VI)(1.0 / p) & nz); /* a zero pivot: det = 0, and the lane is screened out */
            inv[k] = iv;
            for (int i = k + 1; i < na; i++) {
                VD f = a[i * na + k] * iv;
                a[i * na + k] = f;
                for (int c = k + 1; c < na; c++) a[i * na + c] -= f * a[k * na + c];
            }
        }
        VD d = det * ctx->dcuv;
        VD d4 = (d * d) * (d * d);
        double known = m05_rmax_read(ctx);
        int need = 0;
        for (int l = 0; l < ILK_VW; l++) {
            double wn = j->w0[id[l]] * d4[l];
            if (wn > known) known = wn;
            if (wn > 1e-6 * known) need = 1;
        }
        m05_rmax_raise(ctx, known);
        VD tr = ILK_F(set1)(__builtin_nan(""));
        if (need) {
            /* tr(B^-1 H): rows of H permuted (per lane), L solved forward, then U backward down to the diagonal */
            for (int l = 0; l < ILK_VW; l++) {
                double col[M05_MAX_NA];
                for (int c = 0; c < na; c++) {
                    for (int i = 0; i < na; i++) col[i] = h[i * na + c][l];
                    for (int i = 0; i < na; i++) h[i * na + c][l] = col[perm[i][l]];
                }
            }
            for (int i = 1; i < na; i++)
                for (int k = 0; k < i; k++) {
                    VD f = a[i * na + k];
                    for (int c = 0; c < na; c++) h[i * na + c] -= f * h[k * na + c];
                }
            for (int i = na - 1; i >= 0; i--) {
                for (int k = i + 1; k < na; k++) {
                    VD f = a[i * na + k];
                    for (int c = 0; c <= i; c++) h[i * na + c] -= f * h[k * na + c];
                }
                for (int c = 0; c <= i; c++) h[i * na + c] *= inv[i];
            }
            tr = h[0];
            for (int i = 1; i < na; i++) tr += h[i * na + i];
        }
        VD r2 = tr / (double)na - ILK_F(set1)(self / (double)(4 * na));
        for (int l = 0; l < ILK_VW && e + l < e1; l++) {
            ctx->det4[e + l] = d4[l];
            ctx->r2[e + l] = r2[l];
        }
    }
}

#undef VD
#undef VI
