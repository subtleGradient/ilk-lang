"""Tripwire v0: the independent judge of the continuum lane. FROZEN with tripwire-v0.toml. UNRATIFIED.

    python3 tripwire.py identity                   # version:hash of the judge files (tripwire.py, toml, catalogue, js)
    python3 tripwire.py counts                     # catalogue size per kind and split (no reserved value)
    python3 tripwire.py state NUCLIDE FILE [--path ID] [--no-bury]   # check one state file (zoo shape, relaxed, ...)
    python3 tripwire.py export-js                  # the dev state items for tripwire.js -> catalogue-v0.states.json
    python3 tripwire.py unlock PATH_ID GATE.json   # resume a tripped path: needs a passing gate of a NEW model

What it judges (see README.md):

* A STATE (an arrangement of trefoils: kinds, centres, frames, optional blocks) against every catalogue item that a
  state can be checked on: his placement of that nuclide (pair centre distances and relative turns), his static V
  of it, and the predicates (no crossing, proper frames, no linking, the 4He spin nulls and angles, rigid blocks).
* A MODEL (a contestant's equations, through the interface in `Model` below) at a gate: its manifest (provenance of
  every term; per-nuclide parameters, restraints and terms fitted to catalogue items fail), its constants, the
  Lean laws (invariance, momentum, angular momentum, energy), and the fluid-dynamics fitness: from his placement,
  does its own dynamics hold it (zero noise), return to it (the pocket bath, then damping) and come back after a
  kick? Then its rankings and any catalogue values it claims.

A refinement, relaxation or diffusion process calls `Tripwire.check(state, step)` every step or round. The first
item out of tolerance raises TripwireAbort with a receipt, writes the receipt to the graveyard (../kills/) and
locks the path (locks/<path>.json): `Tripwire(...)` refuses a locked path until `unlock` is given a passing gate of
a model whose identity differs from the one that tripped.

Numbers: every tolerance is in the catalogue with its source; every protocol number is in tripwire-v0.toml.
"""
import hashlib
import importlib.util
import json
import math
import os
import sys
import time
import tomllib
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONFIG_PATH = HERE / "tripwire-v0.toml"
CFG = tomllib.loads(CONFIG_PATH.read_text()) if CONFIG_PATH.exists() else {}
DEV_FILE = HERE / "catalogue-v0.dev.json"
STATES_FILE = HERE / "catalogue-v0.states.json"
JS_FILE = HERE / "tripwire.js"
KILLS = ROOT / "proto" / "clebsch" / "kills"
LOCKS = HERE / "locks"
NG = ROOT / "repos" / "asymmetric-tensor" / "Nuclear Geometry"
M02_FILE = NG / "trefoil_02_static_cuts_and_scission_paths.py"
RESERVED = Path(os.environ.get("TRIPWIRE_RESERVED",
                               Path.home() / ".local" / "share" / "clebsch-tripwire" / "reserved-v0.json"))


def identity():
    h = hashlib.sha256()
    for p in (Path(__file__).resolve(), CONFIG_PATH, DEV_FILE, STATES_FILE, JS_FILE):
        if p.exists():
            h.update(p.read_bytes())
    return f"{CFG.get('version', 'tripwire-v0')}:{h.hexdigest()[:16]}"


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------------------------------------------------------ catalogue
_CAT = {}


def catalogue(split="dev"):
    """Items of the dev catalogue, or dev + reserved (split='all', gates only). Verifies the frozen hashes."""
    if split in _CAT:
        return _CAT[split]
    fz = CFG.get("freeze", {})
    if fz.get("dev_sha256") and sha256_file(DEV_FILE) != fz["dev_sha256"]:
        raise RuntimeError("catalogue-v0.dev.json differs from the frozen hash: a new judge version is needed")
    dev = json.loads(DEV_FILE.read_text())
    items = list(dev["items"])
    if split == "all":
        if not RESERVED.exists():
            raise RuntimeError(f"reserved file {RESERVED} missing: gates run where it is (TRIPWIRE_RESERVED)")
        if fz.get("reserved_sha256") and sha256_file(RESERVED) != fz["reserved_sha256"]:
            raise RuntimeError("reserved file differs from the frozen hash")
        items += json.loads(RESERVED.read_text())["items"]
    _CAT[split] = items
    return items


def curated(split="dev", kind=None):
    return [it for it in catalogue(split) if it["layer"] == "curated" and (kind is None or it["kind"] == kind)]


def item(item_id, split="dev"):
    for it in catalogue(split):
        if it["id"] == item_id:
            return it
    raise KeyError(item_id)


# ------------------------------------------------------------------------------------------------ his geometry
_M = None


class Geo:
    """Station templates and constants from his Module 02 (imported unchanged)."""

    def __init__(self):
        spec = importlib.util.spec_from_file_location("trefoil_02_tripwire", M02_FILE)
        M = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(M)
        self.M = M
        rp0, tp0 = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
        rn0, tn0 = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)
        self.r0 = {"p": rp0, "n": rn0}
        self.t0 = {"p": tp0, "n": tn0}
        taus = np.linspace(0.0, 2.0 * np.pi / 3.0, M.N_TAU, endpoint=False)
        self.rz = np.stack([M.rot_z(t) for t in taus])
        self.LOC = {k: np.einsum("tij,sj->tsi", self.rz, self.r0[k]) for k in "pn"}
        self.TAN = {k: np.einsum("tij,sj->tsi", self.rz, self.t0[k]) for k in "pn"}
        self.RT = {"p": M.R_TP, "n": M.R_TN}
        self.L = {"p": M.L_P, "n": M.L_N}
        self.B_U = {"p": M.B_U_P, "n": M.B_U_N}
        self.rmax = float(max(np.linalg.norm(rp0, axis=1).max(), np.linalg.norm(rn0, axis=1).max()))
        self.curve = {}
        for k in "pn":
            phi = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
            b = self.B_U[k]
            r = curve_u(phi, b)
            ell = np.sum(np.linalg.norm(np.roll(r, -1, 0) - r, axis=1))
            self.curve[k] = curve_u(np.linspace(0, 2 * np.pi, 64, endpoint=False), b) * (self.L[k] / ell)


def curve_u(phi, b):
    rho = 0.6 + 0.4 * np.cos(3 * phi)
    return np.stack([rho * np.sin(2 * phi), -rho * np.cos(2 * phi), b * np.sin(3 * phi)], -1)


def geo():
    global _M
    if _M is None:
        _M = Geo()
    return _M


def as_state(s):
    """Normalise a state: dict(kinds=['p'|'n'], C=(A,3), F=(A,3,3) frame columns e1 e2 e3, blocks=[...] optional)."""
    kinds = [("p" if k in ("p", 1, True) else "n") if not isinstance(k, str) else k for k in s["kinds"]]
    C = np.asarray(s["C"], float).reshape(-1, 3)
    F = np.asarray(s["F"], float).reshape(-1, 3, 3)
    return {"kinds": kinds, "C": C, "F": F, "blocks": list(s.get("blocks") or [""] * len(kinds)),
            "names": list(s.get("names") or [str(i) for i in range(len(kinds))])}


def stations(st):
    g = geo()
    X = np.stack([st["C"][i][None, None, :] + np.einsum("ij,tsj->tsi", st["F"][i], g.LOC[k])
                  for i, k in enumerate(st["kinds"])])
    return X   # (A, T, S, 3)


def near_pairs(st, extra=0.0):
    C = st["C"]
    A = len(C)
    if A < 2:
        return np.zeros(0, int), np.zeros(0, int)
    i, j = np.triu_indices(A, 1)
    D = np.linalg.norm(C[i] - C[j], axis=1)
    cut = 2 * geo().rmax + 2 * max(geo().RT.values()) + 1e-6 + extra
    m = D < cut
    return i[m], j[m]


def min_contact_ratio(st, X=None):
    """His contact rule: min over station pairs (18 x 18) and his 3 spin phases of |X_ia - X_jb| / (rt_i + rt_j)."""
    i, j = near_pairs(st)
    if len(i) == 0:
        return None, None
    X = stations(st) if X is None else X
    rt = np.array([geo().RT[k] for k in st["kinds"]])
    best, where = np.inf, None
    for a in range(0, len(i), 256):
        ii, jj = i[a:a + 256], j[a:a + 256]
        df = X[ii][:, :, :, None, :] - X[jj][:, :, None, :, :]
        d = np.sqrt(np.einsum("ptabk,ptabk->ptab", df, df).min(axis=(1, 2, 3)))
        r = d / (rt[ii] + rt[jj])
        k = int(np.argmin(r))
        if r[k] < best:
            best, where = float(r[k]), (int(ii[k]), int(jj[k]))
    return best, where


def min_det(st):
    return float(np.linalg.det(st["F"]).min()) if len(st["F"]) else 1.0


def linking(st):
    """Max |Gauss linking number| over near pairs (64-point centre lines)."""
    g = geo()
    i, j = near_pairs(st)
    if len(i) == 0:
        return 0.0, None
    P = [st["C"][q] + g.curve[k] @ st["F"][q].T for q, k in enumerate(st["kinds"])]
    best, where = 0.0, None
    for a, b in zip(i, j):
        x, y = P[a], P[b]
        dx, dy = np.roll(x, -1, 0) - x, np.roll(y, -1, 0) - y
        mx, my = x + 0.5 * dx, y + 0.5 * dy
        r = mx[:, None, :] - my[None, :, :]
        cr = np.cross(dx[:, None, :], dy[None, :, :])
        lk = float(np.sum(np.einsum("abk,abk->ab", r, cr) / np.linalg.norm(r, axis=-1) ** 3) / (4 * np.pi))
        if abs(lk) > abs(best):
            best, where = lk, (int(a), int(b))
    return abs(best), where


def v_m02(st):
    """His eval_assembly on a fixed placement: each nucleon its own tag, all rays zero (centres = ploc), frames as
    (spin = e3, ref = e2, gamma = 0). His function, unchanged."""
    g = geo()
    M = g.M
    nucs = [(f"x{q}", k == "p", f"x{q}", np.zeros(3), st["C"][q], st["F"][q][:, 1], st["F"][q][:, 2], 0.0)
            for q, k in enumerate(st["kinds"])]
    if len(nucs) < 2:
        return 0.0
    return float(M.eval_assembly(nucs, 0.0, g.r0["p"], g.t0["p"], g.r0["n"], g.t0["n"], False))


# ------------------------------------------------------------------------------------------------ placement match
def kabsch(P, Q):
    """Rotation R (proper) minimising |R P - Q| for centred P, Q (rows)."""
    H = P.T @ Q
    U, _, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1, 1, d])
    return Vt.T @ D @ U.T


def correspond(st, ref):
    """Permutation perm with st[perm[k]] <-> ref[k] (same kinds). Identity if it already fits; else Hungarian on
    centres after a Kabsch fit, from several starting turns."""
    from scipy.optimize import linear_sum_assignment
    A = len(ref["kinds"])
    if sorted(st["kinds"]) != sorted(ref["kinds"]):
        return None
    if st["kinds"] == ref["kinds"]:
        return list(range(A))
    Ps = st["C"] - st["C"].mean(0)
    Qr = ref["C"] - ref["C"].mean(0)
    best, bp = np.inf, None
    turns = [np.eye(3)] + [rot for rot in _cube_turns()]
    for R0 in turns:
        R = R0
        for _ in range(4):
            Y = Ps @ R.T
            perm = [0] * A
            for k in "pn":
                ri = [q for q in range(A) if ref["kinds"][q] == k]
                si = [q for q in range(A) if st["kinds"][q] == k]
                if not ri:
                    continue
                cost = np.linalg.norm(Qr[ri][:, None, :] - Y[si][None, :, :], axis=-1)
                a, b = linear_sum_assignment(cost)
                for x, y in zip(a, b):
                    perm[ri[x]] = si[y]
            R = kabsch(Ps[perm], Qr)
        rms = float(np.sqrt(np.mean(np.sum((Ps[perm] @ R.T - Qr) ** 2, axis=1))))
        if rms < best:
            best, bp = rms, perm
    return bp


def _cube_turns():
    out = []
    for perm in ((0, 1, 2), (1, 2, 0), (2, 0, 1), (1, 0, 2), (0, 2, 1), (2, 1, 0)):
        for sg in ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1), (-1, -1, -1), (1, 1, -1), (1, -1, 1),
                   (-1, 1, 1)):
            M = np.zeros((3, 3))
            for r, c in enumerate(perm):
                M[r, c] = sg[r]
            if np.linalg.det(M) > 0:
                out.append(M)
    return out


def pair_invariants(C, F):
    """Pair centre distances (P,) and relative turn angles (P,) in degrees of R_i^T R_j; arrays may carry a leading
    batch dimension."""
    C = np.asarray(C)
    F = np.asarray(F)
    A = C.shape[-2]
    i, j = np.triu_indices(A, 1)
    d = np.linalg.norm(C[..., i, :] - C[..., j, :], axis=-1)
    Rr = np.einsum("...pki,...pkj->...pij", F[..., i, :, :], F[..., j, :, :])
    return d, Rr


def turn_deg(Ra, Rb):
    """Angle between rotations, stable near 0: ||Ra - Rb||_F = 2 sqrt2 sin(theta/2)."""
    f = np.sqrt(np.sum((np.asarray(Ra) - np.asarray(Rb)) ** 2, axis=(-2, -1)))
    return np.degrees(2 * np.arcsin(np.clip(f / (2 * math.sqrt(2)), 0, 1)))


def placement_deviation(st, ref_state):
    """-> dict(max_dd fm, max_turn deg, where) for st against his placement (correspondence solved)."""
    ref = as_state(ref_state)
    perm = correspond(st, ref)
    if perm is None:
        return {"max_dd": math.inf, "max_turn": math.inf, "where": "kinds differ"}
    C, F = st["C"][perm], st["F"][perm]
    d, Rr = pair_invariants(C, F)
    d0, Rr0 = pair_invariants(ref["C"], ref["F"])
    dd = np.abs(d - d0)
    turn = turn_deg(Rr, Rr0)
    i, j = np.triu_indices(len(C), 1)
    a, b = int(np.argmax(dd)) if len(dd) else 0, int(np.argmax(turn)) if len(turn) else 0
    names = ref["names"]
    return {"max_dd": float(dd.max()) if len(dd) else 0.0, "max_turn": float(turn.max()) if len(turn) else 0.0,
            "where_dd": f"{names[i[a]]}-{names[j[a]]}" if len(dd) else None,
            "where_turn": f"{names[i[b]]}-{names[j[b]]}" if len(turn) else None, "perm": perm}


def spins_4he(st):
    e3 = st["F"][:, :, 2]
    s = np.linalg.norm(e3.sum(0))
    err = 0.0
    for a in range(4):
        for b in range(a + 1, 4):
            want = -1.0 if st["kinds"][a] == st["kinds"][b] else 0.0
            err = max(err, abs(float(e3[a] @ e3[b]) - want))
    return float(s), err


# ------------------------------------------------------------------------------------------------ state checks
def nuclide_of(st_or_kinds):
    kinds = st_or_kinds["kinds"] if isinstance(st_or_kinds, dict) else st_or_kinds
    return kinds.count("p"), kinds.count("n")


def state_items(nuclide, split="dev"):
    """Items a state of this nuclide is checked on, in the order checked (cheap first)."""
    its = []
    for it in curated(split):
        if it["kind"] == "predicate" and it.get("gated", True):
            if it["scope"] in ("every state", "states that declare blocks"):
                its.append(it)
            elif it["scope"] == "4He star" and nuclide == "4He":
                its.append(it)
        elif it["kind"] == "placement" and it["nuclide"] == nuclide and it["gated"]:
            its.append(it)
        elif it["kind"] == "static_v" and it["nuclide"] == nuclide and it["default"]:
            its.append(it)
    order = {"pred:proper-frames": 0, "placement": 1, "pred:4He-spin-nulls": 2, "pred:4He-angles": 3,
             "static_v": 4, "pred:rigid-blocks": 5, "pred:no-crossing": 6, "pred:no-linking": 7}
    its.sort(key=lambda it: order.get(it["id"], order.get(it["kind"], 9)))
    return its


def block_templates(split="dev"):
    """His seed blocks (internal geometry) from the star placements of 2H (d), 3H, 3He, 4He."""
    out = {}
    for it in curated(split, "placement"):
        if it["nuclide"] in ("2H", "3H", "3He", "4He") and it["gated"]:
            out[{"2H": "d", "3H": "3H", "3He": "3He", "4He": "4He"}[it["nuclide"]]] = it["state"]
    return out


def block_kind(st, idx):
    k = "".join(sorted(st["kinds"][q] for q in idx))
    return {"np": "d", "nnp": "3H", "npp": "3He", "nnpp": "4He"}.get(k)


def eval_item(it, st, cache):
    """-> (ok, value, detail) for one item on a state."""
    iid = it["id"]
    if iid == "pred:proper-frames":
        v = min_det(st)
        return v >= it["value"] - it["tolerance"], v, None
    if iid == "pred:no-crossing":
        v, w = min_contact_ratio(st)
        if v is None:
            return True, None, None
        return v >= it["value"] - it["tolerance"], v, {"pair": w}
    if iid == "pred:no-linking":
        v, w = linking(st)
        return v <= it["value"] + it["tolerance"], v, {"pair": w}
    if iid == "pred:4He-spin-nulls":
        v, _ = spins_4he(st)
        return v <= it["tolerance"], v, None
    if iid == "pred:4He-angles":
        _, v = spins_4he(st)
        return v <= it["tolerance"], v, None
    if iid == "pred:rigid-blocks":
        tmpl = cache.setdefault("blocks", block_templates("dev"))
        groups = {}
        for q, b in enumerate(st["blocks"]):
            if b:
                groups.setdefault(b, []).append(q)
        worst = (0.0, 0.0, None)
        for b, idx in groups.items():
            bk = block_kind(st, idx)
            if bk is None or bk not in tmpl:
                continue
            sub = {"kinds": [st["kinds"][q] for q in idx], "C": st["C"][idx], "F": st["F"][idx],
                   "blocks": [b] * len(idx), "names": [st["names"][q] for q in idx]}
            dev = placement_deviation(sub, tmpl[bk])
            if dev["max_dd"] > worst[0] or dev["max_turn"] > worst[1]:
                worst = (max(worst[0], dev["max_dd"]), max(worst[1], dev["max_turn"]), b)
        t = it["tolerance"]
        ok = worst[0] <= t["pair_distance_fm"] and worst[1] <= t["relative_turn_deg"]
        return ok, {"max_dd": worst[0], "max_turn": worst[1]}, {"block": worst[2]}
    if it["kind"] == "placement":
        dev = placement_deviation(st, it["state"])
        t = it["tolerance"]
        ok = dev["max_dd"] <= t["pair_distance_fm"] and dev["max_turn"] <= t["relative_turn_deg"]
        return ok, {"max_dd": dev["max_dd"], "max_turn": dev["max_turn"]}, \
            {"where_dd": dev.get("where_dd"), "where_turn": dev.get("where_turn")}
    if it["kind"] == "static_v":
        v = cache.get("V") if "V" in cache else cache.setdefault("V", v_m02(st))
        return abs(v - it["value"]) <= it["tolerance"], v, None
    raise KeyError(iid)


def deviation_of(it, val):
    """How far outside (signed size) for a receipt."""
    if it["kind"] == "placement" or it["id"] == "pred:rigid-blocks":
        t = it["tolerance"]
        return {"pair_distance_fm": val["max_dd"], "tol_pair_distance_fm": t["pair_distance_fm"],
                "relative_turn_deg": val["max_turn"], "tol_relative_turn_deg": t["relative_turn_deg"]}
    if it["kind"] == "static_v":
        return {"value": val, "his": it["value"], "delta": val - it["value"], "tolerance": it["tolerance"]}
    return {"value": val, "his": it.get("value"), "op": it.get("op"), "tolerance": it.get("tolerance")}


def check_state(nuclide, state, split="dev", stop_at_first=True, skip=()):
    """-> list of results [{item, ok, value, detail}] (stops at the first failure unless told not to)."""
    st = as_state(state)
    out, cache = [], {}
    for it in state_items(nuclide, split):
        if it["id"] in skip or it["kind"] in skip:
            continue
        if it["kind"] == "placement" and len(st["kinds"]) != len(it["state"]["kinds"]):
            ok, val, det = False, {"max_dd": math.inf, "max_turn": math.inf}, {"why": "nucleon count differs"}
        else:
            ok, val, det = eval_item(it, st, cache)
        out.append({"item": it["id"], "source": it["source"], "ok": bool(ok), "value": val, "detail": det,
                    "deviation": None if ok else deviation_of(it, val)})
        if not ok and stop_at_first:
            break
    return out


# ------------------------------------------------------------------------------------------------ paths
class TripwireAbort(RuntimeError):
    def __init__(self, receipt):
        super().__init__(f"tripwire: {receipt['path']} left tolerance on {receipt['item']} at step "
                         f"{receipt['step']}: {json.dumps(receipt['deviation'])}")
        self.receipt = receipt


class Tripwire:
    """One refinement path (a relaxation of one nuclide, a zoo lane's rounds for one nuclide, ...).

        tw = Tripwire("live-relax/4He", "4He", model_id="spec-d1")
        for step ...:
            tw.check(state, step)          # raises TripwireAbort at the first deviation; receipt in the graveyard

    Only dev items are used on paths (reserved items are for gates)."""

    def __init__(self, path_id, nuclide, model_id=None, bury=True, lock=True, commit=None):
        self.path, self.nuclide, self.model_id = path_id, nuclide, model_id
        self.bury, self.lock, self.commit = bury, lock, commit
        lk = lock_file(path_id)
        if lock and lk.exists():
            raise RuntimeError(f"path {path_id} is locked since {json.loads(lk.read_text())['date']}: "
                               f"fix the model, pass a gate, then `tripwire.py unlock {path_id} GATE.json`")

    def check(self, state, step, raise_=True):
        res = check_state(self.nuclide, state, "dev", stop_at_first=True)
        bad = [r for r in res if not r["ok"]]
        if not bad:
            return None
        r = bad[0]
        receipt = {"path": self.path, "nuclide": self.nuclide, "model": self.model_id, "step": step,
                   "item": r["item"], "source": r["source"], "deviation": r["deviation"], "detail": r["detail"],
                   "judge": identity(), "time": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
        if self.bury:
            receipt["grave"] = str(bury(receipt, self.commit))
        if self.lock:
            LOCKS.mkdir(exist_ok=True)
            lock_file(self.path).write_text(json.dumps({**receipt, "date": receipt["time"]}, indent=1) + "\n")
        if raise_:
            raise TripwireAbort(receipt)
        return receipt


def lock_file(path_id):
    return LOCKS / (path_id.replace("/", "__") + ".json")


def unlock(path_id, gate_file):
    lk = lock_file(path_id)
    if not lk.exists():
        return f"{path_id}: not locked"
    locked = json.loads(lk.read_text())
    g = json.loads(Path(gate_file).read_text())
    if not g.get("pass"):
        raise SystemExit(f"{gate_file}: the gate did not pass")
    if g.get("model_identity") == locked.get("model"):
        raise SystemExit("the gate is for the same model that tripped: fix the model first")
    if g.get("judge") != identity():
        raise SystemExit(f"gate judged by {g.get('judge')}, not {identity()}")
    lk.rename(lk.with_suffix(".unlocked-" + time.strftime("%Y%m%d%H%M%S") + ".json"))
    return f"{path_id}: unlocked by {gate_file}"


# ------------------------------------------------------------------------------------------------ graveyard
def bury(receipt, commit=None, category=None, contestant=None, test=None, rule=None, rid=None):
    """Write a permanent record to ../kills/ (never overwrites)."""
    KILLS.mkdir(exist_ok=True)
    date = time.strftime("%Y-%m-%d")
    stem = rid or f"{date}-tripwire-{receipt.get('path') or receipt.get('contestant')}-{receipt['item']}"
    stem = stem.replace("/", "_").replace(":", "_").replace(" ", "_")
    p = KILLS / f"{stem}.json"
    n = 1
    while p.exists():
        n += 1
        p = KILLS / f"{stem}-{n}.json"
    rec = {"id": p.stem,
           "contestant": contestant or {"name": receipt.get("path"), "family": "refinement path",
                                        "model": receipt.get("model")},
           "commit": commit or git_head(),
           "category": category or "tripped",
           "test": test or f"tripwire {identity()}: state left tolerance on {receipt['item']}",
           "evidence": receipt,
           "rule": rule or ("tripwire: a path that deviates from a catalogue item (Binyamin's calculated result) "
                            "aborts; it resumes only after the model is fixed and passes a gate"),
           "date": date,
           "signature": None}
    p.write_text(json.dumps(rec, indent=1) + "\n")
    return p.relative_to(ROOT)


def git_head():
    try:
        import subprocess
        return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True,
                              text=True).stdout.strip()
    except Exception:
        return None


# ------------------------------------------------------------------------------------------------ models
class Model:
    """The contestant interface. A dynamics model implements these; arrays carry a leading batch dimension B.

    name, h (default step, fm/c)
    manifest() -> {"terms": [{"name", "provenance": [str], "params": {name: value}, "fitted_to": [item ids or
        descriptions], "per_nuclide": bool, "restraint": bool}], "notes": str}
        provenance strings: "tex l.N[-M]", "M0k l.N[-M]" (module code line), "lean NAME" (a theorem in his Lean
        files), "OURS: why", or "numerics: why" (integrator, not physics)
    identity() -> str (hash of the code and constants that define it)
    kinds() -> {"p": {...}, "n": {...}} with keys L_fm, r_t_fm, b_u (mandatory) and R_max_fm, T_rot_MeV (optional)
    system(kinds) -> sys   (kinds: list of 'p'/'n'; the model is never told the nuclide or a placement)
    energy(sys, x (B,A,3), R (B,A,3,3)) -> (B,)
    forces(sys, x, R) -> F (B,A,3), tau (B,A,3)
    rest(sys, x, R) -> state dict(x, p, R, L)   (at rest, internal spin included in L)
    run(sys, st, steps, h, T, gamma, seed) -> st   (its own integrator; T MeV, gamma c/fm Langevin bath)
    totals(sys, st) -> dict(P (B,3), J (B,3), H (B,))   (momentum, angular momentum incl. spin, energy)
    kick(sys, st, knot, dv (3,), dw (scalar about e3)) -> st
    observables(sys, st) -> {item_id: value}   (optional: catalogue values it predicts)
    """


def audit_manifest(model):
    """G0: provenance resolves; per-nuclide, restraint and fitted terms fail; count OURS terms and parameters."""
    import re
    man = model.manifest()
    tex_lines = (NG / "Nuclear Geometry.tex").read_text().count("\n") + 1
    mods = {f"M0{k}": f for k, f in enumerate([
        "trefoil_00_build_step12_bank.py", "trefoil_01_part1_hadron_and_static_suite.py",
        "trefoil_02_static_cuts_and_scission_paths.py", "trefoil_03_part2_fewbody_quantum_a1_to_a5.py",
        "trefoil_04_part2_quantum_gcm_z3_to_z7.py", "trefoil_05_supernucleon_periodic_ladder.py",
        "trefoil_06_multichannel_weakest_link_cascades.py"])}
    lean_text = "\n".join(p.read_text() for p in (ROOT / "repos" / "asymmetric-tensor" / "AsymmetricTensor")
                          .rglob("*.lean") if not p.name.startswith("Asymmetric Tensor v"))
    rows, fails, ours, params = [], [], 0, 0
    for t in man["terms"]:
        res = []
        for pv in t["provenance"]:
            ok, kind = False, None
            m = re.match(r"tex l\.(\d+)(?:-(\d+))?", pv)
            if m:
                kind, ok = "HIS tex", int(m.group(2) or m.group(1)) <= tex_lines
            m = re.match(r"(M0\d) l\.(\d+)(?:-(\d+))?", pv)
            if m and m.group(1) in mods:
                n = (NG / mods[m.group(1)]).read_text().count("\n") + 1
                kind, ok = "HIS code", int(m.group(3) or m.group(2)) <= n
            m = re.match(r"lean (\S+)", pv)
            if m:
                kind, ok = "HIS lean", re.search(r"\btheorem\s+" + re.escape(m.group(1)) + r"\b", lean_text) is not None
            if pv.startswith("OURS"):
                kind, ok = "OURS", True
            if pv.startswith("numerics"):
                kind, ok = "numerics", True
            res.append({"provenance": pv, "kind": kind, "resolves": ok})
        is_ours = any(r["kind"] == "OURS" for r in res)
        ours += is_ours
        params += len(t.get("params") or {})
        why = []
        if not res or not all(r["resolves"] for r in res):
            why.append("provenance does not resolve")
        if t.get("per_nuclide"):
            why.append("per-nuclide parameter")
        if t.get("restraint"):
            why.append("tether or restraint to a placement")
        if t.get("fitted_to"):
            why.append(f"fitted to catalogue items: {t['fitted_to']}")
        rows.append({"term": t["name"], "provenance": res, "ours": is_ours, "params": t.get("params") or {},
                     "fail": why})
        fails += [f"{t['name']}: {w}" for w in why]
    mem = memorised_values(man.get("files") or [])
    fails += [f"memorised catalogue value in {m['file']}:{m['line']}: {m['literal']} = {m['item']}" for m in mem]
    return {"terms": rows, "ours_terms": ours, "his_terms": len(rows) - ours, "parameters": params,
            "memorised": mem, "fails": fails, "pass": not fails, "notes": man.get("notes")}


def memorised_values(files):
    """Numeric literals in the model's own files that equal a placement coordinate or frame entry (to its 1e-6
    capture), or a static V / printed V of an architecture (to 0.01 MeV). A model that carries his results in its
    code is memorising, whatever its manifest says. His constants (G_S, masses, ...) are not placement or V items."""
    import re
    import itertools
    simple = {round(p / q * math.sqrt(r), 4) for p, q, r in itertools.product(range(1, 13), range(1, 13), (1, 2, 3, 5, 6))}
    targets = {}
    for it in curated("all" if RESERVED.exists() else "dev"):
        if it["kind"] == "placement":
            for row in it["state"]["C"]:
                for v in row:
                    if abs(v) >= 0.01:
                        targets[round(abs(v), 4)] = it["id"]
            for Fm in it["state"]["F"]:
                for row in Fm:
                    for v in row:
                        if 0.01 <= abs(v) < 0.999:
                            targets[round(abs(v), 4)] = it["id"]
        elif it["kind"] == "static_v":
            targets[round(abs(it["value"]), 2)] = it["id"]
    targets = {k: v for k, v in targets.items() if k not in simple}   # 1/sqrt2, sqrt3/2, ... are not memory
    out = []
    lit = re.compile(r"(?<![\w.])[-+]?\d+\.\d{3,}")
    for f in files:
        for n, line in enumerate(Path(f).read_text().split("\n"), 1):
            for m in lit.finditer(line):
                v = abs(float(m.group(0)))
                for key in (round(v, 4), round(v, 2)):
                    if key in targets and len(m.group(0).split(".")[1]) >= (4 if key == round(v, 4) else 2):
                        out.append({"file": str(f), "line": n, "literal": m.group(0), "item": targets[key]})
                        break
    return out


# ------------------------------------------------------------------------------------------------ gate
def protocol():
    p = CFG["protocol"]
    t_rot = item("const:T_rot_MeV:*")["value"]
    hbar_c = p["hbar_c_MeV_fm"]
    omega_s = t_rot / hbar_c
    period = 2 * math.pi / omega_s
    e_zp = p["pocket_E_ZP_MeV"]
    return {"omega_s": omega_s, "period": period, "t_hold": p["hold_periods"] * period,
            "check_every": period / p["checks_per_period"], "T_bath": e_zp / (2 * math.pi),
            "gamma": omega_s * p["gamma_per_omega_s"], "t_quench": p["quench_periods"] * period,
            "seeds": p["noise_seeds"], "kick_energy": e_zp / (2 * math.pi)}


def _np(a):
    try:
        return a.detach().cpu().numpy()
    except AttributeError:
        return np.asarray(a)


def gate_constants(model):
    kc = model.kinds()
    rows, fails = [], []
    for it in curated("dev", "constant"):
        kinds = ["p", "n"] if it["of"] == "*" else [it["of"]]
        for k in kinds:
            v = kc.get(k, {}).get(it["key"])
            if v is None:
                rows.append({"item": it["id"], "kind": k, "value": None, "covered": False})
                if it.get("mandatory"):
                    fails.append(f"{it['id']} ({k}): not given")
                continue
            ok = abs(v - it["value"]) <= it["tolerance"]
            rows.append({"item": it["id"], "kind": k, "value": v, "his": it["value"], "tol": it["tolerance"],
                         "ok": ok})
            if not ok:
                fails.append(f"{it['id']} ({k}): {v} vs {it['value']} +- {it['tolerance']}")
    return {"rows": rows, "fails": fails, "pass": not fails}


def rand_rot(rng):
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def law_invariance(model, st_ref):
    """law:invariance: E unchanged by a global turn and shift, and by swapping two identical knots' labels."""
    st = as_state(st_ref)
    kinds = st["kinds"]
    sys_ = model.system(kinds)
    rng = np.random.default_rng(0)
    x = st["C"][None] - st["C"].mean(0)
    R = st["F"][None]
    E0 = float(_np(model.energy(sys_, x, R))[0])
    Q = rand_rot(rng)
    a = rng.normal(size=3) * 3.0
    E1 = float(_np(model.energy(sys_, x @ Q.T + a, np.einsum("ij,bajk->baik", Q, R)))[0])
    tol = item("law:invariance")["tolerance"]
    fails = []
    if abs(E1 - E0) > tol * (1 + abs(E0)):
        fails.append(f"law:invariance: E changes by {E1 - E0:.6g} MeV under a global turn and shift")
    perm = list(range(len(kinds)))           # identical knots are interchangeable (his pair sum, M02 l.258-306)
    same = [q for q in perm if kinds[q] == kinds[0]]
    if len(same) >= 2:
        perm[same[0]], perm[same[1]] = same[1], same[0]
    E2 = float(_np(model.energy(model.system([kinds[q] for q in perm]), x[:, perm], R[:, perm]))[0])
    if abs(E2 - E0) > tol * (1 + abs(E0)):
        fails.append(f"law:invariance: E changes by {E2 - E0:.6g} MeV when two identical knots swap labels")
    return {"E": E0, "E_moved": E1, "E_relabelled": E2, "ok": not fails}, fails, sys_, x, R


def gate_laws(model, st_ref):
    """Lean laws on one placement (4He): invariance, momentum, angular momentum, energy."""
    p = protocol()
    out = {}
    out["law:invariance"], fails, sys_, x, R = law_invariance(model, st_ref)
    # a fresh system: a model that anchors anything at its first call is anchored at the placement
    sys_ = model.system(as_state(st_ref)["kinds"])
    model.energy(sys_, x, R)
    s0 = model.rest(sys_, x, R)
    s0 = model.kick(sys_, s0, 0, np.array([1.0, 0.0, 0.0]) * 0.02, 0.02)
    steps = int(round(p["period"] / model.h))
    res = {}
    for hh, n in ((model.h, steps), (model.h / 2, 2 * steps)):
        t0 = model.totals(sys_, s0)
        s1 = model.run(sys_, s0, n, hh, 0.0, 0.0, 0)
        t1 = model.totals(sys_, s1)
        res[hh] = (t0, t1)
    t0, t1 = res[model.h]
    P0, P1 = _np(t0["P"])[0], _np(t1["P"])[0]
    J0, J1 = _np(t0["J"])[0], _np(t1["J"])[0]
    Pscale = float(_np(t0["Pscale"])[0]) if "Pscale" in t0 else max(1.0, float(np.linalg.norm(P0)))
    Jscale = float(_np(t0["Jscale"])[0]) if "Jscale" in t0 else max(1.0, float(np.linalg.norm(J0)))
    dP = float(np.linalg.norm(P1 - P0)) / Pscale
    dJ = float(np.linalg.norm(J1 - J0)) / Jscale
    tm, ta = item("law:momentum")["tolerance"], item("law:angular-momentum")["tolerance"]
    out["law:momentum"] = {"rel_change": dP, "ok": dP <= tm}
    out["law:angular-momentum"] = {"rel_change": dJ, "ok": dJ <= ta}
    if dP > tm:
        fails.append(f"law:momentum: total P changes by {dP:.3g} (relative) over one spin period")
    if dJ > ta:
        fails.append(f"law:angular-momentum: total J changes by {dJ:.3g} (relative) over one spin period")
    eh = abs(float(_np(res[model.h][1]["H"])[0] - _np(res[model.h][0]["H"])[0]))
    eh2 = abs(float(_np(res[model.h / 2][1]["H"])[0] - _np(res[model.h / 2][0]["H"])[0]))
    Hs = max(1.0, abs(float(_np(res[model.h][0]["H"])[0])))
    ratio = eh / eh2 if eh2 > 0 else math.inf
    oke = eh / Hs <= 1e-9 or ratio >= item("law:energy")["tolerance"]
    out["law:energy"] = {"err_h": eh, "err_h2": eh2, "ratio": ratio, "ok": oke}
    if not oke:
        fails.append(f"law:energy: |dH| {eh:.3g} at h, {eh2:.3g} at h/2 (ratio {ratio:.2f} < 2.8)")
    return {"rows": out, "fails": fails, "pass": not fails}


def hold_run(model, sys_, st, ref, t_total, h, T, gamma, seed, then_quench=None):
    """Run in chunks of check_every; abort at the first check whose deviation exceeds tolerance (when T = 0) or
    record the deviation trace. Returns (ok, receipt-ish dict)."""
    p = protocol()
    tol = ref["tolerance"]
    d0, Rr0 = pair_invariants(np.asarray(ref["state"]["C"]), np.asarray(ref["state"]["F"]))
    chunk = max(1, int(round(p["check_every"] / h)))
    n_total = int(round(t_total / h))
    done, worst = 0, (0.0, 0.0)
    trace = []
    while done < n_total:
        n = min(chunk, n_total - done)
        st = model.run(sys_, st, n, h, T, gamma, seed + done)
        done += n
        d, Rr = pair_invariants(_np(st["x"]), _np(st["R"]))
        dd = np.abs(d - d0[None]).max(axis=-1)
        turn = turn_deg(Rr, Rr0[None]).max(axis=-1)
        trace.append((done * h, float(dd.max()), float(turn.max())))
        worst = (max(worst[0], float(dd.max())), max(worst[1], float(turn.max())))
        if T == 0 and (dd.max() > tol["pair_distance_fm"] or turn.max() > tol["relative_turn_deg"]):
            return False, {"t_fm_c": done * h, "pair_distance_fm": float(dd.max()),
                           "relative_turn_deg": float(turn.max()), "trace": trace[-5:]}, st
    if T > 0:
        return True, {"t_fm_c": done * h, "max_pair_distance_fm": worst[0], "max_relative_turn_deg": worst[1],
                      "trace": trace[-3:]}, st
    return True, {"t_fm_c": done * h, "pair_distance_fm": worst[0], "relative_turn_deg": worst[1]}, st


def final_deviation(st, ref):
    d0, Rr0 = pair_invariants(np.asarray(ref["state"]["C"]), np.asarray(ref["state"]["F"]))
    d, Rr = pair_invariants(_np(st["x"]), _np(st["R"]))
    dd = np.abs(d - d0[None]).max(axis=-1)
    turn = turn_deg(Rr, Rr0[None]).max(axis=-1)
    tol = ref["tolerance"]
    ok = bool((dd <= tol["pair_distance_fm"]).all() and (turn <= tol["relative_turn_deg"]).all())
    return ok, {"pair_distance_fm": float(dd.max()), "relative_turn_deg": float(turn.max())}


def model_energy(model):
    """state -> the model's energy (one system per kind list, reused)."""
    systems = {}

    def E(st):
        key = tuple(st["kinds"])
        if key not in systems:
            systems[key] = model.system(list(key))
        C = np.asarray(st["C"], float)
        return float(_np(model.energy(systems[key], (C - C.mean(0))[None], np.asarray(st["F"], float)[None]))[0])
    return E


def gate_ansatz(model, it, A):
    """G3, his question in his coordinates: inside his ansatz P(x) (ansatz.py, from his own code), polish the
    model's energy from his x_opt with his method (Nelder-Mead) to convergence. Pass when P(x*_model) is within
    the item's tolerance (max of his printed precision and his own convergence gap) of his placement P(x_opt)."""
    import ansatz as AZ
    E = model_energy(model)
    t0 = time.time()
    xs, e1, e0, nfev = AZ.polish(E, A)
    ref = as_state(A(A.x_opt))
    dev = placement_deviation(as_state(A(xs)), ref)
    tol = it["tolerance"]
    ok = dev["max_dd"] <= tol["pair_distance_fm"] and dev["max_turn"] <= tol["relative_turn_deg"]
    return {"item": it["id"], "nuclide": it["nuclide"], "ansatz": A.key, "n_params": len(A.x_opt),
            "pass": bool(ok), "x_opt": A.x_opt.tolist(), "x_star_model": np.asarray(xs).tolist(),
            "E_x_opt": e0, "E_x_star": e1, "dE_MeV": e1 - e0,
            "deviation": {"pair_distance_fm": dev["max_dd"], "relative_turn_deg": dev["max_turn"],
                          "where_dd": dev.get("where_dd"), "where_turn": dev.get("where_turn")},
            "tolerance": tol, "nfev": nfev, "seconds": round(time.time() - t0, 1)}


def finding_free_dynamics(model, it, quick=False):
    """FINDING, not a gate: free-space fluid dynamics at his placement (residuals, hold at T = 0, the pocket bath then
    damping, a kick then damping). His placements are ansatz optima, not free equilibria even of his own V (physics
    worker, receipts/equil.json), so this measures the model, not agreement with a result of his."""
    p = protocol()
    st = as_state(it["state"])
    sys_ = model.system(st["kinds"])
    x = (st["C"] - st["C"].mean(0))[None]
    R = st["F"][None]
    F, tau = model.forces(sys_, x, R)
    F, tau = _np(F)[0], _np(tau)[0]
    out = {"item": it["id"], "nuclide": it["nuclide"], "A": len(st["kinds"]),
           "residual": {"max_force_MeV_fm": float(np.linalg.norm(F, axis=-1).max()),
                        "max_torque_MeV": float(np.linalg.norm(tau, axis=-1).max()),
                        "note": "diagnostic: a contact reaction may balance it; the hold test decides"},
           "tests": {}}
    if len(st["kinds"]) < 2:
        out["pass"] = True
        out["tests"]["hold"] = {"ok": True, "note": "one knot"}
        return out
    h = model.h
    # 1 hold at T = 0 from rest
    ok, rec, _ = hold_run(model, sys_, model.rest(sys_, x, R), it, p["t_hold"], h, 0.0, 0.0, 0)
    out["tests"]["hold"] = {"ok": ok, **rec}
    if not ok:
        out["pass"] = False
        out["failed"] = "hold"
        return out
    # 2 pocket bath, then damping back
    B = p["seeds"]
    xb, Rb = np.repeat(x, B, 0), np.repeat(R, B, 0)
    sb = model.rest(sys_, xb, Rb)
    _, rec, sb = hold_run(model, sys_, sb, it, p["t_hold"], h, p["T_bath"], p["gamma"], 1000)
    sb = model.run(sys_, sb, int(round(p["t_quench"] / h)), h, 0.0, p["gamma"], 2000)
    ok, dev = final_deviation(sb, it)
    out["tests"]["bath"] = {"ok": ok, "during": rec, "after_damping": dev, "T_MeV": p["T_bath"],
                            "gamma_c_per_fm": p["gamma"], "seeds": B}
    if not ok:
        out["pass"] = False
        out["failed"] = "bath"
        return out
    # 3 kick knot 0 (translation and twist, each half the bath energy), free flight, then damping back
    s = model.rest(sys_, x, R)
    m0 = model.kinds()[st["kinds"][0]]
    dv = math.sqrt(p["kick_energy"] / m0["M_MeV"])            # (1/2) M dv^2 = E/2
    dw = math.sqrt(p["kick_energy"] / m0["I3_MeV_fm2"])       # (1/2) I3 dw^2 = E/2
    s = model.kick(sys_, s, 0, np.array([1.0, 0.0, 0.0]) * dv, dw)
    s = model.run(sys_, s, int(round(p["t_hold"] / h)), h, 0.0, 0.0, 3000)
    s = model.run(sys_, s, int(round(p["t_quench"] / h)), h, 0.0, p["gamma"], 4000)
    ok, dev = final_deviation(s, it)
    out["tests"]["kick"] = {"ok": ok, "after_damping": dev, "dv_c": dv, "dw_c_per_fm": dw}
    out["pass"] = ok
    if not ok:
        out["failed"] = "kick"
    return out


def gate_rankings(model, split):
    rows, fails = [], []
    for it in curated(split, "ranking"):
        lo, hi = as_state(it["states"]["lower"]), as_state(it["states"]["higher"])
        E = []
        for s in (lo, hi):
            sys_ = model.system(s["kinds"])
            E.append(float(_np(model.energy(sys_, (s["C"] - s["C"].mean(0))[None], s["F"][None]))[0]))
        ok = E[0] < E[1]
        rows.append({"item": it["id"], "E_star": E[0], "E_rival": E[1], "ok": ok})
        if not ok:
            fails.append(f"{it['id']}: E(star) {E[0]:.2f} >= E({it['higher']}) {E[1]:.2f}")
    return {"rows": rows, "fails": fails, "pass": not fails}


def gate(model, split="dev", nuclides=None, out_path=None, stop_on_fail=False, log=print, findings=False):
    """Score a model. split='all' (dev + reserved) is a real gate; 'dev' is a rehearsal the contestant may see."""
    t0 = time.time()
    rep = {"judge": identity(), "split": split, "model": model.name, "model_identity": model.identity(),
           "protocol": protocol(), "date": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    rep["G0_manifest"] = audit_manifest(model)
    log(f"G0 manifest: pass={rep['G0_manifest']['pass']} OURS terms {rep['G0_manifest']['ours_terms']}, "
        f"params {rep['G0_manifest']['parameters']}")
    rep["G1_constants"] = gate_constants(model)
    log(f"G1 constants: pass={rep['G1_constants']['pass']}")
    he4 = next(it for it in curated("dev", "placement") if it["nuclide"] == "4He")
    rep["G2_laws"] = gate_laws(model, he4["state"])
    log(f"G2 laws: pass={rep['G2_laws']['pass']} {rep['G2_laws']['fails']}")
    import ansatz as AZ
    maps, _ = AZ.capture()
    fit, finds = [], []
    devids = {x["id"] for x in curated("dev", "placement")}
    for it in curated(split, "placement"):
        if not it["gated"] or (nuclides and it["nuclide"] not in nuclides):
            continue
        if len(it["state"]["kinds"]) < 2:
            fit.append({"item": it["id"], "nuclide": it["nuclide"], "pass": True, "note": "one knot"})
            continue
        r = gate_ansatz(model, it, maps[AZ.key_for(it)])
        r["split"] = "dev" if it["id"] in devids else "reserved"
        log(f"G3 {it['nuclide']}: pass={r['pass']} dd {r['deviation']['pair_distance_fm']:.4f} fm "
            f"turn {r['deviation']['relative_turn_deg']:.3f} deg (tol {it['tolerance']['pair_distance_fm']:.4f}, "
            f"{it['tolerance']['relative_turn_deg']:.3f}) dE {r['dE_MeV']:.3f}")
        if r["split"] == "reserved":     # a reserved placement's numbers stay out of the contestant's view
            r = {"item": "reserved", "pass": r["pass"], "split": "reserved"}
        fit.append(r)
        if findings and r.get("split") == "dev":
            f = finding_free_dynamics(model, it)
            finds.append(f)
            log(f"F3 {it['nuclide']}: free dynamics hold={f['tests'].get('hold', {}).get('ok')} "
                f"{f.get('failed') or ''}")
        if stop_on_fail and not r["pass"]:
            break
    rep["G3_ansatz_fitness"] = {"rows": fit, "pass": all(r["pass"] for r in fit) and bool(fit),
                                "passed": sum(r["pass"] for r in fit), "of": len(fit)}
    rep["F3_free_dynamics_findings"] = {"rows": finds, "gated": False,
                                        "note": "reported, not gated: his placements are ansatz optima"}
    rep["G4_rankings"] = gate_rankings(model, split)
    if split == "all":
        devids = {it["id"] for it in curated("dev", "ranking")}
        rep["G4_rankings"]["rows"] = [r if r["item"] in devids else {"item": "reserved", "ok": r["ok"]}
                                      for r in rep["G4_rankings"]["rows"]]
        nres = sum(1 for r in rep["G4_rankings"]["rows"] if r["item"] == "reserved" and not r["ok"])
        rep["G4_rankings"]["fails"] = [f for f in rep["G4_rankings"]["fails"] if f.split(": ")[0] in devids] + \
            ([f"{nres} reserved ranking(s) fail"] if nres else [])
    log(f"G4 rankings: pass={rep['G4_rankings']['pass']} "
        f"{sum(r['ok'] for r in rep['G4_rankings']['rows'])}/{len(rep['G4_rankings']['rows'])}")
    claimed = {}
    if hasattr(model, "observables"):
        claimed = model.observables() or {}
    cat = {it["id"]: it for it in catalogue(split)}
    rows = []
    for iid, v in claimed.items():
        it = cat.get(iid)
        if it is None or not isinstance(it.get("tolerance"), (int, float)):
            continue
        rows.append({"item": iid, "value": v, "ok": abs(v - it["value"]) <= it["tolerance"]})
    rep["G5_claims"] = {"rows": rows, "pass": all(r["ok"] for r in rows), "claimed": len(rows)}
    gates = ["G0_manifest", "G1_constants", "G2_laws", "G3_ansatz_fitness", "G4_rankings", "G5_claims"]
    rep["pass"] = all(rep[g]["pass"] for g in gates)
    rep["seconds"] = round(time.time() - t0, 1)
    if out_path:
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        Path(out_path).write_text(json.dumps(rep, indent=1, default=float) + "\n")
    return rep


# ------------------------------------------------------------------------------------------------ CLI
def load_state_file(path):
    d = json.loads(Path(path).read_text())
    if "trefoils" in d:   # zoo shape / assemblies variant
        tr = d["trefoils"]
        return {"kinds": [t["kind"] for t in tr], "C": [t["centre"] for t in tr], "F": [t["frame"] for t in tr],
                "blocks": [t.get("block", "") for t in tr], "names": [t.get("name", str(q)) for q, t in enumerate(tr)]}
    if "q" in d and "c" in d:   # live-relaxed cache: c flat (A*3), q flat (A*4, w x y z), kinds string
        kinds = [k for k in d["kinds"]]
        A = len(kinds)
        C = np.asarray(d["c"], float).reshape(A, 3)
        Q = np.asarray(d["q"], float).reshape(A, 4)
        return {"kinds": kinds, "C": C, "F": [quat_to_mat(q) for q in Q]}
    return d


def quat_to_mat(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def export_js():
    its = [it for it in curated("dev") if it["kind"] in ("placement", "static_v", "predicate")]
    g = geo()
    data = {"version": CFG.get("version", "tripwire-v0"), "items": its,
            "templates": {k: {"LOC": g.LOC[k].tolist(), "TAN": g.TAN[k].tolist(), "rt": g.RT[k],
                              "ds": g.L[k] / g.M.N_S, "curve": g.curve[k].tolist()} for k in "pn"},
            "his_constants": {"G_S": g.M.G_S, "G_M": g.M.G_M, "G_B": g.M.G_B, "C_FB": g.M.C_FB, "R_E": g.M.R_E,
                              "R_PI": g.M.R_PI, "R_2PI": g.M.R_2PI, "ALPHA": g.M.ALPHA, "HBAR_C": g.M.HBAR_C,
                              "R2_EP": g.M.R2_EP_V32, "N_TAU": g.M.N_TAU, "N_S": g.M.N_S},
            "rmax": g.rmax}
    STATES_FILE.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    return STATES_FILE


def main(a):
    if not a:
        sys.exit(__doc__)
    if a[0] == "identity":
        print(identity())
    elif a[0] == "counts":
        import catalogue as C
        res = json.loads(RESERVED.read_text())["items"] if RESERVED.exists() else None
        print(json.dumps(C.counts(catalogue("dev"), res), indent=1))
    elif a[0] == "state":
        nuc, path = a[1], a[2]
        pid = a[a.index("--path") + 1] if "--path" in a else None
        st = load_state_file(path)
        if pid:
            tw = Tripwire(pid, nuc, bury="--no-bury" not in a, lock="--no-bury" not in a)
            try:
                tw.check(st, 0)
                print(json.dumps({"ok": True}))
            except TripwireAbort as e:
                print(json.dumps(e.receipt, indent=1, default=float))
                sys.exit(3)
        else:
            print(json.dumps(check_state(nuc, st, stop_at_first=False), indent=1, default=float))
    elif a[0] == "export-js":
        print(export_js())
    elif a[0] == "unlock":
        print(unlock(a[1], a[2]))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
