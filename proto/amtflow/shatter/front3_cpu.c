/* CM 141–167, baseline inertia. Fuse front3.acceleration's spatial passes
 * without regrouping differences. Strides are in doubles, not nodes. */
#include <stddef.h>

static inline double mixed(const double *p, ptrdiff_t a, ptrdiff_t b)
{
    return (p[a+b] - p[a-b] - p[b-a] + p[-a-b]) / 4;
}

void front3_acceleration(const double *restrict u, double *restrict out,
                         ptrdiff_t n, double alpha, double dx2)
{
    const ptrdiff_t z = 3, y = z*n, x = y*n;
    const double bulk = 1 + alpha/3;
    for (ptrdiff_t i = 1; i < n-1; ++i) {
        for (ptrdiff_t j = 1; j < n-1; ++j) {
            const double *p = u + i*x + j*y + z;
            for (ptrdiff_t k = 1; k < n-1; ++k, p += z, out += z) {
                double lap[3], g[3];
                for (int c = 0; c < 3; ++c) {
                    const double twice = 2*p[c];
                    const double xx = p[c+x] - twice + p[c-x];
                    const double yy = p[c+y] - twice + p[c-y];
                    const double zz = p[c+z] - twice + p[c-z];
                    lap[c] = xx + yy + zz;
                    g[c] = c == 0 ? xx : c == 1 ? yy : zz;
                }
                g[0] += mixed(p+1, x, y);
                g[1] += mixed(p,   x, y);
                g[0] += mixed(p+2, x, z);
                g[2] += mixed(p,   x, z);
                g[1] += mixed(p+2, y, z);
                g[2] += mixed(p+1, y, z);
                for (int c = 0; c < 3; ++c)
                    out[c] = (bulk*g[c] + alpha*lap[c]) / dx2;
            }
        }
    }
}
