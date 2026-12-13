// Lower skew planes 01,02,03,23,31,12. A launch reads one triple and
// updates only the other, so no thread reads another thread's writes.
extern "C" __global__ void update(const double *src, double *dst,
                                  int nx, int ny, int nz, double width,
                                  double scale) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    int yz = ny*nz, n = nx*yz;
    if (i >= n) return;
    int x = i/yz, y = i/nz%ny, z = i%nz;
    int xp = i + (x == nx-1 ? yz-n : yz);
    int xm = i - (x == 0 ? yz-n : yz);
    int yp = i + (y == ny-1 ? nz-yz : nz);
    int ym = i - (y == 0 ? nz-yz : nz);
    int zp = i + (z == nz-1 ? 1-nz : 1);
    int zm = i - (z == 0 ? 1-nz : 1);
    const double *a = src, *b = a+n, *c = b+n;
    dst[i]     += scale*((c[yp]-c[ym])/width - (b[zp]-b[zm])/width);
    dst[i+n]   += scale*((a[zp]-a[zm])/width - (c[xp]-c[xm])/width);
    dst[i+2*n] += scale*((b[xp]-b[xm])/width - (a[yp]-a[ym])/width);
}
