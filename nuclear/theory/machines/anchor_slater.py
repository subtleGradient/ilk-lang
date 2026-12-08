"""Spherical closed-shell Slater calculator for 0+ anchors, after Binyamin's #105 "heavy nuclei" sketch.

Source of the prescription (author's words, #105 reply of 2026-12-07, item 3): "construct the nonlocal
Slater determinant in a spherical harmonic-oscillator ... basis filling the Z_0 proton spin-orbit orbitals
and N_0 neutron spin-orbit orbitals ... and minimize E(b_p, b_n) using the exact nonlocal direct/exchange
two-body traces C^+- evaluated with poly[ch](Sigma_ab), spin-orbit V_LS (fits["l_*"]), and anti-screened
(1 + Sigma_pp) V_Coul", with Sigma from "(2*J_dir - J_exc) @ s_qq + 2*J_dir @ s_pn" (#105 Q12).

Every operator comes from M05 at upstream 01ada1f, imported unmodified:
  poly[ch]   SuperNucleonEngine.poly        (M05:260-263), degree-4 in Sigma, 28-Gaussian SOG per power
  odd_sog    SuperNucleonEngine.odd_sog     (M05:239-243), Sigma-independent odd channels (pp includes Coulomb)
  VCoul_erf  SuperNucleonEngine.sog         (M05:113)
  s_*, l_*   SuperNucleonEngine.fits        (M05:105-108), 5-Gaussian compliance / spin-orbit fits
  channel weights and the C^+- = (G G +- G G)/2 even/odd split follow su4_proj_alphasq (M05:717-727);
  kinetic compliance F = (1 + S)^-1 and its symmetric trace follow M05:577-578, 665-674.
  V_LS fold follows build_core_quasiparticle_fields / solve_quasiparticle_sturm_liouville (M05:970-978,
  1017-1018).
Where the sketch leaves a choice open, the choice is OURS and is named CHOICE-n below and in the results file.

Method (ours): Cartesian HO basis up to N_max, separate widths b_p, b_n. Two-body matrix elements of every
Gaussian exp(-beta r12^2) factorise over x, y, z; each 1D factor is computed exactly by a Fourier integral
with Gauss-Hermite quadrature. Spin-orbit subshells (0f7/2 etc.) are selected by diagonalising
10 L^2 + l.s inside a major shell. Energies are HF expectation values of one Slater determinant per species.

Two-body contraction (numerics only, same operator; task-nuclear-calc-anchor-slater-scale):
  contraction="axis" (default) never forms W[k,c,d,c',d'] = prod_axis I[k,..]. It builds the mean field of
  a one-body source matrix axis by axis on the (n_max+1)^2 pair cube of each axis, blocked by per-axis pair
  parity (each 1D factor conserves it), then dots it with the other density. Spin traces use the Pauli split
  rho = (R + S.sigma)/2. Cost per Gaussian and source ~ 3 (n^2/2)^4 with n = n_max+1; memory ~ (n^2/2)^3.
  contraction="dense" is the original n_cart^4 tensor, kept for comparison.
Radial freedom (CHOICE-8 alternative; default n_rad_extra=0 = pure HO as before): every occupied (l, j)
  block of n_occ orbitals is expanded in n_occ + K HO radial functions R_{n l}(r; b_q), n = 0..n_occ+K-1.
  The occupied span is [I; Theta] (Lowdin-orthonormalised); Theta (K x n_occ per block and species) is
  variational. Radial excitations are built in the Cartesian basis as P_{N+2} r^2 |n l j m> with the
  standard sign of <R_{n+1 l}|r^2|R_{n l}>, so the radial functions used by the V_LS fold match.

Release gates (log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md; anchor_slater_gates.py):
  pn spatial exchange integrates the swapped kets with their own species' widths (pn_exchange="repaired"; the
  pre-gate "legacy" bra-width form stays selectable for the published shifts); intrinsic radii and skins via
  D_q = <|sum_q r_i|^2> (radii()); V_LS grid endpoint r_so is a parameter (GRIDS); READINGS holds the primary and
  the five one-change variants (global Sigma, kappa 0/1, scalar secant/curvature); design_occupation() gives the
  frozen closures. M05 file: 01ada1f, or any file whose engine span equals 01ada1f's (03af72a does; see load_m05).

Scope: this module evaluates whatever it is given. Its drivers (anchor_slater_run/_scale/_gates) compute only
M05's own cores (4He, 16O, 40Ca, 56Ni), the (2,8)/(8,2) Sigma/radius fixtures and nonphysical cost occupations.
`occupation=` takes explicit subshell lists (design_occupation() inputs, or nonphysical cost occupations).
"""
import functools
import hashlib
import importlib.util
import itertools
import pathlib
import time

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.optimize import minimize

ROOT = pathlib.Path(__file__).resolve().parents[3]
M05_PATH = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"
M05_SHA256 = "7fa7671365965f611f41602f1d87c07e6f72ceac0cb2db21dc85f992a77a0b41"  # 01ada1f

# Validation roster: M05's own cores (and 4He). Anything else is reserved for the preregistered test.
ALLOWED = {"4He": (2, 2), "16O": (8, 8), "40Ca": (20, 20), "56Ni": (28, 28)}

# Spherical shell filling order (n, l, 2j). Standard spin-orbit order up to 28; M05 has no SHELL_ORDER
# table at 01ada1f (#105 names one), so this list is ours (CHOICE-1) and only used up to 28 here.
SHELL_ORDER = [(0, 0, 1), (0, 1, 3), (0, 1, 1), (0, 2, 5), (1, 0, 1), (0, 2, 3), (0, 3, 7)]


def ho_shells(Nmax):
    """Every subshell (n, l, 2j) of major shells 0..Nmax."""
    return [((N - l) // 2, l, j2) for N in range(Nmax + 1) for l in range(N % 2, N + 1, 2)
            for j2 in ((2 * l + 1, 2 * l - 1) if l else (1,))]


# Closures of the frozen heavy-anchor design (log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md,
# "Frozen calculator"): full HO shells, plus the next stretched subshell, plus 0g7/2 1d5/2 for 64. Inputs, not
# derived. Counts 2/8/20/28 give the same subshell sets as SHELL_ORDER (asserted in anchor_slater_gates.py).
DESIGN_CLOSURES = {2: (0, []), 8: (1, []), 20: (2, []), 40: (3, []), 70: (4, []), 112: (5, []), 168: (6, []),
                   28: (2, [(0, 3, 7)]), 50: (3, [(0, 4, 9)]), 82: (4, [(0, 5, 11)]), 126: (5, [(0, 6, 13)]),
                   64: (3, [(0, 4, 9), (0, 4, 7), (1, 2, 5)])}


def design_occupation(count, remove=()):
    """Subshell list for `count` nucleons of one species under the frozen design; `remove` drops subshells
    (e.g. neutron 1p1/2 from 40 for 66Ni, 2p1/2 from 126 for 206Pb). Returns occupations only; computes nothing."""
    Nmax, extra = DESIGN_CLOSURES[count + sum(j2 + 1 for _, _, j2 in remove)]
    sel = ho_shells(Nmax) + list(extra)
    for r in remove:
        sel.remove(tuple(r))
    assert sum(j2 + 1 for _, _, j2 in sel) == count
    return sel


# The six frozen readings (FINAL.md): primary and five one-change variants. Keyword arguments to AnchorSlater.
READINGS = {
    "primary": {},                                    # pair spectator mean, full clipped quartic, kappa = 1/2
    "global": {"sigma_mode": "bar"},                  # particle-weighted global Sigma at polynomial and Coulomb
    "kappa0": {"ls_factor": 0.0},
    "kappa1": {"ls_factor": 1.0},
    "secant": {"sigma_trunc": "secant"},
    "curvature": {"sigma_trunc": "curvature"},
}

# Release-gate grids (nq, nx, n_so, r_so/fm).
GRIDS = {"coarse": (40, 481, 351, 14.0), "fine": (64, 961, 1401, 28.0)}


# The calculator uses only M05's module constants and SuperNucleonEngine (the source from `HBAR_C =` to the end
# of `class SuperNucleonEngine`). That span is byte-identical in 01ada1f and in 03af72a (repo commit ea357c3),
# which changed only later stages (the alpha-cluster kernel, Stage 3/4). So the calculator accepts any file whose
# engine span has this hash; the replay/Brink-check scripts, which call the changed kernel, stay strict.
M05_ENGINE_SPAN_SHA256 = "7615e443e203f63f54dbcfe9cb90c132ee13198db266f165519e9ce43ec2d148"


def m05_engine_span_sha(text):
    i = text.index("\nHBAR_C =")
    j = text.index("\ndef ", text.index("\nclass SuperNucleonEngine"))
    return hashlib.sha256(text[i:j].rstrip().encode()).hexdigest()


@functools.lru_cache(maxsize=2)
def load_m05(strict=True):
    raw = M05_PATH.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != M05_SHA256:
        if strict:
            raise SystemExit(f"M05 hash {digest} != pinned {M05_SHA256} (01ada1f)")
        span = m05_engine_span_sha(raw.decode())
        if span != M05_ENGINE_SPAN_SHA256:
            raise SystemExit(f"M05 engine span {span} != 01ada1f's {M05_ENGINE_SPAN_SHA256}")
    spec = importlib.util.spec_from_file_location("m05", M05_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.FILE_SHA256 = digest
    return mod


@functools.lru_cache(maxsize=2)
def engine(strict=True):
    m = load_m05(strict)
    return m, m.SuperNucleonEngine(b_core=1.43)


# ----------------------------------------------------------------------------------------------
# Basis
# ----------------------------------------------------------------------------------------------
class Basis:
    """Cartesian HO functions (nx, ny, nz), nx+ny+nz <= nmax, times spin up/down."""

    def __init__(self, nmax):
        self.nmax = nmax
        self.cart = [c for n in range(nmax + 1) for c in itertools.product(range(nmax + 1), repeat=3)
                     if sum(c) == n]
        self.nc = len(self.cart)
        self.idx = {c: i for i, c in enumerate(self.cart)}
        self.shell = np.array([sum(c) for c in self.cart])
        self._ang()

    def _ang(self):
        # a_k (annihilation along axis k) in the Cartesian basis; L = i(a_j^+ a_i - a_i^+ a_j) cyclic.
        nc = self.nc
        a = np.zeros((3, nc, nc))
        for i, c in enumerate(self.cart):
            for k in range(3):
                if c[k] > 0:
                    d = list(c); d[k] -= 1
                    a[k, self.idx[tuple(d)], i] = np.sqrt(c[k])
        ad = np.transpose(a, (0, 2, 1))
        L = np.zeros((3, nc, nc), dtype=complex)
        for k, (i, j) in enumerate([(1, 2), (2, 0), (0, 1)]):   # Lx uses (y,z), Ly (z,x), Lz (x,y)
            L[k] = 1j * (ad[j] @ a[i] - ad[i] @ a[j])
        self.L = L
        sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], dtype=complex)
        self.L2 = sum(L[k] @ L[k] for k in range(3))
        self.ls = sum(np.kron(L[k], 0.5 * sig[k]) for k in range(3))   # (c, s) ordering: c major

    @staticmethod
    def select(nucleons):
        """Subshells (n, l, 2j) filling SHELL_ORDER up to `nucleons`; closed (sub)shells only."""
        left, sel = nucleons, []
        for n, l, j2 in SHELL_ORDER:
            if left == 0:
                break
            deg = j2 + 1
            if deg > left:
                raise ValueError(f"{nucleons} does not close a subshell (stops inside n={n} l={l} j={j2}/2)")
            sel.append((n, l, j2)); left -= deg
        if left:
            raise ValueError("SHELL_ORDER too short")
        return sel

    def subshell(self, N, l, j2):
        """(2j+1) x 2nc spinor rows spanning the (l, j) multiplet of major shell N."""
        if N > self.nmax:
            raise ValueError("nmax too small")
        m = np.where(self.shell == N)[0]
        mi = np.concatenate([2 * m, 2 * m + 1])        # spinor indices (c, s) -> 2c + s
        h = 10.0 * np.kron(self.L2, np.eye(2))[np.ix_(mi, mi)] + self.ls[np.ix_(mi, mi)]
        ev, vc = np.linalg.eigh(h)
        target = 10.0 * l * (l + 1) + (0.5 * l if j2 == 2 * l + 1 else -0.5 * (l + 1))
        pick = np.where(np.abs(ev - target) < 1e-6)[0]
        assert len(pick) == j2 + 1, (N, l, j2, ev)
        rows = np.zeros((j2 + 1, 2 * self.nc), dtype=complex)
        rows[:, mi] = vc[:, pick].T
        return rows

    def orbitals(self, nucleons):
        """Spinor coefficients U (n_occ x 2 nc) filling SHELL_ORDER up to `nucleons`; closed (sub)shells only."""
        sel = self.select(nucleons)
        U = np.concatenate([self.subshell(2 * n + l, l, j2) for n, l, j2 in sel])
        assert np.allclose(U @ U.conj().T, np.eye(len(U)), atol=1e-10)
        return U, sel

    def op1(self, mat1d):
        """3D one-body operator sum_axis mat1d (nc x nc), e.g. r^2 from the 1D x^2 matrix."""
        C = np.array(self.cart)
        out = np.zeros((self.nc, self.nc))
        for ax in range(3):
            M = np.ones((self.nc, self.nc))
            for ax2 in range(3):
                a, c = C[:, ax2][:, None], C[:, ax2][None, :]
                M = M * (mat1d[a, c] if ax2 == ax else (a == c))
            out += M
        return out

    def axis_ops(self, mat1d):
        """[X, Y, Z]: mat1d acting on one Cartesian axis (identity on the others), each nc x nc."""
        C = np.array(self.cart)
        out = []
        for ax in range(3):
            M = np.ones((self.nc, self.nc))
            for ax2 in range(3):
                a, c = C[:, ax2][:, None], C[:, ax2][None, :]
                M = M * (mat1d[a, c] if ax2 == ax else (a == c))
            out.append(M)
        return out

    def radial_ladder(self, l, j2, nrad):
        """[rows_0, ..., rows_{nrad-1}]: |n l j m> for n = 0..nrad-1 with consistent m labels and the standard
        radial sign convention of radial_ho (rows_n = sign * normalised P_{l+2n} r^2 rows_{n-1})."""
        out = [self.subshell(l, l, j2)]
        r2 = np.kron(self.op1(onebody_1d(self.nmax, 1.0)[2]), np.eye(2))
        spin_shell = np.repeat(self.shell, 2)
        for n in range(1, nrad):
            v = out[-1] @ r2                              # rows: (r^2 u)^T, r^2 real symmetric
            v[:, spin_shell != l + 2 * n] = 0.0
            nrm = np.linalg.norm(v, axis=1)
            assert np.allclose(nrm, nrm[0], rtol=1e-10), nrm
            out.append(_r2_sign(n - 1, l) * v / nrm[:, None])
        return out

    def cube(self):
        """Per-axis pair-cube bookkeeping for the axis contraction (built once).

        Pair index of 1D quanta (a, b) is a*n + b, n = nmax+1. A 1D Gaussian factor I[p,q,r,s] vanishes unless
        p+q+r+s is even, so a source matrix in pair-parity sector (px, py, pz) yields a field in the same sector.
        """
        if hasattr(self, "_sec"):
            return self._sec
        n = self.nmax + 1
        C = np.array(self.cart)
        idx = np.arange(n * n)
        par = (idx // n + idx % n) % 2
        self.P = [np.where(par == 0)[0], np.where(par == 1)[0]]
        pos = np.empty(n * n, dtype=np.intp)
        for p in (0, 1):
            pos[self.P[p]] = np.arange(len(self.P[p]))
        pr = [(C[:, ax][:, None] * n + C[:, ax][None, :]).ravel() for ax in range(3)]
        sec = sum(par[pr[ax]] << (2 - ax) for ax in range(3))
        self._sec = {}
        for s in range(8):
            ent = np.flatnonzero(sec == s)
            if len(ent):
                pp = tuple((s >> (2 - ax)) & 1 for ax in range(3))
                self._sec[s] = (ent, tuple(pos[pr[ax][ent]] for ax in range(3)), pp)
        return self._sec


@functools.lru_cache(maxsize=None)
def _r2_sign(n, l):
    """Sign of <R_{n+1 l}| r^2 |R_{n l}> in radial_ho's convention."""
    r = np.linspace(1e-4, 40.0, 40001)
    v = np.sum(radial_ho(n + 1, l, 1.0, r) * radial_ho(n, l, 1.0, r) * r ** 4) * (r[1] - r[0])
    assert abs(abs(v) - np.sqrt((n + 1) * (n + l + 1.5))) < 1e-6, (n, l, v)
    return float(np.sign(v))


def hermite_1d(nmax, b, x):
    """Normalised 1D HO functions phi_n(x; b), n = 0..nmax, on grid x."""
    t = x / b
    out = np.zeros((nmax + 1, len(x)))
    out[0] = np.pi ** -0.25 / np.sqrt(b) * np.exp(-0.5 * t * t)
    if nmax >= 1:
        out[1] = np.sqrt(2.0) * t * out[0]
    for n in range(2, nmax + 1):
        out[n] = np.sqrt(2.0 / n) * t * out[n - 1] - np.sqrt((n - 1) / n) * out[n - 2]
    return out


def gauss_1d(nmax, bA, bB, betas, nq=40, nx=481, bA_ket=None, bB_ket=None):
    """I[k, a, c, b, d] = int phi_a(x1; bA) phi_c(x1; bA_ket) exp(-beta_k (x1-x2)^2) phi_b(x2; bB) phi_d(x2; bB_ket),
    exact to quadrature. Ket widths default to the bra widths (direct integrals); pn spatial exchange needs
    bA_ket = bB, bB_ket = bA because the kets are swapped with their species.

    exp(-beta u^2) = (1/2pi) int dk sqrt(pi/beta) exp(-k^2/4beta) exp(iku). A product of HO functions of widths
    b, b' has Fourier transform poly(k) exp(-k^2 / 2s), s = 1/b^2 + 1/b'^2 (= b^2/4 for b = b'), so the k integral
    is Gauss-Hermite exact for nq >= ~2 nmax+3. beta = 0 (a constant kernel, fixtures only) is the product of overlaps.
    """
    bA_ket = bA if bA_ket is None else bA_ket
    bB_ket = bB if bB_ket is None else bB_ket
    t, w = hermgauss(nq)
    bmax = max(bA, bB, bA_ket, bB_ket)
    xg = np.linspace(-12.0 * bmax, 12.0 * bmax, nx)
    dx = xg[1] - xg[0]
    pa = hermite_1d(nmax, bA, xg)[:, None, :] * hermite_1d(nmax, bA_ket, xg)[None, :, :]     # (a, c, x)
    pb = hermite_1d(nmax, bB, xg)[:, None, :] * hermite_1d(nmax, bB_ket, xg)[None, :, :]
    envA = 0.5 / (bA ** -2 + bA_ket ** -2)
    envB = 0.5 / (bB ** -2 + bB_ket ** -2)
    out = np.zeros((len(betas), nmax + 1, nmax + 1, nmax + 1, nmax + 1))
    for kk, beta in enumerate(betas):
        if beta == 0.0:
            out[kk] = np.einsum("ac,bd->acbd", pa.sum(2) * dx, pb.sum(2) * dx)
            continue
        if bA_ket == bA and bB_ket == bB:   # same expression as before the exchange repair (bit-identical)
            gam = 1.0 / (4.0 * beta) + 0.25 * (bA * bA + bB * bB)
        else:
            gam = 1.0 / (4.0 * beta) + envA + envB
        k = t / np.sqrt(gam)
        ph = np.exp(1j * k[:, None] * xg[None, :])                         # (q, x)
        FA = np.einsum("acx,qx->qac", pa, ph) * dx                          # F_ac(k)
        FB = np.einsum("bdx,qx->qbd", pb, ph.conj()) * dx                   # F_bd(-k)
        wt = w * np.exp(-k * k / (4.0 * beta) + gam * k * k) / np.sqrt(gam) * np.sqrt(np.pi / beta) / (2 * np.pi)
        out[kk] = np.einsum("q,qac,qbd->acbd", wt, FA, FB).real
    return out


def onebody_1d(nmax, b):
    """1D matrices of -d2/dx2, d/dx and x^2 in phi_n(x; b)."""
    n = np.arange(nmax + 1)
    p2 = np.diag((2 * n + 1) / (2 * b * b))
    dd = np.zeros((nmax + 1, nmax + 1))
    x2 = np.diag((2 * n + 1) * b * b / 2.0)
    for i in range(nmax + 1):
        if i + 2 <= nmax:
            p2[i, i + 2] = p2[i + 2, i] = -np.sqrt((i + 1) * (i + 2)) / (2 * b * b)
            x2[i, i + 2] = x2[i + 2, i] = np.sqrt((i + 1) * (i + 2)) * b * b / 2.0
        if i + 1 <= nmax:
            dd[i, i + 1] = np.sqrt(i + 1) / (np.sqrt(2.0) * b)      # <i| d/dx |i+1>
            dd[i + 1, i] = -np.sqrt(i + 1) / (np.sqrt(2.0) * b)
    return p2, dd, x2


def x_1d(nmax, b):
    """1D matrix of x in phi_n(x; b): <i|x|i+1> = b sqrt((i+1)/2)."""
    X = np.zeros((nmax + 1, nmax + 1))
    for i in range(nmax):
        X[i, i + 1] = X[i + 1, i] = b * np.sqrt((i + 1) / 2.0)
    return X


def _axis_field(Ms, X3, par):
    """T[k, a', b', c'] = sum_{a,b,c} Mx[k,a,a'] My[k,b,b'] Mz[k,c,c'] X3[a,b,c] (pair-parity sector `par`)."""
    Mx, My, Mz = Ms[par[0]], Ms[par[1]], Ms[par[2]]
    k = Mx.shape[0]
    a, b, c = X3.shape
    T = np.matmul(Mx.transpose(0, 2, 1), X3.reshape(a, b * c)).reshape(k, Mx.shape[2], b, c)
    T = np.matmul(My.transpose(0, 2, 1)[:, None], T)
    return np.matmul(T, Mz[:, None])


class AxisW:
    """The 3D two-body tensor W[k, c, d, c', d'] = prod_axis I[k, c_ax, c'_ax, d_ax, d'_ax], never formed.

    I letters p q r s = bra1 ket1 bra2 ket2. Each kind maps a source pair (in) to a field pair (out):
      tr_dir  sum W[c,d,C,D] X[C,c] Y[D,d]   source X[C,c]=(q,p), field on (s,r) dotted with Y[D,d]
      tr_exc  sum W[c,d,D,C] X[C,c] Y[D,d]   source (s,p), field on (q,r)
      mf_dir  G[c,C] = sum W[c,d,C,D] R[D,d] source (s,r), field (p,q)
      mf_exc  G[c,D] = sum W[c,d,C,D] X[C,d] source (q,r), field (p,s)
    """
    KINDS = {"tr_dir": ("qp", "sr"), "tr_exc": ("sp", "qr"), "mf_dir": ("sr", "pq"), "mf_exc": ("qr", "ps")}
    TOL = 1e-13   # sources (density entries, O(1)) below this are skipped

    def __init__(self, I, B):
        self.I, self.B = I, B
        self.sec = B.cube()
        self._M = {}

    def M(self, kind):
        if kind not in self._M:
            ins, outs = self.KINDS[kind]
            k, n = self.I.shape[:2]
            M = np.einsum(f"kpqrs->k{ins}{outs}", self.I).reshape(k, n * n, n * n)
            self._M[kind] = [np.ascontiguousarray(M[:, P][:, :, P]) for P in self.B.P]
        return self._M[kind]

    def _fields(self, kind, X):
        """Yield (part, entries, positions, T) for the field of X (real/imag parts, per sector)."""
        Ms = self.M(kind)
        parts = [(1.0, X.real)] + ([(1j, X.imag)] if np.iscomplexobj(X) else [])
        for part, Xp in parts:
            flat = Xp.ravel()
            if np.abs(flat).max() < self.TOL:
                continue
            for ent, pos, par in self.sec.values():
                xs = flat[ent]
                if np.abs(xs).max() < self.TOL:
                    continue
                X3 = np.zeros((len(self.B.P[par[0]]), len(self.B.P[par[1]]), len(self.B.P[par[2]])))
                X3[pos] = xs
                yield part, ent, pos, _axis_field(Ms, X3, par)

    def trace(self, kind, X, Y):
        out = np.zeros(self.I.shape[0], dtype=complex)
        Yf = Y.ravel()
        for part, ent, pos, T in self._fields(kind, X):
            out += part * (T[:, pos[0], pos[1], pos[2]] @ Yf[ent])
        return out

    def meanfield(self, kind, X, w):
        nc = self.B.nc
        G = np.zeros(nc * nc, dtype=complex)
        for part, ent, pos, T in self._fields(kind, X):
            G[ent] += part * np.tensordot(w, T, 1)[pos]
        return G.reshape(nc, nc)


SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], dtype=complex)


# ----------------------------------------------------------------------------------------------
# Calculator
# ----------------------------------------------------------------------------------------------
class AnchorSlater:
    """E(b_p, b_n) for a spherical closed-(sub)shell Z, N determinant with M05's operators."""

    def __init__(self, Z, N, nmax=None, *, sigma_mode="pair_mean", ls_factor=0.5, cm_two_body=True,
                 zero_compliance=False, nq=40, nx=481, n_so=351, r_so=14.0, contraction="axis", n_rad_extra=0,
                 occupation=None, sigma_trunc="full", pn_exchange="repaired", compliance=None):
        """sigma_mode: "pair_mean" (primary: x_qq' = (S_q + S_q')/2 - mutual wake) | "bar" (particle-weighted global).
        sigma_trunc: "full" (primary: clipped quartic poly) | "secant" | "curvature" (scalar truncations, see _poly).
        pn_exchange: "repaired" (swap ket widths with the indices) | "legacy" (bra widths on swapped kets; pre-gate).
        (nq, nx, n_so, r_so): k quadrature, 1D x grid, V_LS radial grid points and endpoint (fm).
        compliance: fixtures only, {"alphas": a, "s_pp": w, "s_nn": w, "s_pn": w} replaces the 5-Gaussian s fits.
        """
        self.nq, self.nx, self.n_so, self.r_so = nq, nx, n_so, float(r_so)
        if sigma_trunc not in ("full", "secant", "curvature") or pn_exchange not in ("repaired", "legacy"):
            raise ValueError((sigma_trunc, pn_exchange))
        self.sigma_trunc, self.pn_exchange = sigma_trunc, pn_exchange
        self.m, self.eng = engine(strict=False)
        if occupation is None:
            sel = {"p": Basis.select(Z), "n": Basis.select(N)}
        else:   # explicit subshell lists: design_occupation() inputs, or nonphysical cost occupations
            sel = {"p": list(occupation[0]), "n": list(occupation[1])}
            Z, N = (sum(j2 + 1 for _, _, j2 in sel[q]) for q in ("p", "n"))
        self.Z, self.N, self.A = Z, N, Z + N
        self.sel_p, self.sel_n = sel["p"], sel["n"]
        if contraction not in ("axis", "dense"):
            raise ValueError(contraction)
        self.contraction, self.K = contraction, int(n_rad_extra)
        # occupied (l, j) blocks: n = 0..n_occ-1 must all be occupied (closed spherical determinant)
        self.blocks = {}
        for q in ("p", "n"):
            bl = {}
            for n, l, j2 in sel[q]:
                bl.setdefault((l, j2), []).append(n)
            for key, ns in bl.items():
                if sorted(ns) != list(range(len(ns))):
                    raise ValueError(f"block l={key[0]} j={key[1]}/2 occupies n={ns}, not 0..n_occ-1")
            self.blocks[q] = [(l, j2, len(ns)) for (l, j2), ns in bl.items()]
        need = max(l + 2 * (no + self.K - 1) for q in ("p", "n") for l, _, no in self.blocks[q])
        if nmax is None:
            nmax = need
        elif nmax < need:
            raise ValueError(f"nmax {nmax} < {need} needed")
        self.B = Basis(nmax)
        self.ladder = {q: [self.B.radial_ladder(l, j2, no + self.K) for l, j2, no in self.blocks[q]]
                       for q in ("p", "n")}
        self.n_theta_q = {q: sum(self.K * no for _, _, no in self.blocks[q]) for q in ("p", "n")}
        self.n_theta = self.n_theta_q["p"] + self.n_theta_q["n"]
        self.sigma_mode, self.ls_factor, self.cm_two_body = sigma_mode, ls_factor, cm_two_body
        self.zero_compliance = zero_compliance
        e = self.eng
        self.fits = {k: (0.0 * v if zero_compliance and k[0] == "s" else v) for k, v in e.fits.items()}
        self.al5c = e.al5                      # compliance (s_*) Gaussian exponents
        if compliance is not None:
            self.al5c = np.asarray(compliance["alphas"], dtype=float)
            for k in ("s_pp", "s_nn", "s_pn"):
                self.fits[k] = np.asarray(compliance[k], dtype=float)
        self.set_theta(None)

    def set_theta(self, theta):
        """Radial mixing Theta (flat, p blocks then n blocks; None = pure HO). Rebuilds orbitals and densities."""
        theta = np.zeros(self.n_theta) if theta is None else np.asarray(theta, dtype=float)
        assert theta.shape == (self.n_theta,)
        self.theta = theta.copy()
        off = 0
        self.radC, U = {}, {}
        for q in ("p", "n"):
            rows, cs = [], []
            for (l, j2, no), lad in zip(self.blocks[q], self.ladder[q]):
                Th = theta[off: off + self.K * no].reshape(self.K, no); off += self.K * no
                Cm = np.vstack([np.eye(no), Th])
                w, v = np.linalg.eigh(Cm.T @ Cm)
                Cm = Cm @ (v / np.sqrt(w)) @ v.T                       # Lowdin: same span, orthonormal columns
                cs.append((l, j2, Cm))
                for k in range(no):
                    rows.append(np.tensordot(Cm[:, k], np.array(lad), 1))
            self.radC[q] = cs
            U[q] = np.concatenate(rows)
        self.Up, self.Un = U["p"], U["n"]
        for Uq in (self.Up, self.Un):
            assert np.allclose(Uq @ Uq.conj().T, np.eye(len(Uq)), atol=1e-10)
        self.rho = {"p": self._rho(self.Up), "n": self._rho(self.Un)}

    def _rho(self, U):
        nc = self.B.nc
        r = np.einsum("ia,ib->ab", U, U.conj()).reshape(nc, 2, nc, 2)   # rho[c s, c' s'] = sum_i U U*
        # Pauli split rho[a s, b t] = (R[a,b] delta_st + sum_k S_k[a,b] sigma_k[s,t]) / 2
        return {"full": r, "R": np.einsum("asbs->ab", r), "S": np.einsum("asbt,kts->kab", r, SIGMA)}

    # 3D spatial two-body tensors W[k, c, d, c', d'] for a list of Gaussian exponents
    def _W(self, betas, bA, bB, bA_ket=None, bB_ket=None):
        I = gauss_1d(self.B.nmax, bA, bB, np.asarray(betas), self.nq, self.nx, bA_ket, bB_ket)
        if self.contraction == "axis":
            return AxisW(I, self.B)
        C = np.array(self.B.cart)
        # W[k, c, d, c', d'] = prod_axis I[k, c_ax, c'_ax, d_ax, d'_ax]
        W = np.ones((len(betas), self.B.nc, self.B.nc, self.B.nc, self.B.nc))
        for ax in range(3):
            ca = C[:, ax]
            W *= I[:, ca[:, None, None, None], ca[None, None, :, None], ca[None, :, None, None],
                   ca[None, None, None, :]]
        return W

    def _traces(self, W, A, B, Wx=None):
        """T00, T10, T01, T11 = sum_{i in A, j in B} <ij| V P_r^x P_sigma^y |ij> for each Gaussian.

        W holds direct integrals (particle 1 width A on bra and ket, particle 2 width B). Wx holds the spatial
        exchange integrals <c d|V|D C> with ket widths swapped (particle-1 ket of species B); Wx = W for like pairs.
        """
        Wx = W if Wx is None else Wx
        rA, rB = self.rho[A], self.rho[B]
        RA, RB = rA["R"], rB["R"]
        if isinstance(W, AxisW):
            # sum_{st} rA[C t, c s] rB[D s, d t] = (RA RB + sum_k SA_k SB_k) / 2
            T00 = W.trace("tr_dir", RA, RB)
            T10 = Wx.trace("tr_exc", RA, RB)
            T01 = 0.5 * (T00 + sum(W.trace("tr_dir", rA["S"][k], rB["S"][k]) for k in range(3)))
            T11 = 0.5 * (T10 + sum(Wx.trace("tr_exc", rA["S"][k], rB["S"][k]) for k in range(3)))
            return T00.real, T10.real, T01.real, T11.real
        Mx = np.einsum("Ctcs,Dsdt->CcDd", rA["full"], rB["full"])     # spin-swapped product
        T00 = np.einsum("kcdCD,Cc,Dd->k", W, RA, RB).real
        T10 = np.einsum("kcdDC,Cc,Dd->k", Wx, RA, RB).real
        T01 = np.einsum("kcdCD,CcDd->k", W, Mx).real
        T11 = np.einsum("kcdDC,CcDd->k", Wx, Mx).real
        return T00, T10, T01, T11

    def _meanfield(self, W5, q, qq, fitkey, like):
        """Compliance mean-field matrix on species q from species qq (5 Gaussians weighted by fits[fitkey])."""
        nc = self.B.nc
        r = self.rho[qq]
        if isinstance(W5, AxisW):
            w = self.fits[fitkey]
            G = np.kron(W5.meanfield("mf_dir", r["R"], w), np.eye(2))
            if like:
                G -= 0.5 * np.kron(W5.meanfield("mf_exc", r["R"], w), np.eye(2))
                for k in range(3):
                    G -= 0.5 * np.kron(W5.meanfield("mf_exc", r["S"][k], w), SIGMA[k])
            return G
        Wc = np.einsum("kcdCD,k->cdCD", W5, self.fits[fitkey])
        G = np.zeros((nc, 2, nc, 2), dtype=complex)
        Gd = np.einsum("cdCD,Dd->cC", Wc, r["R"])
        G += Gd[:, None, :, None] * np.eye(2)[None, :, None, :]
        if like:   # exchange: Gex[(c s),(D t)] = sum_{d,C} W[c,d,C,D] rho[(C s),(d t)]
            G -= np.einsum("cdCD,Csdt->csDt", Wc, r["full"])
        return G.reshape(2 * nc, 2 * nc)

    def compliance_sigma(self, bp, bn, W=None):
        """Compliance Sigma (#105 Q12): (2 J_dir - J_exc) s_qq + 2 J_dir s_pn, in orbital space, and the pair arguments.

        Species means S_q = tr S_q / Q. Spectator ("pair_mean", primary): x_qq' = (S_q + S_q')/2 - u_qq', with the
        mutual wake u_qq = (like direct-minus-exchange trace)/(Q(Q-1)), u_pn = (unlike direct trace)/(ZN). "bar":
        every argument is the particle-weighted global mean (Z S_p + N S_n)/A, at polynomial and Coulomb sites.
        """
        if W is None:
            W = {"pp5": self._W(self.al5c, bp, bp), "nn5": self._W(self.al5c, bn, bn),
                 "pn5": self._W(self.al5c, bp, bn), "np5": self._W(self.al5c, bn, bp)}
        Gp_like = self._meanfield(W["pp5"], "p", "p", "s_pp", True)
        Gn_like = self._meanfield(W["nn5"], "n", "n", "s_nn", True)
        Gp = Gp_like + self._meanfield(W["pn5"], "p", "n", "s_pn", False)
        Gn = Gn_like + self._meanfield(W["np5"], "n", "p", "s_pn", False)
        Sp = self.Up.conj() @ Gp @ self.Up.T
        Sn = self.Un.conj() @ Gn @ self.Un.T
        Sp, Sn = 0.5 * (Sp + Sp.conj().T), 0.5 * (Sn + Sn.conj().T)
        # like / unlike pieces for the pair-Sigma bookkeeping
        tr_like_p = float((self.Up.conj() @ Gp_like @ self.Up.T).trace().real)
        tr_like_n = float((self.Un.conj() @ Gn_like @ self.Un.T).trace().real)
        tr_p, tr_n = float(Sp.trace().real), float(Sn.trace().real)
        tr_pn = tr_p - tr_like_p       # = sum_{a in p, b in n} s_pn(ab) direct
        Z, N, A = self.Z, self.N, self.A
        sig_p, sig_n = tr_p / Z, tr_n / N
        sig_bar = (tr_p + tr_n) / A
        # CHOICE-2: Sigma_ab -> species-pair mean, minus the pair's own mutual wake (spectator Sigma).
        # Reproduces M05's alpha bookkeeping (pp: 2 s_pn4; pn: s_pp4 + s_pn4 up to 4e-4) exactly at A = 4.
        mut_pp = tr_like_p / (Z * (Z - 1)) if Z > 1 else 0.0
        mut_nn = tr_like_n / (N * (N - 1)) if N > 1 else 0.0
        mut_pn = tr_pn / (Z * N)
        if self.sigma_mode == "pair_mean":
            s_pair = {"pp": sig_p - mut_pp, "nn": sig_n - mut_nn, "pn": 0.5 * (sig_p + sig_n) - mut_pn}
        elif self.sigma_mode == "bar":            # CHOICE-2 alternative: every pair sees Sigma_bar
            s_pair = {"pp": sig_bar, "nn": sig_bar, "pn": sig_bar}
        else:
            raise ValueError(self.sigma_mode)
        return {"Sp": Sp, "Sn": Sn, "sig_p": sig_p, "sig_n": sig_n, "sig_bar": sig_bar, "s_pair": s_pair,
                "u": {"pp": mut_pp, "nn": mut_nn, "pn": mut_pn}, "coulomb_multiplier": 1.0 + s_pair["pp"]}

    def _poly(self, ch, x):
        """Even-channel SOG coefficients at pair argument x, clipped to [0, 3.6] (M05 eval_poly).

        full: the degree-4 STEP12 polynomial P (primary). secant: P(0) + x (P(t) - P(0))/t with t = M05 sig_pp_4
        = 2 s_pn_4 for like pairs, sig_pn_4 = s_pp_4 + s_pn_4 for pn. curvature: like pairs secant; pn the quadratic
        through P(0), P(t) with slope P'(0). Neither truncation is an exact M05 cluster contraction.
        """
        e = self.eng
        if self.sigma_trunc == "full":
            return e.eval_poly(ch, x)
        xc = float(np.clip(x, 0.0, 3.6))
        p = e.poly[ch]
        pn = "_pn_" in ch
        t = (e.s_pp_4 + e.s_pn_4) if pn else 2.0 * e.s_pn_4
        P0, Pt = p[0], e.eval_poly(ch, t)
        if self.sigma_trunc == "secant" or not pn:
            return P0 + xc * (Pt - P0) / t
        c2 = (Pt - P0 - p[1] * t) / (t * t)
        return P0 + p[1] * xc + c2 * xc * xc

    def energy(self, bp, bn, detail=False, theta=None):
        if theta is not None:
            self.set_theta(theta)
        m, e = self.m, self.eng
        B = self.B
        W = {}
        betas = e.betas
        al5 = self.al5c
        widths = {"pp": (bp, bp), "nn": (bn, bn), "pn": (bp, bn), "np": (bn, bp)}
        for key, (bA, bB) in widths.items():
            if key == "np":
                continue
            W[key] = self._W(betas, bA, bB)
            W[key + "5"] = self._W(al5, bA, bB)
        W["np5"] = self._W(al5, bn, bp)
        # pn spatial exchange <p n|V|n p>: the kets carry their own species' widths (release gate 1)
        W["pnx"] = self._W(betas, bp, bn, bn, bp) if (self.pn_exchange == "repaired" and bp != bn) else W["pn"]
        cs = self.compliance_sigma(bp, bn, W)
        Sp, Sn, s_pair = cs["Sp"], cs["Sn"], cs["s_pair"]
        sig_p, sig_n, sig_bar = cs["sig_p"], cs["sig_n"], cs["sig_bar"]
        Z, N, A = self.Z, self.N, self.A
        # --- kinetic with compliance F = (1+S)^-1 (M05:577-578, 665-674), CM one-body piece included
        m_tot = Z * m.M_P + N * m.M_N
        hc2 = m.HBAR_C ** 2
        p2, dd, x2 = {}, {}, {}
        for q, b in (("p", bp), ("n", bn)):
            p2[q], dd[q], x2[q] = onebody_1d(B.nmax, b)
        C = np.array(B.cart)

        def op3(mat1d, which):
            """3D one-body operator: sum over axes (which=None) or a single axis."""
            out = []
            for ax in range(3):
                M = np.ones((B.nc, B.nc))
                for ax2 in range(3):
                    a, c = C[:, ax2][:, None], C[:, ax2][None, :]
                    M = M * (mat1d[a, c] if ax2 == ax else (a == c))
                out.append(M)
            return out if which == "axes" else sum(out)

        T1 = 0.0
        F = {}
        for q, U, S, mq in (("p", self.Up, Sp, m.M_P), ("n", self.Un, Sn, m.M_N)):
            K = np.kron(op3(p2[q], None), np.eye(2))
            Kocc = U.conj() @ K @ U.T
            F[q] = np.linalg.inv(np.eye(len(U)) + S)
            T1 += hc2 * (1.0 / (2 * mq) - 1.0 / (2 * m_tot)) * float(np.trace(0.5 * (F[q] @ Kocc + Kocc @ F[q])).real)
        f_bar = 0.5 * (float(np.mean(np.diag(F["p"]).real)) + float(np.mean(np.diag(F["n"]).real)))
        T2 = 0.0
        if self.cm_two_body:   # + hbar^2/2M * f_bar * sum_{ij same species} |<i|grad|j>|^2
            for q, U in (("p", self.Up), ("n", self.Un)):
                for Dax in op3(dd[q], "axes"):
                    g = U.conj() @ np.kron(Dax, np.eye(2)) @ U.T
                    T2 += float(np.sum(np.abs(g) ** 2))
            T2 *= hc2 / (2 * m_tot) * f_bar
        # --- two-body traces with poly[ch](Sigma_pair), odd channels, anti-screened Coulomb
        vcoul = e.sog["VCoul_erf"]
        odd = e.odd_sog

        ep = self._poly
        tr = {k: self._traces(W[k], k[0], k[1]) for k in ("pp", "nn")}
        tr["pn"] = self._traces(W["pn"], "p", "n", W["pnx"])

        def chan(T, pi, s):   # sum <ij| V P_pi P_S |ij> per Gaussian
            T00, T10, T01, T11 = T
            return 0.25 * (T00 + pi * T10 + s * T01 + pi * s * T11)

        spp, snn, spn = s_pair["pp"], s_pair["nn"], s_pair["pn"]
        e_pp_e0, e_pp_o1 = chan(tr["pp"], +1, -1), chan(tr["pp"], -1, +1)
        e_nn_e0, e_nn_o1 = chan(tr["nn"], +1, -1), chan(tr["nn"], -1, +1)
        V_pp = e_pp_e0 @ (ep("V0_pp_ev", spp) - vcoul) + e_pp_o1 @ (odd["V1_pp_od"] - vcoul)
        V_coul = (1.0 + spp) * ((e_pp_e0 + e_pp_o1) @ vcoul)
        V_nn = e_nn_e0 @ ep("V0_nn_ev", snn) + e_nn_o1 @ odd["V1_nn_od"]
        T = tr["pn"]
        V_pn = (chan(T, +1, +1) @ ep("VC_pn_ev", spn) + chan(T, +1, -1) @ ep("V0_pn_ev", spn) +
                chan(T, -1, +1) @ odd["VC_pn_od"] + chan(T, -1, -1) @ odd["V0_pn_od"])
        # --- spin-orbit: one-body fold of fits["l_*"] (M05 Stage 3 operator); CHOICE-4 ls_factor
        E_ls = self._spin_orbit(bp, bn) * self.ls_factor if self.ls_factor else 0.0
        E = T1 + T2 + V_pp + V_coul + V_nn + V_pn + E_ls
        if not detail:
            return E
        # radii: point-proton <r^2> with HO CM correction; charge radius as M05:883-884 (CHOICE-9, unchanged)
        rad = self.radii(bp, bn)
        r2p, r2n = rad["r2_p_lab"], rad["r2_n_lab"]
        bbar2 = (Z * bp * bp + N * bn * bn) / A
        lam = (1.0 - m.ETA_CAV_PKT * (sig_bar / (1.0 + sig_bar))) ** (-0.5)
        rE = np.sqrt(r2p - 1.5 * bbar2 / A + lam * (m.R2_EP + (N / Z) * m.RE2_N))
        return {"E": E, "T1": T1, "T2_cm": T2, "V_pp_nuc": V_pp, "V_coul": V_coul, "V_nn": V_nn,
                "V_pn": V_pn, "E_ls": E_ls, "Sigma_bar": sig_bar, "Sigma_p": sig_p, "Sigma_n": sig_n,
                "Sigma_pair": s_pair, "u_wake": cs["u"], "coulomb_multiplier": cs["coulomb_multiplier"],
                "clipped": {k: bool(v < 0.0 or v > 3.6) for k, v in s_pair.items()},
                "f_bar": f_bar, "rE": float(rE), "r_p": float(np.sqrt(r2p)), "r_n": float(np.sqrt(r2n)),
                "r_p_int": rad["r_p_int"], "r_n_int": rad["r_n_int"], "skin_int": rad["skin_int"],
                "D_p": rad["D_p"], "D_n": rad["D_n"], "bp": bp, "bn": bn, "grid": self.grid()}

    def grid(self):
        r_lo = 1e-3
        return {"nq": self.nq, "nx": self.nx, "n_so": self.n_so, "r_so_fm": self.r_so,
                "dr_so_fm": (self.r_so - r_lo) / (self.n_so - 1), "nmax": self.B.nmax}

    def radii(self, bp, bn):
        """Lab and intrinsic point radii of a centred determinant (release gate 3).

        D_q = <|sum_{i in q} r_i|^2> = sum_i <i|r^2|i> - sum_{i,j in q} |<i|r|j>|^2 (exchange included; the direct
        term (sum_i <i|r|i>)^2 vanishes for a centred determinant). r_q,int^2 = r_q,lab^2 - 2 D_q/(A Q) + (D_p+D_n)/A^2.
        """
        out = {}
        D, r2 = {}, {}
        for q, b, U, Q in (("p", bp, self.Up, self.Z), ("n", bn, self.Un, self.N)):
            x2 = self.B.op1(onebody_1d(self.B.nmax, b)[2])
            s_r2 = float(np.trace(U.conj() @ np.kron(x2, np.eye(2)) @ U.T).real)
            ex = 0.0
            for Xax in self.B.axis_ops(x_1d(self.B.nmax, b)):
                g = U.conj() @ np.kron(Xax, np.eye(2)) @ U.T
                ex += float(np.sum(np.abs(g) ** 2))
            D[q], r2[q] = s_r2 - ex, s_r2 / Q
        A = self.A
        for q, Q in (("p", self.Z), ("n", self.N)):
            out[f"r2_{q}_lab"] = r2[q]
            out[f"r2_{q}_int"] = r2[q] - 2.0 * D[q] / (A * Q) + (D["p"] + D["n"]) / A ** 2
            out[f"r_{q}_int"] = float(np.sqrt(out[f"r2_{q}_int"]))
            out[f"D_{q}"] = D[q]
        out["skin_int"] = out["r_n_int"] - out["r_p_int"]
        return out

    def _spin_orbit(self, bp, bn):
        """sum_i <i| V_LS |i> with V_LS = +3 hb2/2m0 (1/r) dlambda/dr l.s, lambda folded from fits l_*."""
        m, e = self.m, self.eng
        r = np.linspace(1e-3, self.r_so, self.n_so)
        dr = r[1] - r[0]
        orbs = {q: self._radial_orbitals(q, b, r) for q, b in (("p", bp), ("n", bn))}
        dens = {q: sum((j2 + 1) * R * R for _, j2, R in orbs[q]) / (4 * np.pi) for q in orbs}
        bx2 = e.b2        # P_ex = exp(-r^2 / 2 b_core^2) with b_core = 1.43 as in M05:971 (CHOICE-5)

        def fold(rho, wts, alphas):
            out = np.zeros_like(r)
            for w, a in zip(wts, alphas):
                ker = (np.exp(-a * (r[:, None] - r[None, :]) ** 2) - np.exp(-a * (r[:, None] + r[None, :]) ** 2))
                out += w * (2 * np.pi / (2 * a)) * (ker * (r[None, :] / r[:, None]) * rho[None, :]).sum(1) * dr
            return out

        tot = 0.0
        for q, qq, lk in (("p", "n", "l_pp"), ("n", "p", "l_nn")):
            lam = (fold(dens[q], e.fits[lk], e.al5) -
                   0.5 * fold(dens[q], e.fits[lk], e.al5 + 1.0 / (2 * bx2)) +
                   fold(dens[qq], e.fits["l_pn"], e.al5))
            dl = np.gradient(lam, dr)
            v_rad = 3.0 * m.HB2_2M0 * dl / r
            for l, j2, R in orbs[q]:
                j = 0.5 * j2
                ls = 0.5 * (j * (j + 1) - l * (l + 1) - 0.75)
                if l == 0:
                    continue
                tot += (j2 + 1) * ls * float(np.sum(R * R * r * r * v_rad) * dr)
        return tot

    def _radial_orbitals(self, q, b, r):
        """[(l, 2j, R(r))] per occupied radial orbital of species q: R = sum_n C[n, k] R_{n l}(r; b)."""
        out = []
        for l, j2, Cm in self.radC[q]:
            Rn = np.array([radial_ho(n, l, b, r) for n in range(Cm.shape[0])])
            for k in range(Cm.shape[1]):
                out.append((l, j2, Cm[:, k] @ Rn))
        return out

    def minimize(self, b0=(1.7, 1.7), bounds=((0.9, 3.5), (0.9, 3.5))):
        res = minimize(lambda x: self.energy(x[0], x[1]), np.array(b0), method="L-BFGS-B", bounds=bounds,
                       options={"ftol": 1e-12, "gtol": 1e-7, "eps": 1e-5})
        return res


def radial_ho(n, l, b, r):
    """Normalised radial HO function R_nl(r; b), int R^2 r^2 dr = 1."""
    from scipy.special import eval_genlaguerre, gammaln
    x = r / b
    lognorm = 0.5 * (np.log(2.0) + gammaln(n + 1) - gammaln(n + l + 1.5)) - 1.5 * np.log(b)
    return np.exp(lognorm) * x ** l * np.exp(-0.5 * x * x) * eval_genlaguerre(n, l + 0.5, x * x)
