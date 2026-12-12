"""Domain of SC-1 near rest: what the source caps, what a rest-start disturbance reaches.

No time integration. Exact closed forms, Taylor coefficients of the SC-1
Lagrangian (sc1_tangent.Model), and one algebraic jump condition. Units
c = rho_tau = n0 = 1, P_c = 1/2. Explicit raises, safe under `python -O`.

    python sc1_domain.py [out.json]      # default: sc1_domain.json here
"""
import hashlib
import json
import os
import platform
import sys
from pathlib import Path

import numpy as np

import sc1_tangent as st
from sc1_tangent import ALPHA, PC, Model, need, rest_psi

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[2]/"repos/asymmetric-tensor"
CS = 1e-30
SOURCES = {
    "AsymmetricTensor/Asymmetric Tensor Preprint.tex": "03763aebdefad695680bbf4619936bdbfe4d0572",
    "Cavitation Mechanics/Cavitation Mechanics.tex": "47f8eb0ef90a773e2dd4dbacdae79758ca5af074",
    "Nuclear Geometry/Nuclear Geometry.tex": "6fb210e54f7fbbb2439cbecc021977f9052f53aa",
}
PP, CM, NG = SOURCES
QUOTES = [
    (PP, 107, r"$dh$ represents the irrotational and longitudinal phase (compression and translation)"),
    (PP, 131, r"the sum of remaining static pressure ($P_{static}$) and all applied kinematic loads equates to this limit"),
    (PP, 155, r"\alpha_s^2 = \frac{P_{static}}{P_c} = \alpha_g^2 - \frac{P_{dyn}}{P_c} - \frac{P_{shear}}{\Pi_{shear}}"),
    (PP, 2307, r"are defined on the subcritical domain $\alpha_s \in (0, 1]$"),
    (CM, 193, r"P_c = P_{static} + P_{dyn} + \frac{1}{\alpha}P_{shear}"),
    (CM, 144, r"\sigma_{ij} = K_{bulk}\,\text{Tr}(\varepsilon)\delta_{ij} + 2\mu_s \varepsilon'_{ij}"),
    (CM, 152, r"bulk capacity $K_{bulk} = 2 P_c$"),
    (CM, 1145, r"K_{local}(r) = 2 P_{static}(r) = \alpha_s^2 K_0"),
    (CM, 266, r"\text{(iii) Incompressible Lock:}"),
    (NG, 1585, r"the unperturbed baseline sits under isotropic static tension $\mathbb{T}_c = -P_c$"),
]


def pins():
    for name, want in SOURCES.items():
        data = (SRC/name).read_bytes()
        need(hashlib.sha1(b"blob %d\0" % len(data)+data).hexdigest() == want, f"{name} blob")
    for name, line, text in QUOTES:
        need(text in (SRC/name).read_text().splitlines()[line-1], f"{name}:{line} lacks {text!r}")
    return dict(blobs=SOURCES, quotes=len(QUOTES))


# ------------------------------------------------------------ A. linear rest
def linear(variant):
    M, _ = Model(variant).hessian(rest_psi(1.))
    w, _ = st.rest_speeds(M, np.array([[0, 0, 1.]]))
    e = st.VOLUME[variant](1.)
    W = e+PC
    return dict(c_L2=float(w[0, 2]), c_T2=float(w[0, 0]), w0=W, e0=e,
                dp_ds=2*PC, rest_mass=float(st.VOLUME[variant](1e-9)/1e-9))


# ----------------------------------------------- B. exact 3D focusing example
def focusing(cL):
    """Radial 3D wave, data ds = f(r) = -exp(-r^2), ds_t = 0 (a pure rarefaction).

    r ds = [(r - cL t) f(r - cL t) + (r + cL t) f(r + cL t)]/2, f even.
    The centre gives ds(0, t) = f(cL t) + cL t f'(cL t) = -(1 - 2 cL^2 t^2) exp(-cL^2 t^2)."""
    f = lambda x: -np.exp(-x*x)
    r = np.linspace(1e-6, 12, 4001)[:, None]
    t = np.linspace(0, 8/cL, 2001)[None, :]
    a, b = r-cL*t, r+cL*t
    ds = (a*f(a)+b*f(b))/(2*r)
    centre = lambda tt: -(1-2*(cL*tt)**2)*np.exp(-(cL*tt)**2)
    need(abs(ds[0].max()-centre(t[0]).max()) < 1e-5, "centre closed form")
    tau = np.linspace(-12, 12, 240001)
    k = .5*tau*f(tau)                         # far field: r ds -> F(r - cL t)/2, F(x) = x f(x)
    return dict(initial_min=-1., max_ds_over_amplitude=float(ds.max()),
                centre_max=float(centre(np.sqrt(1.5)/cL)), centre_time_cL_t=float(np.sqrt(1.5)),
                far_field_tau_integral=float(np.trapezoid(k, tau)), far_field_max=float(k.max()), far_field_min=float(k.min()))


# --------------------------------------------- C. plane second-order shear
def plane_L(model, x):
    """x = (U_t, U_x, V_t, V_x); psi^1 = x - U, psi^2 = y - V, psi^3 = z."""
    a, b, c, d = np.moveaxis(np.asarray(x), -1, 0)
    psi = np.zeros(np.shape(a)+(3, 4), dtype=np.result_type(a, float))
    psi[..., 0, 0], psi[..., 0, 1] = -a, 1-b
    psi[..., 1, 0], psi[..., 1, 1], psi[..., 1, 2] = -c, -d, 1
    psi[..., 2, 3] = 1
    return model.L(psi)


def plane_s(x):
    a, b, c, d = np.moveaxis(np.asarray(x), -1, 0)
    psi = np.zeros(np.shape(a)+(3, 4), dtype=np.result_type(a, float))
    psi[..., 0, 0], psi[..., 0, 1] = -a, 1-b
    psi[..., 1, 0], psi[..., 1, 1], psi[..., 1, 2] = -c, -d, 1
    psi[..., 2, 3] = 1
    return np.sqrt(np.linalg.det(psi@st.ETA@psi.swapaxes(-1, -2)))


def grad1(f, x, i):
    e = np.zeros(4)
    e[i] = 1
    return f(x+CS*1j*e).imag/CS


def deriv(f, idx, h=2e-3):
    """Mixed partial of f at 0 for index tuple idx (length 2 or 3); first via complex step."""
    x0 = np.zeros(4)
    i, rest = idx[0], idx[1:]
    g = lambda x: grad1(f, x, i)
    def once(h):
        if len(rest) == 1:
            e = np.zeros(4)
            e[rest[0]] = h
            return (g(x0+e)-g(x0-e))/(2*h)
        j, k = rest
        ej, ek = np.zeros(4), np.zeros(4)
        ej[j], ek[k] = h, h
        if j == k:
            return (g(x0+ej)-2*g(x0)+g(x0-ej))/h**2
        return (g(x0+ej+ek)-g(x0+ej-ek)-g(x0-ej+ek)+g(x0-ej-ek))/(4*h*h)
    return (4*once(h/2)-once(h))/3


def plane_shear(variant, phi):
    model = Model(variant, phi)
    L = lambda x: plane_L(model, x)
    A, B, C, D = range(4)
    Laa, Lbb, Lcc, Ldd = (deriv(L, (i, i)) for i in range(4))
    Lab, Lcd = deriv(L, (A, B)), deriv(L, (C, D))
    need(abs(Lab) < 1e-9 and abs(Lcd) < 1e-9, "rest cross terms")
    cT = np.sqrt(-Ldd/Lcc)
    cL = np.sqrt(-Lbb/Laa)
    lin = linear(variant)
    need(abs(cT**2-lin["c_T2"]) < 1e-8 and abs(cL**2-lin["c_L2"]) < 1e-8, "plane speeds vs tangent")
    qa = .5*(deriv(L, (A, C, C))*cT**2-2*deriv(L, (A, C, D))*cT+deriv(L, (A, D, D)))
    qb = .5*(deriv(L, (B, C, C))*cT**2-2*deriv(L, (B, C, D))*cT+deriv(L, (B, D, D)))
    BU = (cT*qa-qb)/(Laa*cT**2+Lbb)                 # bound U' = BU V'^2
    sb = grad1(plane_s, np.zeros(4), B)
    sig = .5*(deriv(plane_s, (C, C))*cT**2-2*deriv(plane_s, (C, D))*cT+deriv(plane_s, (D, D)))
    beta = sb*BU+sig                                # bound ds = beta V'^2
    # route 2: exact steady-profile jump condition at finite amplitude, Richardson in eps
    def u_of(eps):
        G = lambda u: (-cT*grad1(L, np.array([-cT*u, u, -cT*eps, eps]), A)
                       + grad1(L, np.array([-cT*u, u, -cT*eps, eps]), B)-grad1(L, np.zeros(4), B))
        u0, u1 = 0., BU*eps*eps
        for _ in range(30):
            g0, g1 = G(u0), G(u1)
            if g1 == g0:
                break
            u0, u1 = u1, u1-g1*(u1-u0)/(g1-g0)
        x = np.array([-cT*u1, u1, -cT*eps, eps])
        return u1, float(plane_s(x)-1)
    e1 = 1e-3
    (u1, s1), (u2, s2) = u_of(e1), u_of(2*e1)
    BU2 = (4*u1/e1**2-u2/(4*e1**2))/3
    beta2 = (4*s1/e1**2-s2/(4*e1**2))/3
    need(abs(BU-BU2) <= 1e-6 and abs(beta-beta2) <= 1e-6, f"{variant} {phi}: routes {BU} {BU2} {beta} {beta2}")
    need(abs(sb+1) < 1e-12 and abs(sig+cT**2/2) < 1e-7, "s expansion")
    # rest-start (release or lab-density-preserving kick): U = 0 at t = 0, so
    # integral(s gamma - 1) = -[U] = 0; late free longitudinal pulses carry net ds = BU * sum int V'^2.
    exit_bound, exit_free = beta > 1e-9, BU > 1e-9
    return dict(c_T2=float(cT**2), c_L2=float(cL**2), BU=float(BU), BU_jump=float(BU2), beta=float(beta),
                beta_jump=float(beta2), beta_over_cT2=float(beta/cT**2), BU_over_cT2=float(BU/cT**2),
                bound_compresses=bool(exit_bound), free_net_compression=bool(exit_free),
                plane_rest_start_exits=bool(exit_bound or exit_free),
                window=bool(not (exit_bound or exit_free)))


# ------------------------------------------- D. 3D shear-shear -> longitudinal
def collisions(variant, count=200, seed=3):
    model = Model(variant)
    psi0 = rest_psi(1.)
    E = np.eye(12).reshape(12, 3, 4)
    C = np.empty((12, 12, 12))
    h = 1e-3
    for i in range(12):
        Mp = model.hessian(psi0+h*E[i])[0].reshape(12, 12)
        Mm = model.hessian(psi0-h*E[i])[0].reshape(12, 12)
        Mp2 = model.hessian(psi0+h/2*E[i])[0].reshape(12, 12)
        Mm2 = model.hessian(psi0-h/2*E[i])[0].reshape(12, 12)
        C[i] = (4*(Mp2-Mm2)/h-(Mp-Mm)/(2*h))/3
    C = C.reshape(3, 4, 3, 4, 3, 4)
    lin = linear(variant)
    cT = np.sqrt(lin["c_T2"])
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(count):
        k1, k2 = rng.normal(size=3), rng.normal(size=3)
        k1 /= np.linalg.norm(k1)
        k2 /= np.linalg.norm(k2)
        e1 = np.cross(k1, rng.normal(size=3))
        e2 = np.cross(k2, rng.normal(size=3))
        e1 /= np.linalg.norm(e1)
        e2 /= np.linalg.norm(e2)
        xi1, xi2 = np.r_[-cT, k1], np.r_[-cT, k2]
        J = np.einsum("AmBnCr,n,B,r,C->mA", C, xi1, e1, xi2, e2)     # cross flux, per unit amplitudes
        K = xi1+xi2
        S = np.einsum("m,mA->A", K, J)
        kh = K[1:]/np.linalg.norm(K[1:])
        out.append(abs(kh@S))
    out = np.array(out)
    return dict(pairs=count, min_longitudinal_coupling=float(out.min()), median=float(np.median(out)),
                max=float(out.max()), all_nonzero=bool(out.min() > 1e-8))


def bernoulli(variant):
    """Steady barotropic flow from a rest reservoir: (w/n) gamma = const along streamlines.
    Compare the static-pressure depletion 1 - p/P_c with the source ledger 1 - alpha_s^2 = v^2 (PP 155)."""
    e = st.VOLUME[variant]
    h = lambda s: (e(s)+PC*s*s)/s                    # w/n per reference particle
    out = []
    for v in (1e-3, 1e-2, .1, .3):
        g = 1/np.sqrt(1-v*v)
        lo, hi = 1e-9, 1.
        for _ in range(200):
            mid = (lo+hi)/2
            lo, hi = (mid, hi) if h(mid)*g < h(1.) else (lo, mid)
        s = (lo+hi)/2
        out.append(dict(v=v, s=s, depletion_over_ledger=float((1-s*s)/(v*v))))
    return out


def main(out):
    report = dict(units="c = rho_tau = n0 = 1, P_c = 1/2", alpha=ALPHA, host=platform.node(),
                  machine=platform.machine(), numpy=np.__version__,
                  threads=os.environ.get("OPENBLAS_NUM_THREADS"), sources=pins())
    report["linear"] = {v: linear(v) for v in ("1a", "1b")}
    for v in ("1a", "1b"):
        lin = report["linear"][v]
        need(abs(lin["c_L2"]-(2*PC+4*ALPHA/3)/lin["w0"]) < 1e-8, f"{v} c_L")
    report["focusing"] = {v: focusing(np.sqrt(report["linear"][v]["c_L2"])) for v in ("1a", "1b")}
    report["plane_shear"] = {f"{v} {p}": plane_shear(v, p) for v in ("1a", "1b") for p in st.PHIS}
    report["collisions"] = {v: collisions(v) for v in ("1a", "1b")}
    report["bernoulli"] = {v: bernoulli(v) for v in ("1a", "1b")}
    for v, want in (("1a", 1.5), ("1b", 2.)):
        need(abs(report["bernoulli"][v][0]["depletion_over_ledger"]-want) < 1e-5, f"{v} Bernoulli limit")
    # source ledger transverse-velocity reach of a plane shear wave: v = c_T gamma_s <= v_s = sqrt(alpha)
    report["ledger_shear_reach"] = {v: float(np.sqrt(ALPHA/report["linear"][v]["c_T2"])) for v in ("1a", "1b")}
    Path(out).write_text(json.dumps(report, indent=1, allow_nan=False)+"\n")
    print(json.dumps(dict(plane=report["plane_shear"], focusing=report["focusing"],
                          collisions=report["collisions"]), indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE/"sc1_domain.json")
