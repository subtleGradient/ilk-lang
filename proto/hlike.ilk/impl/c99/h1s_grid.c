#include "_h1s.h"

/* Every (Z, N) with 1 <= Z <= zm and 0 <= N < nm, row-major: w[((z-1)*nm + n)*3 + k]. */
void ilk_h1s_grid__c99(int32_t *w, long zm, long nm)
{
    for (long z = 1; z <= zm; ++z)
        for (long n = 0; n < nm; ++n)
            h1s_eval(w + ((z - 1) * nm + n) * 3, z, n);
}
