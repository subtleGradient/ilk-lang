"""SC-1 relativistic acoustic tangent, as preregistered in SC1-TANGENT-PREREG.md.

Field theory: body map psi^A(x), h^AB = eta^{mu nu} d_mu psi^A d_nu psi^B,
L = -e(h; gamma), with gamma a frozen natural-state metric (det 1). The
characteristics come from two routes that are computed independently:
  R-EL  Hessian M of L in psi_mu (complex-step gradient, Richardson
        central differences);
  R-T   linearized d_mu T^mu_nu, with T_mu nu = 2 e_AB psi^A_mu psi^B_nu
        - e eta_mu nu built from complex-step dE/dh.
Noether requires R-T = -psi^A_nu (R-EL). The rest frame gives
omega^2 = eig(M00^-1 Q(k)). Boosted backgrounds are solved as quadratic
eigenproblems in the lab frame. Explicit raises only, so `python -O` is safe.

    python sc1_tangent.py [out.json]       # default: sc1_tangent.json here
"""
import json
import os
import platform
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ALPHA = 1/137.035999084
PC = .5
ETA = np.diag([-1., 1, 1, 1])
I3 = np.eye(3)
CS = 1e-30
TOL, CALL = 1e-9, 1e-7          # numerical tolerance; a violation needs > CALL

VOLUME = {"1a": lambda s: s*(.5+.5*s),      # e0 = 1, conserved rest mass 1/2
          "1b": lambda s: s*(1+.5*s),       # conserved rest mass 1, e0 = 3/2
          "stiff": lambda s: PC*s*s}        # control: p = e
PHIS = ("N", "I", "M")


class Fail(Exception):
    pass


def need(ok, what):
    if not ok:
        raise Fail(what)


def tr(a):
    return np.trace(a, axis1=-2, axis2=-1)


class Model:
    def __init__(self, variant, phi="N", gamma=I3, mu_scale=1., shear=True):
        self.variant, self.phi, self.gamma = variant, phi, np.asarray(gamma, float)
        self.mu_scale, self.shear = mu_scale, shear and variant != "stiff"
        need(abs(np.linalg.det(self.gamma)-1) < 1e-12, "memory metric must have det 1")

    def energy(self, h):
        X = h@self.gamma
        d = np.linalg.det(X)
        s = np.sqrt(d)
        e = VOLUME[self.variant](s)
        if not self.shear:
            return e
        Xh = X*(d**(-1/3))[..., None, None]
        tN = .5*(tr(np.linalg.inv(Xh))-3)
        tI = .5*(tr(Xh)-3)
        phi = {"N": tN, "I": tI, "M": .5*(tN+tI)}[self.phi]
        return e+self.mu_scale*ALPHA*s*s*phi           # mu = 2 alpha p = alpha s^2

    def L(self, psi):
        return -self.energy(psi@ETA@psi.swapaxes(-1, -2))

    def dEdh(self, h):
        out = np.empty(h.shape, float)
        for a in range(3):
            for b in range(3):
                E = np.zeros((3, 3))
                E[a, b] = 1
                out[..., a, b] = self.energy(h+CS*1j*E).imag/CS
        return out

    def T(self, psi):
        """Mixed T^mu_nu [mu, nu] (pressure positive, T^0_0 = -e at rest)."""
        h = psi@ETA@psi.T
        eAB = self.dEdh(h)
        e = self.energy(h)
        return 2*(ETA@psi.T)@eAB@psi-e*np.eye(4)

    def hessian(self, psi, step=1e-4):
        """M[A, mu, C, rho] = d^2 L / d psi^A_mu d psi^C_rho."""
        E = np.eye(12).reshape(12, 3, 4)
        steps = np.array([step, -step, step/2, -step/2])
        X = (psi[None, None, None]+steps[:, None, None, None, None]*E[None, :, None]
             + CS*1j*E[None, None, :])
        g = self.L(X).imag/CS                                   # [step, fd, cs]
        H = (4*(g[2]-g[3])/step-(g[0]-g[1])/(2*step))/3
        asym = float(np.abs(H-H.T).max()/np.abs(H).max())
        return ((H+H.T)/2).reshape(3, 4, 3, 4), asym

    def T_jacobian(self, psi, step=1e-4):
        J = np.empty((4, 4, 3, 4))
        for C in range(3):
            for r in range(4):
                E = np.zeros((3, 4))
                E[C, r] = 1
                d1 = (self.T(psi+step*E)-self.T(psi-step*E))/(2*step)
                d2 = (self.T(psi+step/2*E)-self.T(psi-step/2*E))/step
                J[..., C, r] = (4*d2-d1)/3
        return J


# ---------------------------------------------------------------- geometry
def fib(m, half=True):
    i = np.arange(m)+.5
    z = i/m if half else 1-2*i/m
    phi = i*np.pi*(3-np.sqrt(5))
    r = np.sqrt(1-z*z)
    pts = np.column_stack((r*np.cos(phi), r*np.sin(phi), z))
    return np.vstack((pts, I3)) if half else pts


DIRS = fib(1200)


def lode(theta):
    return np.sqrt(2/3)*np.diag([np.cos(theta), np.cos(theta-2*np.pi/3), np.cos(theta+2*np.pi/3)])


def expm_sym(X):
    w, v = np.linalg.eigh(X)
    return (v*np.exp(w))@v.T


def rest_psi(s, r=0., theta=0., gamma=I3):
    """Spatial Psi with h = Psi Psi^T = L^-1 s^(2/3) exp(2 r D) L^-T, L^T L = gamma."""
    Pe = s**(1/3)*expm_sym(r*lode(theta))
    Lg = np.linalg.cholesky(gamma).T          # gamma = Lg^T Lg
    psi = np.zeros((3, 4))
    psi[:, 1:] = np.linalg.solve(Lg, Pe)
    return psi


def boost(beta, n):
    n = np.asarray(n, float)/np.linalg.norm(n)
    g = 1/np.sqrt(1-beta*beta)
    Lam = np.eye(4)
    Lam[0, 0] = g
    Lam[0, 1:] = Lam[1:, 0] = g*beta*n
    Lam[1:, 1:] += (g-1)*np.outer(n, n)
    return Lam


# ------------------------------------------------------------- characteristics
def rest_speeds(M, N=DIRS):
    M00 = M[:, 0, :, 0]
    Q = -np.einsum("AiCj,di,dj->dAC", M[:, 1:, :, 1:], N, N)
    m00 = np.linalg.eigvalsh(M00)
    if m00.min() <= 0:
        return None, m00
    Li = np.linalg.inv(np.linalg.cholesky(M00))
    return np.linalg.eigvalsh(Li@Q@Li.T), m00


def refine(M, k0, sign=1, mode=2, iters=60):
    """Pattern search on the sphere for the extreme omega^2 of one mode."""
    def f(k):
        w, _ = rest_speeds(M, k[None]/np.linalg.norm(k))
        return sign*w[0, mode]
    k, best, h = np.array(k0, float), f(np.array(k0, float)), .1
    basis = np.vstack((I3, -I3))
    for _ in range(iters):
        moved = False
        for d in basis:
            t = k+h*d
            t /= np.linalg.norm(t)
            v = f(t)
            if v > best:
                k, best, moved = t, v, True
        if not moved:
            h /= 2
    return sign*best, k


def assess(model, psi, refine_it=True):
    M, asym = model.hessian(psi)
    w, m00 = rest_speeds(M)
    if w is None:
        return dict(H=False, C=False, why="M00 not positive definite", m00=m00.tolist(), asym=asym)
    i_max = np.unravel_index(w[..., 2].argmax(), w[..., 2].shape)[0]
    i_min = np.unravel_index(w[..., 0].argmin(), w[..., 0].shape)[0]
    fast, kf = float(w[..., 2].max()), DIRS[i_max]
    slow, ks = float(w[..., 0].min()), DIRS[i_min]
    if refine_it:
        fast, kf = max((fast, kf), refine(M, kf), key=lambda t: t[0])
        s2, k2 = refine(M, ks, sign=-1, mode=0)
        if s2 < slow:
            slow, ks = s2, k2
    return dict(H=bool(slow > CALL*0), C=bool(fast <= 1+CALL), fast=fast, slow=slow,
                k_fast=np.asarray(kf).tolist(), k_slow=np.asarray(ks).tolist(), asym=asym,
                m00_min=float(m00.min()))


def lab_roots(M, k):
    """omega for lab wave vector k: M00 w^2 - (M0i+Mi0)k_i w + Mij k_i k_j singular."""
    A2 = M[:, 0, :, 0]
    A1 = -np.einsum("AiC,i->AC", M[:, 0, :, 1:].transpose(0, 2, 1)+M[:, 1:, :, 0], k)
    A0 = np.einsum("AiCj,i,j->AC", M[:, 1:, :, 1:], k, k)
    inv = np.linalg.inv(A2)
    comp = np.block([[np.zeros((3, 3)), I3], [-inv@A0, -inv@A1]])
    return np.linalg.eigvals(comp)


def symbol(M, xi):
    return np.einsum("AmCr,m,r->AC", M, xi, xi)


# --------------------------------------------------------------- controls
def controls():
    out = {}
    s = np.array([.05, .2, .5, 1., 2., 8.])
    # 1. isotropic rest speeds vs (K + 4mu/3)/w, mu/w (the formula is under test)
    for v in ("1a", "1b"):
        rows = []
        for si in s:
            M, asym = Model(v).hessian(rest_psi(si))
            w, _ = rest_speeds(M, DIRS[:50])
            p, e = PC*si**2, VOLUME[v](si)
            W, mu = e+p, ALPHA*si**2
            want = np.array([mu/W, mu/W, (2*p+4*mu/3)/W])
            err = float(np.abs(w-want).max())
            need(err <= 1e-8, f"control 1 {v} s={si}: {err:.2e}")
            rows.append(dict(s=float(si), c_L=float(np.sqrt(want[2])), c_T=float(np.sqrt(want[0])), err=err))
        out[f"isotropic {v}"] = rows
    r1 = out["isotropic 1a"][3]
    need(abs(r1["c_L"]-.82046) < 5e-6 and abs(r1["c_T"]-.069749) < 5e-7, "1a prereg values")
    r1 = out["isotropic 1b"][3]
    need(abs(r1["c_L"]**2-(1+4*ALPHA/3)/2) < 1e-12 and abs(r1["c_T"]**2-ALPHA/2) < 1e-15, "1b prereg values")
    # dilute limit: conserved rest mass per reference particle
    out["dilute e/s at s=1e-9"] = {v: float(VOLUME[v](1e-9)/1e-9) for v in ("1a", "1b")}
    # 2. stiff fluid luminal, no transverse stiffness, at anisotropic background too
    worst = 0.
    for si in s:
        for r in (0., .4):
            M, _ = Model("stiff").hessian(rest_psi(si, r, .3))
            w, _ = rest_speeds(M, DIRS[:200])
            worst = max(worst, float(np.abs(w[..., 2]-1).max()), float(np.abs(w[..., :2]).max()))
    need(worst <= 1e-8, f"control 2 stiff fluid off by {worst:.2e}")
    out["stiff fluid worst"] = worst
    # 3, 4 at a sheared state with memory
    gamma = expm_sym(2*.3*lode(1.1))
    model = Model("1a", "N", gamma)
    psi = rest_psi(.6, .5, .7, gamma)
    M, asym = model.hessian(psi)
    P = psi[:, 1:]
    Tm = model.T(psi)
    e = model.energy(P@P.T)
    inert = P.T@M[:, 0, :, 0]@P
    Tspatial = Tm[1:, 1:]
    err3 = float(np.abs(inert-(e*I3+Tspatial)).max())
    need(err3 <= 1e-8, f"control 3 inertia != e + T ({err3:.2e})")
    need(abs(Tm[0, 0]+e) <= 1e-12 and np.abs(Tm[0, 1:]).max() <= 1e-12, "T at rest")
    J = model.T_jacobian(psi)
    rng = np.random.default_rng(9)
    res = 0.
    for _ in range(16):
        xi = rng.normal(size=4)
        N = np.einsum("mnCr,m,r->nC", J, xi, xi)
        S = symbol(M, xi)
        res = max(res, float(np.abs(N+psi.T@S).max()/np.abs(N).max()))
    need(res <= 1e-7, f"control 4 R-T != -psi R-EL ({res:.2e})")
    out.update(inertia_vs_e_plus_T=err3, routes_relative_residual=res, hessian_asymmetry=asym)
    # 6. frozen natural-state memory: same elastic state, same speeds direction by direction
    worst = 0.
    for q, th in ((.3, .4), (1., 2.2)):
        g = expm_sym(2*q*lode(th))
        for (si, r, t) in ((1., 0., 0.), (.5, .6, 1.3)):
            Ma, _ = Model("1a", "N", g).hessian(rest_psi(si, r, t, g))
            Mb, _ = Model("1a", "N").hessian(rest_psi(si, r, t))
            wa, _ = rest_speeds(Ma, DIRS[:300])
            wb, _ = rest_speeds(Mb, DIRS[:300])
            worst = max(worst, float(np.abs(wa-wb).max()))
    need(worst <= 1e-8, f"control 6 memory changed the frozen tangent ({worst:.2e})")
    out["memory worst"] = worst
    return out


def boosts():
    out = {}
    states = {
        "1a iso s=1": (Model("1a"), rest_psi(1.)),
        "1b iso s=1": (Model("1b"), rest_psi(1.)),
        "1a N sheared s=.5 r=.8": (Model("1a"), rest_psi(.5, .8, .9)),
        "1a iso s=64": (Model("1a"), rest_psi(64.)),
    }
    lab_k = fib(400, half=False)
    rng = np.random.default_rng(4)
    for name, (model, psi) in states.items():
        Mr, _ = model.hessian(psi)
        rest = assess(model, psi)
        rows = []
        for n in ((1., 0, 0), (1., 2, 2)):
            for beta in (.3, .6, .9, .99):
                Lam = boost(beta, n)
                M, _ = model.hessian(psi@np.linalg.inv(Lam))
                roots = np.array([lab_roots(M, k) for k in lab_k])
                imag = float(np.abs(roots.imag).max())
                vmax = float(np.abs(roots.real).max())
                mapres = 0.
                for j in rng.choice(len(lab_k), 12, replace=False):
                    for om in roots[j].real:
                        xi_lab = np.r_[-om, lab_k[j]]
                        S = symbol(Mr, xi_lab@Lam)
                        sv = np.linalg.svd(S, compute_uv=False)
                        mapres = max(mapres, float(sv[-1]/sv[0]))
                need(imag <= 1e-7, f"{name} beta={beta}: complex lab roots {imag:.2e}")
                need(mapres <= 1e-7, f"{name} beta={beta}: lab roots not rest characteristics {mapres:.2e}")
                need((vmax <= 1+CALL) == rest["C"], f"{name} beta={beta}: lab/rest causality disagree")
                row = dict(beta=beta, n=list(n), lab_max=vmax, map_residual=mapres, max_imag=imag)
                if name.endswith("iso s=1") or name.endswith("s=64"):
                    k = np.asarray(n)/np.linalg.norm(n)
                    om = np.sort(lab_roots(M, k).real)
                    cL = np.sqrt(rest["fast"])
                    row["composition_error"] = float(max(abs(om[-1]-(cL+beta)/(1+beta*cL)),
                                                         abs(om[0]-(beta-cL)/(1-beta*cL))))
                    need(row["composition_error"] <= 1e-8, f"{name}: velocity composition")
                rows.append(row)
        out[name] = dict(rest_fast=rest["fast"], rest_causal=rest["C"], boosts=rows)
    return out


# ------------------------------------------------------------------- scans
S_CAP = (.05, .1, .2, .35, .5, .7, .85, 1.)
S_ISO = (.05, .1, .2, .35, .5, .7, .85, 1., 2., 8., 32., 64.)
THETA = [j*np.pi/24 for j in range(48)]


def dev_stress(model, psi):
    P = psi[:, 1:]
    T = model.T(psi)[1:, 1:]
    D = T-tr(T)*I3/3
    return float(np.abs(np.linalg.eigvalsh(D)).max()), float(tr(T)/3)


def cap_r(model, s, theta, cap):
    if dev_stress(model, rest_psi(s, 1., theta))[0] <= cap:
        return 1., True
    lo, hi = 0., 1.
    for _ in range(45):
        mid = (lo+hi)/2
        if dev_stress(model, rest_psi(s, mid, theta))[0] > cap:
            hi = mid
        else:
            lo = mid
    return lo, False


def scan(variant, phi):
    model = Model(variant, phi)
    first, inside, rows = None, None, {}
    iso = []
    for s in S_ISO:
        a = assess(model, rest_psi(s), refine_it=False)
        iso.append(dict(s=s, fast=a["fast"], slow=a["slow"], H=a["H"], C=a["C"]))
        if first is None and not (a["H"] and a["C"]):
            first = dict(stage="isotropic", s=s, criterion="C" if a["H"] else "H", fast=a["fast"], slow=a["slow"],
                         inside_capacity=s <= 1)
    rows["isotropic"] = iso
    fast, slow, capped, n, loc_fail, cap_fail = -np.inf, np.inf, 0, 0, 0, 0
    worst = None
    for s in S_CAP:
        for th in THETA:
            rc, binds = cap_r(model, s, th, ALPHA*PC)
            capped += binds
            for kk in range(1, 9):
                r = rc*kk/8
                psi = rest_psi(s, r, th)
                a = assess(model, psi, refine_it=kk == 8)     # refine at each ray's end
                n += 1
                bad = not (a["H"] and a["C"])
                local = dev_stress(model, psi)[0] <= ALPHA*PC*s*s
                cap_fail += bad
                loc_fail += bad and local
                if a["fast"] > fast:
                    fast, worst = a["fast"], (s, r, th)      # rest_psi order
                slow = min(slow, a["slow"])
                if bad and inside is None:
                    inside = dict(stage="capacity", s=s, theta=th, r=r, criterion="C" if a["H"] else "H",
                                  fast=a["fast"], slow=a["slow"], inside_capacity=True)
                    if first is None:
                        first = inside
    a = assess(model, rest_psi(*worst))
    rows["capacity"] = dict(states=n, rays=len(S_CAP)*len(THETA), strain_cap_binds=capped,
                            max_omega2=max(fast, a["fast"]), at=dict(zip(("s", "r", "theta"), worst)),
                            min_omega2=slow,
                            failures=cap_fail, failures_within_local_capacity=loc_fail)
    outer = []
    for s in (.05, .2, 1., 8., 64.):
        f_s = None
        for th in THETA:
            for r in np.linspace(0, 1.5, 13)[1:]:
                a = assess(model, rest_psi(s, r, th), refine_it=False)
                if not (a["H"] and a["C"]):
                    if f_s is None or r < f_s["r"]:
                        f_s = dict(theta=th, r=float(r), criterion="C" if a["H"] else "H",
                                   fast=a["fast"], slow=a["slow"])
                    break
        outer.append(dict(s=s, first_failure=f_s))
        if first is None and f_s is not None:
            first = dict(stage="outer", s=s, **f_s, inside_capacity=False)
    rows["outer"] = outer
    rows["first_obstruction"] = first
    rows["first_within_capacity"] = inside
    return rows


def main(out):
    report = dict(prereg="SC1-TANGENT-PREREG.md @ 9fa2fba", alpha=ALPHA, host=platform.node(),
                  machine=platform.machine(), numpy=np.__version__,
                  threads=os.environ.get("OPENBLAS_NUM_THREADS"))
    report["controls"] = controls()
    report["boosts"] = boosts()
    report["scans"] = {f"{v} {p}": scan(v, p) for v in ("1a", "1b") for p in PHIS}
    report["verdict"] = {k: dict(pass_within_capacity=v["capacity"]["failures"] == 0
                                 and all(r["H"] and r["C"] for r in v["isotropic"] if r["s"] <= 1),
                                 first_obstruction=v["first_obstruction"],
                                 first_within_capacity=v["first_within_capacity"],
                                 max_omega2_capacity=v["capacity"]["max_omega2"],
                                 min_omega2_capacity=v["capacity"]["min_omega2"])
                         for k, v in report["scans"].items()}
    Path(out).write_text(json.dumps(report, indent=1, allow_nan=False)+"\n")
    print(json.dumps(report["verdict"], indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE/"sc1_tangent.json")
