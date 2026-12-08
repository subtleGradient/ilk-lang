"""Woods-Saxon comparator for the odd-spins task (ours; parameters published, not refit).

Primary comparator: the "Universal" parameter set of J. Dudek, Z. Szymanski, T. Werner,
A. Faessler and C. Lima, Phys. Rev. C 26, 1712 (1982), as tabulated in N. Schwierz,
I. Wiedenhoever and A. Volya, arXiv:0709.3525v1, Table III (row 'Universal'):

    neutrons: V0 = 49.6 MeV, kappa = 0.86, R0 = 1.347 fm, a = 0.7 fm, lambda = 35, R0SO = 1.31 fm
    protons : V0 = 49.6 MeV, kappa = 0.86, R0 = 1.275 fm, a = 0.7 fm, lambda = 36, R0SO = 1.32 fm

It was adjusted to the 208Pb region and to ground-state spins near A = 180, so 16O, 40Ca and
56Ni are outside its fit set. Schwierz et al. (Table IV) report its RMS orbital-energy
deviation per nuclide; we use their 40Ca neutron figure (1.68 MeV) as an implementation check.

Secondary, for reference only: their own "Seminole" set (Table V: V0 = 52.06, kappa = 0.639,
R0 = 1.260, a = 0.662, lambda = 24.1, R0SO = 1.16; Eqs. 7, 11-14, 16). It was FITTED to the
orbitals around 16O, 40Ca and 56Ni, so it is in-sample on these cards and is never the
comparator for scoring.

Hamiltonian (Schwierz et al. Eqs. 3, 4, 6, 9, 10):
    H = p^2/2m + V(r) + Vc(r) + (1/(2 mu_so^2)) (1/r) d/dr[Vt f(r, Rso, a)] l.s     (hbar = c = 1)
    V(r) = -V f(r, R, a),  f = 1/(1 + exp((r - R)/a)),  R = R0 A^(1/3),  Rso = R0SO A^(1/3)
    Vc   = uniform sphere of radius R(proton) and charge Z' = Z - 1 (the core's charge)
Universal (Sec. III.C, as implemented in swbeta): V = V0 [1 +- kappa (N - Z)/A] (+ protons),
Vt = lambda V, bare nucleon mass in the kinetic term, mu_so = (A-1)/A u in the spin-orbit term.
Seminole: V = V0 [1 - 4 kappa <t.T'>/A] with Eq. 14, Vt = lambda V0, reduced mass Eq. 7
(core mass (A-1) u) in both terms.
Which nucleus sets (N, Z, A) (Sec. IV.A): particle orbitals at (N0+1, Z0) or (N0, Z0+1);
hole orbitals at (N0, Z0). The Coulomb charge and the l.s sign convention are our reading of
Eqs. 6 and 9-10 (j = l + 1/2 is lowered). Every choice here is fixed in code, not tuned.

Solver: 3-point finite differences for u(r) on r_i = i h, u(0) = u(R_box) = 0, symmetric
tridiagonal eigenproblem (scipy.linalg.eigh_tridiagonal).
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal

HBARC = 197.3269804
M_N, M_P, U = 939.565420, 938.272088, 931.49410242
E2 = 1.43996448  # e^2 [MeV fm]

PARAMS = {
    "universal": {"n": dict(V0=49.6, kappa=0.86, R0=1.347, a=0.7, lam=35.0, R0SO=1.31),
                  "p": dict(V0=49.6, kappa=0.86, R0=1.275, a=0.7, lam=36.0, R0SO=1.32),
                  "cite": "Dudek et al., PRC 26, 1712 (1982); values from Schwierz et al., "
                          "arXiv:0709.3525v1 Table III"},
    "seminole": {"n": dict(V0=52.06, kappa=0.639, R0=1.260, a=0.662, lam=24.1, R0SO=1.16),
                 "p": dict(V0=52.06, kappa=0.639, R0=1.260, a=0.662, lam=24.1, R0SO=1.16),
                 "cite": "Schwierz et al., arXiv:0709.3525v1 Table V (fitted to 16O/40Ca/56Ni "
                         "orbitals: in-sample, reference only)"},
}

# Implementation conventions; the defaults are the documented ones above. odd_spins_wscheck.py
# varies them only to test the implementation against Schwierz et al.'s published RMS values.
CONV = {"kin_mass": "bare", "so_mass": "(A-1)/A u", "radius_A": "A", "coulomb_Z": "Z-1", "hole_nucleus": "A0"}

# filled radial states per (l, 2j) channel for the N = Z magic cores
OCC = {
    8: {(0, 1): 1, (1, 3): 1, (1, 1): 1},
    20: {(0, 1): 2, (1, 3): 1, (1, 1): 1, (2, 5): 1, (2, 3): 1},
    28: {(0, 1): 2, (1, 3): 1, (1, 1): 1, (2, 5): 1, (2, 3): 1, (3, 7): 1},
}
LETTER = "spdfghi"


def orb_label(nr, l, j2):
    return f"{nr}{LETTER[l]}{j2}/2"


def jp_label(l, j2):
    return f"{j2}/2{'+' if l % 2 == 0 else '-'}"


def ws(r, R, a):
    return 1.0 / (1.0 + np.exp((r - R) / a))


def dws(r, R, a):
    e = np.exp(np.clip((r - R) / a, -700, 700))
    return -e / (a * (1.0 + e) ** 2)


def potential_params(pset, q, Z, N):
    """Depth, radii and masses for species q in the nucleus (Z, N)."""
    p = PARAMS[pset][q]
    A = Z + N
    if pset == "universal":
        sgn = +1.0 if q == "p" else -1.0
        V = p["V0"] * (1.0 + sgn * p["kappa"] * (N - Z) / A)
        Vt = p["lam"] * V
        m_kin = M_P if q == "p" else M_N
        if CONV["kin_mass"] == "reduced":
            m_kin = 1.0 / (1.0 / m_kin + 1.0 / ((A - 1.0) * U))
        mu_so = {"(A-1)/A u": (A - 1.0) / A * U, "nucleon": M_P if q == "p" else M_N,
                 "u": U}[CONV["so_mass"]]
    else:  # seminole, Eqs. 13-14, 16, 7
        if N == Z:
            m4tT = 3.0
        else:
            s = +1.0 if q == "p" else -1.0
            m4tT = s * (N - Z + 1) + 2 if N > Z else s * (N - Z - 1) + 2
        V = p["V0"] * (1.0 + p["kappa"] * m4tT / A)
        Vt = p["lam"] * p["V0"]
        m = M_P if q == "p" else M_N
        Mc = (A - 1.0) * U
        m_kin = mu_so = 1.0 / (1.0 / m + 1.0 / Mc)
    Ar = A if CONV["radius_A"] == "A" else A - 1
    R = p["R0"] * Ar ** (1.0 / 3.0)
    Rso = p["R0SO"] * Ar ** (1.0 / 3.0)
    Rc = PARAMS[pset]["p"]["R0"] * Ar ** (1.0 / 3.0)
    zc = (Z - 1) if CONV["coulomb_Z"] == "Z-1" else Z
    return dict(A=A, V=V, Vt=Vt, R=R, Rso=Rso, a=p["a"], Rc=Rc, m_kin=m_kin, mu_so=mu_so,
                Zc=zc if q == "p" else 0)


def channel_levels(pset, q, Z, N, l, j2, h=0.01, rbox=25.0, n_lev=4):
    """Lowest n_lev eigenvalues (MeV) of the (l, j) channel; box states included."""
    pp = potential_params(pset, q, Z, N)
    n = int(round(rbox / h)) - 1
    r = h * np.arange(1, n + 1)
    j = j2 / 2.0
    ls = 0.5 * (j * (j + 1) - l * (l + 1) - 0.75)
    v = -pp["V"] * ws(r, pp["R"], pp["a"])
    v += (HBARC ** 2) / (2.0 * pp["mu_so"] ** 2) * (1.0 / r) * pp["Vt"] * dws(r, pp["Rso"], pp["a"]) * ls
    if pp["Zc"]:
        Rc = pp["Rc"]
        v += np.where(r <= Rc, pp["Zc"] * E2 * (3 * Rc ** 2 - r ** 2) / (2 * Rc ** 3), pp["Zc"] * E2 / r)
    t = (HBARC ** 2) / (2.0 * pp["m_kin"] * h * h)
    d = 2.0 * t + v + (HBARC ** 2) / (2.0 * pp["m_kin"]) * l * (l + 1) / r ** 2
    e = np.full(n - 1, -t)
    w = eigh_tridiagonal(d, e, eigvals_only=True, select="i", select_range=(0, n_lev - 1))
    return [float(x) for x in w]


def system_levels(pset, q, Z0, N0, kind, lmax=5, h=0.01, rbox=25.0):
    """Particle or hole orbitals around the N = Z = A0/2 magic core.

    particle: first unoccupied root of every (l, j) channel, l <= lmax
    hole    : every occupied root
    Returns {orbital label: eps}, plus the predicted gs (label, J^pi).
    """
    occ = OCC[Z0]
    if kind == "particle":
        Z, N = (Z0 + 1, N0) if q == "p" else (Z0, N0 + 1)
    elif CONV["hole_nucleus"] == "A0":
        Z, N = Z0, N0
    else:
        Z, N = (Z0 - 1, N0) if q == "p" else (Z0, N0 - 1)
    out = {}
    for l in range(lmax + 1):
        for j2 in ((2 * l + 1, 2 * l - 1) if l else (1,)):
            nocc = occ.get((l, j2), 0)
            ev = channel_levels(pset, q, Z, N, l, j2, h=h, rbox=rbox, n_lev=nocc + 1)
            if kind == "particle":
                out[orb_label(nocc, l, j2)] = (ev[nocc], l, j2)
            else:
                for k in range(nocc):
                    out[orb_label(k, l, j2)] = (ev[k], l, j2)
    if kind == "particle":
        gs = min(out.items(), key=lambda kv: kv[1][0])
    else:
        gs = max(out.items(), key=lambda kv: kv[1][0])
    return ({k: v[0] for k, v in out.items()},
            {"orbital": gs[0], "jp": jp_label(gs[1][1], gs[1][2]), "eps": gs[1][0]})


def orbital_eps(pset, q, Z, N, label, h=0.01, rbox=25.0):
    """eps of one orbital label like '1f7/2' (0-based n_r) in the nucleus (Z, N)."""
    nr, l, j2 = int(label[0]), LETTER.index(label[1]), int(label[2:].split("/")[0])
    return channel_levels(pset, q, Z, N, l, j2, h=h, rbox=rbox, n_lev=nr + 1)[nr]
