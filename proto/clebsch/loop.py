#!/usr/bin/env python3
"""loop: theory variants -> GPU relaxation -> predictions -> gaps against measured nuclei -> complexity-ranked table.

One run relaxes every (theory, charge A, seed) at once in a single batch (clebsch.ilk's relax column), measures each
steady state (energy, Hopf charge, energy radius), turns them into the predictions the dictionary names, and scores
them against reality (AME2020 binding, IAEA charge radii). The rule for initial fields is a function of (A, seed,
theory) only: no per-nucleus placements.

  python3 proto/clebsch/loop.py [--tier vulkan|c99] [--N 64] [--hq 160] [--amax 4] [--seeds 2] [--laps 12]
                                [--steps 400] [--theories NAME,...] [--cap-s S] [--no-check] [--no-score]

Dictionary D1 (each rule is a stroke): baryon number A = Hopf charge Q; a nucleus is the lowest steady state of
charge A; mass = field energy; charge radius is proportional to the energy radius.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "ref"))
sys.path.insert(0, str(HERE))
import spec as S                    # noqa: E402
import clebsch_ctypes as CT          # noqa: E402

M_NUC_KEV = 938918.7                 # (m_p + m_n)/2 in keV, CODATA 2022 rounded: b(A) = (B/A) / M_NUC
R_PROTON = 0.84075                   # fm, CODATA 2022 (the IAEA table's 0.8783 is the older electron-scattering value)

# The theories: the paper's energy 1/4 (U:U - 4) with our changes T1 (Clebsch pair on the sphere) and T2 (static
# energy = +L), cavitation strength zeta, hyperelastic gamma. Strokes are counted by strokes() below.
THEORIES = {
    "amt-z02": dict(zeta=0.02, gamma=0.0),
    "amt-z05": dict(zeta=0.05, gamma=0.0),
    "amt-z03-g1": dict(zeta=0.03, gamma=0.01),
}
T1 = "T1 Clebsch pair as a point on the sphere"
TWEAKS = {0: [T1, "T2 static energy = +L"],                      # per energy form
          1: [T1],                                               # T00 is the paper's own energy density
          2: [T1, "T3 vorticity energy added to T00"],
          # the linear-E(A) test's invariant candidates (preregistered; spec.py docstring)
          3: [T1, "T2 static energy = +1/4 (S:S - 4)", "T4 the S:S half of U:U alone"],
          4: [T1, "T2 static energy = +1/4 A:A", "T5 the A:A half of U:U alone"],
          5: [T1, "T6 static energy = (-det U - 1)/2"]}


def theory(name: str) -> dict:
    """a named theory, or one written as z<zeta>-g<gamma>[-t<form>] (e.g. z0.02-g0.1, z0.04-g0-t2): the paper's energy
    at those constants. form 0 (default) is the Lagrangian, 1 the section 4.1 T00, 2 T00 plus vorticity, 3 SS, 4 AA,
    5 det (spec.py)."""
    if name in THEORIES:
        return {"form": 0, **THEORIES[name]}
    parts = dict((p[0], float(p[1:])) for p in name.split("-"))
    return {"zeta": parts.get("z", 0.02), "gamma": parts.get("g", 0.0), "form": int(parts.get("t", 0))}
DICTIONARY = ["A = Hopf charge", "r_charge proportional to r_energy"]


def strokes(th: dict) -> dict:
    """golf strokes: every change to the paper, every free constant, every dictionary rule, every extra term."""
    free = (th.get("form", 0) != 4) + (th["gamma"] != 0)   # zeta (not read by form 4, AA); gamma when present
    terms = (th["gamma"] != 0)                       # hyperelastic e^2 is the paper's own C1 term, but it is a term
    tweaks = len(TWEAKS[th.get("form", 0)])
    return {"tweaks": tweaks, "free": free, "dictionary": len(DICTIONARY), "terms": int(terms),
            "total": tweaks + free + len(DICTIONARY) + int(terms)}


def code_strokes() -> int:
    """the GPU code's size in tokens (comments and the generated headers excluded): every vulkan kernel and its shared
    _amt.glsl. One number for the engine; theories that need new kernel code add to it."""
    import re
    root = HERE.parent / "clebsch.ilk" / "impl" / "vulkan"
    n = 0
    for f in sorted(root.glob("*.comp")) + sorted(root.glob("_*.glsl")):
        text = re.sub(r"//[^\n]*|/\*.*?\*/", " ", f.read_text(), flags=re.S)
        n += len(re.findall(r"[A-Za-z_]\w*|\d+\.?\d*(?:e[-+]?\d+)?|\S", text))
    return n


# ------------------------------------------------------------------------------------------------- reality

def reality(amax: int) -> dict:
    """for each A <= amax, the most bound measured nuclide (AME2020, no '#' estimates): b = (B/A)/m_N, and its
    charge radius over the proton's (IAEA table) when measured."""
    best = {}
    for line in (HERE / "data" / "mass_1.mas20.txt").read_text().splitlines()[36:]:
        if len(line) < 80:
            continue
        try:
            A, Z, el = int(line[14:19]), int(line[9:14]), line[20:23].strip()
        except ValueError:
            continue
        ba = line[54:67].strip()
        if A > amax or "#" in ba or "*" in ba or A < 2:
            continue
        ba = float(ba)
        if A not in best or ba > best[A][0]:
            best[A] = (ba, Z, el)
    radii = {}
    for row in (HERE / "data" / "charge_radii.csv").read_text().splitlines()[1:]:
        z, sym, n, a, r = row.split(",")[:5]
        if r:
            radii[(int(z), int(a))] = float(r)
    out = {}
    for A, (ba, Z, el) in sorted(best.items()):
        r = radii.get((Z, A))
        out[A] = {"nuclide": f"{A}{el}", "b": ba / M_NUC_KEV, "rho": None if r is None else r / R_PROTON}
    return out


# ------------------------------------------------------------------------------------------------- one batch

def initial(N, h, A, seed, zeta):
    """the uniform initial rule: spec.init at size 1.2 A^(1/3), widened by 10% steps until the peak load is under 0.9."""
    R = 1.2
    for _ in range(12):
        n = S.init(N, h, A, seed, R)
        if zeta * S.density(n, h, 0.0, 0.0)[1].max() < 0.9:
            return n, R
        R *= 1.1
    return n, R


def run(args):
    if not args.no_check:
        root = HERE.parent.parent
        r = subprocess.run([sys.executable, str(root / "ilk" / "ilk.py"), "check", str(HERE.parent / "clebsch.ilk"),
                            "--col", "relax"], capture_output=True, text=True)
        print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-500:])
        if r.returncode:
            sys.exit("ilk check failed: not running unverified cells")
    names = args.theories.split(",") if args.theories else list(THEORIES)
    N, hq = args.N, args.hq
    h = hq / 1024
    jobs, fields, prm = [], [], []
    for name in names:
        th = theory(name)
        for A in range(1, args.amax + 1):
            for seed in range(args.seeds):
                n, R = initial(N, h, A, seed, th["zeta"])
                jobs.append({"theory": name, "A": A, "seed": seed, "R0": R})
                fields.append(n)
                prm.append([th["zeta"], th["gamma"], -1.0, th["form"]])
    B = len(jobs)
    print(f"batch: {B} configurations on {N}^3 (h={h}), {args.tier}; theories {names}", flush=True)
    bt = CT.Batch(np.stack(fields), np.array(prm), hq)
    t0, prevE = time.time(), None
    for lap in range(args.laps):
        bt.run(args.steps, args.tier)
        E = bt.st.reshape(B, 4)[:, 0].astype(np.float64)
        dts = bt.st.reshape(B, 4)[:, 1]
        with np.errstate(invalid="ignore"):
            rel = np.abs(E - prevE) / np.abs(E) if prevE is not None else np.full(B, np.inf)
        rel = np.where(np.isfinite(E), rel, 0.0)       # a configuration that failed (nan) does not hold the batch
        prevE = E.copy()
        print(f"lap {lap:2d} {time.time() - t0:7.1f}s  max rel dE {np.nanmax(rel):.2e}  dt [{dts.min():.1e}, {dts.max():.1e}]",
              flush=True)
        if np.all(rel < args.tol):
            break
        if args.cap_s and time.time() - t0 > args.cap_s:
            print(f"capped at {args.cap_s:.0f}s after lap {lap}: unconverged configurations are used as they stand", flush=True)
            args.capped = True
            break
    wall = time.time() - t0
    F = bt.fields()
    rows = []
    for j, job in enumerate(jobs):
        th = theory(job["theory"])
        o = S.observe(F[j], h, th["zeta"], th["gamma"], th["form"])
        rows.append({**job, **o, "steps": (lap + 1) * args.steps, "rel_dE": float(rel[j]), "dt": float(dts[j])})
    return rows, wall, F, jobs


# ------------------------------------------------------------------------------------------------- scoring

def score(rows, amax):
    real = reality(amax)
    out = {}
    for name in sorted({r["theory"] for r in rows}):
        th = theory(name)
        best = {}
        for r in rows:
            if r["theory"] != name or not all(math.isfinite(r[k]) for k in ("E", "Q", "r_rms", "edge")) \
                    or abs(r["Q"] - r["A"]) > 0.35 * r["A"] or r["edge"] > 0.01:
                continue                        # topology lost, or touching the box: not a steady state of charge A
            if r["A"] not in best or r["E"] < best[r["A"]]["E"]:
                best[r["A"]] = r
        pred, errs = {}, []
        e1 = best.get(1)
        for A in range(2, amax + 1):
            p = {"nuclide": real.get(A, {}).get("nuclide")}
            if e1 and A in best:
                p["b"] = 1 - best[A]["E"] / (A * e1["E"])
                p["rho"] = best[A]["r_rms"] / e1["r_rms"]
                rb, rr = real[A]["b"], real[A]["rho"]
                p["gap_b"] = math.log(p["b"] / rb) if p["b"] > 0 else 5.0     # unbound where reality is bound
                errs.append(p["gap_b"])
                if rr:
                    p["gap_rho"] = math.log(p["rho"] / rr)
                    errs.append(p["gap_rho"])
            else:
                errs.append(5.0)                # no steady state of this charge: the worst gap
                p["missing"] = True
            pred[A] = p
        loss = math.sqrt(sum(e * e for e in errs) / len(errs)) if errs else math.inf
        out[name] = {"theory": th, "strokes": strokes(th), "loss": loss, "pred": pred,
                     "E1_norm": e1["E_norm"] if e1 else None, "r1": e1["r_rms"] if e1 else None}
    # the null model: no physics, b = mean measured b, rho = A^(1/3)
    bs = [real[A]["b"] for A in range(2, amax + 1)]
    mb = sum(bs) / len(bs)
    nerr = []
    for A in range(2, amax + 1):
        nerr.append(math.log(mb / real[A]["b"]))
        if real[A]["rho"]:
            nerr.append(math.log(A ** (1 / 3) / real[A]["rho"]))
    out["_null"] = {"loss": math.sqrt(sum(e * e for e in nerr) / len(nerr)), "strokes": {"total": 1}}
    return out, real


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", default="vulkan")
    ap.add_argument("--N", type=int, default=64)
    ap.add_argument("--hq", type=int, default=160)
    ap.add_argument("--amax", type=int, default=4)
    ap.add_argument("--seeds", type=int, default=2)
    ap.add_argument("--laps", type=int, default=12)
    ap.add_argument("--steps", type=int, default=400)
    ap.add_argument("--tol", type=float, default=2e-5)
    ap.add_argument("--theories", default="")
    ap.add_argument("--cap-s", type=float, default=0, help="stop after the lap that passes this wall time (0: none)")
    ap.add_argument("--no-check", action="store_true")
    ap.add_argument("--no-score", action="store_true", help="record the steady states only; read no measured data")
    ap.add_argument("--out", default=str(HERE / "runs"))
    args = ap.parse_args()
    args.capped = False
    rows, wall, F, jobs = run(args)
    sc, real = (None, None) if args.no_score else score(rows, args.amax)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rec = {"stamp": stamp, "args": vars(args), "wall_s": wall, "rows": rows}
    if args.no_score:
        rec["theories"] = {n: {"theory": theory(n), "strokes": strokes(theory(n))} for n in dict.fromkeys(r["theory"] for r in rows)}
    else:
        rec.update(score=sc, reality=real)
    (out / f"{stamp}.json").write_text(json.dumps(rec, indent=1, default=float))
    np.savez_compressed(out / f"{stamp}-fields.npz", fields=F.astype(np.float32), jobs=json.dumps(jobs))
    print(f"\nwall {wall:.1f}s for {len(rows)} configurations · {out / (stamp + '.json')}")
    print("\nper configuration:")
    for r in rows:
        print(f"  {r['theory']:12s} A={r['A']} seed={r['seed']}  E/NORM {r['E_norm']:.4f}  Q {r['Q']:+.3f}  r {r['r_rms']:.3f}"
              f"  load {r['load_max']:.2f}  edge {r['edge']:.4f}")
    if args.no_score:
        return
    print("\nreality:", {A: (v["nuclide"], f"b={v['b']:.5f}", f"rho={v['rho']:.3f}" if v["rho"] else "rho=-") for A, v in real.items()})
    print(f"\nGPU code: {code_strokes()} tokens (every theory below runs the same kernels)")
    print(f"\n{'theory':14s} {'strokes':>7s} {'loss':>7s}  per A: b (pred/real), rho (pred/real)")
    for name, s in sorted(sc.items(), key=lambda kv: (kv[1]["loss"], kv[1]["strokes"]["total"])):
        if name == "_null":
            print(f"{'null model':14s} {s['strokes']['total']:7d} {s['loss']:7.3f}  b = mean measured, rho = A^(1/3)")
            continue
        parts = []
        for A, p in s["pred"].items():
            if p.get("missing"):
                parts.append(f"A{A}: none")
            else:
                parts.append(f"A{A}: b {p['b']:.4f}/{real[A]['b']:.5f} rho {p['rho']:.2f}/"
                             + (f"{real[A]['rho']:.2f}" if real[A]['rho'] else "-"))
        print(f"{name:14s} {s['strokes']['total']:7d} {s['loss']:7.3f}  " + " · ".join(parts))


if __name__ == "__main__":
    main()
