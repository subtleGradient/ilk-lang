#!/usr/bin/env python3
"""Property machine #1b, iteration 2: block-bond v2 (binding energy and charge radius, every (Z,N)).

Preregistered in nuclear/theory/results/block-bond-v2-prereg.md BEFORE any comparison with measurement.
This module holds the model and the geometry optimiser; block_bond_v2_run.py runs the chart (cached,
parallel) and block_bond_v2_score.py scores it and writes the card JSON.

Model (prereg section 3), in short:
  partition   A8 as v1 (block_bond.partition), 11Li = 3t + 2n.
  alpha-alpha V_text(R): the recomputed M04 kernel curve, joined to bare Coulomb at 12.42 fm
              (cards/data/derived/alpha-gas-vbo-curve.json; alpha-gas A-AG-2 "text" anchor).
  Coulomb     every charged pair other than alpha-alpha: Q_I Q_J (alpha hbar c) erf(R/lam_IJ)/R,
              Gaussian charge clouds with the block charge radii (A-BB2-3).
  immersion   every non-alpha block X: E_X = E_X(0) - S_X(Lt),  Lt = Sig/(1+Sig),
              Sig = sigma_c * sum_{J != X} (B_J/4) s(R_XJ),
              S_X(Lt) = chi1 Lt - chi2 Lt^2 / 2   (NG eq. b2n_borromean_eos / alpha_internal_eos form),
              chi calibrated on NG's own light-nucleus seam energies only (A-BB2-4..6).
  steric      pairs with a non-alpha member: K/2 (d_st - R)^2 for R < d_st (A-BB2-7).
  geometry    FCC-lattice simulated annealing over block sites + continuous L-BFGS relaxation (A-BB2-8).
  radius      v1 formula on the relaxed coordinates.
"""
import hashlib
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import block_bond as bb  # noqa: E402  (partition, greedy placer, constants)

ROOT = bb.ROOT
ALPHA, HBAR_C = bb.ALPHA, bb.HBAR_C
AHC = ALPHA * HBAR_C                     # 1.43996 MeV fm
CURVE = os.path.join(ROOT, "nuclear/cards/data/derived/alpha-gas-vbo-curve.json")

# name: (Z, N, E0 MeV, charge, charge radius fm or None, baryon number)
BLOCK = {
    "a":  (2, 2, -28.243, 2, 1.690, 4),
    "d":  (1, 1, -2.2246, 1, 2.208, 2),
    "t":  (1, 2, -8.117, 1, 1.821, 3),
    "h":  (2, 1, -7.346, 2, 2.006, 3),
    "2n": (0, 2, 0.066, 0, None, 2),
    "2p": (2, 0, 0.066 + 0.78, 2, 2.208, 2),
    "n":  (0, 1, 0.0, 0, None, 1),
    "p":  (1, 0, 0.0, 1, 0.8195, 1),
}
KINDS = list(BLOCK)
KI = {k: i for i, k in enumerate(KINDS)}

# NG's own light-nucleus energies (Table L1232-1260, MeV) -> seam energies S_NG(k) of block X with k
# alpha contacts (N_br, NG L1276-1303).  S_NG = E(core) + E_X(0) - E(nucleus).
NG_E = {"4He": -28.243, "6Li": -31.468, "7Li": -38.451, "7Be": -36.693, "8Be": -56.574, "9Be": -57.608,
        "10B": -61.562, "12C": -92.288, "13C": -97.111, "14C": -105.218, "14N": -104.693}
SEAM = {  # block: [(k, core, nucleus)]
    "n": [(1, "8Be", "9Be"), (3, "12C", "13C")],
    "d": [(1, "4He", "6Li"), (2, "8Be", "10B"), (3, "12C", "14N")],
    "2n": [(3, "12C", "14C")],
    "t": [(1, "4He", "7Li")],
    "h": [(1, "4He", "7Be")],
}
SHAPE_DONOR = {"2n": "n", "t": "n", "h": "n"}   # A-BB2-5: single-point blocks borrow n's shape
MIRROR = {"p": "n", "2p": "2n"}                  # A-BB-3 carried over: mirror nuclear part, explicit Coulomb


class Curve:
    def __init__(self, variant="text"):
        d = json.load(open(CURVE))
        rows = np.array(d["rows"], float)
        self.join = d["join_R_fm"]
        self.kc = d["coulomb_MeV_fm"]
        keep = rows[:, 0] <= self.join + 1e-9
        r = rows[keep, 0]
        v = rows[keep, 1].copy()
        if variant == "ng15":
            # M04 as coded subtracts e(12.42) instead of c: deeper by V_text(12.42) = 0.464 MeV at every R;
            # we keep the bare Coulomb tail beyond the join (alpha-gas section 1)
            self.shift = float(v[-1])
            v = v - self.shift
        # extend with bare Coulomb out to 400 fm on a log grid so np.interp covers everything
        rx = np.geomspace(self.join + 0.05, 400.0, 400)
        self.r = np.concatenate([r, rx])
        self.v = np.concatenate([v, self.kc / rx])
        self.slope = np.diff(self.v) / np.diff(self.r)
        i = int(np.argmin(v))
        self.rmin, self.vmin = float(r[i]), float(v[i])
        # wake profile s(R): 1 inside the V_text minimum, V/Vmin outside, clipped to [0,1] (A-BB2-4)
        s = np.where(self.r <= self.rmin, 1.0, np.clip(self.v / self.vmin, 0.0, 1.0))
        self.s = s
        self.sslope = np.diff(s) / np.diff(self.r)

    def _seg(self, R):
        i = np.searchsorted(self.r, R) - 1
        return np.clip(i, 0, len(self.r) - 2)

    def V(self, R):
        return np.interp(R, self.r, self.v)

    def dV(self, R):
        g = self.slope[self._seg(R)]
        return np.where(R < self.r[0], 0.0, g)

    def S(self, R):
        return np.interp(R, self.r, self.s)

    def dS(self, R):
        g = self.sslope[self._seg(R)]
        return np.where(R < self.r[0], 0.0, g)


def coul_lambda(ki, kj):
    ri, rj = BLOCK[ki][4] or 0.0, BLOCK[kj][4] or 0.0
    return math.sqrt(2.0 * (ri * ri + rj * rj) / 3.0)


class Params:
    """All model constants.  Defaults = BB2-0 (prereg section 3)."""

    def __init__(self, variant="BB2-0"):
        self.variant = variant
        self.curve = Curve("ng15" if variant == "BB2-ng15" else "text")
        self.d0 = self.curve.rmin                 # lattice nn spacing = V_text minimum (3.90 fm)
        self.sigma_c = {"BB2-s06": 0.06, "BB2-s24": 0.24}.get(variant, 0.12)
        self.lin = variant == "BB2-lin"
        self.clamp = variant == "BB2-clamp"     # Sigma capped at its k = 3 calibration value
        self.dress = variant == "BB2-dress"
        self.k_steric = 100.0                     # MeV/fm^2
        self.d_steric = self.d0
        self.chi = calibrate(self)
        n = len(KINDS)
        self.Q = np.array([BLOCK[k][3] for k in KINDS], float)
        self.B = np.array([BLOCK[k][5] for k in KINDS], float)
        self.E0 = np.array([BLOCK[k][2] for k in KINDS], float)
        self.lam = np.array([[coul_lambda(a, b) for b in KINDS] for a in KINDS])
        self.chi1 = np.array([self.chi.get(k, (0.0, 0.0))[0] for k in KINDS])
        self.chi2 = np.array([self.chi.get(k, (0.0, 0.0))[1] for k in KINDS])
        self.isA = np.array([k == "a" for k in KINDS])
        assert n == 8


def coulomb_pair(ki, kj, R):
    qi, qj = BLOCK[ki][3], BLOCK[kj][3]
    if qi == 0 or qj == 0:
        return 0.0
    lam = coul_lambda(ki, kj)
    return qi * qj * AHC * math.erf(R / lam) / R


def simplex(k, d):
    """k alpha positions mutually at distance d, plus the block X at distance d from each."""
    if k == 1:
        return [np.array([0.0, 0, 0])], np.array([d, 0, 0])
    if k == 2:
        return [np.array([0.0, 0, 0]), np.array([d, 0, 0])], np.array([d / 2, d * math.sqrt(3) / 2, 0])
    if k == 3:
        a = [np.array([0.0, 0, 0]), np.array([d, 0, 0]), np.array([d / 2, d * math.sqrt(3) / 2, 0])]
        c = sum(a) / 3
        return a, c + np.array([0, 0, d * math.sqrt(2.0 / 3.0)])
    raise ValueError(k)


def calibrate(p):
    """chi1, chi2 per block from NG's seam energies (no measured mass enters)."""
    sc = p.sigma_c

    def lt(k):
        s = sc * k
        return s / (1 + s)

    def target(x, k, core, nuc):
        s_ng = NG_E[core] + BLOCK[x][2] - NG_E[nuc]
        apos, xpos = simplex(k, p.d0)
        coul = sum(coulomb_pair(x, "a", float(np.linalg.norm(xpos - q))) for q in apos)
        return s_ng + coul          # nuclear part: our machine adds the Coulomb explicitly

    chi = {}
    for x in ("n", "d"):
        pts = [(lt(k), target(x, k, c, n)) for k, c, n in SEAM[x]]
        if p.lin:
            L, S = max(pts)
            chi[x] = (S / L, 0.0)
        else:
            A = np.array([[L, -0.5 * L * L] for L, _ in pts])
            y = np.array([S for _, S in pts])
            sol = np.linalg.lstsq(A, y, rcond=None)[0]
            chi[x] = (float(sol[0]), float(sol[1]))
    for x, donor in SHAPE_DONOR.items():
        (k, c, n), = SEAM[x]
        L, S = lt(k), target(x, k, c, n)
        c1, c2 = chi[donor]
        f = c1 * L - 0.5 * c2 * L * L
        chi[x] = (c1 * S / f, c2 * S / f)
    for x, m in MIRROR.items():
        chi[x] = chi[m]
    return chi


def s_of(chi1, chi2, lt):
    return chi1 * lt - 0.5 * chi2 * lt * lt


# ---------------------------------------------------------------- energy of a configuration
class Config:
    """Static data for one nucleus: block kinds and the pair-type matrices."""

    def __init__(self, kinds, p):
        self.p = p
        self.kinds = list(kinds)
        k = np.array([KI[x] for x in kinds])
        self.k = k
        n = len(k)
        self.n = n
        self.isA = p.isA[k]
        self.QQ = np.outer(p.Q[k], p.Q[k])
        self.lam = p.lam[np.ix_(k, k)]
        aa = np.outer(self.isA, self.isA)
        self.aa = aa
        iu = np.triu_indices(n, 1)
        self.iu = iu
        self.aa_u = aa[iu]
        self.coul_u = (~aa[iu]) & (self.QQ[iu] != 0)
        self.ster_u = ~aa[iu]
        self.Bw = p.B[k] / 4.0
        self.chi1 = p.chi1[k]
        self.chi2 = p.chi2[k]
        self.E0sum = float(p.E0[k].sum())
        self.nonA = ~self.isA
        self.q2p = np.array([x in ("2p", "h") for x in kinds])
        self.ac = AHC * 4.0  # alpha-alpha bare Coulomb strength (dress variant)

    def energy(self, X, grad=False, parts=False):
        p = self.p
        c = p.curve
        n = self.n
        i, j = self.iu
        d = X[i] - X[j]
        R = np.sqrt((d * d).sum(1))
        R = np.maximum(R, 1e-6)
        E_aa = E_c = E_st = 0.0
        gR = np.zeros_like(R)
        # alpha-alpha
        m = self.aa_u
        if m.any():
            E_aa = float(c.V(R[m]).sum())
            if grad:
                gR[m] += c.dV(R[m])
        # Coulomb (non alpha-alpha charged pairs)
        m = self.coul_u
        if m.any():
            Rm, lam, qq = R[m], self.lam[i[m], j[m]], self.QQ[i[m], j[m]]
            from scipy.special import erf
            er = erf(Rm / lam)
            E_c = float((qq * AHC * er / Rm).sum())
            if grad:
                gR[m] += qq * AHC * (2 / math.sqrt(math.pi) * np.exp(-(Rm / lam) ** 2) / lam / Rm - er / Rm ** 2)
        # steric
        m = self.ster_u & (R < p.d_steric)
        if m.any():
            dd = p.d_steric - R[m]
            E_st = float(0.5 * p.k_steric * (dd * dd).sum())
            if grad:
                gR[m] += -p.k_steric * dd
        # immersion
        s = c.S(R)
        Sig = np.zeros(n)
        np.add.at(Sig, i, s * self.Bw[j])
        np.add.at(Sig, j, s * self.Bw[i])
        Sig *= p.sigma_c
        clamped = None
        if p.clamp:
            cap = 3 * p.sigma_c
            clamped = Sig > cap
            Sig = np.minimum(Sig, cap)
        lt = Sig / (1 + Sig)
        Sx = s_of(self.chi1, self.chi2, lt)
        E_im = -float(Sx[self.nonA].sum())
        E_dr = 0.0
        if p.dress:
            # NG eq. alpha_internal_eos Coulomb term and 2p/h ridge term, plus spectator-dressed
            # alpha-alpha Coulomb (1 + Sig_spec) C(R)  (prereg variant BB2-dress)
            E_dr = 0.78 * float(Sig[self.isA].sum() + Sig[self.q2p].sum())
            m = self.aa_u
            if m.any():
                from scipy.special import erf
                Rm = R[m]
                sspec = 0.5 * (Sig[i[m]] + Sig[j[m]]) - p.sigma_c * s[m]
                C = self.ac * erf(Rm / 2.0222) / Rm
                E_dr += float((sspec * C).sum())
        E = self.E0sum + E_aa + E_c + E_st + E_im + E_dr
        if parts:
            fam = {}
            for kk, sx, na_ in zip(self.kinds, Sx, self.nonA):
                if na_:
                    f = {"n": "N", "p": "N", "2n": "2N", "2p": "2N", "d": "d", "t": "3N", "h": "3N"}[kk]
                    fam[f] = fam.get(f, 0.0) - float(sx)
            aa_coul = 0.0
            m = self.aa_u
            if m.any():
                from scipy.special import erf
                aa_coul = float((4 * AHC * erf(R[m] / 2.0222) / R[m]).sum())
            return {"E": E, "aa_coulomb_part": aa_coul, "imm_by_family": fam, "internal": self.E0sum, "alpha_alpha": E_aa, "coulomb_other": E_c,
                    "steric": E_st, "immersion": E_im, "dress": E_dr,
                    "Sigma": Sig.tolist(), "S": Sx.tolist()}
        if not grad:
            return E
        # immersion gradient: dE/dSig_X = -dS/dLt * dLt/dSig
        dSdL = self.chi1 - self.chi2 * lt
        dE_dSig = np.where(self.nonA, -dSdL / (1 + Sig) ** 2, 0.0) * p.sigma_c
        if clamped is not None:
            dE_dSig = np.where(clamped, 0.0, dE_dSig)
        if p.dress:
            raise NotImplementedError("dress variant uses numerical relaxation off")
        ds = c.dS(R)
        gR += ds * (dE_dSig[i] * self.Bw[j] + dE_dSig[j] * self.Bw[i])
        u = d / R[:, None]
        G = np.zeros_like(X)
        np.add.at(G, i, gR[:, None] * u)
        np.add.at(G, j, -gR[:, None] * u)
        return E, G


# ---------------------------------------------------------------- lattice annealing
FCC_NB = np.array([(a, b, 0) for a in (1, -1) for b in (1, -1)] + [(a, 0, b) for a in (1, -1) for b in (1, -1)]
                  + [(0, a, b) for a in (1, -1) for b in (1, -1)])


def site_pool(nblocks):
    span = 2
    while True:
        g = np.arange(-span, span + 1)
        P = np.array(np.meshgrid(g, g, g, indexing="ij")).reshape(3, -1).T
        P = P[P.sum(1) % 2 == 0]
        r2 = (P * P).sum(1)
        P = P[np.argsort(r2, kind="stable")]
        if len(P) >= 4 * nblocks + 80:
            return P[: 4 * nblocks + 80]
        span += 1


class Lattice:
    """Precomputed site-pair tables for one nucleus; full-recompute energy (vectorised gather)."""

    def __init__(self, cfg, pool):
        self.cfg, self.p = cfg, cfg.p
        self.pool = pool
        self.idx = {tuple(q): t for t, q in enumerate(pool)}
        self.nb = [[self.idx.get(tuple(q + o)) for o in FCC_NB] for q in pool]
        self.nb = [[x for x in row if x is not None] for row in self.nb]
        S = self.p.d0 / math.sqrt(2.0)
        Xs = pool * S
        self.Xs = Xs
        D = np.sqrt(((Xs[:, None, :] - Xs[None, :, :]) ** 2).sum(-1))
        np.fill_diagonal(D, 1e-6)
        self.D = D

    def energy(self, sites):
        return self.cfg.energy(self.Xs[sites])


def greedy_start(z, n, na, blocks):
    """v1 greedy placement (machine #1 core + most-alpha-contacts rule), as integer FCC coordinates."""
    core = _CORE[0]
    placer = _PLACER[0]
    s = placer.place(na, blocks)
    ints = [bb.SITES[q] for q in core[:na] + s]
    return np.array(ints, int)


_CORE, _PLACER = [None], [None]


def init_greedy(max_na=130):
    _CORE[0] = bb.alpha_core(max_na + 1)
    _PLACER[0] = bb.Placer(_CORE[0])


class IncState:
    """Incremental O(N) energy changes for lattice moves (same energy function as Config.energy,
    BB2-0-type variants; the dress variant falls back to full recomputation)."""

    def __init__(self, lat, sites):
        from scipy.special import erf
        self.erf = erf
        self.lat, self.cfg, self.p = lat, lat.cfg, lat.p
        c = self.cfg
        self.sites = np.array(sites)
        n = c.n
        D = lat.D[np.ix_(self.sites, self.sites)]
        self.sig = np.zeros(n)
        S = self.p.curve.S(D)
        np.fill_diagonal(S, 0.0)
        self.sig = self.p.sigma_c * (S * c.Bw[None, :]).sum(1)
        self.E = lat.energy(self.sites)

    def pair_row(self, i, R, others):
        """pair energies of block i (kind) with blocks `others` at distances R."""
        c, p = self.cfg, self.p
        e = np.zeros(len(others))
        aa = c.isA[i] & c.isA[others]
        if aa.any():
            e[aa] = p.curve.V(R[aa])
        qq = c.QQ[i, others]
        cm = (~aa) & (qq != 0)
        if cm.any():
            lam = c.lam[i, others[cm]]
            e[cm] += qq[cm] * AHC * self.erf(R[cm] / lam) / R[cm]
        st = (~aa) & (R < p.d_steric)
        if st.any():
            dd = p.d_steric - R[st]
            e[st] += 0.5 * p.k_steric * dd * dd
        return e

    def imm(self, sig):
        c = self.cfg
        if self.p.clamp:
            sig = np.minimum(sig, 3 * self.p.sigma_c)
        lt = sig / (1 + sig)
        return -np.where(c.nonA, s_of(c.chi1, c.chi2, lt), 0.0)

    def delta(self, moved, newsites):
        """moved: list of block indices; newsites: their new site ids. Returns (dE, new_sig)."""
        c, p, D = self.cfg, self.p, self.lat.D
        n = c.n
        mask = np.ones(n, bool)
        mask[moved] = False
        others = np.nonzero(mask)[0]
        dE = 0.0
        sig = self.sig.copy()
        for i, snew in zip(moved, newsites):
            sold = self.sites[i]
            Ro, Rn = D[sold, self.sites[others]], D[snew, self.sites[others]]
            dE += float(self.pair_row(i, Rn, others).sum() - self.pair_row(i, Ro, others).sum())
            sig[others] += p.sigma_c * c.Bw[i] * (p.curve.S(Rn) - p.curve.S(Ro))
        if len(moved) == 2:
            i, j = moved
            si, sj = newsites
            R0 = D[self.sites[i], self.sites[j]]
            R1 = D[si, sj]
            if abs(R1 - R0) > 1e-9 or c.k[i] != c.k[j]:
                # pair i-j: kinds unchanged, distance unchanged for a swap; general case below
                ar = np.array([j])
                dE += float(self.pair_row(i, np.array([R1]), ar).sum() - self.pair_row(i, np.array([R0]), ar).sum())
        newpos = self.sites.copy()
        newpos[moved] = newsites
        for i in moved:
            Rrow = D[newpos[i], newpos]
            sr = p.curve.S(Rrow)
            sr[i] = 0.0
            sig[i] = p.sigma_c * float((sr * c.Bw).sum())
        dE += float(self.imm(sig).sum() - self.imm(self.sig).sum())
        return dE, sig, newpos


def anneal(lat, sites0, rng, nmoves, T0=3.0, T1=0.02):
    """Metropolis over (relocate to an empty site adjacent to the cluster) and (swap two blocks of
    different kinds).  Returns best (E, sites)."""
    cfg = lat.cfg
    inc = not lat.p.dress
    sites = np.array(sites0)
    st = IncState(lat, sites) if inc else None
    E = lat.energy(sites)
    best = (E, sites.copy())
    occ = set(sites.tolist())
    kinds = cfg.k
    n = len(sites)
    distinct = len(set(kinds.tolist())) > 1
    for m in range(nmoves):
        T = T0 * (T1 / T0) ** (m / max(1, nmoves - 1))
        new = sites.copy()
        if n > 1 and distinct and rng.random() < 0.4:
            a, b = rng.integers(n, size=2)
            if kinds[a] == kinds[b]:
                continue
            new[a], new[b] = sites[b], sites[a]
            moved = [int(a), int(b)]
        else:
            a = int(rng.integers(n))
            # candidate: empty neighbour of a random occupied site
            host = int(sites[rng.integers(n)])
            cand = [q for q in lat.nb[host] if q not in occ]
            if not cand:
                continue
            new[a] = cand[int(rng.integers(len(cand)))]
            moved = [a]
        if inc:
            dE, sig_new, _ = st.delta(moved, [int(new[x]) for x in moved])
            E2 = E + dE
        else:
            E2 = lat.energy(new)
            dE = E2 - E
        if dE <= 0 or rng.random() < math.exp(-dE / T):
            sites = new
            occ = set(sites.tolist())
            E = E2
            if inc:
                st.sites, st.sig, st.E = sites, sig_new, E
            if E < best[0] - 1e-12:
                best = (E, sites.copy())
    if inc:  # remove accumulated round-off
        best = (lat.energy(best[1]), best[1])
    return best


def relax(cfg, X0, maxiter=3000):
    from scipy.optimize import minimize
    if cfg.n < 2:
        return cfg.energy(X0), X0, {"nit": 0, "success": True}
    if cfg.p.dress:
        f = lambda x: cfg.energy(x.reshape(-1, 3))
        r = minimize(f, X0.ravel(), method="Powell", options={"maxiter": 20000, "xtol": 1e-3, "ftol": 1e-7})
        return float(r.fun), r.x.reshape(-1, 3), {"nit": int(r.nit), "success": bool(r.success)}

    def f(x):
        E, G = cfg.energy(x.reshape(-1, 3), grad=True)
        return E, G.ravel()
    r = minimize(f, X0.ravel(), jac=True, method="L-BFGS-B", options={"maxiter": maxiter, "gtol": 1e-6, "ftol": 1e-12})
    return float(r.fun), r.x.reshape(-1, 3), {"nit": int(r.nit), "success": bool(r.success)}


def seed_of(cid, tag):
    return int.from_bytes(hashlib.sha256(f"{cid}|{tag}".encode()).digest()[:8], "little")


def solve(z, n, p, nmoves=None, restarts=3, anneal_on=True, relax_on=True):
    """Optimise one nucleus.  Returns a dict with energies, kinds, coordinates (CM frame)."""
    na, blocks = bb.partition(z, n)
    kinds = ["a"] * na + list(blocks)
    cfg = Config(kinds, p)
    cid = f"nuc-{z}-{n}"
    nb = len(kinds)
    S = p.d0 / math.sqrt(2.0)
    if nb == 1:
        X = np.zeros((1, 3))
        E = cfg.energy(X)
        return pack(z, n, na, blocks, kinds, cfg, X, E, E, E, {"nit": 0, "success": True}, 0)
    g_int = greedy_start(z, n, na, blocks)
    pool = site_pool(nb)
    # make sure the greedy start lies inside the pool
    lat_pool = pool
    have = {tuple(q) for q in pool.tolist()}
    extra = [q for q in g_int.tolist() if tuple(q) not in have]
    if extra:
        lat_pool = np.concatenate([pool, np.array(extra)])
    lat = Lattice(cfg, lat_pool)
    s0 = np.array([lat.idx[tuple(q)] for q in g_int.tolist()])
    E_greedy = lat.energy(s0)
    if nmoves is None:
        nmoves = max(3000, 200 * nb)
    best = (E_greedy, s0)
    for r in range(restarts if anneal_on else 0):
        rng = np.random.default_rng(seed_of(cid, r))
        b = anneal(lat, best[1] if r == 0 else s0, rng, nmoves)
        if b[0] < best[0]:
            best = b
    E_lat = best[0]
    X0 = lat.Xs[best[1]]
    if relax_on and not p.dress:
        E_rel, X, info = relax(cfg, X0)
    else:
        E_rel, X, info = E_lat, X0, {"nit": 0, "success": None}
    if E_rel > E_lat + 1e-9:          # never accept a worse relaxed state
        E_rel, X = E_lat, X0
    return pack(z, n, na, blocks, kinds, cfg, X, E_rel, E_lat, E_greedy, info, nmoves)


def pack(z, n, na, blocks, kinds, cfg, X, E, E_lat, E_greedy, info, nmoves):
    mass = np.array([BLOCK[k][0] + BLOCK[k][1] for k in kinds], float)
    cm = (mass[:, None] * X).sum(0) / mass.sum()
    Xc = X - cm
    parts = cfg.energy(X, parts=True)
    return {"Z": z, "N": n, "na": na, "blocks": blocks, "kinds": kinds,
            "E": E, "E_lattice": E_lat, "E_greedy": E_greedy, "relax": info, "nmoves": nmoves,
            "parts": {k: v for k, v in parts.items() if k not in ("Sigma", "S")},
            "aa_dist": None,
            "Sigma": [round(x, 4) for x in parts["Sigma"]],
            "X": np.round(Xc, 4).tolist(), "r_E": radius(z, kinds, Xc)}


def radius(z, kinds, Xc):
    if z < 1:
        return None
    acc = 0.0
    for k, x in zip(kinds, Xc):
        q = BLOCK[k][3]
        if q:
            acc += q * (float((x * x).sum()) + BLOCK[k][4] ** 2)
    nfree = sum(BLOCK[k][1] for k in kinds if k in ("2n", "n"))
    val = acc / z + nfree / z * bb.R2_NEUTRON
    return math.sqrt(val) if val > 0 else None


if __name__ == "__main__":
    for v in ("BB2-0", "BB2-ng15", "BB2-lin", "BB2-clamp", "BB2-s06", "BB2-s24", "BB2-dress"):
        p = Params(v)
        print(v, "d0=%.3f vmin=%.4f" % (p.d0, p.curve.vmin),
              {k: (round(a, 4), round(b, 4)) for k, (a, b) in p.chi.items()})
