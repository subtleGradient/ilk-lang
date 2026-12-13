"""Exact local algebra for G1 return; no orbit or spectral discretization."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from law_helicity_check import cross, dot
from law_nonlinear import ALPHA as alpha


def curl(d):
    return tuple(d[i-2][i-1]-d[i-1][i-2] for i in range(3))


def jet(s, r, seed):
    E = (Q(1, 90), Q(seed, 120), Q(-1, 80))
    B = (Q(1, 70), Q(-1, 110), Q(seed, 90))
    ds = (Q(2, 7), Q(-3, 5), Q(1, 3))
    eps = alpha/2+(s-1)**2/alpha
    nu = alpha/2+r*(s-1)**2/alpha
    de = [2*(s-1)*x/alpha for x in ds]
    dn = [r*x for x in de]
    # Rows are spatial derivatives. Solve only for the two Gauss entries.
    dE = [[Q(seed+2*i-j, 19) for j in range(3)] for i in range(3)]
    dB = [[Q(1-i+seed*j, 23) for j in range(3)] for i in range(3)]
    dE[2][2] = -dot(de, E)/eps-dE[0][0]-dE[1][1]
    dB[2][2] = -dB[0][0]-dB[1][1]
    dH = [[nu*dB[i][j]+dn[i]*B[j] for j in range(3)] for i in range(3)]
    Et = [-x/eps for x in curl(dH)]
    Bt = curl(dE)
    load = (dot(E, E)-r*dot(B, B))/alpha
    assert 1-load > 0
    wrong = False
    for j in range(3):
        pt = cross(Et, B)[j]+cross(E, Bt)[j]
        dW = (de[j]*dot(E, E)+dn[j]*dot(B, B))/2+eps*dot(E, dE[j])+nu*dot(B, dB[j])
        div = dW-sum(
            de[i]*E[i]*E[j]+eps*(dE[i][i]*E[j]+E[i]*dE[i][j])
            +dn[i]*B[i]*B[j]+nu*(dB[i][i]*B[j]+B[i]*dB[i][j])
            for i in range(3))
        assert div-eps*pt == load*(s-1)*ds[j]
        dload = 2*(dot(E, dE[j])-r*dot(B, dB[j]))/alpha
        total = div-nu*pt+s*ds[j]-(2*s-1)*ds[j]*load-s*(s-1)*dload
        force = s*((1-load)*ds[j]-(s-1)*dload)
        assert total == force+(eps-nu)*pt
        wrong |= total != force
    assert wrong == (s != 1 and r != 1)


def elliptic(seed):
    # Product rule for curl(nu curl E) under differentiated electric Gauss.
    E = (1, -2, seed)
    p = (Q(2, 5), Q(1, 3), Q(-1, 7))  # grad log eps
    dp = [[Q(i+j+seed, 11) for j in range(3)] for i in range(3)]
    d = [[Q(i-2*j+seed, 9) for j in range(3)] for i in range(3)]
    d[2][2] = -dot(p, E)-d[0][0]-d[1][1]
    dd = [[[Q(i*j-k+seed, 13) for k in range(3)] for j in range(3)] for i in range(3)]
    for i in range(3):
        dd[i][2][2] = dd[2][i][2] = -dot(dp[i], E)-dot(p, d[i])-dd[i][0][0]-dd[i][1][1]
    nu, dn = Q(7, 9), (1, 2, -3)
    c = curl(d)
    lhs = curl([[dn[i]*c[j]+nu*curl(dd[i])[j] for j in range(3)] for i in range(3)])
    for i in range(3):
        lap = sum(dd[j][j][i] for j in range(3))
        assert lhs[i] == -nu*(lap+dot(dp[i], E)+dot(p, d[i]))+cross(dn, c)[i]


def main():
    for args in product((1-alpha, Q(1), 1+alpha), (0, Q(1, 2), 1), (-2, 1, 3)):
        jet(*args)
    for seed in (-2, 1, 3):
        elliptic(seed)
    # k=(x,y,z), translation velocity aligned with x, frequency shift n.
    for speed, n, x, z in product((0, Q(1, 2), 1, 2), (-1, 0, 1), (-2, 3), (0, 1)):
        def dispersion(y):
            return x*x+y*y+z*z-(speed*x+n)**2
        assert dispersion(1)+dispersion(-1)-2*dispersion(0) == 2
        if speed == 1 and n == z == 0:
            assert dispersion(0) == 0
    print(json.dumps(dict(freeze="da19c53", momentum=27, elliptic=3, dispersion=48,
                          files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                 for name in (Path(__file__).name, "law_helicity_check.py", "law_nonlinear.py")})))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
