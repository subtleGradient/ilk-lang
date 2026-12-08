// CUDA entry points around gpu_proj_energy.h (forward) and fastsearch_gpu_adj.h (reverse). NVRTC; -DNA=, -DREAL=.
#define INLINE static __device__ __forceinline__
#define G
#define THREAD
#define EXP(x) exp(x)
#define LOG(x) log(x)
#define FABS(x) fabs(x)
#define FMAX(a, b) fmax(a, b)
#include "gpu_proj_energy.h"
#include "fastsearch_gpu_adj.h"
#define BS 128

// forward one-body state; tails[t] = (logdet, base, r2) so the host need not read the whole state back
extern "C" __global__ void k_fwd(const REAL *cfg, const REAL *rm, const REAL *con, REAL *st, REAL *tails, int ncfg,
                                 int nrot) {
    int t = blockIdx.x * blockDim.x + threadIdx.x;
    if (t >= ncfg * nrot) return;
    REAL *s = st + (size_t)t * ST_STRIDE;
    en_prep(cfg + (size_t)(t / nrot) * CFG_STRIDE, rm + 9 * (t % nrot), con, s);
    for (int q = 0; q < 3; q++) tails[3 * t + q] = s[ST_STRIDE - 3 + q];
}

// One block per active (configuration, rotation); its threads share the centres and add into acc (zeroed).
extern "C" __global__ void k_adj_centre(const REAL *cfg, const REAL *st, const REAL *con, const int *active,
                                        REAL *acc, int nactive, int nrot) {
    int a = blockIdx.x;
    if (a >= nactive) return;
    int t = active[a];
    REAL local[ACC_STRIDE];
    for (int q = 0; q < ACC_STRIDE; q++) local[q] = 0;
    for (int centre = threadIdx.x; centre < NCENTRE; centre += BS)
        adj_centre(cfg + (size_t)(t / nrot) * CFG_STRIDE, st + (size_t)t * ST_STRIDE, con, centre, local);
    REAL *dst = acc + (size_t)a * ACC_STRIDE;
    for (int q = 0; q < ACC_STRIDE; q++)
        if (local[q] != REAL(0)) atomicAdd(dst + q, local[q]);
}

extern "C" __global__ void k_adj_prep(const REAL *cfg, const REAL *rm, const REAL *con, const REAL *st,
                                      const REAL *acc, const int *active, REAL *out, int nactive, int nrot) {
    int a = blockIdx.x * blockDim.x + threadIdx.x;
    if (a >= nactive) return;
    int t = active[a];
    adj_prep(cfg + (size_t)(t / nrot) * CFG_STRIDE, rm + 9 * (t % nrot), con, st + (size_t)t * ST_STRIDE,
             acc + (size_t)a * ACC_STRIDE, out + (size_t)a * OUT_STRIDE);
}
