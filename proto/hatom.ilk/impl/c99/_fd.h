/* Intentionally instantiated twice in ILK's unity build. The plain instance has no
   counter or trace parameters, updates, or tests. The split timer calls its phases. */
#include "ilk.h"
#include <math.h>
#include <string.h>

#ifdef FD_METERED
#define FN(name) fd_meter_##name
#define LINKAGE static
#define EXTRA , int32_t *g, uint8_t **trace
#define PASS , g, trace
#define CHARGE(slot, amount) (g[slot] += (amount))
#define EVENT(code) do { if (trace) *(*trace)++ = (uint8_t)(code); } while (0)
#else
#define FN(name) hatom_##name
#define LINKAGE
#define EXTRA
#define PASS
#define CHARGE(slot, amount) ((void)0)
#define EVENT(code) ((void)0)
#endif

/* Counter slots: 0 add/sub, 1 mul, 2 div, 3 float compare, 4 integer data. */
LINKAGE double FN(setup)(double *d, long n, long rq EXTRA)
{
    double h = ((double)rq / 1000.0) / ((double)n + 1.0);
    double a = 1.0 / (h*h), b = -0.5*a, b2 = b*b;
    CHARGE(0, 1); CHARGE(1, 3); CHARGE(2, 3);
    for (long i = 1; i <= n; ++i) {
        d[i-1] = a - 1.0 / ((double)i*h);
        CHARGE(0, 1); CHARGE(1, 1); CHARGE(2, 1);
    }
    return b2;
}

static int32_t FN(count)(const double *d, long n, double b2, double x EXTRA)
{
    double previous = 0.0;
    int32_t c = 0;
    for (long i = 0; i < n; ++i) {
        double p = d[i] - x;
        CHARGE(0, 1);
        if (i != 0) {
            p -= b2 / previous;
            CHARGE(0, 1); CHARGE(2, 1);
        }
        int guard = fabs(p) < 0x1p-450;
        if (guard) p = -0x1p-450;
        int negative = p < 0.0;
        c += (int32_t)negative;
        CHARGE(3, 2); CHARGE(4, 1);
        EVENT(2*guard + negative);
        previous = p;
    }
    return c;
}

LINKAGE void FN(solve)(int32_t *words, const double *d, long n, double b2, long steps EXTRA)
{
    double lo = -1.0, hi = 0.0;
    int left = FN(count)(d, n, b2, lo PASS) < 1;
    int right = FN(count)(d, n, b2, hi PASS) >= 1;
    CHARGE(4, 2);
    EVENT(4 + left); EVENT(4 + right);
    if (!(left & right)) {
        words[0] = 1; words[1] = words[2] = 0;
        return;
    }
    for (long j = 0; j < steps; ++j) {
        double x = (lo + hi)*0.5;
        int below = FN(count)(d, n, b2, x PASS) < 1;
        CHARGE(0, 1); CHARGE(1, 1); CHARGE(4, 1);
        EVENT(4 + below);
        if (below) lo = x; else hi = x;
    }
    double energy = (lo + hi)*0.5;
    CHARGE(0, 1); CHARGE(1, 1);
    uint64_t bits;
    memcpy(&bits, &energy, sizeof bits);
    uint32_t low = (uint32_t)bits, high = (uint32_t)(bits >> 32);
    words[0] = 0;
    memcpy(words+1, &low, sizeof low);
    memcpy(words+2, &high, sizeof high);
}
#undef EVENT
#undef CHARGE
#undef PASS
#undef EXTRA
#undef LINKAGE
#undef FN
