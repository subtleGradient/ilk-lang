"""AC-W2 field current joined to SC-1 material. See AMT-JOINT-CURRENT.md.

Exact Fractions. Units c = ρ_τ = n₀ = 1, so P_c = 1/2, as in CAUSAL-MATERIAL
and SC1-ENERGY. x⁰ = t, first index transports. Isotropic SC-1 states only:
the finite-strain tangent and the energy normalization belong to other lanes,
so the dilute coefficient m is an input. No q evolution. PROPOSED JC-1 is
`joint(..., linear=False)` with a PEC void face in the material frame.
"""
from fractions import Fraction as Q

import amt_channels as a
import amt_wave_current as w

M = a.Medium(c=1, rho=1, alpha=Q(1, 137), tp=1)
PC, ALPHA = M.pc, M.alpha
KAPPA = PC/ALPHA                                  # AC-W2
DILUTE = {"SC-1a": PC, "SC-1b": 2*PC}             # e = m s + P_c s² (SC1-ENERGY §1)
ETA = a.ETA


def sc1(m, s):
    """(e, p, μ) of the isotropic SC-1 branch with dilute coefficient m."""
    p = PC*s*s
    return m*s+p, p, 2*ALPHA*p


def four_velocity(h):
    """Rational 4-velocity from h = γβ/(γ+1) (|h| < 1): γ = (1+h²)/(1-h²)."""
    h = tuple(Q(x) for x in h)
    h2 = a.dot(h, h)
    if h2 >= 1:
        raise ValueError("non-timelike")
    return ((1+h2)/(1-h2), *(2*x/(1-h2) for x in h))


def fluid(e, p, u):
    """Upper perfect-fluid stress-energy (e+p) u u + p η: pressure-positive flux."""
    if not (len(u) == 4 and w.minkowski(u) == -1 and u[0] > 0):
        raise ValueError("unit future 4-velocity required")
    return a.matrix(lambda i, j: (e+p)*u[i]*u[j] + p*ETA[i][j])


def lambda_offset():
    """PP 269 read as a flat current: -P_c η, (e, p) = (P_c, -P_c)."""
    return w.times(-PC, ETA)


def cauchy_offset(u):
    """PP 269 read with NG's sign (Cauchy -P_c I): (e, p) = (P_c, +P_c) in frame u."""
    return fluid(PC, PC, u)


def field(x, linear, kappa=KAPPA, dx=None):
    """A-sector current: [P_c A] + κ M(A), or its derivative along dx."""
    quad = w.wave(M, x, dx, kappa)
    if not linear:
        return quad
    return w.add(w.linear(M, x if dx is None else dx), quad)


def joint(e, p, u, x, linear, kappa=KAPPA, offset=None):
    parts = [fluid(e, p, u), field(x, linear, kappa)]
    if offset is not None:
        parts.append(offset)
    return w.add(*parts)


def margin(e, p, a_lin=PC, kappa=KAPPA):
    """T1′: Σ_fluid(e,p,u) + aA + κM is causal for every observer, field and u
    iff κ(e - p) - a² ≥ 0 (with w = e + p ≥ 0)."""
    return kappa*(e-p) - a_lin**2


def material_slip(x, u):
    """Slip one-form e′_μ = A_μν u^ν read by a material moving with u. Lower."""
    return tuple(sum(x[i][j]*u[j] for j in range(4)) for i in range(4))


# ---- void face x = 0: material and field in x < 0, empty for x > 0 ----

def te_plane(E, R, cos, sin):
    """Lower A at the face: incident TE right mover along (cos,0,sin) with
    e = Eŷ, reflected along (-cos,0,sin) with e = Rŷ."""
    ni, nr = (cos, 0, sin), (-cos, 0, sin)
    bi = w.scale(-1, a.wedge(ni, (0, E, 0)))
    br = w.scale(-1, a.wedge(nr, (0, R, 0)))
    return w.from_eb((0, E+R, 0), tuple(p+q for p, q in zip(bi, br)))


def tm_plane(B, Br, cos, sin):
    """TM pair with b = Bŷ (incident) and Br ŷ (reflected); e = n × b."""
    ni, nr = (cos, 0, sin), (-cos, 0, sin)
    ei, er = a.wedge(ni, (0, B, 0)), a.wedge(nr, (0, Br, 0))
    return w.from_eb(tuple(p+q for p, q in zip(ei, er)), (0, B+Br, 0))


def slip_t(x):
    return w.slip(M, x)[1]


LAWS = {
    "A-traction-free": lambda x, v: PC*w.raise2(x)[1][2],      # P_c A^{xy} = 0
    "no-slip": lambda x, v: slip_t(x) - v,                      # V_t = v_t (metric frame)
    "PEC": lambda x, v: w.eb(x)[0][1],                          # e_t = 0
    "PMC": lambda x, v: w.eb(x)[1][2],                          # b_t = 0
}


def friction(zeta):
    """Traction = ζ (V_t - v_t): the generic dissipative law (ζ ≥ 0 is not sourced)."""
    return lambda x, v: PC*w.raise2(x)[1][2] - zeta*(slip_t(x)-v)


def te_face(law, E, cos, sin, Z, linear, kappa=KAPPA):
    """Solve the free void face for reflected R and material face velocity v.

    Material: shear wave leaving the face into x < 0 with tangential
    impedance Z > 0 (outgoing y-momentum flux -Z v, outgoing power -Z v²).
    Free face: total outgoing y-momentum flux is zero. Returns the state and
    D_s = total power delivered to the face (must be ≥ 0, = 0 without a sink).
    """
    if Z <= 0:
        raise ValueError("finite positive impedance")
    rule = LAWS[law] if isinstance(law, str) else law

    def traction(R, v):
        return field(te_plane(E, R, cos, sin), linear, kappa)[1][2] - Z*v

    def lawres(R, v):
        return rule(te_plane(E, R, cos, sin), v)

    rows = []
    for f in (traction, lawres):
        f0 = f(0, 0)
        rows.append((f(1, 0)-f0, f(0, 1)-f0, -f0))
        if f(2, 3) != f0 + 2*rows[-1][0] + 3*rows[-1][1]:
            raise ValueError("face conditions are not affine")
    (a1, b1, c1), (a2, b2, c2) = rows
    det = a1*b2 - a2*b1
    if det == 0:
        raise ValueError("face law leaves the state undetermined")
    R, v = Q(c1*b2 - c2*b1)/Q(det), Q(a1*c2 - a2*c1)/Q(det)
    x = te_plane(E, R, cos, sin)
    j = field(x, linear, kappa)
    out = dict(R=R, v=v, slip=slip_t(x), b_n=w.eb(x)[1][0],
               power_A=j[1][0], traction_A=j[1][2], power_mat=-Z*v*v,
               D_s=j[1][0]-Z*v*v, normal_A=j[1][1], shear_xz=j[1][3])
    if any(isinstance(val, float) for val in out.values()):
        raise TypeError("float leaked into the face solve")
    out["x"] = x
    return out


def box_torque(x, linear, kappa=KAPPA):
    """Rate of material angular momentum (yz, zx, xy) from the A-sector's
    outgoing momentum flux on the six faces of the unit cube, for uniform
    static A. At a free face the material receives exactly that flux."""
    j = field(x, linear, kappa)
    total = [0, 0, 0]
    for k in range(3):
        for sign in (1, -1):
            n = tuple(sign if i == k else 0 for i in range(3))
            centre = w.scale(Q(1, 2), n)
            flux = tuple(sum(n[r]*j[r+1][c+1] for r in range(3)) for c in range(3))
            for slot, (p, q) in enumerate(((1, 2), (2, 0), (0, 1))):
                total[slot] += centre[p]*flux[q] - centre[q]*flux[p]
    return tuple(total)
