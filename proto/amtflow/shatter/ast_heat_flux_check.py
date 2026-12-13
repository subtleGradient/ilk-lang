"""Exact rest-symbol controls for AST-HEAT-FLUX, freeze def1ded."""

from fractions import Fraction as F


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i * a * det([r[:i] + r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


def check(m):
    w = 1 + m + F(1, 4)
    shear = F(1, 137)
    g = 4 * shear / 3
    L = 1 + g
    for beta, C, expected in [(3, F(1, 2), "regular"),
                              (1, F(1, 2), "fast"),
                              (F(1, 3), F(1, 6), "unstable"),
                              (1/w, 1/(2*w), "singular")]:
        assert 0 < C/beta < 1
        # d_x=1, d_t=-c; r,b,v,q, longitudinal shear stress.
        # Six samples determine this degree-five determinant.
        for c in map(F, range(-2, 4)):
            z = c*c
            for a in [0, F(1, 5)]:
                longitudinal = [
                    [-c, 0, 1, 0, 0], [0, -c, 0, 1, 0],
                    [1, a, -c*w, -c, 1], [a, C, -c, -c*beta, 0],
                    [0, 0, g, 0, -c]]
                assert det(longitudinal) == -c*((L-w*z)*(C-beta*z)-(a-z)**2)
            transverse = [[-c*w, -c, 1], [-c, -c*beta, 0], [shear, 0, -c]]
            assert det(transverse) == -c*((w*beta-1)*z-beta*shear)
        margin = (w-L)*(beta-C)-1
        if w*beta == 1:
            result = "singular"
        elif w*beta < 1:
            result = "unstable"
            rate = w/(1-w*beta)  # resistance one; zero total momentum
            assert rate > 0 and rate*(1-beta*w)-w == 0
        elif margin < 0:
            result = "fast"
        else:
            assert margin > 0 and w-1/beta > shear
            result = "regular"
        assert result == expected
        print(f"m={m} beta={beta} C={C} {result} longitudinal margin={margin}")


if __name__ == "__main__":
    for mass in [F(1, 2), F(1)]:
        check(mass)
