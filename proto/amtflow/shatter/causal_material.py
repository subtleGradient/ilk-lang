"""Necessary constraints on a causal replacement for the MEET material law.

Diagnostic only, no physical claim. Units c = rho_tau = 1, P_c = 1/2, mu and
K in units of rho_tau c^2. Each Newtonian law is an isotropic stored energy
W(F) per reference volume, F the deformation from the rest state. Its first
Piola stress is written out and checked against complex-step derivatives of W.
The tangent is the complex step of that stress, so initial stress is
included. The current speed relative to the material is
c^2 = eig Q(N)/|F^-T N|^2, with Q_ik = A_iJkL N_J N_L, as in MEET-CAUSAL.md.
Relativistic statements use closed forms for isotropic states only. Explicit
raises: `python -O` cannot skip a check.

    python causal_material.py [out.json]     # default: causal_material.json here
"""
import hashlib
import json
import os
import platform
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[2]/"repos/asymmetric-tensor"
ALPHA = 1/137.035999084
PC = .5
I3 = np.eye(3)
CS = 1e-30

# Pinned upstream 02617fb (as in AMT-CHANNELS.md): blob id, then quoted lines.
SOURCES = {
    "AsymmetricTensor/Asymmetric Tensor Preprint.tex": "03763aebdefad695680bbf4619936bdbfe4d0572",
    "Cavitation Mechanics/Cavitation Mechanics.tex": "47f8eb0ef90a773e2dd4dbacdae79758ca5af074",
    "Nuclear Geometry/Nuclear Geometry.tex": "6fb210e54f7fbbb2439cbecc021977f9052f53aa",
}
PP, CM, NG = SOURCES
QUOTES = [
    (CM, 149, r"\left(K_{bulk} + \frac{1}{3}\mu_s\right)\nabla(\nabla \cdot \mathbf{u}) + \mu_s \nabla^2 \mathbf{u}"),
    (CM, 154, r"c &= \sqrt{\frac{K_{bulk}}{\rho_\tau}} = \sqrt{\frac{2 P_c}{\rho_\tau}} \iff P_c = \frac{1}{2}\rho_\tau c^2"),
    (CM, 155, r"v_s &= \sqrt{\frac{\mu_s}{\rho_\tau}}"),
    (CM, 164, r"\frac{3 - 2\alpha}{2(3 + \alpha)} \approx 0.496365"),
    (CM, 1145, r"K_{local}(r) = 2 P_{static}(r) = \alpha_s^2 K_0, \qquad \mu_{s,local}(r) = 2\alpha P_{static}(r)"),
    (CM, 1151, r"c_{local}(r) = \sqrt{\frac{K_{local}(r)}{\rho_\tau}} = \alpha_s c"),
    (CM, 1030, r"\rho_\tau\left(\frac{\partial\mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}\right)"),
    (CM, 828, r"\sigma_{ij} + t_r\frac{\partial\sigma_{ij}}{\partial t} = 2\mu_s t_r\frac{\partial\varepsilon_{ij}}{\partial t}"),
    (NG, 403, r"c^2 = (K_{\mathrm{bulk}} + \frac{4}{3}\mu_s)/\rho_\tau$, the ratio $v_s^2/c^2 = \frac{1-2\nu}{2(1-\nu)} = \alpha$"),
    (NG, 632, r"\mu_s \equiv K_0 = \kappa_{\mathrm{Hooke}}/R_\pi = 108.04\text{ MeV/fm}^3$, bulk cavitation ceiling $P_c = \mu_s/\alpha"),
    (NG, 1585, r"isotropic static tension $\mathbb{T}_c = -P_c$"),
    (PP, 435, r"\rho_{dyn} = P_{dyn}/c^2 = \frac{1}{2}\rho_\tau v^2/c^2"),
    (PP, 244, r"2C_1 \left( I_2 - 4 \right)"),
]


class Fail(Exception):
    pass


def need(ok, what):
    if not ok:
        raise Fail(what)


def pins():
    out = {}
    for name, want in SOURCES.items():
        data = (SRC/name).read_bytes()
        got = hashlib.sha1(b"blob %d\0" % len(data)+data).hexdigest()
        need(got == want, f"{name}: blob {got} != {want}")
        out[name] = got
    for name, line, text in QUOTES:
        row = (SRC/name).read_text().splitlines()[line-1]
        need(text in row, f"{name}:{line} lacks {text!r}")
    return dict(blobs=out, quotes=len(QUOTES))


# ------------------------------------------------------------ Newtonian laws
def tr(a):
    return np.trace(a, axis1=-2, axis2=-1)


def T(a):
    return a.swapaxes(-1, -2)


class Law:
    """W = vol(J) + prestress + deviatoric(F_e), F_e = F F_m^-1 (isochoric F_m).

    vol:  ("log", K)  K (J ln J - J + 1), constant tangent bulk modulus K;
                      prestress -P_c[(1-beta)(J-1) + beta(tr C - 3)/2].
          ("pow", k)  P_c (J^(1-k) - 1)/(k-1): p = P_c J^-k, K_c = k p; built-in prestress.
    dev:  ("quad", mu) mu(J) |dev E - m|^2, the MEET form (additive memory m);
          ("neo", mu)  mu(J)/2 (J^-2/3 tr C - 3).
    mu(J) = mu, or mu P(J)/P_c with scale=True (CM 1145: mu_local tied to P_static).
    """
    def __init__(self, vol, dev, beta=0., scale=False, m=None, Fm=None):
        self.vol, self.dev, self.beta, self.scale = vol, dev, beta, scale
        self.m = np.zeros((3, 3)) if m is None else m
        self.Fm = I3 if Fm is None else Fm
        self.Fmi = np.linalg.inv(self.Fm)

    def pressure(self, J):
        kind, k = self.vol
        return PC*J**(-k) if kind == "pow" else PC-k*np.log(J)

    def shear(self, J):
        mu = self.dev[1]
        if not self.scale:
            return mu+0*J, 0*J
        kind, k = self.vol
        need(kind == "pow", "scaled shear needs a pow volume law")
        return mu*J**(-k), -k*mu*J**(-k-1)

    def W(self, F):
        Fe = F@self.Fmi
        J = np.linalg.det(Fe)
        C = T(Fe)@Fe
        kind, k = self.vol
        if kind == "log":
            w = k*(J*np.log(J)-J+1)-PC*((1-self.beta)*(J-1)+self.beta*(tr(C)-3)/2)
        else:
            w = PC*(J**(1-k)-1)/(k-1)
        mu, _ = self.shear(J)
        if self.dev[0] == "quad":
            E = (C-I3)/2
            G = E-tr(E)[..., None, None]*I3/3-self.m
            w = w+mu*np.sum(G*G, axis=(-1, -2))
        else:
            w = w+mu/2*(J**(-2/3)*tr(C)-3)
        return w

    def P(self, F):
        Fe = F@self.Fmi
        J = np.linalg.det(Fe)
        Fit = T(np.linalg.inv(Fe))
        C = T(Fe)@Fe
        kind, k = self.vol
        if kind == "log":
            P = (k*np.log(J)-PC*(1-self.beta))[..., None, None]*J[..., None, None]*Fit-PC*self.beta*Fe
        else:
            P = -(PC*J**(-k))[..., None, None]*J[..., None, None]*Fit
        mu, dmu = self.shear(J)
        if self.dev[0] == "quad":
            E = (C-I3)/2
            G = E-tr(E)[..., None, None]*I3/3-self.m
            dG = G-tr(G)[..., None, None]*I3/3
            P = P+2*mu[..., None, None]*Fe@dG+(dmu*J*np.sum(G*G, axis=(-1, -2)))[..., None, None]*Fit
        else:
            P = P+(mu*J**(-2/3))[..., None, None]*(Fe-(tr(C)/3)[..., None, None]*Fit)
            P = P+(dmu*J/2*(J**(-2/3)*tr(C)-3))[..., None, None]*Fit
        return P@T(self.Fmi)


def tangent(law, F):
    A = np.empty(F.shape[:1]+(3, 3, 3, 3))
    for k in range(3):
        for L in range(3):
            E = np.zeros((3, 3))
            E[k, L] = 1
            A[..., k, L] = law.P(F+CS*1j*E).imag/CS
    return A


def stress_check(law, F):
    """Analytic P against the complex step of W; worst relative error."""
    num = np.empty(F.shape)
    for k in range(3):
        for L in range(3):
            E = np.zeros((3, 3))
            E[k, L] = 1
            num[..., k, L] = law.W(F+CS*1j*E).imag/CS
    P = law.P(F)
    return float(np.abs(P-num).max()/max(np.abs(num).max(), 1e-300))


def hemisphere(m):
    i = np.arange(m)+.5
    z = i/m
    phi = i*np.pi*(3-np.sqrt(5))
    r = np.sqrt(1-z*z)
    return np.vstack((np.column_stack((r*np.cos(phi), r*np.sin(phi), z)), I3))


DIRS = hemisphere(600)


def speeds(law, F, N=DIRS):
    """c^2 relative to the material [state, direction, mode] (rho0 = 1)."""
    A = tangent(law, F)
    Q = np.einsum("eiJkL,dJ,dL->edik", A, N, N)
    need(np.abs(Q-T(Q)).max() <= 1e-12*max(1, np.abs(Q).max()), "acoustic tensor not symmetric")
    a = np.einsum("eJi,dJ->edi", np.linalg.inv(F), N)
    return np.linalg.eigvalsh(Q)/np.sum(a*a, axis=-1)[..., None]


def expm_sym(X):
    w, v = np.linalg.eigh(X)
    return (v*np.exp(w)[..., None, :])@T(v)


# --------------------------------------------------------------------- rest
K_CM, K_NG = 1., 1-4*ALPHA/3     # CM 154 (K = 2 P_c);  NG 403 (K + 4 mu/3 = rho c^2)
MU_CM, MU_NG = ALPHA, ALPHA/2    # CM 155 (mu = rho v_s^2 = 2 alpha P_c);  NG 632 (mu = alpha P_c)


def rest():
    F = I3[None]
    rows = {}
    combos = {
        "CM K, CM mu (MEET)": (K_CM, MU_CM, 0.),
        "NG relation, CM mu": (K_NG, MU_CM, 0.),
        "NG relation, NG 632 mu": (1-4*MU_NG/3, MU_NG, 0.),
        "CM K, NG 632 mu": (K_CM, MU_NG, 0.),
        "NG relation, CM mu, prestress as 2nd-PK (beta=1)": (K_NG, MU_CM, 1.),
        "NG relation, CM mu, beta=2 alpha": (K_NG, MU_CM, 2*ALPHA),
    }
    for name, (K, mu, beta) in combos.items():
        for dev in ("quad", "neo"):
            law = Law(("log", K), (dev, mu), beta)
            need(stress_check(law, F) <= 1e-13, f"{name}: stress")
            c2 = speeds(law, F)[0]
            want = np.array([mu-beta*PC, mu-beta*PC, K+4*mu/3-beta*PC])
            err = float(np.abs(c2-want).max())
            need(err <= 1e-13, f"{name} {dev}: rest spectrum off by {err}")
        rows[name] = dict(K=K, mu=mu, beta=beta, c2=want.tolist(),
                          c_T=float(np.sqrt(max(want[0], 0))), c_L=float(np.sqrt(want[2])),
                          v_s_matches_sqrt_alpha=bool(abs(want[0]-ALPHA) < 1e-15),
                          admissible=bool(want[0] > 0 and want[2] <= 1+1e-15))
    # the sign of the prestress (NG 1585 "tension -P_c") does not reach the rest tangent
    flip = Law(("log", K_NG), ("quad", MU_CM))
    PCs = globals()["PC"]
    globals()["PC"] = -PCs
    try:
        c2flip = speeds(flip, F)[0]
    finally:
        globals()["PC"] = PCs
    need(np.abs(c2flip-[MU_CM, MU_CM, 1]).max() <= 1e-13, "prestress sign entered the rest tangent")
    return dict(combos=rows, prestress_sign_independent=True,
                transverse_bound_on_beta=f"beta <= mu/P_c = {2*ALPHA:.6f}")


# -------------------------------------------------------------------- local
def families(t):
    """Unit strain directions, each a one-parameter path through F = I."""
    s = np.sign(t)*1.
    return {
        "volumetric": (1+t)**(1/3)*I3,
        "uniaxial isochoric": np.diag([np.exp(t), np.exp(-t/2), np.exp(-t/2)]),
        "pure shear": np.diag([np.exp(t), np.exp(-t), 1.]),
        "simple shear": I3+t*np.outer([1, 0, 0], [0, 1, 0]),
    }, s


def first_order(make, h=1e-4):
    """max over directions/modes of c^2 - 1 at F(+-h) for every family."""
    out = {}
    for t in (h, -h):
        fam, _ = families(t)
        for name, F in fam.items():
            law = make()
            c2 = speeds(law, F[None])[0]
            out.setdefault(name, {})["+" if t > 0 else "-"] = float(c2[..., 2].max()-1)
    for name, v in out.items():
        v["slope"] = max(v["+"], v["-"])/h
        v["superluminal"] = bool(max(v["+"], v["-"]) > 1e-12)
    return out


def memory_states(h=1e-3):
    """A fully relaxed Maxwell state: memory equals the current strain."""
    F = np.diag([np.exp(h), np.exp(-h), 1.])
    E = (T(F)@F-I3)/2
    dev = E-np.trace(E)*I3/3
    res = {}
    add = Law(("log", K_NG), ("quad", MU_CM), m=dev)
    mult = Law(("log", K_NG), ("quad", MU_CM), Fm=F)
    for name, law in (("additive (MEET form)", add), ("multiplicative natural state", mult)):
        need(stress_check(law, F[None]) <= 1e-12, f"{name}: stress")
        c2 = speeds(law, F[None])[0]
        res[name] = dict(max_c2_minus_1=float(c2[..., 2].max()-1), min_c2=float(c2[..., 0].min()),
                         elastic_dev_stress=float(np.abs(law.P(F[None])[0]@T(F)
                                                       - np.trace(law.P(F[None])[0]@T(F))*I3/3).max()))
    # memory held at F = I (stress relaxed elsewhere, then unloaded): additive shifts c_L at first order
    for s in (1, -1):
        m = s*h*np.diag([1., -1, 0])
        c2 = speeds(Law(("log", K_NG), ("quad", MU_CM), m=m), I3[None])[0]
        res[f"additive m={'+' if s > 0 else '-'}h diag(1,-1,0) at F=I"] = dict(
            max_c2_minus_1=float(c2[..., 2].max()-1), predicted=2*MU_CM*h)
    need(abs(res["multiplicative natural state"]["max_c2_minus_1"]) <= 1e-13, "natural state moved c_L")
    need(res["additive (MEET form)"]["max_c2_minus_1"] > 1e-8, "additive relaxed state stayed luminal")
    return res


def yield_set(dev, count=400, seed=20261213):
    """Isochoric elastic states up to the CM shear capacity |s| <= Pi_shear = alpha P_c."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(count, 3, 3))
    X = (X+T(X))/2
    X -= tr(X)[:, None, None]*I3/3
    X /= np.linalg.norm(X, axis=(1, 2))[:, None, None]
    law = Law(("log", K_NG), (dev, MU_CM))
    lo, hi = np.zeros(count), np.ones(count)
    for _ in range(50):          # bisection on the largest deviatoric stress eigenvalue magnitude
        mid = (lo+hi)/2
        F = expm_sym(mid[:, None, None]*X)
        sig = law.P(F)@T(F)
        s = sig-tr(sig)[:, None, None]*I3/3
        big = np.abs(np.linalg.eigvalsh(s)).max(axis=1) > ALPHA*PC
        hi = np.where(big, mid, hi)
        lo = np.where(big, lo, mid)
    worst_fast, worst_slow = -np.inf, np.inf
    for frac in (.25, .5, 1.):
        F = expm_sym((frac*lo)[:, None, None]*X)
        c2 = speeds(law, F, hemisphere(200))
        worst_fast = max(worst_fast, float(c2[..., 2].max()-1))
        worst_slow = min(worst_slow, float(c2[..., 0].min()))
    return dict(states=count, max_strain_norm=float(lo.max()), max_c2_minus_1=worst_fast,
                min_c2=worst_slow, min_c2_over_alpha=worst_slow/ALPHA)


def scaling():
    """CM 1145: K_local = 2 P_static, mu_local = 2 alpha P_static, on pure dilation."""
    J = np.array([.8, .9, .99, 1.01, 1.1, 1.25])
    F = J[:, None, None]**(1/3)*I3
    out = {}
    for name, k in (("CM K = 2p", 2.), ("NG ratio K = 2p(1-4a/3)", 2*(1-4*ALPHA/3))):
        law = Law(("pow", k), ("quad", 2*ALPHA*PC), scale=True)
        need(stress_check(law, F) <= 1e-13, f"{name}: stress")
        c2 = speeds(law, F, hemisphere(50))[..., 2].max(axis=1)
        p = law.pressure(J)
        # vol: J^2 W'' = K_c J (rho = 1/J);  quad dev at F = J^(1/3) I: (4/3) mu(J) J^(4/3)
        current = k*p*J+4/3*2*ALPHA*p*J**(4/3)
        fixed = (k*p+4/3*2*ALPHA*p)               # CM 1151 holds rho_tau fixed
        need(np.abs(c2-current).max() <= 1e-12, f"{name}: dilation speed")
        out[name] = dict(J=J.tolist(), c2_current_density=c2.tolist(), c2_fixed_rho_tau=fixed.tolist(),
                         superluminal_compression=bool(c2[J < 1].min() > 1 and fixed[J < 1].min() > 1))
    return out


# ------------------------------------------------------- finite expansion
def cavitation():
    """Newtonian: c_L^2 = J^2 W''(J) + (4/3) J mu_c <= 1 bounds the pressure drop."""
    J_ng = float(np.exp(PC/K_NG))
    law = Law(("log", K_NG), ("quad", MU_CM))
    Js = np.linspace(1, J_ng, 9)
    c2 = speeds(law, Js[:, None, None]**(1/3)*I3, hemisphere(50))[..., 2].max(axis=1)
    need(np.all(c2[1:] > 1), "NG-rest law expanding to p=0 should be superluminal")
    # relativistic barotropic: dp/de = kappa(e) <= 1 - 4 mu/(3 w); from (e0, p0)
    rng = np.random.default_rng(5)
    rel = {}
    for label, e0 in (("rho_tau c^2 = e0 + P_c (enthalpy reading)", PC), ("rho_tau c^2 = e0 (rest-mass reading)", 1.)):
        reached, minw = 0, np.inf
        for trial in range(200):
            e, p = e0, PC
            mu_frac = rng.uniform(0, 4*ALPHA/3)     # shear share of the longitudinal stiffness
            while p > 0 and e+p > 1e-12:
                kappa = (1-mu_frac)*rng.uniform(.3, 1)
                de = -1e-3
                e, p = e+de, p+kappa*de
                if label.startswith("rho_tau c^2 = e0 +"):
                    need(p >= e-1e-12, "p >= e violated on a causal path")
            minw = min(minw, e+p)
            reached += p <= 0 and e+p > 0
        rel[label] = dict(paths=200, reached_p0_with_positive_inertia=int(reached), min_inertia=float(minw))
    need(rel["rho_tau c^2 = e0 + P_c (enthalpy reading)"]["reached_p0_with_positive_inertia"] == 0,
         "enthalpy reading reached p=0 with positive inertia")
    return dict(newtonian_J_cav_bound=2., meet_J_cav=float(np.exp(.5)), ng_log_J_cav=J_ng,
                ng_log_c2_along_expansion=c2.tolist(), relativistic_random_paths=rel)


# ------------------------------------------------------------- relativistic
def relativistic():
    """Isotropic states, inertia w = e + p: c_L^2 = (K + 4mu/3)/w, c_T^2 = mu/w,
    K = n dp/dn and de/dn = w/n. Rest e0 = P_c (w0 = rho_tau c^2) unless stated."""
    s = np.array([.5, .8, .95, 1., 1.05, 1.25, 2.])        # n/n0, so J = 1/s
    out = {}
    # CM 1145 with the enthalpy reading: p = P_c s^2 gives e = p exactly (stiff fluid)
    p = PC*s**2
    e = PC*s**2
    w = e+p
    for name, mu in (("fluid, mu = 0", 0*p), ("CM shear mu = 2 alpha p", 2*ALPHA*p)):
        cL2 = (2*p+4*mu/3)/w
        out[f"CM K=2p, {name}"] = dict(c_L2=cL2.tolist(), c_T2=(mu/w).tolist())
    need(np.allclose(out["CM K=2p, fluid, mu = 0"]["c_L2"], 1, rtol=0, atol=1e-15), "stiff fluid not luminal")
    # check e(s) from de/dn = w/n numerically (independent of the closed form)
    grid = np.linspace(1, 2, 20001)
    ee = np.empty_like(grid)
    ee[0] = PC
    for i in range(1, len(grid)):
        hs = grid[i]-grid[i-1]
        f = lambda x, y: (y+PC*x*x)/x
        x0, y0 = grid[i-1], ee[i-1]
        k1 = f(x0, y0); k2 = f(x0+hs/2, y0+hs*k1/2); k3 = f(x0+hs/2, y0+hs*k2/2); k4 = f(x0+hs, y0+hs*k3)
        ee[i] = y0+hs*(k1+2*k2+2*k3+k4)/6
    need(np.abs(ee-PC*grid**2).max() <= 1e-10, "stiff-fluid energy integration")
    # NG ratio with moduli tied to p: K = 2 kp p, mu = 2 alpha p, kp = 1 - 4a/3
    kp = 1-4*ALPHA/3
    p = PC*s**(2*kp)
    e = s*(PC+PC*(s**(2*kp-1)-1)/(2*kp-1))
    cL2 = (2*kp*p+4*2*ALPHA*p/3)/(e+p)
    out["NG ratio, moduli tied to p"] = dict(c_L2=cL2.tolist(), superluminal_expansion=bool(cL2[s < 1].min() > 1))
    need(abs(cL2[s == 1][0]-1) < 1e-15 and cL2[s < 1].min() > 1, "NG-ratio scaling should break on expansion")
    # rest-mass reading: e0 = rho_tau c^2, w0 = 3 P_c. CM 1145 moduli K = 2p, mu = 2 alpha p,
    # p = P_c s^2, e = s (1 + P_c (s - 1)): c_L^2 = (1 + 4a/3) 2s/(1+2s), c_T^2 = 2a s/(1+2s).
    w0 = 1+PC
    star = 3/(8*ALPHA)
    s = np.array([1e-3, .1, .5, 1, 2, 10, star*(1-1e-9), star*(1+1e-9), 1e3])
    p = PC*s**2
    e = s*(1+PC*(s-1))
    w = e+p
    cL2 = (2*p+4*2*ALPHA*p/3)/w
    cT2 = 2*ALPHA*p/w
    need(np.allclose(cL2, (1+4*ALPHA/3)*2*s/(1+2*s), rtol=1e-14, atol=0), "rest-mass closed form")
    need((cL2[s < star] < 1).all() and (cL2[s > star] > 1).all() and (w > 0).all(), "rest-mass window")
    grid = np.linspace(1, 60, 59001)
    ee = np.empty_like(grid)
    ee[0] = 1.
    f = lambda x, y: (y+PC*x*x)/x
    for i in range(1, len(grid)):
        hs, x0, y0 = grid[i]-grid[i-1], grid[i-1], ee[i-1]
        k1 = f(x0, y0); k2 = f(x0+hs/2, y0+hs*k1/2); k3 = f(x0+hs/2, y0+hs*k2/2); k4 = f(x0+hs, y0+hs*k3)
        ee[i] = y0+hs*(k1+2*k2+2*k3+k4)/6
    need(np.abs(ee-grid*(1+PC*(grid-1))).max() <= 1e-8*ee.max(), "rest-mass energy integration")
    out["rest-mass reading"] = dict(
        w0=w0, s=s.tolist(), c_L2=cL2.tolist(), c_T2=cT2.tolist(), rest_c_L=float(np.sqrt(cL2[3])),
        rest_c_T=float(np.sqrt(cT2[3])), luminal_compression_n_over_n0=star,
        luminal_compression_J=1/star, mu_for_source_v_s_over_P_c=ALPHA*w0/PC)
    # Galilean composition of CM 1151's alpha_s c under a pure longitudinal load (Ma = v/c)
    v = np.linspace(0, 1, 100001)
    gal = v+np.sqrt(1-v*v)
    lor = (v+np.sqrt(1-v*v))/(1+v*np.sqrt(1-v*v))
    out["alpha_s c carried by flow"] = dict(galilean_max=float(gal.max()), at_v=float(v[gal.argmax()]),
                                            relativistic_max=float(lor.max()))
    return out


def main(out):
    report = dict(units="c = rho_tau = 1, P_c = 1/2", alpha=ALPHA, host=platform.node(),
                  machine=platform.machine(), python=sys.version.split()[0], numpy=np.__version__,
                  threads=os.environ.get("OPENBLAS_NUM_THREADS"))
    report["sources"] = pins()
    report["rest"] = rest()
    report["local"] = dict(
        ng_rest_quad=first_order(lambda: Law(("log", K_NG), ("quad", MU_CM))),
        ng_rest_neo=first_order(lambda: Law(("log", K_NG), ("neo", MU_CM))),
        fluid_only=first_order(lambda: Law(("log", K_NG+4*MU_CM/3), ("quad", 0.))),
        memory=memory_states(),
        yield_quad=yield_set("quad"), yield_neo=yield_set("neo"),
        moduli_tied_to_pressure=scaling())
    report["finite_expansion"] = cavitation()
    report["relativistic"] = relativistic()
    Path(out).write_text(json.dumps(report, indent=1, allow_nan=False)+"\n")
    summary = {k: report["rest"]["combos"][k]["admissible"] for k in report["rest"]["combos"]}
    print(json.dumps(dict(rest_admissible=summary,
                          local_quad={k: v["superluminal"] for k, v in report["local"]["ng_rest_quad"].items()},
                          local_neo={k: v["superluminal"] for k, v in report["local"]["ng_rest_neo"].items()},
                          memory=report["local"]["memory"],
                          cavitation=report["finite_expansion"]["relativistic_random_paths"]), indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE/"causal_material.json")
