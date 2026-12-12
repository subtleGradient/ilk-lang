"""Paper checks for COLLAPSE-EXCLUSIONS.md. No time integration, no simulation.

Checks the algebra behind C1 and C2 against collapse_lock.py and its receipt,
then evaluates the linear spherical-breathing reference model and the box
confound estimates quoted in the note. Writes collapse_exclusions_check.json
next to this file and exits nonzero if any check fails.
"""
import json
import math
import os
from fractions import Fraction as Q

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
G = 1/137.035999084
PC = .5
checks = {}


def record(name, ok, **values):
    checks[name] = dict(ok=bool(ok), **values)


# ---- exact polynomial identities (coefficient lists, index = power of y) ----
def mul(a, b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, z in enumerate(b):
            out[i+j] += x*z
    return out


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def sub(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0)-(b[i] if i < len(b) else 0) for i in range(n)])


f = [Q(5, 3), Q(-2), Q(0), Q(-2, 3), Q(1)]      # W = G R^3 <f>/2
g = [Q(-5), Q(4), Q(0), Q(0), Q(1)]             # P_el = G <g>/2
df = [i*c for i, c in enumerate(f)][1:]
y_df = [Q(0)] + df
record("f_factor", trim(f) == trim(mul(mul([-1, 1], [-1, 1]), [Q(5, 3), Q(4, 3), 1])))
record("g_factor", trim(g) == trim(mul([-1, 1], [5, 1, 1, 1])))
record("3f_minus_y_df_is_minus_g", sub([3*c for c in f], y_df) == trim([-c for c in g]))

# the code's closure must be these polynomials, and its rhs the one transcribed below
src = open(os.path.join(HERE, "collapse_lock.py")).read()
needles = ["elastic = G*(m4+4*m1-5)/2",
           "stored = G*r**3*(5/3-2*m1+m4-2*m3/3)/2",
           "moments = [rate*r*(1-m)-j*v*m for j, m in zip((1,3,4), y[2:5])]",
           "return [v, -3*y[1]*v*gamma/(gamma+1)+p-.5, *moments, r, r*rate*w]"]
record("code_matches_transcription", all(n in src for n in needles),
       missing=[n for n in needles if n not in src])


def fnum(y):
    return 5/3-2*y+y**4-2*y**3/3


def gnum(y):
    return y**4+4*y-5


# ---- tail bound |g| <= 19 sqrt(3/5) sqrt(f) + 6 f for all y > 0 ----
c1 = 19*math.sqrt(3/5)
ys = np.concatenate([np.logspace(-6, 4, 400001), 1+np.linspace(-1e-3, 1e-3, 20001)])
ys = ys[ys != 1]
ratio = abs(gnum(ys))/(c1*np.sqrt(fnum(ys))+6*fnum(ys))
lower = fnum(ys)/((ys-1)**2)
record("tail_bound", ratio.max() <= 1 and lower.min() >= 5/3*(1-1e-12),
       c1=c1, max_ratio=float(ratio.max()), min_f_over_sq=float(lower.min()))


# ---- energy identity with the code's rhs, by complex-step derivatives ----
def rhs(state, rate):
    x, q, m1, m3, m4, _, _ = state
    r = np.exp(x)
    gamma = np.sqrt(1+q*q)
    p = G*(m4+4*m1-5)/2
    w = G*r**3*(5/3-2*m1+m4-2*m3/3)/2
    v = q/gamma
    moments = [rate*r*(1-m)-j*v*m for j, m in zip((1, 3, 4), (m1, m3, m4))]
    return np.array([v, -3*q*v*gamma/(gamma+1)+p-.5, *moments, r, r*rate*w])


def energy(state):          # mechanical energy per 4 pi, plus accumulated heat
    x, q, m1, m3, m4, _, heat = state
    r = np.exp(x)
    return r**3*(np.sqrt(1+q*q)-1)+PC*r**3/3+G*r**3*(5/3-2*m1+m4-2*m3/3)/2+heat


rng = np.random.default_rng(20261212)
worst_total = worst_mech = worst_q = worst_parcel = 0.
for _ in range(2000):
    n = rng.integers(1, 6)
    weights = rng.dirichlet(np.ones(n))
    yv = np.exp(rng.normal(0, 1.5, n))                    # an actual age distribution of y=a/R
    m = [float(weights@yv**j) for j in (1, 3, 4)]
    rate = 10**rng.uniform(-2, 2)
    state = np.array([rng.uniform(-6, 0), rng.normal(0, 3), *m, 0., 0.])
    d = rhs(state, rate)
    grad = np.array([energy(state+1e-30j*np.eye(7)[k]).imag/1e-30 for k in range(7)])
    r = math.exp(state[0])
    gamma = math.hypot(1, state[1])
    w = G*r**3*float(weights@fnum(yv))/2
    p = G*float(weights@gnum(yv))/2
    scale = np.sum(abs(grad[:5]*d[:5]))+r*rate*w+1e-300     # term sizes; the net cancels
    worst_total = max(worst_total, abs(grad@d)/scale)
    worst_mech = max(worst_mech, abs(grad[:5]@d[:5]+r*rate*w)/scale)
    worst_q = max(worst_q, abs(d[1]-(-3*(gamma-1)+p-PC))/(abs(d[1])+3*(gamma-1)+abs(p)+PC))
    # parcel picture: y' = -v y between renewals, renewal to y=1 at rate R*rate in s
    v = state[1]/gamma
    dW_parcels = G/2*(3*v*r**3*float(weights@fnum(yv))
                      + r**3*float(weights@(-v*yv*(-2+4*yv**3-2*yv**2)))
                      + r**3*rate*r*(0-float(weights@fnum(yv))))
    worst_parcel = max(worst_parcel, abs(dW_parcels-(-r**3*v*p-r*rate*w))/(abs(r**3*v*p)+r*rate*w+1e-300))
record("energy_identity_code_rhs", max(worst_total, worst_mech, worst_q, worst_parcel) < 1e-10,
       total=worst_total, mechanical_minus_heat=worst_mech, q_form=worst_q, parcel_dW=worst_parcel)

# ---- C2: permanent solid ----
ystar = brentq(lambda y: gnum(y)-2*PC/G, 1, 10, xtol=1e-15)
rstar = 1/ystar
kappa = 2*G/PC*(ystar**4+ystar)
h = 1e-6
pel = lambda R, a=1.: G*gnum(a/R)/2
kappa_fd = -rstar/PC*(pel(rstar+h)-pel(rstar-h))/(2*h)
U = lambda R: PC*R**3/3+G*R**3*fnum(1/R)/2
inner = brentq(lambda R: U(R)-PC/3, 1e-4, rstar, xtol=1e-15)
receipt = json.load(open(os.path.join(HERE, "receipts", "collapse-lock.json")))
solid_turns = [row["events"]["turn"]["radius"] for row in receipt if row["model"] == "solid"]
maxwell_turns = {str(row["model"]): row["events"]["turn"]["radius"]
                 for row in receipt if row["stop"] == "turn" and row["model"] != "solid"}
grid = np.logspace(-4, 2, 20001)
monotone = np.all(np.diff(pel(grid)) < 0)
record("C2_permanent_solid",
       abs(kappa/kappa_fd-1) < 1e-6 and all(abs(t/inner-1) < 1e-6 for t in solid_turns) and monotone
       and abs(pel(.37, 1e-12)+5*G/2) < 1e-9,
       ystar=ystar, rstar_over_a=rstar, kappa=kappa, kappa_fd=kappa_fd, inner_root=inner,
       receipt_solid_turns=solid_turns, receipt_maxwell_turns=maxwell_turns,
       intact_limit_over_G=pel(.37, 1e-12)/G, Pel_strictly_decreasing=bool(monotone))


# ---- linear spherical breathing reference model ----
def roots(beta2):
    return np.roots([1, -1j*beta2, -beta2])


rows = []
ok = True
for label, pratio, kap in [("bath .16, K=1", .16, .1), ("bath .16, K=1", .16, 1), ("bath .16, K=1", .16, 3),
                           ("Pc=rho c^2/2, a=c", .5, 1), ("Pc=rho c^2/2, a=c", .5, 3.851),
                           ("Pc=rho c^2/2, a=c", .5, 4.2), ("Pc=rho c^2/2, a=c", .5, 10),
                           ("water bubble", 1e5/(1000*1500**2), 4.2)]:
    b2 = kap*pratio
    rts = roots(b2)
    if b2 < 4:
        om = max(rts, key=lambda z: z.real)
        closed = 1j*b2/2+math.sqrt(b2)*math.sqrt(1-b2/4)
        circle = om.real**2+(om.imag-1)**2-1
        branches = [1-math.sqrt(1-om.real**2), 1+math.sqrt(1-om.real**2)]
        branch = int(np.argmin([abs(b-om.imag) for b in branches]))
        ok &= abs(om-closed) < 1e-12 and abs(circle) < 1e-12 and abs(2*branches[branch]-b2) < 1e-10
        rows.append(dict(case=label, P_over_rho_a2=pratio, kappa=kap, beta2=b2,
                         omega_r=om.real, omega_i=om.imag, Q=om.real/(2*om.imag),
                         amplitude_per_cycle=math.exp(-2*math.pi*om.imag/om.real),
                         inverse_branches=branches, branch_used="1-sqrt" if branch == 0 else "1+sqrt"))
    else:
        decay = sorted(z.imag for z in rts)
        ok &= all(abs(z.real) < 1e-9 for z in rts) and all(abs(r**2/(r-1)-b2) < 1e-9 for r in decay) \
            and min(decay) >= 1
        rows.append(dict(case=label, P_over_rho_a2=pratio, kappa=kap, beta2=b2, overdamped_rates=decay))
record("breathing_model", ok, rows=rows)

# ---- box confound estimates (illustrative parameters, no run uses them) ----
rho = math.exp(-.34)
a = 1/math.sqrt(rho)
P = .16
box = []
for R, L in [(2.5, 12), (2.5, 16), (2.5, 24), (4, 12), (4, 16), (4, 24)]:
    vc, vb = 4/3*math.pi*R**3, L**3
    box.append(dict(R=R, L=L, Vc_over_Vbox=vc/vb, closing_drop_over_P=rho*a**2*vc/(vb-vc)/P,
                    kappa_box=3*rho*a**2/P*vc/vb, first_face_echo=(L-2*R)/a,
                    rayleigh_time=.91468*R*math.sqrt(rho/P)))
record("box_estimates", True, rho=rho, a=a, P=P, rows=box)

out = dict(script="collapse_exclusions_check.py", all_ok=all(c["ok"] for c in checks.values()), checks=checks)
with open(os.path.join(HERE, "collapse_exclusions_check.json"), "w") as fh:
    json.dump(out, fh, indent=1, allow_nan=False)
print(json.dumps({k: v["ok"] for k, v in checks.items()}, indent=1))
raise SystemExit(0 if out["all_ok"] else 1)
