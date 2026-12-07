/* column csvd: the complex Jacobi SVD behind the minors, with its residuals. */
#include "_m04.h"

void ilk_csvd__c99(int32_t *w, const float *a, long n_, long rank) {
    int n = (int)n_;
    cd b[M04_MAXN * M04_MAXN], u[M04_MAXN * M04_MAXN], v[M04_MAXN * M04_MAXN];
    double s[M04_MAXN], out[M04_MAXN + 3];
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++)
            b[i * n + k] = i < rank ? cmk(a[(i * n + k) * 2], a[(i * n + k) * 2 + 1]) : cmk(0.0, 0.0);
    m04_svd(n, b, u, s, v);
    double res = 0.0, uu = 0.0, vv = 0.0;
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++) {
            cd r = cscl(b[i * n + k], -1.0), x = {i == k ? -1.0 : 0.0, 0.0}, y = x;
            for (int m = 0; m < n; m++) {
                cacc(&r, cscl(cmul(u[i * n + m], cjg(v[k * n + m])), s[m]));
                cacc(&x, cjmul(u[m * n + i], u[m * n + k]));
                cacc(&y, cjmul(v[m * n + i], v[m * n + k]));
            }
            res = fmax(res, sqrt(cabs2(r)));
            uu = fmax(uu, sqrt(cabs2(x)));
            vv = fmax(vv, sqrt(cabs2(y)));
        }
    for (int i = 0; i < n; i++) out[i] = s[i];
    out[n] = res, out[n + 1] = uu, out[n + 2] = vv;
    memcpy(w, out, (size_t)(n + 3) * sizeof(double));
}
