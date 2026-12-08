"""AMT chart: the cheapest first-draft ground-state energy and charge radius from Binyamin's equations, per (Z, N).

    python3 nuclear/anytime/amt_chart.py build [--m04 live|receipt] [--out DIR]   # chart-wide run (cake/tosh)
    python3 nuclear/anytime/amt_chart.py lookup Z N                               # instant, from the committed CSV
    python3 nuclear/anytime/amt_chart.py compare                                  # radii vs dev.csv fold >= 0 only

Every cell gets one value per observable (E = ground-state energy relative to free nucleons, MeV; rE = rms charge
radius, fm) from the cheapest tier that has a defensible path, a provenance tag, and a refinement handle. Cells
with no defensible path stay EMPTY. Tags (see amt_chart.md for the reach map):

  UPSTREAM-EXACT       a number the published code computes as published: M03 (A = 2, 3 radii), M04 Table 10
                       (Z = 2..7, rerun live through m04core or read from its committed printout), M05 Stage 2A
                       cores, Stage 3A particle/hole rows, Stage 3B 54Fe/56Fe (rerun live, m05core kernel).
  UPSTREAM-CONVERGED   the same M05 rule with converged numerics: the variational-scale winners on a converged Euler
                       grid (energies from the committed audit receipt, radii re-projected live with rprep/rproj),
                       Stage 3A/3B rerun on those cores. Written as the refinement of the EXACT cells.
  OURS-ladder-sph/-def NG Theorem L1355-1368 (anchor (+) block / (-) block), which M05 implements only for B_n and
                       B_p around 16O/40Ca (3A) and B_2p, B_2n around 56Ni (3B). We apply the same functions
                       (build_core_quasiparticle_fields, solve_quasiparticle_sturm_liouville, singlet_pair_eos,
                       quasideuteron_eos) around all nine M05 cores, for blocks n, p, 2n, 2p, d and their holes, with
                       |dZ| + |dN| <= 4 (half the NG L1412 stepping-stone spacing dA0 <= 8). Orbitals are filled by
                       the model's own h_rel roots (#108); the nearest anchor wins, then an NG L1351 anchor, then
                       the lower energy (#105). Radius: core point radius + valence orbitals with CM recoil, then
                       NG eq. 128 with (N/Z) r_En^2. -sph: closed-shell core (16O, 40Ca, 56Ni); -def: a deformed
                       M05 core with spherically averaged fields, which #108 says needs Nilsson/K projection.

Measured values enter nothing. `compare` reads nuclear/anytime/dev.csv folds >= 0 only (fold -1 is spent), and never
prints a fold -1 row. Forecast targets (44Ti, 48Cr, 60Zn, 64Ge, 68Se) and the pending 42Si forecast are withheld.
Lockbox cards keep their model value and are flagged; nothing compares to them.
"""
import argparse
import contextlib
import csv
import hashlib
import importlib.util
import io
import json
import os
import platform
import re
import resource
import socket
import subprocess
import sys
import time
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

try:
    import numpy as np  # noqa: E402
except ImportError:      # `lookup` needs only the standard library
    np = None

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
_PIN_SPEC = importlib.util.spec_from_file_location("upstream_pin", ROOT / "nuclear/theory/machines/upstream_pin.py")
_PIN = importlib.util.module_from_spec(_PIN_SPEC)
_PIN_SPEC.loader.exec_module(_PIN)    # 03af72a files: vendored if it is the pin, else nuclear/upstream-pins/03af72a
M03_PATH = _PIN.path("trefoil_03_part2_fewbody_quantum_a1_to_a5.py")
M05_PATH = _PIN.path("trefoil_05_supernucleon_periodic_ladder.py")
M03_SHA = "6cdebff4e825d0caae28c0acb7830b6dbe7b209b3e99e884c962ec2b550fdd6a"
M04_PATH = _PIN.path("trefoil_04_part2_quantum_gcm_z3_to_z7.py")
M04_SHA = "7d8d41dd90788d25c5709f00ed635a2996aa0190c2a3ebb18595f24c7285582f"
M04_RECEIPT = ROOT / "nuclear/theory/results/m04-fast-kernel-work/runs/cake/c.txt"
VARIANT = ROOT / "nuclear/theory/results/m05-final-audit-work/variant-cake.txt"
CENSUS = ROOT / "nuclear/atlas/ground-states.csv"
DEV = HERE / "dev.csv"
CSV_OUT = HERE / "amt_chart.csv"
JSON_OUT = HERE / "amt_chart.json"

FORECAST = {(22, 22): "44Ti", (24, 24): "48Cr", (30, 30): "60Zn", (32, 32): "64Ge", (34, 34): "68Se",
            (14, 28): "42Si"}
# M05 Stage 2A cores (specs, M05:1134-1144): name -> (N_alpha, Z0)
CORES = {"16O": (4, 8), "20Ne": (5, 10), "24Mg": (6, 12), "28Si": (7, 14), "32S": (8, 16), "36Ar": (9, 18),
         "40Ca": (10, 20), "52Fe": (13, 26), "56Ni": (14, 28)}
SPHERICAL = {"16O", "40Ca", "56Ni"}       # closed j-shells for both species
NG_ANCHORS = {"16O", "28Si", "40Ca", "56Ni"}   # the M05 cores in NG L1351's anchor list {4He,12C,16O,28Si,40Ca,48Ca,56Ni,208Pb}


def ladder_tag(core):
    return "OURS-ladder-sph" if core in SPHERICAL else "OURS-ladder-def"
LMAX = 5
GRID = (18.0, 320)                        # M05:1374, Stage 3A radial grid
DA_MAX = 4                                # half of NG L1412's stepping-stone spacing (dA0 <= 8)
# standard spherical filling, (n_r, l, 2j), used only to say which h_rel roots are occupied
FILL = [(0, 0, 1), (0, 1, 3), (0, 1, 1), (0, 2, 5), (1, 0, 1), (0, 2, 3), (0, 3, 7), (1, 1, 3), (0, 3, 5),
        (1, 1, 1), (0, 4, 9)]
SYM = ["n", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K",
       "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "As", "Se", "Br", "Kr"]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def name(z, n):
    return f"{z + n}{SYM[z] if z < len(SYM) else 'Z' + str(z)}"


def peak_rss_mib():
    v = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return round(v / (1024.0 ** 2) if sys.platform == "darwin" else v / 1024.0, 1)


# ------------------------------------------------------------------------------------------------ upstream tiers

def run_m03():
    """M03 main() as a subprocess; A = 2 and A = 3 rows. 3H/3He energies here are pre-LOCV (#103), so only the
    radii are used; the energies come from M04's LOCV thresholds."""
    if sha(M03_PATH) != M03_SHA:
        raise SystemExit("M03 sha256 changed")
    t0 = time.time()
    out = subprocess.run([sys.executable, M03_PATH.name], cwd=M03_PATH.parent, capture_output=True, text=True, check=True).stdout
    rows = {}
    m = re.search(r"E_d=([-+0-9.]+) MeV, r_E=([0-9.]+) fm", out)
    rows[(1, 1)] = (float(m.group(1)), float(m.group(2)))
    for lab, zn in (("3H", (1, 2)), ("3He", (2, 1))):
        m = re.search(rf"{lab}\s+\(\w+\)\s*: E =\s*([-+0-9.]+) MeV.*?r_E = ([0-9.]+) fm", out)
        rows[zn] = (float(m.group(1)), float(m.group(2)))
    return rows, time.time() - t0, out


M04_ROWS = {"4He": (2, 2), "6Li": (3, 3), "7Li": (3, 4), "7Be": (4, 3), "8Be": (4, 4), "9Be": (4, 5),
            "10B": (5, 5), "12C": (6, 6), "13C": (6, 7), "14C": (6, 8), "14N": (7, 7)}


def run_m04(mode):
    """M04 Table 10 (E_0, rE) and its LOCV block thresholds. live: upstream main() with the m04core kernels."""
    t0 = time.time()
    if mode == "live":
        if sha(M04_PATH) != M04_SHA:
            raise SystemExit("M04 sha256 changed")
        text = subprocess.run([sys.executable, str(ROOT / "proto/m04core.ilk/m04core.py"), "replay"],
                              cwd=ROOT, capture_output=True, text=True, check=True).stdout
        src = "live m04core replay"
    else:
        text = M04_RECEIPT.read_text()
        src = str(M04_RECEIPT.relative_to(ROOT))
    rows = {}
    for lab, zn in M04_ROWS.items():
        m = re.search(rf"^\s*{lab} \([^)]*\)\s*\|\s*([-+0-9.]+) /\s*[-+0-9.]+ \|\s*([0-9.]+) /", text, re.M)
        rows[zn] = (float(m.group(1)), float(m.group(2)))
    m = re.search(r"Thresholds: 2H=([-0-9.]+), 3H=([-0-9.]+), 3He=([-0-9.]+)", text)
    thr = {(1, 1): float(m.group(1)), (1, 2): float(m.group(2)), (2, 1): float(m.group(3))}
    return rows, thr, time.time() - t0, src


def load_m05():
    sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
    import m05core
    import m05prep
    m05, eng, ie4 = m05core.setup()                      # sha256-checked upstream 03af72a
    m05core.install(m05)
    return m05, eng, m05core, m05prep


def lam_of(m05, sig):
    return (1.0 - m05.ETA_CAV_PKT * (sig / (1.0 + sig))) ** (-0.5)   # M05:1211


def stage3_rows(m05, eng, core_out):
    """Stage 3A/3B as published (the functions' own returns, printout suppressed)."""
    with contextlib.redirect_stdout(io.StringIO()):
        rows, (de1, de2, _) = m05.run_stage3_particle_hole_and_iron_peak(eng, core_out)
    lab2zn = {"17O  (16O + B_n)": ((8, 9), "16O"), "17F  (16O + B_p)": ((9, 8), "16O"),
              "15N  (16O - B_p)": ((7, 8), "16O"), "15O  (16O - B_n)": ((8, 7), "16O"),
              "41Ca (40Ca + B_n)": ((20, 21), "40Ca"), "41Sc (40Ca + B_p)": ((21, 20), "40Ca"),
              "39K  (40Ca - B_p)": ((19, 20), "40Ca"), "39Ca (40Ca - B_n)": ((20, 19), "40Ca")}
    out = {}
    for sys_s, orb, em, _ex, rr, _note in rows:
        if sys_s in lab2zn:
            zn, core = lab2zn[sys_s]
            out[zn] = {"E": core_out[core][1] + em, "orbital": orb.strip(), "e_qp": em, "r_orb": rr, "core": core}
    e56 = core_out["56Ni"][0]                        # 3B composes on E_C3 of 56Ni (M05:1464), not E_LOCV4
    out[(26, 28)] = {"E": e56 + de1, "orbital": "0f7/2^-2 (B_2p hole)", "core": "56Ni"}
    out[(26, 30)] = {"E": e56 + de1 + de2, "orbital": "+1p3/2^2 (B_2n) on 54Fe", "core": "56Ni"}
    return out


def converged_cores(m05, eng, m05core, m05prep):
    """Variational-scale winners on converged grids (audit receipt), radii re-projected live with rprep + rproj."""
    text = VARIANT.read_text()
    out, chk = {}, {}
    pat = re.compile(r"^\s*(\w+)\s+(.+?)\s+sc=([0-9.]+) grid=(\d+)\s+E_C3=\s*([-0-9.]+) E_LOCV4=\s*([-0-9.]+) "
                     r"rE=([0-9.]+) sig=([0-9.]+)", re.M)
    for m in pat.finditer(text):
        core, arch, sc, ng = m.group(1), m.group(2).strip(), float(m.group(3)), int(m.group(4))
        na = CORES[core][0]
        fn = dict(m05.candidate_architectures(na))[arch]
        centres = fn(sc)
        t0 = time.time()
        cfg = m05prep.radius_prep()(eng, centres)
        rm, w0 = m05.euler_grid_o3(ng, ng, ng)
        n_acc, r_acc, sig_m = m05core.rproj(cfg, cfg, rm, w0)
        r2 = r_acc / n_acc
        re_live = float(np.sqrt(r2 + lam_of(m05, sig_m) * (m05.R2_EP + m05.RE2_N)))
        out[core] = (float(m.group(5)), float(m.group(6)), re_live, float(sig_m))
        chk[core] = {"arch": arch, "sc": sc, "grid": ng, "rE_receipt": float(m.group(7)), "rE_live": re_live,
                     "sig_receipt": float(m.group(8)), "sig_live": float(sig_m), "rproj_s": round(time.time() - t0, 3),
                     "pts": (centres - centres.mean(axis=0)).tolist()}
    return out, chk


# ------------------------------------------------------------------------------------------------ OURS-ladder

def occupancy(z0):
    occ, left = {}, z0
    for nr, l, j2 in FILL:
        k = min(left, j2 + 1)
        if k:
            occ[(nr, l, j2)] = k
        left -= k
    assert left == 0
    return occ


def orb_label(nr, l, j2):
    return f"{nr}{'spdfghi'[l]}{j2}/2"


class Ladder:
    """Anchor (+/-) block energies and radii around one M05 core, with the core's own Stage 3A fields."""

    def __init__(self, m05, eng, core, core_val):
        self.m05, self.eng, self.core = m05, eng, core
        self.na, self.z0 = CORES[core]
        self.a0 = 4 * self.na
        e_c3, self.e_core, self.re_core, self.sig = core_val
        r_m, n_g = GRID
        self.rc = (np.arange(n_g) + 0.5) * (r_m / n_g)
        m_a0 = 2.0 * self.na * (m05.M_P + m05.M_N) + self.e_core            # M05:1385
        self.mu = {"pn": m05.M_N * m_a0 / (m05.M_N + m_a0), "pp": m05.M_P * m_a0 / (m05.M_P + m_a0),
                   "hn": m05.M_N * (m_a0 - m05.M_N) / m_a0, "hp": m05.M_P * (m_a0 - m05.M_P) / m_a0}
        self.lam = lam_of(m05, self.sig)
        self.r2c = self.re_core ** 2 - self.lam * (m05.R2_EP + m05.RE2_N)   # point ms radius (M05:1212 inverted)
        self.occ = occupancy(self.z0)
        self.fields = {}
        self.slots = {}
        self._pair = {}
        for q in ("n", "p"):
            self.fields[(q, 0, 0)] = m05.build_core_quasiparticle_fields(eng, self.rc, self.na, 0.0, q == "p")
            self.slots[q] = self._levels(q)

    def field(self, q, dz, dn):
        key = (q, dz, dn)
        if key not in self.fields:   # residual spectator core, as Stage 3B (M05:1474-1479)
            self.fields[key] = self.m05.build_core_quasiparticle_fields(
                self.eng, self.rc, self.na, 0.0, q == "p", z_core=self.z0 + dz, n_core=self.z0 + dn)
        return self.fields[key]

    def _levels(self, q):
        v_part, v_hole, vcp, vch, sg, dl = self.fields[(q, 0, 0)]
        solve = self.m05.solve_quasiparticle_sturm_liouville
        part, hole = [], []
        for l in range(LMAX + 1):
            for j2 in ((2 * l + 1, 2 * l - 1) if l else (1,)):
                cap = j2 + 1
                filled = [nr for (nr, ll, jj) in self.occ if ll == l and jj == j2]
                nr0 = 0
                while self.occ.get((nr0, l, j2), 0) == cap:
                    nr0 += 1
                for nr in (nr0, nr0 + 1):
                    free = cap - self.occ.get((nr, l, j2), 0)
                    e, r = solve(self.rc, self.mu["p" + q], l, j2 / 2.0, nr, v_part, vcp, sg, dl)
                    part.append({"orb": orb_label(nr, l, j2), "eps": e, "r": r, "free": free})
                for nr in filled:
                    e, r = solve(self.rc, self.mu["h" + q], l, j2 / 2.0, nr, v_hole, vch, sg, dl)
                    hole.append({"orb": orb_label(nr, l, j2), "eps": e, "r": r, "free": self.occ[(nr, l, j2)]})
        part.sort(key=lambda s: s["eps"])
        hole.sort(key=lambda s: -s["eps"])
        return {"part": part, "hole": hole}

    def fill(self, q, k, kind):
        out = []
        for s in self.slots[q][kind]:
            take = min(s["free"], k - len(out))
            out += [s] * take
            if len(out) == k:
                break
        return out

    def pair_eos(self, kind, sig):
        key = (kind, round(float(sig), 9))
        if key not in self._pair:
            if kind == "d":
                self._pair[key] = self.eng.quasideuteron_eos(sig)[0]
            else:
                self._pair[key] = self.eng.singlet_pair_eos(sig, kind == "2p")[0]
        return self._pair[key]

    def route(self, dz, dn):
        """E and rE of (Z0+dz, N0+dn), dz and dn of one sign; blocks: like pairs first, a leftover p+n is d."""
        m05 = self.m05
        hole = dz < 0 or dn < 0
        kind = "hole" if hole else "part"
        kp, kn = abs(dz), abs(dn)
        ps, ns = self.fill("p", kp, kind), self.fill("n", kn, kind)
        if len(ps) < kp or len(ns) < kn:
            return None
        sign = -1.0 if hole else 1.0
        e = sign * (sum(s["eps"] for s in ps) + sum(s["eps"] for s in ns))
        fz, fn = (dz, dn) if hole else (0, 0)          # pair wakes: residual core for holes, core for particles
        sg = {q: self.field(q, fz, fn)[4] for q in ("p", "n")}
        blocks = []
        for q, lst in (("p", ps), ("n", ns)):
            for i in range(0, len(lst) - 1, 2):
                rbar = 0.5 * (lst[i]["r"] + lst[i + 1]["r"])
                s = float(np.interp(rbar, self.rc, sg[q]))
                ei = self.pair_eos("2" + q, s)
                e += sign * ei
                blocks.append(f"2{q}({lst[i]['orb']}) S={s:.3f} E_int={ei:+.3f}")
        if kp % 2 and kn % 2:
            sp = float(np.interp(ps[-1]["r"], self.rc, sg["p"]))
            sn = float(np.interp(ns[-1]["r"], self.rc, sg["n"]))
            ei = self.pair_eos("d", 0.5 * (sp + sn))
            e += sign * ei
            blocks.append(f"d({ps[-1]['orb']},{ns[-1]['orb']}) S={0.5 * (sp + sn):.3f} E_int={ei:+.3f}")
        for q, lst in (("p", ps), ("n", ns)):
            if len(lst) % 2 and not (kp % 2 and kn % 2):
                blocks.append(f"{q}({lst[-1]['orb']}) eps={lst[-1]['eps']:+.3f}")
        z, n = self.z0 + dz, self.z0 + dn
        a = z + n
        if hole:   # remove the hole orbitals' share; recoil is second order and left out
            rp2 = (self.z0 * self.r2c - sum(s["r"] ** 2 for s in ps)) / z
        else:      # valence relative to the core, CM recoil (independent valence coordinates)
            s2 = sum(s["r"] ** 2 for s in ps + ns)
            rp2 = (self.z0 * (self.r2c + s2 / a ** 2) + sum(s["r"] ** 2 * (1 - 2.0 / a) + s2 / a ** 2 for s in ps)) / z
        re2 = rp2 + self.lam * (m05.R2_EP + (n / z) * m05.RE2_N)            # NG eq. 128 with M05's lambda
        unbound = [s["orb"] for s in (ps + ns) if (not hole and s["eps"] > 0)]
        return {"E": self.e_core + e, "rE": float(np.sqrt(re2)), "core": self.core, "dz": dz, "dn": dn,
                "blocks": blocks, "unbound_levels": unbound}

    def routes(self):
        out = {}
        for dz in range(-DA_MAX, DA_MAX + 1):
            for dn in range(-DA_MAX, DA_MAX + 1):
                if (dz, dn) == (0, 0) or dz * dn < 0 or abs(dz) + abs(dn) > DA_MAX:
                    continue
                if abs(dz) == 2 and abs(dn) == 2:            # the alpha block: the adjacent core itself
                    continue
                r = self.route(dz, dn)
                if r is not None:
                    out[(self.z0 + dz, self.z0 + dn)] = r
        return out


def ladder_all(m05, eng, core_out, winners=None):
    """Routes from every core. winners: {N_alpha: centred pts} to install as polyhedron_alpha's cache first."""
    if winners:
        for na, pts in winners.items():
            m05._TOURNAMENT_WINNERS[na] = np.asarray(pts, dtype=float)
    cells, levels = {}, {}
    for core in CORES:
        lad = Ladder(m05, eng, core, core_out[core])
        levels[core] = {q: {k: [{kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in s.items()}
                                for s in lad.slots[q][k][:6]] for k in ("part", "hole")} for q in ("n", "p")}
        for zn, r in lad.routes().items():
            cells.setdefault(zn, []).append(r)
    return cells, levels


# ------------------------------------------------------------------------------------------------ assembly

def custody_sets():
    spec = importlib.util.spec_from_file_location("lockbox", ROOT / "nuclear/gap-loop/lockbox.py")
    lb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lb)
    box = set()
    for cid in lb.lockbox():         # card ids only; no measured value is read here
        p = cid.split("-")
        if p[0] == "nuc" and len(p) == 3:
            box.add((int(p[1]), int(p[2])))
    return box


def universe():
    cells = {}
    with open(CENSUS, newline="") as f:
        for r in csv.DictReader(f):            # Z and A only
            z, a = int(r["Z"]), int(r["A"])
            cells[(z, a - z)] = r["nuclide"]
    return cells


def dist(r):
    return abs(r["dz"]) + abs(r["dn"])


def pick(routes):
    """#105: the nearest 0+ anchor, the channel chosen variationally. At equal distance an anchor NG L1351 names
    wins (this reproduces his own 3B choice of 56Ni over 52Fe for 54Fe), then the lower energy. Lowest E over all
    anchors would pick whichever core M05 overbinds most (52Fe is -57 MeV off its literal).
    Returns the route and the energy spread over every route that reaches the cell (a free consistency check:
    NG L1368's alpha-complement duality says the routes should agree)."""
    best = min(routes, key=lambda r: (dist(r), r["core"] not in NG_ANCHORS, r["E"]))
    es = [r["E"] for r in routes]
    return best, (max(es) - min(es)) if len(es) > 1 else None


def same_route(routes, best):
    for r in routes or []:
        if (r["core"], r["dz"], r["dn"]) == (best["core"], best["dz"], best["dn"]):
            return r
    return None


def nearest_core_note(z, n):
    d = min((abs(z - z0) + abs(n - z0), c) for c, (_, z0) in CORES.items())
    return d


def build(args):
    t_all = time.time()
    timing = {}
    m03, timing["m03_s"], _ = run_m03()
    m04, thr, timing["m04_s"], m04_src = run_m04(args.m04)

    t0 = time.time()
    m05, eng, m05core, m05prep = load_m05()
    timing["m05_engine_s"] = round(time.time() - t0, 2)
    t0 = time.time()
    with contextlib.redirect_stdout(io.StringIO()):
        core1 = m05.run_stage2_macro_cores(eng)
    win1 = {na: m05._TOURNAMENT_WINNERS[na].copy() for na in m05._TOURNAMENT_WINNERS}
    timing["m05_stage2A_author_grid_s"] = round(time.time() - t0, 2)
    t0 = time.time()
    s3_1 = stage3_rows(m05, eng, core1)
    timing["m05_stage3_s"] = round(time.time() - t0, 2)
    t0 = time.time()
    lad1, lev1 = ladder_all(m05, eng, core1)
    timing["ladder_author_cores_s"] = round(time.time() - t0, 2)

    t0 = time.time()
    core2, chk2 = converged_cores(m05, eng, m05core, m05prep)
    timing["converged_cores_rproj_s"] = round(time.time() - t0, 2)
    win2 = {CORES[c][0]: chk2[c]["pts"] for c in chk2}
    for na in win2:
        m05._TOURNAMENT_WINNERS[na] = np.asarray(win2[na])
    t0 = time.time()
    s3_2 = stage3_rows(m05, eng, core2)
    lad2, _ = ladder_all(m05, eng, core2, win2)
    timing["converged_stage3_and_ladder_s"] = round(time.time() - t0, 2)
    for na, pts in win1.items():                    # restore
        m05._TOURNAMENT_WINNERS[na] = pts

    lockbox = custody_sets()
    uni = universe()
    rows, cross = [], []
    for (z, n), nuc in sorted(uni.items()):
        row = {"Z": z, "N": n, "A": z + n, "nuclide": nuc, "custody": "", "E_MeV": "", "E_tag": "EMPTY", "E_src": "",
               "rE_fm": "", "rE_tag": "EMPTY", "rE_src": "", "E_ref_MeV": "", "rE_ref_fm": "", "ref_tag": "",
               "n_routes": "", "E_route_spread_MeV": "", "next": "", "notes": ""}
        if (z, n) in lockbox:
            row["custody"] = "lockbox"
        if (z, n) in FORECAST:
            row["custody"] = "forecast-target"
            row["E_tag"] = row["rE_tag"] = "WITHHELD"
            row["notes"] = "pending forecast target: no value emitted"
            rows.append(row)
            continue
        notes = []
        # --- upstream exact
        if (z, n) in ((1, 1), (1, 2), (2, 1)):
            if (z, n) == (1, 1):
                row["E_MeV"], row["E_src"] = m03[(1, 1)][0], "M03 A=2 bound state"
                notes.append("E_d is the A=2 calibration input of G_S (NG L807), not a prediction; "
                             f"M04's LOCV threshold is {thr[(1, 1)]:+.3f}")
            else:
                row["E_MeV"], row["E_src"] = thr[(z, n)], "M04 LOCV block threshold (#103: authoritative)"
                notes.append(f"M03 pre-LOCV E = {m03[(z, n)][0]:+.3f}")
            row["E_tag"] = "UPSTREAM-EXACT"
            row["rE_fm"], row["rE_tag"], row["rE_src"] = m03[(z, n)][1], "UPSTREAM-EXACT", "M03"
            if (z, n) != (1, 1):
                notes.append("radius from M03's pre-LOCV A=3 solution (#103: M03 lags NG V3.4)")
            row["next"] = "LOCV A=3 wavefunctions exportable from M04 (#112) for an LOCV radius"
        elif (z, n) in m04:
            e, r = m04[(z, n)]
            row.update(E_MeV=e, E_tag="UPSTREAM-EXACT", E_src="M04 Table 10", rE_fm=r, rE_tag="UPSTREAM-EXACT",
                       rE_src="M04 Table 10",
                       next="M04 quadrature convergence (Euler/K grids) unaudited for these rows")
            if (z, n) == (2, 2):
                row["E_src"] = row["rE_src"] = "M04 Table 10 = M05 Stage 1 (-28.243249, 1.690)"
        elif nuc_core(z, n):
            c = nuc_core(z, n)
            row.update(E_MeV=core1[c][1], E_tag="UPSTREAM-EXACT", E_src=f"M05 Stage 2A E_LOCV4 ({c})",
                       rE_fm=core1[c][2], rE_tag="UPSTREAM-EXACT", rE_src="M05 Stage 2A",
                       E_ref_MeV=core2[c][1], rE_ref_fm=core2[c][2], ref_tag="UPSTREAM-CONVERGED",
                       next="free alpha-centre shape search (OURS, v3 rule) / Binyamin's Eq.(77) push")
            notes.append(f"E_C3 {core1[c][0]:+.3f}; converged: arch {chk2[c]['arch']} sc {chk2[c]['sc']} "
                         f"grid {chk2[c]['grid']}")
        elif (z, n) in s3_1:
            s = s3_1[(z, n)]
            row.update(E_MeV=s["E"], E_tag="UPSTREAM-EXACT",
                       E_src=f"M05 Stage 3{'B' if (z, n) in ((26, 28), (26, 30)) else 'A'}: {s['core']} {s['orbital']}",
                       E_ref_MeV=s3_2[(z, n)]["E"], ref_tag="UPSTREAM-CONVERGED",
                       next="Stage 3 on converged cores (given as ref); then the h_rel lowest root (#108)")
            if "e_qp" in s:
                notes.append(f"E = E_LOCV4({s['core']}) + printed {s['e_qp']:+.3f} (the 3B composition); "
                             f"orbital rms {s['r_orb']:.2f} fm is not a charge radius")
            else:
                notes.append("3B composes on E_C3(56Ni) (M05:1464)")
        # --- ours
        routes = lad1.get((z, n))
        best = ref = None
        if routes:
            best, spread = pick(routes)
            ref = same_route(lad2.get((z, n)), best)
            row.update(n_routes=len(routes), E_route_spread_MeV="" if spread is None else round(spread, 3))
        if routes and row["E_tag"] == "EMPTY":
            row.update(E_MeV=best["E"], E_tag=ladder_tag(best["core"]), E_src=route_src(best))
            if ref:
                row["E_ref_MeV"], row["ref_tag"] = ref["E"], ladder_tag(best["core"]) + "@converged-core"
            row["next"] = ("ladder on the converged core (given as ref); then 3B-style stepwise spectator refold "
                           "and block-block residuals")
            if best["unbound_levels"]:
                notes.append("box-discretised unbound level(s): " + ",".join(best["unbound_levels"]))
            if best["core"] not in SPHERICAL:
                notes.append(f"{best['core']} is deformed: spherical-averaged fields (#108: needs Nilsson/K)")
        if routes and row["rE_tag"] == "EMPTY":
            row.update(rE_fm=best["rE"], rE_tag=ladder_tag(best["core"]), rE_src=route_src(best),
                       rE_ref_fm=ref["rE"] if ref else "")
            if row["ref_tag"] == "UPSTREAM-CONVERGED":
                row["ref_tag"] = "UPSTREAM-CONVERGED (E); OURS-ladder@converged-core (rE)"
        if (z, n) in s3_1 and routes:
            notes.append(f"OURS-ladder (#108 lowest root) gives E {best['E']:+.3f} via {route_src(best)}")
        if routes and row["E_tag"] == "UPSTREAM-EXACT":
            cross.append({"cell": name(z, n), "upstream_E": float(row["E_MeV"]), "upstream_src": row["E_src"],
                          "ladder_E": best["E"], "ladder_route": route_src(best),
                          "dE": best["E"] - float(row["E_MeV"]),
                          "upstream_rE": row["rE_fm"] if row["rE_tag"] == "UPSTREAM-EXACT" else None,
                          "ladder_rE": best["rE"]})
        if row["E_tag"] == "EMPTY" and row["rE_tag"] == "EMPTY":
            row["next"] = empty_handle(z, n)
        row["notes"] = "; ".join(notes)
        for k in ("E_MeV", "rE_fm", "E_ref_MeV", "rE_ref_fm"):
            if row[k] != "":
                row[k] = round(float(row[k]), 4)
        rows.append(row)

    timing["total_s"] = round(time.time() - t_all, 2)
    counts = {}
    for r in rows:
        for obs in ("E", "rE"):
            k = f"{obs}:{r[obs + '_tag']}"
            counts[k] = counts.get(k, 0) + 1
    counts_lockbox = sum(1 for r in rows if r["custody"] == "lockbox" and r["E_tag"] not in ("EMPTY", "WITHHELD"))
    out_dir = Path(args.out) if args.out else HERE
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / CSV_OUT.name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    import scipy
    receipt = {
        "env": {"host": socket.gethostname(), "platform": platform.platform(), "python": platform.python_version(),
                "numpy": np.__version__, "scipy": scipy.__version__, "cpu_count": os.cpu_count(),
                "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "m05_sha256": sha(M05_PATH), "m04_sha256": sha(M04_PATH),
                "m03_sha256": sha(M03_PATH), "amt_chart_sha256": sha(__file__), "m04_source": m04_src,
                "m05core_tier": os.environ.get("M05CORE_TIER", "auto"), "peak_rss_mib": peak_rss_mib()},
        "timing": timing, "cells": len(rows), "counts": counts, "lockbox_cells_with_value": counts_lockbox,
        "route_spread": spread_summary(rows), "cross_tier": cross,
        "author_cores": {c: dict(zip(("E_C3", "E_LOCV4", "rE", "sig"), map(float, v))) for c, v in core1.items()},
        "converged_cores": {c: {k: v for k, v in chk2[c].items() if k != "pts"} | {
            "E_C3": core2[c][0], "E_LOCV4": core2[c][1]} for c in chk2},
        "ladder_levels_author_cores": levels_json(lev1),
        "routes_author_cores": {f"{z},{n}": [{k: v for k, v in r.items()} for r in rs]
                                for (z, n), rs in sorted(lad1.items())},
    }
    with open(out_dir / JSON_OUT.name, "w") as f:
        json.dump(receipt, f, indent=1)
    print(json.dumps({"timing": timing, "counts": counts, "lockbox_cells_with_value": counts_lockbox}, indent=1))


def levels_json(lev):
    return lev


def spread_summary(rows):
    sp = [float(r["E_route_spread_MeV"]) for r in rows if r["E_tag"].startswith("OURS-ladder") and r["E_route_spread_MeV"] != ""]
    one = sum(1 for r in rows if r["E_tag"].startswith("OURS-ladder") and r["E_route_spread_MeV"] == "")
    if not sp:
        return {}
    sp = np.array(sp)
    return {"cells_multi_route": int(sp.size), "cells_single_route": one, "median_MeV": round(float(np.median(sp)), 3),
            "q90_MeV": round(float(np.quantile(sp, 0.9)), 3), "max_MeV": round(float(sp.max()), 3)}


def nuc_core(z, n):
    for c, (_, z0) in CORES.items():
        if (z, n) == (z0, z0):
            return c
    return None


def route_src(r):
    sgn = lambda v: f"{v:+d}"  # noqa: E731
    return f"{r['core']} (dZ{sgn(r['dz'])},dN{sgn(r['dn'])}): " + " + ".join(r["blocks"])


def empty_handle(z, n):
    if z + n <= 1:
        return "nucleon: M01 domain, not a nucleus"
    if z + n <= 14:
        return "M04 GCM needs a hand-built cluster configuration for this (Z,N) (Z<=7 engine)"
    d = nearest_core_note(z, n)
    return (f"nearest computed anchor is {d[1]} at |dZ|+|dN|={d[0]} > {DA_MAX}: needs a new 0+ anchor "
            "(M05 Stage 2 for N=Z; #105 Slater for N!=Z, which failed its forecast)")


# ------------------------------------------------------------------------------------------------ lookup / compare

def read_chart():
    with open(CSV_OUT, newline="") as f:
        return list(csv.DictReader(f))


def lookup(z, n):
    for r in read_chart():
        if int(r["Z"]) == z and int(r["N"]) == n:
            for k, v in r.items():
                if v != "":
                    print(f"{k:20s} {v}")
            return
    print(f"({z},{n}) not in the census")


def compare():
    """Model radius - dev.csv radius, folds >= 0 only; fold -1 rows are skipped unread and never printed."""
    chart = {(int(r["Z"]), int(r["N"])): r for r in read_chart()}
    rows = []
    with open(DEV, newline="") as f:
        for r in csv.DictReader(f):
            if int(r["fold"]) < 0:
                continue
            c = chart.get((int(r["Z"]), int(r["N"])))
            if c and c["rE_fm"] and c["custody"] == "":
                rows.append({"Z": int(r["Z"]), "N": int(r["N"]), "fold": int(r["fold"]), "tag": c["rE_tag"],
                             "model": float(c["rE_fm"]), "ref_model": float(c["rE_ref_fm"]) if c["rE_ref_fm"] else None,
                             "meas": float(r["r_fm"]), "src": c["rE_src"]})
    out = {}
    for tag in sorted({r["tag"] for r in rows}):
        d = np.array([r["model"] - r["meas"] for r in rows if r["tag"] == tag])
        d2 = np.array([r["ref_model"] - r["meas"] for r in rows if r["tag"] == tag and r["ref_model"] is not None])
        out[tag] = {"n": int(d.size), "mean_fm": round(float(d.mean()), 4), "rms_fm": round(float(np.sqrt((d ** 2).mean())), 4),
                    "max_abs_fm": round(float(np.abs(d).max()), 4)}
        if d2.size:
            out[tag]["ref_n"] = int(d2.size)
            out[tag]["ref_mean_fm"] = round(float(d2.mean()), 4)
            out[tag]["ref_rms_fm"] = round(float(np.sqrt((d2 ** 2).mean())), 4)
    res = {"source": "nuclear/anytime/dev.csv folds 0..4 (fold -1 skipped unread)", "by_tag": out,
           "rows": sorted(rows, key=lambda r: (r["Z"], r["N"]))}
    path = HERE / "amt_chart_compare.json"
    path.write_text(json.dumps(res, indent=1))
    print(json.dumps(out, indent=1))
    for r in res["rows"]:
        print(f"{r['Z']:3d} {r['N']:3d} fold {r['fold']}  model {r['model']:.3f}  meas {r['meas']:.4f}  "
              f"d {r['model'] - r['meas']:+.3f}  {r['src'][:60]}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--m04", choices=("live", "receipt"), default="live")
    b.add_argument("--out")
    lk = sub.add_parser("lookup")
    lk.add_argument("z", type=int)
    lk.add_argument("n", type=int)
    sub.add_parser("compare")
    a = ap.parse_args()
    if a.cmd == "build":
        build(a)
    elif a.cmd == "lookup":
        lookup(a.z, a.n)
    else:
        compare()


if __name__ == "__main__":
    main()
