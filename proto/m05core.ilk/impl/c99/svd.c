/* column svd: |det| (LU) and the sorted singular values (one-sided Jacobi) the screen and ginv use. */
#include "_proj.h"

void ilk_svd__c99(int32_t *w, const float *a, long n) {
    double m[M05_MAX_NA * M05_MAX_NA], u[M05_MAX_NA * M05_MAX_NA], s[M05_MAX_NA], out[M05_MAX_NA + 1];
    for (long i = 0; i < n * n; i++) m[i] = (double)a[i];
    m05_jacobi((int)n, m, u, NULL, s);
    for (long i = 1; i < n; i++) {
        double x = s[i];
        long k = i - 1;
        while (k >= 0 && s[k] < x) s[k + 1] = s[k], k--;
        s[k + 1] = x;
    }
    out[0] = m05_absdet((int)n, m);
    for (long i = 0; i < n; i++) out[1 + i] = s[i];
    memcpy(w, out, (size_t)(n + 1) * sizeof(double));
}
