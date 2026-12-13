// Span is the axis length in flat indices. Wrap each radius separately.
__device__ inline double diff(const double *v, int i, int x, int size,
                              int stride, double width) {
    int span = size*stride;
    int p = i + stride - (x == size-1 ? span : 0);
    int m = i - stride + (x == 0 ? span : 0);
    double near_diff = v[p] - v[m];
#if SPATIAL_ORDER == 2
    return near_diff/width;
#else
    int pp = i + 2*stride - (x >= size-2 ? span : 0);
    int mm = i - 2*stride + (x < 2 ? span : 0);
    double second = v[pp] - v[mm];
#if SPATIAL_ORDER == 4
    return (8*near_diff - second)/width;
#else
    int ppp = i + 3*stride - (x >= size-3 ? span : 0);
    int mmm = i - 3*stride + (x < 3 ? span : 0);
    return (45*near_diff - 9*second + (v[ppp] - v[mmm]))/width;
#endif
#endif
}

// Lower skew planes 01,02,03,23,31,12. A launch reads one triple and
// updates only the other, so no thread reads another thread's writes.
extern "C" __global__ void update(const double *src, double *dst,
                                  int nx, int ny, int nz, double width,
                                  double scale) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    int yz = ny*nz, n = nx*yz;
    if (i >= n) return;
    int x = i/yz, y = i/nz%ny, z = i%nz;
    const double *a = src, *b = a+n, *c = b+n;
    dst[i]     += scale*(diff(c,i,y,ny,nz,width) - diff(b,i,z,nz,1,width));
    dst[i+n]   += scale*(diff(a,i,z,nz,1,width) - diff(c,i,x,nx,yz,width));
    dst[i+2*n] += scale*(diff(b,i,x,nx,yz,width) - diff(a,i,y,ny,nz,width));
}
