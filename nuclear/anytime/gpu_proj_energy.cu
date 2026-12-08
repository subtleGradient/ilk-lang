// CUDA entry points around gpu_proj_energy.h (NVRTC; -DNA=, -DREAL=).
#define INLINE static __device__ __forceinline__
#define G
#define THREAD
#define EXP(x) exp(x)
#define LOG(x) log(x)
#define FABS(x) fabs(x)
#define FMAX(a, b) fmax(a, b)
#include "gpu_proj_energy.h"
#define BS 128

extern "C" __global__ void k_en_prep(const REAL *cfg, const REAL *rm, const REAL *con, REAL *st, int ncfg, int nrot) {
    int t = blockIdx.x * blockDim.x + threadIdx.x;
    if (t >= ncfg * nrot) return;
    en_prep(cfg + (size_t)(t / nrot) * CFG_STRIDE, rm + 9 * (t % nrot), con, st + (size_t)t * ST_STRIDE);
}

// One block per active (configuration, rotation); its threads share the centres.
extern "C" __global__ void k_en_centre(const REAL *cfg, const REAL *st, const REAL *con, const int *active,
                                       REAL *out, int nactive, int nrot) {
    __shared__ REAL part[BS][2];
    int a = blockIdx.x;
    if (a >= nactive) return;
    int t = active[a];
    REAL s0 = 0, s1 = 0, c0 = 0, c1 = 0;
    for (int centre = threadIdx.x; centre < NCENTRE; centre += BS) {
        REAL e[2];
        en_centre(cfg + (size_t)(t / nrot) * CFG_STRIDE, st + (size_t)t * ST_STRIDE, con, centre, e);
        REAL y = e[0] - c0, u = s0 + y;
        c0 = (u - s0) - y;
        s0 = u;
        y = e[1] - c1, u = s1 + y;
        c1 = (u - s1) - y;
        s1 = u;
    }
    part[threadIdx.x][0] = s0;
    part[threadIdx.x][1] = s1;
    __syncthreads();
    for (int w = BS / 2; w > 0; w >>= 1) {
        if (threadIdx.x < w) {
            part[threadIdx.x][0] += part[threadIdx.x + w][0];
            part[threadIdx.x][1] += part[threadIdx.x + w][1];
        }
        __syncthreads();
    }
    if (threadIdx.x == 0) out[2 * a] = part[0][0], out[2 * a + 1] = part[0][1];
}
