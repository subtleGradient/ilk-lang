// CUDA entry points around gpu_proj_radius.h. Compiled at run time by NVRTC with -DNA=, -DREAL=.
#define INLINE static __device__ __forceinline__
#define G
#define EXP(x) exp(x)
#define LOG(x) log(x)
#define FABS(x) fabs(x)
#define FMAX(a, b) fmax(a, b)
#include "gpu_proj_radius.h"
#define IDX (blockIdx.x * blockDim.x + threadIdx.x)

extern "C" __global__ void k_rot(const REAL *pts, const REAL *rm, REAL inv4b2, REAL *out, int ncfg, int nrot) {
    long long t = (long long)IDX;
    if (t >= (long long)ncfg * nrot) return;
    int c = (int)(t / nrot), e = (int)(t % nrot);
    proj_rot(pts + (size_t)c * NA * 3, rm + 9 * e, inv4b2, out + 2 * t);
}
extern "C" __global__ void k_reduce(const REAL *rot, const REAL *logw, REAL *out, int ncfg, int nrot) {
    int c = IDX;
    if (c >= ncfg) return;
    reduce_cfg(rot + (size_t)2 * c * nrot, logw, nrot, out + 3 * c);
}
extern "C" __global__ void k_sig_prep(const REAL *pts, REAL inv4b2, REAL *s, REAL *p, int ncfg) {
    int c = IDX;
    if (c >= ncfg) return;
    sig_prep(pts + (size_t)c * NA * 3, inv4b2, s + (size_t)c * NA * NA, p + (size_t)c * NA * NA);
}
extern "C" __global__ void k_sig_pair(const REAL *pts, const REAL *s, const REAL *p, const REAL *bank, REAL *out,
                                      int ncfg) {
    long long t = (long long)IDX;
    if (t >= (long long)ncfg * NA * NA) return;
    int c = (int)(t / (NA * NA)), ik = (int)(t % (NA * NA));
    out[t] = sig_pair(pts + (size_t)c * NA * 3, s + (size_t)c * NA * NA, p + (size_t)c * NA * NA, bank, ik);
}
