#define H1S_METERED
#include "_h1s.h"
#undef H1S_METERED

void ilk_h1s_gas__c99(int32_t *w, int32_t *g, long z, long n)
{
    memset(g, 0, 6 * sizeof *g);
    h1s_meter_eval(w, z, n, g);
}
