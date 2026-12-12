"""SC-1 exit E1: mechanical pressure vs channel q, as frozen in SC1-E1-PREREG.md.

q comes from amt_channels.forward on supplied channel fields only. Mechanics are
SC-1 (sc1_tangent.Model), cold, primary Phi_N. Couplings: C0 (no q), C1
(moduli scaled by q, CM 1145 read literally), C1+X (C1 plus a channel-side
exchange). Fractions where the statement is algebraic; floats for the jet
and the speeds. Explicit raises, `python -O` safe.

    python sc1_e1.py [out.json]       # default: sc1_e1.json here
"""
import inspect
import json
import os
import platform
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

import amt_channels as ac
import sc1_tangent as st
from sc1_tangent import ALPHA, PC, need

HERE = Path(__file__).resolve().parent
CS = 1e-30
MASS = {"1a": .5, "1b": 1.}


# --------------------------------------------------------------- F1, F2
def channel_only(count=200, seed=11):
    sig = list(inspect.signature(ac.forward).parameters)
    fields = list(ac.Fields._fields)
    need(sig == ["m", "f"] and fields == ["v0", "longitudinal", "slip", "lam", "dl", "db"],
         "forward() must take only medium constants and channel fields")
    med = ac.Medium(Fr(1), Fr(1), Fr(1, 137), Fr(1))
    rng = np.random.default_rng(seed)
    r = lambda k, d: Fr(int(rng.integers(-k, k+1)), d)
    qs = []
    while len(qs) < count:
        f = ac.Fields(r(3, 10), tuple(r(3, 10) for _ in range(3)), tuple(r(2, 100) for _ in range(3)),
                      r(3, 10), tuple(r(3, 10) for _ in range(3)), tuple(r(2, 100) for _ in range(3)))
        try:
            qs.append(ac.forward(med, f).q)
        except ValueError:
            continue                       # outside (0, 1]: amt_channels refuses, as it should
    need(all(0 < q <= 1 for q in qs), "q outside (0, 1]")
    return med, dict(samples=count, q_min=float(min(qs)), q_max=float(max(qs)),
                     inputs=fields, note="no material argument exists in forward()")


def mat(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(4)) for j in range(4)) for i in range(4))


def boosts(med):
    z = ac.Channels(Fr(3, 4), (Fr(1, 200), Fr(-1, 300), Fr(1, 400)), (Fr(1, 7), Fr(-2, 9), Fr(3, 11)))
    U = ac.lower(med, z)
    rows = []
    for beta, gam in ((Fr(3, 5), Fr(5, 4)), (Fr(5, 13), Fr(13, 12)), (Fr(12, 13), Fr(13, 5))):
        L = ((gam, gam*beta, 0, 0), (gam*beta, gam, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))     # x_lab = L x_rest
        Li = ((gam, -gam*beta, 0, 0), (-gam*beta, gam, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
        LiT = tuple(tuple(Li[j][i] for j in range(4)) for i in range(4))
        Ulab = mat(mat(LiT, U), Li)
        u = (gam, gam*beta, 0, 0)                                                          # u_g in lab
        q_proj = -sum(u[i]*Ulab[i][j]*u[j] for i in range(4) for j in range(4))
        q_naive = -Ulab[0][0]
        need(q_proj == z.q, "projected q not invariant")
        need(q_naive != z.q and q_naive == gam**2*(z.q-beta**2/z.q), "naive control")
        back = mat(mat(tuple(tuple(L[j][i] for j in range(4)) for i in range(4)), Ulab), L)
        need(ac.reconstruct(med, back) == z, "rest channels not recovered by projection")
        rows.append(dict(beta=str(beta), q=str(z.q), projected=str(q_proj), naive=str(q_naive)))
    return rows


# --------------------------------------------------------------------- F3
def steady_flow():
    """Steady relaxed flow from a rest reservoir: (m + s) gamma = m + 1 (w/n = m + s)."""
    out = {}
    for v, (m, label) in [(Fr(3, 5), (Fr(1, 2), "1a")), (Fr(3, 5), (Fr(1), "1b"))]:
        gam = Fr(5, 4)                                      # v = 3/5
        s = (m+1)/gam-m
        need((m+s)*gam == m+1, "Bernoulli")
        out[label] = dict(v="3/5", s=str(s), p_over_Pc=str(s*s), q="1", mismatch=str(1-s*s))
    # leading coefficient with a rational small speed v = 2k/(1+k^2), gamma = (1+k^2)/(1-k^2)
    k = Fr(1, 1000)
    v = 2*k/(1+k*k)
    gam = (1+k*k)/(1-k*k)
    for label, m in (("1a", Fr(1, 2)), ("1b", Fr(1))):
        s = (m+1)/gam-m
        out[label]["depletion_over_v2_at_v~2e-3"] = float((1-s*s)/(v*v))
        out[label]["w0"] = float(m+1)
    return out


# ------------------------------------------------------------ C1 material
class Loaded(st.Model):
    """C1: e = m s + q (P_c s^2 + alpha s^2 Phi_N); q = None gives C0 (plain SC-1)."""
    def __init__(self, variant, q=None):
        super().__init__(variant, "N")
        self.q = q

    def energy(self, h, q=None):
        q = self.q if q is None else q
        base = super().energy(h)
        if q is None:
            return base
        s = np.sqrt(np.linalg.det(h))
        m = MASS[self.variant]
        return m*s+q*(base-m*s)


def rest_identity():
    """F4: C1 at q = 1 is SC-1 exactly (rest-start compression unchanged)."""
    worst = 0.
    for v in ("1a", "1b"):
        for s in (.5, 1., 2., 8.):
            for r in (0., .4):
                h = st.rest_psi(s, r, .7)[:, 1:]
                h = h@h.T
                worst = max(worst, abs(Loaded(v, 1.).energy(h)-st.Model(v).energy(h)))
    need(worst <= 1e-14, f"C1 at q=1 differs from SC-1 by {worst}")
    a = st.assess(Loaded("1a", 1.), st.rest_psi(64.), refine_it=False)
    return dict(worst_energy_difference=worst, s64_fast=a["fast"],
                note="q = 1 everywhere: no exchange (dq = 0), SC1-TANGENT domain unchanged")


def loaded_speeds():
    """F6 (C0) and F8 (C1) against CM 1151 / NG 1588: c_local^2 = q c0^2."""
    out = {}
    for v in ("1a", "1b"):
        m = MASS[v]
        c0 = st.rest_speeds(st.Model(v).hessian(st.rest_psi(1.))[0], np.array([[0, 0, 1.]]))[0][0]
        rows = []
        for q in (1., .75, .5, .25, .1):
            c1 = st.rest_speeds(Loaded(v, q).hessian(st.rest_psi(1.))[0], np.array([[0, 0, 1.]]))[0][0]
            cl_pred = q*(1+4*ALPHA/3)/(m+q)
            need(abs(c1[2]-cl_pred) < 1e-8 and abs(c1[0]-q*ALPHA/(m+q)) < 1e-8, f"C1 closed form {v} {q}")
            ratio = c1[2]/(q*c0[2])
            need(abs(ratio-(m+1)/(m+q)) < 1e-8, "F8 ratio")
            rows.append(dict(q=q, C0_cL2=float(c0[2]), C1_cL2=float(c1[2]), source_cL2=float(q*c0[2]),
                             C1_over_source=float(ratio), predicted=(m+1)/(m+q)))
        out[v] = rows
    return out


# --------------------------------------------------------------- F5 jet
def jet_check(variant="1a", seed=5, h=1e-3, eq_sign=1.):
    rng = np.random.default_rng(seed)
    A2 = rng.normal(scale=.05, size=(3, 4, 4))           # quadratic coefficients
    A3 = rng.normal(scale=.02, size=(3, 4))               # cubic diagonal-ish
    kq, wq = rng.normal(size=4), .3

    def psi_of(x):
        lin = x[..., 1:]
        quad = np.einsum("aij,...i,...j->...a", A2, x, x)
        cub = np.einsum("ai,...i->...a", A3, x**3)
        return lin+quad+cub

    def grad(f, x, n_out):
        g = np.empty(x.shape[:-1]+(n_out, 4), dtype=complex if np.iscomplexobj(x) else float)
        for mu in range(4):
            e = np.zeros(4)
            e[mu] = 1
            g[..., :, mu] = f(x+CS*1j*e).imag/CS
        return g

    q_of = lambda x: .8+.1*np.sin(x@kq)+.05*x[..., 0]
    model = Loaded(variant)

    def fields(x, with_q=True):
        P = grad(psi_of, x, 3)                            # psi^A_mu
        q = q_of(x)
        hh = P@st.ETA@P.T
        eh = np.empty((3, 3))
        for a in range(3):
            for b in range(3):
                E = np.zeros((3, 3))
                E[a, b] = 1
                eh[a, b] = model.energy(hh+CS*1j*E, q).imag/CS
        e = model.energy(hh, q)
        T = 2*(st.ETA@P.T)@eh@P-e*np.eye(4)              # T^mu_nu
        Pi = -2*(st.ETA@P.T@eh)                           # Pi^mu_A
        eq = model.energy(hh, q+CS*1j).imag/CS
        return T, Pi, P, eq

    x0 = np.array([.1, .2, -.15, .05])

    def div(fn):
        def d(step):
            out = 0
            for mu in range(4):
                e = np.zeros(4)
                e[mu] = step
                out = out+(fn(x0+e)[mu]-fn(x0-e)[mu])/(2*step)
            return out
        return (4*d(h/2)-d(h))/3

    divT = div(lambda x: fields(x)[0])                   # [nu]
    E = div(lambda x: fields(x)[1])                      # [A]
    T0, Pi0, P0, eq0 = fields(x0)
    dq = np.array([q_of(x0+CS*1j*e).imag/CS for e in np.eye(4)])
    res = divT+P0.T@E+eq_sign*eq0*dq
    control = divT+P0.T@E
    need(np.abs(res).max() <= 1e-7*max(1, np.abs(divT).max()), f"Noether residual {np.abs(res).max():.2e}")
    need(np.abs(control).max() > 1e-3, "control (no e_q term) failed to fail")
    return dict(residual=float(np.abs(res).max()), control_residual=float(np.abs(control).max()),
                e_q=float(eq0), dq=dq.tolist())


# --------------------------------------------------------------------- F7
def closure():
    """Energy: (e_q - P_c) d_t q with e_q = s^2 (P_c + alpha Phi). Exact, alpha kept symbolic as 1/137."""
    a, Pc = Fr(1, 137), Fr(1, 2)
    rows = []
    zero_set = []
    for s in (Fr(1, 2), Fr(9, 10), Fr(1), Fr(11, 10), Fr(2)):
        for Phi in (Fr(0), Fr(1, 10), Fr(1)):
            eq = s*s*(Pc+a*Phi)
            res = eq-Pc
            rows.append(dict(s=str(s), Phi=str(Phi), e_q_minus_Pc=str(res)))
            if res == 0:
                zero_set.append((str(s), str(Phi)))
    need(zero_set == [("1", "0")], f"closure set {zero_set}")
    # momentum: material force -e_q grad q; the source channel balance takes no material input
    sig = list(inspect.signature(ac.balance).parameters)
    need(sig == ["m", "dj"] and list(inspect.signature(ac.current).parameters) == ["m", "u"],
         "channel current/balance unexpectedly take material input")
    # reading the channel internal force P_c grad q / q^2 as the reaction would need e_q = P_c/q^2
    react = [dict(q=str(q), needed_e_q=str(Pc/q**2), rest_e_q=str(Pc)) for q in (Fr(1), Fr(3, 4), Fr(1, 2))]
    # any coupling that closes energy against E_ch = P_c (1 - q) at every state has e_q = P_c,
    # i.e. e = e_1(s, Phi) + P_c (q - 1): p = s e_s - e shifts by P_c (1 - q), K = s dp/ds and mu
    # are then independent of q. Check with exact polynomials in s.
    m = Fr(1, 2)
    def additive(s, q, Phi):
        return m*s+Pc*s*s+a*s*s*Phi+Pc*(q-1)
    def pK(e, s, q, Phi, d=Fr(1, 10**6)):
        es = lambda ss: (e(ss+d, q, Phi)-e(ss-d, q, Phi))/(2*d)       # exact for quadratics
        p = lambda ss: ss*es(ss)-e(ss, q, Phi)
        return p(s), s*(p(s+d)-p(s-d))/(2*d)
    add = [(str(q), str(pK(additive, Fr(1), q, Fr(0))[1]), str(pK(additive, Fr(1), q, Fr(0))[0]))
           for q in (Fr(1), Fr(3, 4), Fr(1, 2))]
    need(len({k for _, k, _ in add}) == 1, "additive coupling moduli depend on q")
    mult = lambda s, q, Phi: m*s+q*(Pc*s*s+a*s*s*Phi)
    mul = [(str(q), str(pK(mult, Fr(1), q, Fr(0))[1])) for q in (Fr(1), Fr(3, 4), Fr(1, 2))]
    need(len({k for _, k in mul}) == 3, "C1 moduli should scale with q")
    return dict(energy=rows, closes_only_at=zero_set,
                additive_energy_closing_coupling=dict(rows=add, note="(q, K, p) at s=1: K independent of q"),
                C1_K_by_q=mul,
                closure_surface="s^2 (1 + 2 alpha Phi) = 1", reaction_reading=react)


def main(out):
    med, f1 = channel_only()
    report = dict(prereg="SC1-E1-PREREG.md @ 91951f2", alpha=ALPHA, host=platform.node(),
                  machine=platform.machine(), numpy=np.__version__,
                  threads=os.environ.get("OPENBLAS_NUM_THREADS"))
    report["F1_channel_only"] = f1
    report["F2_frame"] = boosts(med)
    report["F3_steady_flow"] = steady_flow()
    report["F4_rest_start"] = rest_identity()
    report["F5_noether"] = {v: jet_check(v) for v in ("1a", "1b")}
    report["F6_F8_loaded_speeds"] = loaded_speeds()
    report["F7_closure"] = closure()
    Path(out).write_text(json.dumps(report, indent=1, allow_nan=False)+"\n")
    print(json.dumps({k: report[k] for k in ("F3_steady_flow", "F5_noether", "F7_closure")}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE/"sc1_e1.json")
