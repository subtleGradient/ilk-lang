/* Hydrogenic-1s binding (nuclear/theory/machines/hydrogenic_1s.py e_bind_ev), same operation order.
   Instantiated at most twice in the unity build: plain, and metered (H1S_METERED); each instance once. */
#include "ilk.h"
#include <math.h>
#include <string.h>

#ifdef H1S_METERED
#ifndef H1S_METERED_DONE
#define H1S_METERED_DONE
#define H1S_EMIT
#define FN(name) h1s_meter_##name
#define EXTRA , int32_t *g
#define CHARGE(slot, amount) (g[slot] += (amount))
#endif
#else
#ifndef H1S_PLAIN_DONE
#define H1S_PLAIN_DONE
#define H1S_EMIT
#define FN(name) h1s_##name
#define EXTRA
#define CHARGE(slot, amount) ((void)0)
#endif
#endif

#ifdef H1S_EMIT
/* Counter slots: 0 add/sub, 1 mul, 2 div, 3 float compare, 4 integer data, 5 libm (sqrt).
   The Python reference multiplies left to right: mu_m * M_E * 1.0e6 * (...); C's * is left-associative too, and
   `za * za`, `z * M_P + n * M_N` are written in the same order. No FP contraction (the build's flags). */
static inline void FN(eval)(int32_t *w, long z, long n EXTRA)
{
    const double alpha = 1.0 / 137.035999084;          /* the monograph's five constants (Tier 1) */
    const double m_p = 938.272088, m_n = 939.565420, m_e = 0.51099895;
    double za = (double)z * alpha;
    CHARGE(1, 1); CHARGE(3, 1);
    if (za >= 1.0) {                                    /* law undefined: Z alpha >= 1 */
        w[0] = 1; w[1] = w[2] = 0;
        return;
    }
    double m_nuc = (double)z * m_p + (double)n * m_n;
    double mu_m = 1.0 / (1.0 + m_e / m_nuc);
    double e = mu_m * m_e * 1.0e6 * (1.0 - sqrt(1.0 - za * za));
    CHARGE(0, 4); CHARGE(1, 6); CHARGE(2, 2); CHARGE(5, 1);
    uint64_t bits;
    memcpy(&bits, &e, sizeof bits);
    uint32_t lo = (uint32_t)bits, hi = (uint32_t)(bits >> 32);
    w[0] = 0;
    memcpy(w + 1, &lo, sizeof lo);
    memcpy(w + 2, &hi, sizeof hi);
}
#undef CHARGE
#undef EXTRA
#undef FN
#undef H1S_EMIT
#endif
