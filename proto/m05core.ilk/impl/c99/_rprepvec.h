/* m05core rprep: the midpoint kernel table, ILK_VW midpoints per vector. A template with _vec.h's three macros,
 * included after common.ilk's _vexp2.h or _vexp4.h. */
#include "_rprep.h"

#define VD ILK_F(vd)

static ILK_ATTR void ILK_F(ptable)(const double *mx, const double *my, const double *mz, long nu, long stride,
                                   const double *rate, const double (*chan)[3], double *k) {
    for (long u = 0; u < nu; u++) {
        double *k0 = k + u * stride, *k1 = k0 + nu * stride, *k2 = k1 + nu * stride;
        VD cx = ILK_F(set1)(mx[u]), cy = ILK_F(set1)(my[u]), cz = ILK_F(set1)(mz[u]);
        for (long q = 0; q < stride; q += ILK_VW) {
            VD dx = cx - ILK_F(load)(mx + q), dy = cy - ILK_F(load)(my + q), dz = cz - ILK_F(load)(mz + q);
            VD d2 = dx * dx + dy * dy + dz * dz;
            VD s0 = ILK_F(set1)(0.0), s1 = s0, s2 = s0;
            for (int a = 0; a < M05_NA5; a++) {
                VD ex = ILK_F(exp)(d2 * rate[a]);
                s0 += ex * chan[a][0];
                s1 += ex * chan[a][1];
                s2 += ex * chan[a][2];
            }
            ILK_F(store)(k0 + q, s0);
            ILK_F(store)(k1 + q, s1);
            ILK_F(store)(k2 + q, s2);
        }
    }
}

#undef VD
