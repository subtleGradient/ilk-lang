"""Build data/shapes.json: a small 3D shape per nucleus, derived from continuum (AMT) mechanics, with an honest tier.

    uv run --no-project --with numpy python proto/clebsch/wallchart/build_shapes.py     # ~2 s, light; fine on gold

The tier definitions, tolerances and source list are in README.md#nucleus-shapes and are repeated in the output.
Sources, all read, none recomputed:

- lane/nuclear (read with `git show lane/nuclear:<path>`, commit recorded in the output):
  * alpha-shape-gen v4 checkpoints (4-10 alpha), v3 seeds (13, 14 alpha): free-shape searches of M05's E_LOCV4.
  * M05 tournament candidates (`candidate_architectures`, pinned 03af72a file via commit 86e671b), at the
    printed and the audit's converged scales (m05-final-audit.md section 3).
  * anytime/amt_chart.csv: M03/M04/M05 ground states and the OURS ladder (core +- small blocks).
- this worktree: nuclear/cards/data (nuclides.csv radii, ENSDF levels/gammas/moments), the frozen
  lockbox.py/holdout.py split (the judge's own modules), and the clebsch knot runs (proto/clebsch/runs).

Custody: measured values are read only for `dev` cells. Lockbox and holdout cells get no check at all, so
their tier is capped at `estimate`, and no measured-only shape is drawn for them.
"""
import ast
import csv
import gzip
import hashlib
import importlib.util
import json
import math
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / "data" / "shapes.json"
LANE = "lane/nuclear"
M05_COMMIT = "86e671b"   # lane/nuclear commit holding the 03af72a subtree of trefoil_05
M05_PATH = "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"
M05_SHA = "f49585c12193a5d1c3b29949edcc0bf976c6e8d425407f8e97ee23587b0b94ff"
RES = "nuclear/theory/results"
ALPHA_WIDTH = 1.43        # M05 global alpha width b_w (fm), m05-final-audit section 3
R_ALPHA = 1.690           # M05 Stage 1 / M04 4He charge radius (fm), amt_chart.csv
CLEBSCH_RUN = "20261208-011343"   # zeta=0.04, Lagrangian form, A <= 8, N=72 (README finding 2)

# ---- tolerances (README: chosen after the M05 audit's radius table was public; not a blind test)
TOL = {
    "radius_rel": 0.03,          # |r_model/r_meas - 1| <= 3 %
    "beta2_ln": math.log(1.5),   # |ln(beta2_model/beta2_meas)| <= ln 1.5 (cluster-rotor prereg threshold)
    "route_spread_MeV": 1.0,     # ladder routes disagreeing by more than this are rough
    "gamma_sign_band_deg": 10.0, # model gamma within 30 +- this: sign of deformation is not defined, no sign check
    "beta2_spherical": 0.02,     # model |beta2| below this counts as spherical
}
TIERS = {
    "confirmed": "restart-confirmed model shape (or unique by construction) on a dev cell whose charge radius and "
                 "every measured deformation observable (size from B(E2), sign from Q) match within tolerance",
    "estimate": "model shape exists and is internally confirmed (restart-confirmed search, or Binyamin's published "
                "core plus a converged upstream orbital), but it is not checked (no data, or custody withholds it) "
                "or the check is mixed",
    "rough": "OURS extension (ladder blocks), an unconfirmed single basin, a hand-picked or folded representative "
             "geometry, a route spread > 1 MeV, a model shape that fails its check, or a shape inferred only from "
             "measured deformation with no continuum geometry",
    "unknown": "nothing defensible; the card has no entry in `shapes`",
}
BADGE = {"confirmed": "✓", "estimate": "⚠", "rough": "⚠", "unknown": "?"}


# ------------------------------------------------------------------------------------------------ sources

def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True).stdout


def lane(path):
    return git("show", f"{LANE}:{path}").decode()


def lane_json(path):
    return json.loads(lane(path))


def lane_jsonl(path):
    return [json.loads(l) for l in lane(path).splitlines() if l.strip()]


def load_module(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def m05_candidates():
    """`candidate_architectures` lifted out of the pinned M05 file by AST, so nothing heavy is imported."""
    src = git("show", f"{M05_COMMIT}:{M05_PATH}")
    assert hashlib.sha256(src).hexdigest() == M05_SHA, "M05 pin changed"
    tree = ast.parse(src)
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "candidate_architectures")
    ns = {"np": np}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "m05", "exec"), ns)
    return ns["candidate_architectures"]


def card(z, n):
    return f"nuc-{z}-{n}"


# ------------------------------------------------------------------------------------------------ geometry

def principal(points):
    """Centre on the charge centroid and rotate into the quadrupole principal frame (z = symmetry axis)."""
    p = np.asarray(points, float)
    p = p - p.mean(axis=0)
    r2 = (p ** 2).sum(axis=1)
    q = 2.0 * (3.0 * np.einsum("ai,aj->ij", p, p) - np.eye(3) * r2.sum())   # charge 2 per alpha, e fm^2
    w, v = np.linalg.eigh(q)                 # ascending
    q0 = math.sqrt(2.0 / 3.0 * float((w * w).sum()))
    # Bohr convention: largest eigenvalue = Q0 cos(gamma), gamma in [0, 60] deg
    gamma = math.degrees(math.acos(max(-1.0, min(1.0, w[2] / q0)))) if q0 > 1e-9 else 0.0
    # draw with z on the distinct axis: the long axis when prolate-like, the short one when oblate-like
    rot = v[:, [0, 1, 2]] if gamma <= 30 else v[:, [1, 2, 0]]
    if np.linalg.det(rot) < 0:
        rot[:, 0] *= -1
    p = p @ rot
    return p, q0, gamma


def beta2_from_q0(q0, z, a):
    return math.sqrt(5 * math.pi) * q0 / (3 * z * (1.2 * a ** (1 / 3)) ** 2)


def cluster_geom(points, z, a, width=ALPHA_WIDTH, blocks=None, units="fm"):
    p, q0, gamma = principal(points)
    b2 = beta2_from_q0(q0, z, a) if z else 0.0
    g = {"kind": "clusters", "centres": [[round(float(c), 4) for c in row] for row in p], "width_fm": width,
         "units": units, "beta2": round(b2, 4), "gamma_deg": round(gamma, 2) if b2 > TOL["beta2_spherical"] else None,
         "q0_efm2": round(q0, 3)}
    if blocks:
        g["blocks"] = blocks
    return g


# ------------------------------------------------------------------------------------------------ measured (dev only)

class Measured:
    def __init__(self):
        lockbox = load_module("nuclear/gap-loop/lockbox.py", "lockbox").lockbox()
        holdout = load_module("nuclear/gap-loop/holdout.py", "holdout")
        self.split = lambda cid: "lockbox" if cid in lockbox else holdout.side(cid)
        self.rows = {}
        with open(ROOT / "nuclear/cards/data/measured/nuclides.csv", newline="") as f:
            for r in csv.DictReader(f):
                if r["kind"] == "ground":
                    self.rows[r["card_id"]] = r
        self._lv = {}
        with gzip.open(ROOT / "nuclear/cards/data/ensdf/levels.csv.gz", "rt", newline="") as f:
            for r in csv.DictReader(f):
                if r["jp"] == "2+" and r["jp_order"] == "1":
                    self._lv[r["gs_card_id"]] = r
                if r["level_idx"] == "0" and r["quadrupole_moment_b"]:
                    self._lv[r["gs_card_id"] + "#gsQ"] = r
        self._be2 = {}
        with gzip.open(ROOT / "nuclear/cards/data/ensdf/gammas.csv.gz", "rt", newline="") as f:
            for r in csv.DictReader(f):
                lv = self._lv.get(r["gs_card_id"])
                if lv and r["start_card_id"] == lv["card_id"] and r["end_level_idx"] == "0" and r["b_e2_wu"]:
                    self._be2[r["gs_card_id"]] = float(r["b_e2_wu"])

    def custody(self, cid):
        return self.split(cid)

    def _dev(self, cid):
        return self.split(cid) == "dev"

    def radius(self, cid):
        if not self._dev(cid):
            return None
        r = self.rows.get(cid, {}).get("charge_radius_fm")
        return float(r) if r else None

    def deformation(self, cid, z, a):
        """{'beta2_abs': from B(E2; 2+1 -> 0+), 'sign': +1 prolate / -1 oblate from Q} for a dev cell, or None."""
        if not self._dev(cid) or z == 0 or z % 2 or (a - z) % 2:
            return None                 # the 2+1 -> 0+ rotor reading only holds for even-even nuclei
        out = {}
        if cid in self._be2:            # even-even first 2+
            b_dn = self._be2[cid] * 0.05940 * a ** (4 / 3)            # W.u. -> e^2 fm^4
            out["BE2_down_e2fm4"] = round(b_dn, 3)
            out["beta2_abs"] = 4 * math.pi / (3 * z * (1.2 * a ** (1 / 3)) ** 2) * math.sqrt(5 * b_dn)  # Raman
        lv = self._lv.get(cid)
        if lv and lv["quadrupole_moment_b"]:
            qs = float(lv["quadrupole_moment_b"]) * 100
            out["Qs_2plus_efm2"] = qs
            out["sign"] = -1 if qs > 0 else 1                           # Q0 = -(7/2) Qs for K = 0
        return out or None

    def gs_quadrupole(self, cid):
        if not self._dev(cid):
            return None
        lv = self._lv.get(cid + "#gsQ")
        return lv


def spin(jp):
    s = jp.strip("()").rstrip("+-").split(",")[0].strip("()")
    try:
        num, den = (s.split("/") + ["1"])[:2]
        return float(num) / float(den)
    except ValueError:
        return None


# ------------------------------------------------------------------------------------------------ checks and tiers

def checks_for(meas, cid, z, a, r_model, geom):
    custody = meas.custody(cid)
    if custody != "dev":
        return [{"kind": "withheld", "custody": custody, "note": "no measured value read for this card"}]
    out = []
    r_meas = meas.radius(cid)
    if r_model is not None and r_meas is not None:
        rel = r_model / r_meas - 1
        out.append({"kind": "charge_radius", "model_fm": round(r_model, 4), "measured_fm": r_meas,
                    "rel": round(rel, 4), "tol_rel": TOL["radius_rel"],
                    "pass": abs(rel) <= TOL["radius_rel"]})
    d = meas.deformation(cid, z, a)
    if d and geom and geom.get("kind") == "clusters" and "core" not in geom:
        b_model = geom["beta2"]
        if "beta2_abs" in d:
            if b_model <= TOL["beta2_spherical"]:
                ok, lr = False, None
            else:
                lr = math.log(b_model / d["beta2_abs"])
                ok = abs(lr) <= TOL["beta2_ln"]
            out.append({"kind": "beta2_size", "model": b_model, "measured_abs": round(d["beta2_abs"], 4),
                        "from": f"B(E2;2+1->0+) = {d['BE2_down_e2fm4']} e2fm4 (ENSDF), Raman convention",
                        "ln_ratio": None if lr is None else round(lr, 3), "tol_ln": round(TOL["beta2_ln"], 3),
                        "pass": ok,
                        "note": "model is static-spherical; measured strength is vibrational or dynamic"
                        if b_model <= TOL["beta2_spherical"] else None})
        if "sign" in d and geom.get("gamma_deg") is not None \
                and abs(geom["gamma_deg"] - 30) > TOL["gamma_sign_band_deg"]:
            ms = 1 if geom["gamma_deg"] < 30 else -1
            out.append({"kind": "deformation_sign", "model": "prolate" if ms > 0 else "oblate",
                        "measured": "prolate" if d["sign"] > 0 else "oblate",
                        "from": f"Q(2+1) = {d['Qs_2plus_efm2']:+.1f} e fm2 (ENSDF), K=0 rotor", "pass": ms == d["sign"]})
    for c in out:
        if c.get("note") is None:
            c.pop("note", None)
    return out


def verdict(checks):
    real = [c for c in checks if "pass" in c]
    if not real:
        return "none"
    if all(c["pass"] for c in real):
        return "pass"
    if not any(c["pass"] for c in real):
        return "fail"
    return "mixed"


def tier_for(base, checks, geom):
    """base: 'confirmable' (restart-confirmed or unique), 'internal' (estimate at best), or 'rough'."""
    v = verdict(checks)
    if base == "rough":
        return "rough", v
    if v == "fail":
        return "rough", v
    if base == "confirmable" and v == "pass":
        kinds = {c["kind"] for c in checks}
        spherical = geom.get("beta2", 0) <= TOL["beta2_spherical"]
        if "charge_radius" in kinds and (spherical or kinds & {"beta2_size", "deformation_sign"}):
            return "confirmed", v
    return "estimate", v


# ------------------------------------------------------------------------------------------------ model sources

V4 = {4: "oxygen", 5: "neon", 6: "magnesium", 7: "silicon", 8: "sulfur", 9: "argon", 10: "calcium"}
V3 = {13: "iron", 14: "nickel"}
# m05-final-audit.md section 3: printed winners (author grid) and the variational winners (converged grid).
M05 = {
    4: ("T_d Tetrahedron", 1.60, -132.42, 2.558, "T_d Tetrahedron", 1.60, -132.43, 2.558),
    5: ("C_3v Stretched Pin (4a+a)", 1.70, -162.80, 3.011, "C_3v Stretched Pin (4a+a)", 1.45, -161.81, 2.822),
    6: ("D_2h Prolate Bitetrahedron", 1.98, -191.24, 2.946, "D_2h Prolate Bitetrahedron", 1.90, -187.31, 2.907),
    7: ("D_5h Pentagonal Bipyramid", 2.35, -223.48, 3.218, "C_3v Capped Octahedron", 2.10, -228.81, 3.023),
    8: ("D_2d Bisdisphenoid", 2.05, -278.15, 3.120, "D_2d Bisdisphenoid", 1.90, -272.50, 3.034),
    9: ("D_3h Tricapped Prism", 2.18, -321.18, 3.325, "D_3h Tricapped Prism", 1.78, -323.98, 3.055),
    10: ("D_4d Bicapped Antiprism", 2.32, -355.83, 3.366, "D_4d Bicapped Antiprism", 2.07, -341.99, 3.213),
    13: ("I_h Icosahedral 1a+12a", 2.55, -504.81, 3.648, "I_h Icosahedral 1a+12a", 2.20, -500.62, 3.403),
    14: ("O_h FCC Cage (6a+8a)", 2.68, -521.17, 3.734, "O_h FCC Cage (6a+8a)", 2.38, -525.96, 3.516),
}
AUDIT = f"{RES}/m05-final-audit.md#3-variational-check"


def m05_alternatives(na, cands):
    z = 2 * na
    arch = dict(cands(na))
    p_name, p_s, p_e, p_r, c_name, c_s, c_e, c_r = M05[na]
    alts = []
    for label, name, s, e, r in (("M05 printed winner (author grid)", p_name, p_s, p_e, p_r),
                                 ("M05 variational winner (audit, converged grid)", c_name, c_s, c_e, c_r)):
        g = cluster_geom(arch[name](s), z, 2 * z)
        alts.append({"label": label, "architecture": name, "scale_fm": s, "E_LOCV4_MeV": e, "r_ch_fm": r,
                     "geometry": g, "source": AUDIT, "tag": "UPSTREAM-EXACT" if "printed" in label else "UPSTREAM-CONVERGED"})
    return alts


def alpha_cores(cands):
    """(Z, N) -> core record from the free-shape searches, with M05's architectures as alternatives."""
    cores = {}
    for na, name in V4.items():
        path = f"{RES}/alpha-shape-gen-v4-{name}/checkpoint-08.json"
        c = lane_json(path)["cores"][0]
        best = c["best"]
        confirmed = c["status"] == "restart-confirmed"
        cores[na] = {
            "points": best["points"], "E": best["E_LOCV4"], "r_ch": best["r_ch"],
            "base": "confirmable" if confirmed else "rough",
            "provenance": {
                "source": path, "method": "alpha-shape-gen v4 (rule 56378ae) on M05 E_LOCV4 at 03af72a",
                "tag": "OURS search numerics on UPSTREAM-EXACT E_LOCV4", "status": c["status"],
                "best_basin_starts": f"{len(c['agreeing'])}/{c['attempted_starts']}",
                "families": c.get("agreeing_families"), "second_basin_gap_MeV": c["second_basin_gap_MeV"],
                "E_LOCV4_MeV": round(best["E_LOCV4"], 6), "r_ch_fm": round(best["r_ch"], 5),
                **({} if confirmed else {"note": "best energy is an upper bound only (v4 replay: needs more starts; "
                                                 "a second shape lies 0.0038 MeV higher)"}),
            },
        }
    for na, name in V3.items():
        files = [l for l in git("ls-tree", "--name-only", f"{LANE}:{RES}/alpha-shape-gen-v3-{name}").decode().split()
                 if l.startswith("seeds-")]
        accepted = []
        for f in files:
            last = None
            for rec in lane_jsonl(f"{RES}/alpha-shape-gen-v3-{name}/{f}"):
                if isinstance(rec.get("points"), list):
                    last = rec                       # the fit whose endpoint the next "accepted" line certifies
                if "accepted" in rec:
                    assert last["grid"] == rec["grid"] and last["restart"] == rec["restart"]
                    accepted.append((rec["accepted"]["E_LOCV4"], rec["accepted"]["rE"], last["points"], f,
                                     rec["double_max_gradient"]))
        accepted.sort(key=lambda t: t[0])
        e, r, pts, f, grad = accepted[0]
        agree = sum(1 for t in accepted if abs(t[0] - e) < 0.01)
        cores[na] = {
            "points": pts, "E": e, "r_ch": r, "base": "rough",
            "provenance": {
                "source": f"{RES}/alpha-shape-gen-v3-{name}/{f}",
                "method": "alpha-shape-gen v3 on M05 E_LOCV4 at 03af72a; stopped, no checkpoint pooled",
                "tag": "OURS search numerics on UPSTREAM-EXACT E_LOCV4", "status": "unresolved",
                "best_basin_starts": f"{agree} accepted of {len(accepted)} finished",
                "E_LOCV4_MeV": round(e, 6), "r_ch_fm": round(r, 5), "double_max_gradient": round(grad, 4),
                "note": "unfinished starts were already lower (v3 replay: 52Fe -507.38, 56Ni -542 to -544.5 MeV); "
                        "the drawn shape is the lowest accepted endpoint, not the ground state",
            },
        }
    for na in cores:
        cores[na]["alternatives"] = m05_alternatives(na, cands)
    return cores


def clebsch_knots():
    """A -> knot record from the Lagrangian-form clebsch run: preimage of the antipode (n3 < -0.8)."""
    run = json.loads((HERE.parent / "runs" / f"{CLEBSCH_RUN}.json").read_text())
    fields = np.load(HERE.parent / "runs" / f"{CLEBSCH_RUN}-fields.npz")["fields"]
    h = run["args"]["hq"] / 1024
    real = run["reality"]
    pred = run["score"]["z0.04-g0"]["pred"]
    out = {}
    for i, r in enumerate(run["rows"]):
        ok = all(math.isfinite(r[k]) for k in ("E", "Q", "r_rms", "edge")) and abs(r["Q"] - r["A"]) <= 0.35 * r["A"] \
            and r["edge"] <= 0.01
        if not ok or r["A"] < 2 or r["A"] in out:
            continue
        f = fields[i]
        idx = np.argwhere(f[2] < -0.8)
        n = f.shape[1]
        pts = (idx - (n - 1) / 2) * h
        bins = {}
        for p in pts:                               # thin to about one point per 0.6 units
            key = tuple(np.floor(p / 0.6).astype(int))
            bins.setdefault(key, []).append(p)
        cen = np.array([np.mean(v, axis=0) for v in bins.values()])
        cen -= cen.mean(axis=0)
        same_seed = sum(1 for s in run["rows"] if s["A"] == r["A"] and math.isfinite(s["Q"])
                        and abs(s["Q"] - s["A"]) <= 0.35 * s["A"] and s["edge"] <= 0.01)
        out[r["A"]] = {
            "nuclide": real[str(r["A"])]["nuclide"],
            "geometry": {"kind": "knot_preimage", "points": [[round(float(c), 3) for c in row] for row in cen],
                         "level": "n3 < -0.8 (preimage of the antipode), lattice voxels thinned to 0.6 units",
                         "units": "Sutcliffe units (no fm scale: zeta's circulation scale is unknown)",
                         "r_rms_units": round(r["r_rms"], 4), "Q": round(r["Q"], 4)},
            "provenance": {"source": f"proto/clebsch/runs/{CLEBSCH_RUN}.json (+ -fields.npz row {i})",
                           "theory": "z0.04-g0: Lagrangian energy, zeta = 0.04, gamma = 0 (OURS T3 vorticity term)",
                           "tag": "OURS (clebsch engine)", "seeds_holding_charge": f"{same_seed}/{run['args']['seeds']}",
                           "replayed_in": "runs/20261208-114827 (same seed, same endpoint: a replay, not a restart)",
                           "note": "the paper's T00 energy holds no charge-1 knot (clebsch README finding 3); "
                                   "A maps to the most-bound measured isobar"},
            "model_check": {"kind": "binding_and_radius_vs_measured", "gap_b_ln": round(pred[str(r["A"])]["gap_b"], 3),
                            "gap_rho_ln": None if pred[str(r["A"])].get("gap_rho") is None
                            else round(pred[str(r["A"])]["gap_rho"], 3),
                            "pass": False, "note": "published in the run's own score (measured A <= 8, scored by "
                            "loop.py); binding is off by a factor of about e^4"},
        }
    return out


# ------------------------------------------------------------------------------------------------ assembly

def ladder_blocks(src):
    """'16O (dZ-1,dN+0): p(0p1/2) eps=...' -> core label and block list."""
    head, _, rest = src.partition(":")
    core = head.split(" (")[0].strip()
    dz, dn = head.split("(")[1].rstrip(")").split(",")
    blocks = []
    for part in rest.split(" + "):
        part = part.strip()
        if part:
            blocks.append({"type": part.split("(")[0], "orbital": part.split("(")[1].split(")")[0]})
    return core, int(dz[2:]), int(dn[2:]), blocks


CORE_BY_LABEL = {"16O": 4, "20Ne": 5, "24Mg": 6, "28Si": 7, "32S": 8, "36Ar": 9, "40Ca": 10, "52Fe": 13, "56Ni": 14}
M04_TOPOLOGY = {   # (Z, N): (alpha count drawn, folding reference, block list); M04 builds GCM superpositions
    (2, 2): (1, None, []), (3, 3): (1, None, [{"type": "d"}]), (3, 4): (1, None, [{"type": "t"}]),
    (4, 3): (1, None, [{"type": "h"}]), (4, 4): (2, (4, 4), []), (4, 5): (2, (4, 4), [{"type": "n"}]),
    (5, 5): (2, (4, 4), [{"type": "d"}]), (6, 6): (3, (6, 6), []), (6, 7): (3, (6, 6), [{"type": "n"}]),
    (6, 8): (3, (6, 6), [{"type": "2n"}]), (7, 7): (3, (6, 6), [{"type": "d"}]),
}


def folded(na, r_model):
    """alpha centres (dumbbell / triangle) scaled so sqrt(r_alpha^2 + <R^2>) equals the model charge radius."""
    if na == 1:
        return [[0.0, 0.0, 0.0]]
    big_r = math.sqrt(max(r_model ** 2 - R_ALPHA ** 2, 0.0))
    if na == 2:
        return [[0, 0, big_r], [0, 0, -big_r]]
    return [[big_r * math.cos(2 * math.pi * k / 3), big_r * math.sin(2 * math.pi * k / 3), 0] for k in range(3)]


def build():
    meas = Measured()
    cands = m05_candidates()
    cores = alpha_cores(cands)
    knots = clebsch_knots()
    amt = list(csv.DictReader(lane("nuclear/anytime/amt_chart.csv").splitlines()))
    shapes = {}

    def put(cid, z, n, rec):
        rec = {"Z": z, "N": n, "A": z + n, "custody": meas.custody(cid), **rec}
        rec["badge"] = BADGE[rec["tier"]]
        rank = ["unknown", "rough", "estimate", "confirmed"]
        old = shapes.get(cid)
        if old is None or rank.index(rec["tier"]) > rank.index(old["tier"]):
            if old is not None:
                rec.setdefault("alternatives", []).append({k: old[k] for k in ("tier", "geometry", "provenance")})
            shapes[cid] = rec
        else:
            old.setdefault("alternatives", []).append({k: rec[k] for k in ("tier", "geometry", "provenance")})

    # 1. alpha-conjugate cores from the free-shape searches
    for na, c in cores.items():
        z = n = 2 * na
        cid = card(z, n)
        geom = cluster_geom(c["points"], z, 4 * na)
        chk = checks_for(meas, cid, z, 4 * na, c["r_ch"], geom)
        tier, v = tier_for(c["base"], chk, geom)
        put(cid, z, n, {"nuclide": f"{4 * na}{meas.rows[cid]['element']}", "tier": tier, "check": v, "checks": chk,
                        "geometry": geom, "provenance": c["provenance"], "alternatives": c["alternatives"]})

    for r in amt:
        z, n, a = int(r["Z"]), int(r["N"]), int(r["A"])
        cid = card(z, n)
        if r["E_tag"] in ("EMPTY", "WITHHELD") or z == n and z % 2 == 0 and z // 2 in cores:
            continue
        r_model = float(r["rE_fm"]) if r["rE_fm"] else None
        prov = {"source": "nuclear/anytime/amt_chart.csv", "E_tag": r["E_tag"], "E_src": r["E_src"],
                "E_MeV": float(r["E_MeV"]), "rE_tag": r["rE_tag"], "rE_src": r["rE_src"], "rE_fm": r_model}
        if r["E_src"].startswith("M04") or r["E_src"].startswith("M03") or r["E_src"].startswith("M05 Stage 1") \
                or (z, n) == (2, 2):
            # 2. light nuclei: M03 (A = 2, 3) and M04 Table 10
            if (z, n) in M04_TOPOLOGY:
                na, _, blocks = M04_TOPOLOGY[(z, n)]
                ref_r = r_model
                if na > 1:
                    ref = M04_TOPOLOGY[(z, n)][1]
                    ref_row = next(x for x in amt if (int(x["Z"]), int(x["N"])) == ref)
                    ref_r = float(ref_row["rE_fm"])
                geom = cluster_geom(folded(na, ref_r), 2 * na, 4 * na, blocks=blocks or None)
                if na == 1:
                    geom.pop("gamma_deg", None)
                prov["drawn"] = ("single alpha: the shape is unique by construction" if (z, n) == (2, 2) else
                                 f"representative {na}-alpha topology of M04's hand-built GCM configurations, "
                                 f"centres folded to the model charge radius of {M04_TOPOLOGY[(z, n)][1] or '4He'} "
                                 f"with r_alpha = {R_ALPHA} fm; blocks are listed, not placed")
                base = "confirmable" if (z, n) == (2, 2) else "rough"
            else:
                geom = {"kind": "sphere", "r_rms_fm": r_model, "units": "fm"}
                prov["drawn"] = "sphere of the model charge radius: M03/M04 compute no shape for A = 2, 3"
                base = "rough"
            chk = checks_for(meas, cid, z, a, r_model, geom)
            tier, v = tier_for(base, chk, geom)
            put(cid, z, n, {"nuclide": r["nuclide"], "tier": tier, "check": v, "checks": chk, "geometry": geom,
                            "provenance": prov})
            continue
        # 3. core +- blocks: M05 Stage 3A/3B (upstream) and the OURS ladder
        core_label, dz, dn, blocks = ladder_blocks(r["rE_src"])
        na = CORE_BY_LABEL[core_label]
        c = cores[na]
        geom = cluster_geom(c["points"], 2 * na, 4 * na, blocks=[{**b, "dZ": dz, "dN": dn} for b in blocks] or None)
        geom["core"] = card(2 * na, 2 * na)
        geom["deformation_of"] = "core only (beta2/gamma are the core's; the model's valence blocks are spherical)"
        spread = float(r["E_route_spread_MeV"] or 0)
        prov.update({"core_drawn": c["provenance"]["source"], "core_status": c["provenance"]["status"],
                     "E_route_spread_MeV": spread, "n_routes": int(r["n_routes"] or 1),
                     "drawn": "core alpha centres from the free-shape search; valence blocks occupy spherical "
                              "orbitals of the core's averaged field, so they are listed, not placed"})
        upstream = r["E_tag"] == "UPSTREAM-EXACT" and r["E_src"].startswith("M05 Stage 3A")
        base = "internal" if upstream and c["base"] == "confirmable" and spread <= TOL["route_spread_MeV"] else "rough"
        chk = checks_for(meas, cid, z, a, r_model, geom)
        tier, v = tier_for(base, chk, geom)
        put(cid, z, n, {"nuclide": r["nuclide"], "tier": tier, "check": v, "checks": chk, "geometry": geom,
                        "provenance": prov})

    # 4. clebsch knots (A <= 6): rough wherever nothing better exists, else an alternative
    for a, k in knots.items():
        row = next(x for x in meas.rows.values() if x["nuclide"] == k["nuclide"])
        z, n = int(row["Z"]), int(row["N"])
        put(card(z, n), z, n, {"nuclide": k["nuclide"], "tier": "rough", "check": "fail",
                               "checks": [k["model_check"]], "geometry": k["geometry"], "provenance": k["provenance"]})

    # 5. measured deformation only (dev cells, no continuum geometry): rough
    for cid, row in meas.rows.items():
        if cid in shapes or row["existence"] == "estimated_only" or meas.custody(cid) != "dev":
            continue
        z, a = int(row["Z"]), int(row["A"])
        if z == 0:
            continue
        d = meas.deformation(cid, z, a)
        geom, how = None, None
        if d and "beta2_abs" in d:
            sign = d.get("sign")
            geom = {"kind": "deformation", "beta2": round(d["beta2_abs"] * (sign or 1), 4), "gamma_deg": None,
                    "r0_fm": 1.2, "sign_known": sign is not None}
            how = f"|beta2| from B(E2;2+1->0+) = {d['BE2_down_e2fm4']} e2fm4 (ENSDF, Raman convention)" + \
                  (f"; sign from Q(2+1) = {d['Qs_2plus_efm2']:+.1f} e fm2" if sign else "; sign unknown, drawn prolate")
        else:
            lv = meas.gs_quadrupole(cid)
            i = spin(row["spin_parity"]) if row["spin_parity"] else None
            if lv and i and i >= 1:
                qs = float(lv["quadrupole_moment_b"]) * 100
                q0 = qs * (i + 1) * (2 * i + 3) / (i * (2 * i - 1))
                geom = {"kind": "deformation", "beta2": round(beta2_from_q0(q0, z, a), 4), "gamma_deg": None,
                        "r0_fm": 1.2, "sign_known": True}
                how = f"beta2 from ground-state Q = {qs:+.2f} e fm2, I = {row['spin_parity']}, assuming K = I " \
                      "(strong coupling)"
        if geom is None:
            continue
        r_meas = meas.radius(cid)
        if r_meas:
            geom["r_rms_fm"] = r_meas
        put(cid, z, int(row["N"]), {"nuclide": row["nuclide"], "tier": "rough", "check": "none", "checks": [],
                                    "geometry": geom, "provenance": {"source": "nuclear/cards/data/ensdf",
                                                                     "tag": "MEASURED-ONLY (no continuum geometry)",
                                                                     "drawn": how}})

    # counts over the wallchart's own cell set (ground states not marked estimated_only)
    drawn = {cid for cid, r in meas.rows.items() if r["existence"] != "estimated_only"}
    counts = {t: sum(1 for cid, s in shapes.items() if s["tier"] == t and cid in drawn)
              for t in ("confirmed", "estimate", "rough")}
    counts["unknown"] = len(drawn) - sum(counts.values())
    counts["cells"] = len(drawn)
    by_source = {}
    for s in shapes.values():
        key = s["provenance"].get("tag") or s["provenance"].get("E_tag")
        by_source.setdefault(s["tier"], {}).setdefault(key, 0)
        by_source[s["tier"]][key] += 1

    return {
        "schema": "shapes-v1",
        "generated_by": "proto/clebsch/wallchart/build_shapes.py",
        "sources": {"lane/nuclear": git("rev-parse", "--short", LANE).decode().strip(),
                    "m05_pin": "03af72a (sha256 f49585c1...)", "clebsch_run": CLEBSCH_RUN,
                    "nuclides_sha256": hashlib.sha256((ROOT / "nuclear/cards/data/measured/nuclides.csv")
                                                      .read_bytes()).hexdigest()[:12]},
        "contract": "shapes[card_id] exists for confirmed, estimate and rough cells; a missing card_id is unknown. "
                    "Geometry kinds: clusters (alpha centres in fm, principal frame, z = symmetry axis, Gaussian "
                    "width_fm; optional unplaced blocks), deformation (beta2, gamma, r0_fm; optional r_rms_fm), "
                    "sphere (r_rms_fm), knot_preimage (points in model units, no fm scale).",
        "tiers": TIERS, "badges": BADGE, "tolerances": {k: round(v, 4) for k, v in TOL.items()},
        "counts": counts, "counts_by_source": by_source,
        "shapes": dict(sorted(shapes.items(), key=lambda kv: (kv[1]["Z"], kv[1]["N"]))),
    }


def main():
    data = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(data["counts"]), json.dumps(data["counts_by_source"], ensure_ascii=False))
    for cid, s in data["shapes"].items():
        if s["tier"] != "rough" or s["provenance"].get("tag") != "MEASURED-ONLY (no continuum geometry)":
            print(f"{cid:11s} {s['nuclide']:6s} {s['tier']:9s} {s['check']:5s} {s['geometry']['kind']:13s} "
                  + "; ".join(f"{c['kind']}:{'ok' if c.get('pass') else 'x'}" + (f"({c.get('rel', c.get('ln_ratio', ''))})"
                              if c['kind'] in ('charge_radius', 'beta2_size') else '') for c in s["checks"]))


if __name__ == "__main__":
    main()
