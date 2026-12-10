#!/usr/bin/env python3
"""The gap tracker (REPORT-SHAPE §8): what is still synthetic, what run is missing, how confident the numbers are,
how far they sit from observations of reality and from the ideal state, and the most valuable next runs.

Reads what build.py wrote (index.json, build.json, tables/, figdata/, verdicts.json) and writes
  gaps.json   {header, products: [...], gaps: [R1..R10, I1..I11 rows of §8], next_runs: [...], ambiguities}
  gaps.md     one line per product, then the reality and ideal gaps, then the top of the queue

  python3 proto/amtflow/report/gaps.py [REPORT_DIR]          # default: proto/amtflow/report

next_runs is ranked by score = stratum weight x value / (N/144)^2: the primary strata in PREREG §2 order first;
within a stratum, the runs that unlock a verdict soonest (the base pair and ladder, chaos, the negative control,
mirror, swaps, then seeds to 8, the lobe set, topology and the other ladder axes). Runs already in the index as
usable REAL runs (done or running) are left out. The unattended loop can take the queue from the top.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import products as P  # noqa: E402
import schema as S  # noqa: E402

# which run categories feed which product (for "what run is missing")
FEEDS = {
    "tables/runs": ["base"], "tables/ic_check": ["base"], "tables/ladder": ["base", "ladder_axes"],
    "tables/chaos": ["chaos"], "tables/pn": ["base", "chaos"], "tables/swap": ["swap"], "tables/mirror": ["mirror"],
    "tables/lifetimes": ["base", "lobes", "topology"], "tables/lobes": ["lobes"], "tables/his_numbers": ["base"],
    "tables/budget": [], "verdicts": ["base", "chaos", "p_med", "mirror", "swap", "seeds8", "lobes"],
    "figdata/F1": ["base", "chaos"], "figdata/F2": ["chaos"], "figdata/F3": ["base"], "figdata/F4": ["base"],
    "figdata/F5": ["base"], "figdata/F6": ["base"], "figdata/F7": ["swap"], "figdata/F8": ["lobes"],
    "figdata/F9": ["bsweep"], "figdata/F10": ["hero"], "figdata/F11": ["hero"], "figdata/F12": ["base", "chaos", "p_med", "mirror", "swap"],
    "figdata/V1": ["hero"], "figdata/V2": ["hero"], "figdata/V3": ["hero"], "figdata/V4": ["hero", "lobes"],
}
# products whose real builder needs a source build.py does not read yet (not a run): stated, not hidden
NEEDS_SOURCE = {
    "tables/ic_check": "the IC check receipts of proto/amtflow/receipts/ (format to fix with the solver's check.py)",
    "tables/his_numbers": "instrument measurements of wall speed, pipe speed, swirl at r_t, anapole ratio, spin area",
    "tables/lobes": "geometry numbers per lobe combination from the IC builder",
    "tables/budget": "per-host budget reports (GPU hours, bytes free)",
    "figdata/F4": "a builder for p/n histograms at the F4 times (data is in the summaries)",
    "figdata/F5": "a builder for (Q, R) histograms at the F5 times (data is in the summaries)",
    "figdata/F6": "a builder for spectra at the F6 times (data is in the summaries)",
    "figdata/F7": "a builder from tables/swap",
    "figdata/F8": "a builder from tables/lifetimes", "figdata/F9": "the b_u sweep runs and a builder",
    "figdata/F10": "hero runs and a pointer builder", "figdata/F11": "hero runs and a pointer builder",
    "figdata/F2": "a builder from the D series (computed in build.py, not yet exported)",
    "figdata/F3": "a builder from tables/ladder", **{f"figdata/V{i}": "hero runs and a manifest builder" for i in range(1, 5)},
}

REALITY = [  # id, observation, value, comparable, why (REPORT-SHAPE §8.1)
    ("R1", "proton stability", "tau_p > 1e34 yr", "no", "horizon 200 tau0 = 2.5e-22 s; we report only 'no loss of identity within T'"),
    ("R2", "free-neutron lifetime", "878.4 +- 0.5 s", "no", "7.0e26 tau0; an activated rate in his theory; only the ordinal proxy of PREREG §3 and the cavitation margin"),
    ("R3", "magnetic moments", "mu_p = +2.7928, mu_n = -1.9130 mu_N", "partly", "flow analogue 1/2 int x cross w dV along the axis; its sign cannot differ unless put in by hand"),
    ("R4", "proton charge radius", "0.84075 fm", "no", "charge is a boundary condition of the exterior potential, not in the flow"),
    ("R5", "neutron mean-square charge radius", "-0.1155 fm^2", "no", "needs a charge density, which the flow model lacks"),
    ("R6", "spin 1/2", "hbar/2 each", "partly", "angular impulse ratio p/n and its conservation; the absolute value needs his density"),
    ("R7", "mass difference", "1.2933 MeV", "partly", "kinetic-energy ratio E_n/E_p; MeV only with the stated normalisation"),
    ("R8", "mirror partners", "exact mirrors", "yes", "mirror control residual"),
    ("R9", "Delta lifetime", "5.6e-24 s = 4.5 tau0", "ordinal only", "uuu and ddd stand in for Delta++ and Delta- by our extrapolation"),
    ("R10", "charged pion", "2.6e-8 s", "no", "2e16 tau0; the 2-lobe figure-eight's t_life as a flow fact only"),
]
IDEAL = [
    ("I1", "every deciding metric converged (GCI < 5 % at three grids)"), ("I2", "his equations only: no OURS term"),
    ("I3", "the cavity as a free boundary with his traction conditions"), ("I4", "compressible medium with c and v_s"),
    ("I5", "one unambiguous flow reading and one viscosity from him"), ("I6", "every IC from his geometry"),
    ("I7", ">= 16 seeds on every compared pair"), ("I8", "box-independent (1.5x box)"), ("I9", "no SYNTHETIC record left"),
    ("I10", "light nuclides as multi-knot flows"), ("I11", "every product reproducible from run.json and the commit"),
]


def _load(p):
    p = Path(p)
    return json.loads(p.read_text()) if p.is_file() else None


def planned_runs():
    """Every run the campaign wants, with its category, value and reason (PREREG §7, REPORT-SHAPE §2)."""
    out = []
    weights = {s: w for s, w in zip(S.PRIMARY, (3.0, 2.0, 1.5))}
    order = list(S.PRIMARY) + [s for s in S.strata() if s not in S.PRIMARY]
    for st in order:
        w = weights.get(st, 0.5)

        def add(ic, N, seed, variant, cat, value, why, control="none", pair=None):
            out.append({"run": S.run_id(ic, st, N, seed, variant), "stratum": S.stratum_id(st), "ic": ic, "grid": N, "seed": seed,
                        "variant": variant, "control": control, "pair_with": pair, "category": cat, "why": why,
                        "score": round(w * value / (N / 144) ** 2, 4)})
        for N, v in zip(S.LADDER_GRIDS, (10, 9, 8)):
            for ic in ("p", "n"):
                add(ic, N, 0, None, "base", v, "base p/n pair, resolution ladder (PREREG §7.2)")
        for N in S.LADDER_GRIDS:
            for ic in ("p", "n"):
                for s in (1, 2):
                    add(ic, N, s, None, "base", 7, "sweep seeds {0,1,2} (§7.5)")
        for N in S.LADDER_GRIDS[1:]:
            for ic in ("p", "n"):
                for s in range(3):
                    add(ic, N, s, "chaos", "chaos", 7, "chaos control at the two finest grids (§7.1)", "chaos", S.run_id(ic, st, N, s))
            for s in range(3):
                add("p_med", N, s, None, "p_med", 6, "negative control p_med vs n (§7.3)")
        for ic in ("p", "n"):
            add(ic, 192, 0, "mirror", "mirror", 5, "mirror control (§7.4)", "mirror", S.run_id(ic, st, 192, 0))
        for x in S.SWAPS:
            if x == "X_sgn" and st[1] != "R2":
                continue
            for ic in ("n", "p"):
                add(ic, 192, 0, x, "swap", 4, f"null swap {x}, {'n with p' if ic == 'n' else 'p with n'}'s factor (§7.3)", f"swap:{x}", S.run_id(ic, st, 192, 0))
        for N in S.LADDER_GRIDS[1:]:
            for ic in ("p", "n", "p_med"):
                for s in range(3, S.SEEDS_REFINE):
                    add(ic, N, s, None, "seeds8", 3, "8 seeds per kind (H0 support needs >= 8; grade B)")
            for ic in S.IC_LOBES:
                for s in range(3):
                    add(ic, N, s, None, "lobes", 3, "lobe combinations for H1b at the two finest grids")
        for ic in S.IC_CONTROLS:
            add(ic, 192, 0, None, "topology", 2, "topology control (§7.4)")
        for var, N in (("cfl0.25", 192), ("cfl0.125", 192), ("box1.5", 192), ("f64", 144), ("dealias_alt", 192)):
            for ic in ("p", "n"):
                add(ic, N, 0, var, "ladder_axes", 2, f"ladder axis {var} (§7.2)", f"ladder:{var}", S.run_id(ic, st, N, 0))
        if st == S.PRIMARY[0]:
            for ic in ("p", "n"):
                add(ic, 256, 0, "hero", "hero", 2.5, "hero run: slices, tracers, video fields (F10, F11, V1-V4)")
    return out


def track(report: Path = HERE, top=60):
    report = Path(report)
    idx = (_load(report / "index.json") or {"runs": []})["runs"]
    build = _load(report / "build.json") or {}
    have = {r["run"] for r in idx if r.get("usable") and r["status"] in ("done", "running")}
    plan = planned_runs()
    missing = [r for r in plan if r["run"] not in have]
    missing.sort(key=lambda r: -r["score"])
    by_cat = {}
    for r in missing:
        if r["stratum"] == S.stratum_id(S.PRIMARY[0]):
            by_cat.setdefault(r["category"], []).append(r["run"])

    # ---- per product
    prods = []
    files = {f"tables/{n}": report / "tables" / f"{n}.json" for n in S.TABLES}
    files |= {f"figdata/{f}": report / "figdata" / f"{f}.json" for f in S.FIGDATA}
    files["verdicts"] = report / "verdicts.json"
    verd = _load(report / "verdicts.json") or {"rows": []}
    for name, f in files.items():
        doc = _load(f)
        if doc is None:
            prods.append({"product": name, "status": "missing", "synthetic_fraction": None, "missing_runs": None, "note": "not built"})
            continue
        frac = doc.get("header", {}).get("synthetic_fraction", doc.get("synthetic_fraction"))
        if name == "verdicts":
            rows = doc["rows"]
            frac = sum(r["synthetic"] for r in rows) / max(1, len(rows))
        status = "synthetic" if frac >= 1 else "real" if frac == 0 else "partial"
        cats = FEEDS.get(name, [])
        miss = {c: len(by_cat.get(c, [])) for c in cats if by_cat.get(c)}
        example = next((by_cat[c][0] for c in cats if by_cat.get(c)), None)
        conf = None
        if name in ("tables/pn", "verdicts", "tables/ladder"):
            conv = build.get("converged", {})
            conf = {s: {"ladder_converged": sum(bool(v) for v in c.values()) / max(1, len(c))} for s, c in conv.items()}
            pn = _load(report / "tables" / "pn.json")
            for r in (pn or {}).get("rows", []):
                if not r["synthetic"] and r.get("ratio_to_floor") is not None and r["metric"] in ("w999", "s999", "D_sh", "Z"):
                    c = conf.setdefault(r["stratum"], {})
                    c["chaos_margin_min"] = min(c.get("chaos_margin_min", math.inf), r["ratio_to_floor"])
        prods.append({"product": name, "status": status, "synthetic_fraction": frac,
                      "missing_runs": miss or None, "example_missing": example, "needs_source": NEEDS_SOURCE.get(name),
                      "confidence": conf, "reality": [g[0] for g in REALITY if name in _REALITY_FEEDS.get(g[0], [])],
                      "distance_to_ideal": {"I9_synthetic_fraction": frac}})

    # ---- reality and ideal (§8)
    tables = {n: (_load(report / "tables" / f"{n}.json") or {"rows": []})["rows"] for n in S.TABLES}
    gaps = []
    for gid, obs, val, comp, why in REALITY:
        feeds = _REALITY_FEEDS.get(gid, [])
        real_rows = [r for n in feeds if n.startswith("tables/") for r in tables[n.split("/")[1]] if not r["synthetic"]]
        status = "not_comparable" if comp == "no" else ("real" if real_rows else "synthetic")
        if gid in ("R3", "R6", "R7") and real_rows:
            status, why = "partial", why + " (the quantity itself is not yet computed by the instruments or build.py)"
        dist = None
        if gid == "R8":
            res = [r["residual"] for r in tables["mirror"] if not r["synthetic"]]
            dist = max(res) if res else None
        if gid == "R9":
            lt = [r["t_life_median"] for r in tables["lifetimes"] if not r["synthetic"] and r["ic"] in ("uuu", "ddd")]
            dist = max(abs(math.log(t / 4.5)) for t in lt) if lt else None
        if gid == "R1":
            pl = [r for r in tables["lifetimes"] if not r["synthetic"] and r["ic"] == "p"]
            dist = None if not pl else ("no loss within T" if all(r["censored_count"] == r["n_seeds"] for r in pl) else "lost identity (a model-level failure)")
        if gid in ("R8", "R9") and dist is None:
            status = "synthetic"
        gaps.append({"id": gid, "kind": "reality", "target": f"{obs}: {val}", "our_product": feeds, "status": status,
                     "distance": dist, "note": (f"not comparable, because {why}" if comp == "no" else why)})
    real_v = [r for r in verd["rows"] if not r["synthetic"]]
    conv = build.get("converged", {})
    ideal_val = {
        "I1": (sum(all(c.values()) for c in conv.values()) / len(conv)) if conv else None,
        "I2": {s: r.get("ours_terms") for s, r in {r["stratum"]: r for r in real_v}.items()} or None,
        "I7": min((r["n_seeds"] for r in real_v), default=None),
        "I8": sum(1 for r in tables["ladder"] if not r["synthetic"] and r["axis"] == "box") or None,
        "I9": sum(p["synthetic_fraction"] or 0 for p in prods) / max(1, len(prods)),
    }
    notes = {"I3": "not done; needs a free-boundary solver with his traction conditions (NG l.647-655)",
             "I4": "not done at M0-M2; M3 carries v_s only", "I5": "open questions Q1-Q3 (GOVERNING.md §8, not yet written)",
             "I6": "count of ICs with OURS geometry: needs the IC builder's provenance", "I10": "not queued tonight",
             "I11": "needs a re-run of one sweep run on the other host"}
    for gid, wish in IDEAL:
        v = ideal_val.get(gid)
        gaps.append({"id": gid, "kind": "ideal", "target": wish, "our_product": None,
                     "status": "not_comparable" if gid in notes and v is None else ("synthetic" if v is None else "partial"),
                     "distance": v, "note": notes.get(gid)})
    doc = {"header": P.header(rows=[{"synthetic": p["status"] != "real"} for p in prods]), "products": prods, "gaps": gaps,
           "next_runs": missing[:top], "next_runs_total": len(missing), "planned_total": len(plan),
           "ambiguities": [list(a) for a in S.AMBIGUITIES]}
    (report / "gaps.json").write_text(json.dumps(P._clean(doc), indent=1) + "\n")
    L = ["# Gaps", "", f"{len(have)} usable REAL runs; {len(missing)} of {len(plan)} planned runs missing.", "",
         "## Products", ""]
    for p in prods:
        sf = p["synthetic_fraction"]
        mr = ", ".join(f"{k} {v}" for k, v in (p["missing_runs"] or {}).items()) or "none"
        conf = ""
        if p.get("confidence"):
            conf = "; " + ", ".join(f"{s}: ladder {c.get('ladder_converged', 0):.0%}" + (f", chaos margin {c['chaos_margin_min']:.2g}" if "chaos_margin_min" in c else "")
                                    for s, c in p["confidence"].items())
        src = f"; real builder needs {p['needs_source']}" if p.get("needs_source") and p["status"] != "real" else ""
        L.append(f"- `{p['product']}`: {p['status'].upper()} (synthetic {sf if sf is None else f'{sf:.0%}'}); missing runs (primary stratum): {mr}{conf}{src}")
    L += ["", "## Against reality (§8.1)", ""]
    L += [f"- {g['id']} {g['target']}: {g['status']}; distance {g['distance']}; {g['note']}" for g in gaps if g["kind"] == "reality"]
    L += ["", "## Against the ideal (§8.2)", ""]
    L += [f"- {g['id']} {g['target']}: {g['status']}; {g['distance']}{'; ' + g['note'] if g['note'] else ''}" for g in gaps if g["kind"] == "ideal"]
    L += ["", f"## Next runs (top {min(top, len(missing))} of {len(missing)})", ""]
    L += [f"{i + 1}. `{r['run']}` ({r['score']}): {r['why']}" for i, r in enumerate(missing[:top])]
    L += ["", "## Ambiguities in PREREG / REPORT-SHAPE and the readings taken", ""]
    L += [f"- {a}: {q} -> {c}" for a, q, c in S.AMBIGUITIES]
    (report / "gaps.md").write_text("\n".join(L) + "\n")
    return doc


_REALITY_FEEDS = {"R1": ["tables/lifetimes"], "R2": ["tables/lifetimes"], "R3": ["tables/pn"], "R6": ["tables/pn"],
                  "R7": ["tables/pn"], "R8": ["tables/mirror"], "R9": ["tables/lifetimes"], "R10": ["tables/lifetimes"]}


if __name__ == "__main__":
    d = track(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)
    print(f"gaps: {sum(p['status'] == 'synthetic' for p in d['products'])} synthetic, "
          f"{sum(p['status'] == 'partial' for p in d['products'])} partial, {sum(p['status'] == 'real' for p in d['products'])} real "
          f"products; {d['next_runs_total']} runs to go; top: {d['next_runs'][0]['run'] if d['next_runs'] else None}")
