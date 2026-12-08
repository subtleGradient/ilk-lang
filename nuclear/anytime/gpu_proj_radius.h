// Batched M05 radius-only angular projection (upstream 03af72a, B. T. Bair-Mosheh; arrangement ours).
// One body for CUDA C++ and Metal. Compile-time: NA (alpha count), REAL (float|double), G (global qualifier).
// Per (configuration, rotation): B_ik = exp(-|p_i - R p_k|^2/4b^2), H = B o |midpoint|^2,
// output log|det B| and tr(B^-1 H). det(c) is a per-configuration constant and cancels in r_acc/n_acc.

// pts: NA x 3 centred centres; rm: 3 x 3 row-major rotation.
INLINE void proj_rot(const G REAL *pts, const G REAL *rm, REAL inv4b2, G REAL *out) {
    REAL a[NA][NA], h[NA][NA];
    for (int k = 0; k < NA; k++) {
        REAL q[3];
        for (int m = 0; m < 3; m++)
            q[m] = rm[3 * m] * pts[3 * k] + rm[3 * m + 1] * pts[3 * k + 1] + rm[3 * m + 2] * pts[3 * k + 2];
        for (int i = 0; i < NA; i++) {
            REAL d2 = 0, s2 = 0;
            for (int m = 0; m < 3; m++) {
                REAL d = pts[3 * i + m] - q[m], s = pts[3 * i + m] + q[m];
                d2 += d * d;
                s2 += s * s;
            }
            a[i][k] = EXP(-d2 * inv4b2);
            h[i][k] = a[i][k] * (REAL(0.25) * s2);
        }
    }
    // LU with partial pivoting on [B | H]
    REAL logdet = 0;
    for (int k = 0; k < NA; k++) {
        int piv = k;
        REAL best = FABS(a[k][k]);
        for (int i = k + 1; i < NA; i++)
            if (FABS(a[i][k]) > best) best = FABS(a[i][k]), piv = i;
        if (piv != k)
            for (int j = 0; j < NA; j++) {
                REAL t = a[k][j]; a[k][j] = a[piv][j]; a[piv][j] = t;
                t = h[k][j]; h[k][j] = h[piv][j]; h[piv][j] = t;
            }
        if (best == REAL(0)) {            // singular: screened out by the reduction
            out[0] = REAL(-1e30);
            out[1] = 0;
            return;
        }
        logdet += LOG(best);
        REAL inv = REAL(1) / a[k][k];
        a[k][k] = inv;
        for (int i = k + 1; i < NA; i++) {
            REAL f = a[i][k] * inv;
            for (int j = k + 1; j < NA; j++) a[i][j] -= f * a[k][j];
            for (int j = 0; j < NA; j++) h[i][j] -= f * h[k][j];
        }
    }
    REAL tr = 0;
    for (int c = 0; c < NA; c++) {        // column c of U^-1 H, only down to row c
        REAL x[NA];
        for (int i = NA - 1; i >= c; i--) {
            REAL t = h[i][c];
            for (int j = i + 1; j < NA; j++) t -= a[i][j] * x[j];
            x[i] = t * a[i][i];
        }
        tr += x[c];
    }
    out[0] = logdet;
    out[1] = tr;
}

// Pocket strength sigma (mean of cfg[11], cfg[12] of prep_su4_cfg), first half: S and P = S^-1.
INLINE void sig_prep(const G REAL *pts, REAL inv4b2, G REAL *s, G REAL *p) {
    REAL a[NA][NA], x[NA][NA];
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) {
            REAL d2 = 0;
            for (int m = 0; m < 3; m++) {
                REAL d = pts[3 * i + m] - pts[3 * k + m];
                d2 += d * d;
            }
            a[i][k] = EXP(-d2 * inv4b2);
            s[i * NA + k] = a[i][k];
            x[i][k] = REAL(i == k);
        }
    for (int k = 0; k < NA; k++) {        // Gauss-Jordan; S is SPD, no pivoting
        REAL inv = REAL(1) / a[k][k];
        for (int j = 0; j < NA; j++) a[k][j] *= inv, x[k][j] *= inv;
        for (int i = 0; i < NA; i++) {
            if (i == k) continue;
            REAL f = a[i][k];
            for (int j = 0; j < NA; j++) a[i][j] -= f * a[k][j], x[i][j] -= f * x[k][j];
        }
    }
    for (int i = 0; i < NA; i++)
        for (int k = 0; k < NA; k++) p[i * NA + k] = REAL(0.5) * (x[i][k] + x[k][i]);
}

// Second half: the (i,k) row of tr(sigma_orb)/NA = sum_jl S_ik S_jl f(|m_ik-m_jl|) (P_ik P_jl wd - P_il P_jk we).
// bank: rate[5], wd[5], we[5].
INLINE REAL sig_pair(const G REAL *pts, const G REAL *s, const G REAL *p, const G REAL *bank, int ik) {
    int i = ik / NA, k = ik % NA;
    REAL acc = 0;
    for (int j = 0; j < NA; j++)
        for (int l = 0; l < NA; l++) {
            REAL d2 = 0;
            for (int m = 0; m < 3; m++) {
                REAL d = (pts[3 * i + m] + pts[3 * k + m]) - (pts[3 * j + m] + pts[3 * l + m]);
                d2 += d * d;
            }
            d2 *= REAL(0.25);
            REAL fd = 0, fe = 0;
            for (int q = 0; q < 5; q++) {
                REAL e = EXP(-d2 * bank[q]);
                fd += e * bank[5 + q];
                fe += e * bank[10 + q];
            }
            acc += s[j * NA + l] * (p[i * NA + k] * p[j * NA + l] * fd - p[i * NA + l] * p[j * NA + k] * fe);
        }
    return acc * s[i * NA + k] / REAL(NA);
}

// Upstream screen and weighting for one configuration. rot: nrot x (logdet, trace).
// out: lmax = max log(w det^4), sum of mass/exp(lmax), mass-weighted mean trace.
INLINE void reduce_cfg(const G REAL *rot, const G REAL *logw, int nrot, G REAL *out) {
    REAL lmax = REAL(-1e30);
    for (int e = 0; e < nrot; e++) lmax = FMAX(lmax, logw[e] + REAL(4) * rot[2 * e]);
    REAL sm = 0, st = 0, cm = 0, ct = 0;       // Kahan sums
    for (int e = 0; e < nrot; e++) {
        REAL m = EXP(logw[e] + REAL(4) * rot[2 * e] - lmax);
        if (!(m > REAL(1e-6))) continue;
        REAL y = m - cm, t = sm + y;
        cm = (t - sm) - y;
        sm = t;
        y = m * rot[2 * e + 1] - ct;
        t = st + y;
        ct = (t - st) - y;
        st = t;
    }
    out[0] = lmax;
    out[1] = sm;
    out[2] = st / sm;
}
