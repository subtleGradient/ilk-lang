/* column parfor: repeated calls of the shared thread pool (_par.h), each item updating its own slot. */
#include "_par.h"

typedef struct {
    uint32_t *w;
    uint32_t round;
} ilk_parfor_ctx;

static void ilk_parfor_item(void *vctx, long i, void *scratch) {
    const ilk_parfor_ctx *c = (const ilk_parfor_ctx *)vctx;
    uint64_t *s = (uint64_t *)scratch; /* the thread's own memory: written, then read back */
    s[0] = (uint64_t)i;
    s[7] = c->round;
    c->w[i] = c->w[i] * 3u + (uint32_t)s[0] + (uint32_t)s[7];
}

void ilk_parfor__c99(int32_t *w, long n, long grain, long nthreads, long rounds) {
    ilk_parfor_ctx c = {(uint32_t *)w, 0};
    for (long i = 0; i < n; i++) c.w[i] = 0;
    long nth = par_threads(nthreads);
    for (long r = 0; r < rounds; r++) { /* every third call asks for fewer threads than the pool holds */
        c.round = (uint32_t)r;
        if (par_run(r % 3 == 2 ? 2 : nth, n, grain, 64, ilk_parfor_item, &c)) {
            c.w[0] = 0x80000000u;
            return;
        }
    }
}
