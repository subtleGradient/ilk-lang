/* One split stage on a disjoint range of xy rows. The three source
   planes stay immutable until all strips have completed. */
#include <math.h>
#include <stddef.h>

typedef ptrdiff_t index_t;

index_t skew_stage(double *restrict dst, const double *restrict src,
                   index_t nx, index_t ny, index_t nz,
                   index_t begin, index_t end, double scale, double spacing,
                   int mixed)
{
    const index_t slab = ny*nz, n = nx*slab;
    const double *a = src, *b = src+n, *c = src+2*n;
    for (index_t row = begin; row < end; ++row) {
        const index_t x = row/ny, y = row%ny;
        const index_t xp = x+1 == nx ? slab-n : slab;
        const index_t xm = x == 0 ? n-slab : -slab;
        const index_t yp = y+1 == ny ? nz-slab : nz;
        const index_t ym = y == 0 ? slab-nz : -nz;
        for (index_t z = 0; z < nz; ++z) {
            const index_t i = row*nz+z;
            const index_t p = z+1 == nz ? i+1-nz : i+1;
            const index_t m = z == 0 ? i+nz-1 : i-1;
            /* Keep the two divisions and the order of the NumPy curl. */
            const double u = (c[i+yp]-c[i+ym])/spacing - (b[p]-b[m])/spacing;
            const double v = (a[p]-a[m])/spacing - (c[i+xp]-c[i+xm])/spacing;
            const double w = (b[i+xp]-b[i+xm])/spacing - (a[i+yp]-a[i+ym])/spacing;
            if (mixed) {
                dst[i] -= scale*u;
                dst[n+i] -= scale*v;
                dst[2*n+i] -= scale*w;
            } else {
                dst[i] += scale*u;
                dst[n+i] += scale*v;
                dst[2*n+i] += scale*w;
            }
            if (!isfinite(dst[i])) return i;
            if (!isfinite(dst[n+i])) return n+i;
            if (!isfinite(dst[2*n+i])) return 2*n+i;
        }
    }
    return -1;
}
