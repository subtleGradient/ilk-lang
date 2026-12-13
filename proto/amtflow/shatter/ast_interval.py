"""Isotropic density tests of AST-INTERVAL, freeze 1301455. η-volume stresses."""
from fractions import Fraction as Q

import law_coincident as lc
import law_edge as le
import law_finite as lf


def slopes(t, r, ell, dell):
    """Taylor triple of D=1-r². ell=d log r/d log s, dell=d ell/d log s."""
    return 1-r*r, -r*r*ell/t, -r*r*(2*ell*ell + dell - 2*ell)/(2*t*t)


def cancel(t, r):
    x = r*r
    return slopes(t, r, x-1, 2*x*(x-1))


def response(row, lam, root, D, offset=0, pp=False):
    """Return H,W,P,K,G. root=√r. row is a minor solid or an SC-1 mass."""
    r, t = root**2, lam**6
    ell = -t*D[1]/r**2
    dell = 2*ell - 2*ell**2 - 2*t*t*D[2]/r**2
    # H=f e(z); a=dot log z, b=dot log f, dot=d/d log s.
    if pp:
        l, f = lam*root, 1/r
        a, b, da, db = 1+3*ell/2, -ell, 3*dell/2, -dell
    else:
        l, f = lam, r
        a, b, da, db = Q(1), ell, Q(0), dell
    if isinstance(row, str):
        A, B, C = lc.material(row)
        e = A*l**6 + 3*B*l**2 + 3*C*l**4 + offset
        w = 2*A*l**6 + 2*B*l**2 + 4*C*l**4
        g = 2*B*l**2 + 2*C*l**4
        k = w - 4*g/3
    else:
        e = row*l**3 + l**6/2 + offset
        w, k, g = row*l**3 + l**6, l**6, lc.ALPHA*l**6
    H, W = f*e, f*(a*w+b*e)
    K = f*(a*a*(k+w) + (da+2*a*b-a)*w + (db+b*b-b)*e)
    return H, W, W-H, K, f*g


def material_jet(row, lam, root, D, offset=0, pp=False, v=None):
    """Independent action derivatives. Static: reference energy under J and shear.
    Dynamic: L for longitudinal and transverse label amplitudes λ(ζx,ζy)."""
    x = lf.Jet(2, 0, [Q(1), Q(0)])
    y = lf.Jet(2, 0, [Q(0), Q(1)])
    if v is None:
        J = 1+x
        l = J.pow1(Q(-1, 3))*lam
        h = [[l*l, l*l*y, 0], [l*l*y, l*l*(1+y*y), 0], [0, 0, l*l]]
    else:
        d = 1-v*v
        h = [[1+2*x+d*x*x, y*(1+d*x), 0], [y*(1+d*x), 1+d*y*y, 0], [0, 0, 1]]
        h = [[z*lam**2 for z in line] for line in h]
    h = [[x.lift(z) for z in line] for line in h]
    _, t = le.adj_inv(h)
    dt = t-lam**6
    r = le.powv(1-D[0]-dt*D[1]-dt*dt*(D[2]/2), Q(1, 2), root**2)
    if pp:
        h = [[z*r for z in line] for line in h]
    inv, det = le.adj_inv(h)
    if isinstance(row, str):
        A, B, C = lc.material(row)
        e = A*det + B*sum(h[i][i] for i in range(3)) + C*det*sum(inv[i][i] for i in range(3))
    else:
        l = lam*root if pp else lam
        s = le.powv(det, Q(1, 2), l**3)
        shape = le.powv(det, Q(1, 3), l**2)*sum(inv[i][i] for i in range(3))
        e = row*s + det/2 + lc.ALPHA*det*(shape-3)/2
    H = (e+offset)/r if pp else (e+offset)*r
    return J*H if v is None else -H


def field_jet(lam, r, D, kappa, E, B):
    """Exact reduced Maxwell action: ζx and a_y at v=r. E=F_0y, B=F_xy."""
    z = lf.Jet(2, 0, [Q(1), Q(0)])
    a = lf.Jet(2, 0, [Q(0), Q(1)])
    dt = lam**6*(2*z + (1-r*r)*z*z)
    def expand(triple):
        return triple[0] + dt*triple[1] + dt*dt*(triple[2]/2)
    R = le.powv(1-expand(D), Q(1, 2), r)
    drift = r*z/(1+z)
    e, b = E-r*a, B+a
    e_rest = (e+drift*b)*(1-drift*drift).pow1(Q(-1, 2))
    return expand(kappa)*(R*(e*e-b*b) + (R.recip()-R)*e_rest*e_rest)/2
