#!/usr/bin/env python3
"""The gap tracker (REPORT-SHAPE §8): what is still synthetic, what run is missing, how confident the numbers are,
how far they sit from observations of reality and from the ideal state, and the most valuable next runs.

Reads what build.py wrote (index.json, build.json, tables/, figdata/, verdicts.json) and writes
  gaps.json   {header, products: [...], gaps: [R1..R10, I1..I11 rows of §8], next_runs: [...], ambiguities}
  gaps.md     one line per product, then the reality and ideal gaps, then the top of the queue

  python3 proto/amtflow/report/gaps.py [REPORT_DIR]          # default: proto/amtflow/report

next_runs follows PLAN §3 in the loop's order (report/plan.py): the pair, its chaos twins and mirrors in the primary
strata, coarse before fine; swaps; lobes; the other ladder axes; secondary levels and readings; hero; stretch;
then the refinement candidates. Runs already in the index as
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


def _category(it):
    if it["control"] == "chaos":
        return "chaos"
    if it["control"] == "mirror":
        return "mirror"
    if it["ic"] == "p_med":
        return "p_med"
    if (it.get("variant") or "").startswith(("cfl", "box", "f64", "sig", "dealias")):
        return "ladder_axes"
    if it["tier"] == "hero":
        return "hero"
    return {"pair": "base", "gate": "base", "levels": "base", "reading": "base", "stretch": "base", "swap": "swap",
            "n384": "base", "seeds256": "seeds8", "m2r2": "base", "rest": "base", "ladder": "ladder_axes", "hero": "hero", "refine": "seeds8",
            "lobe": "topology" if it["ic"] in S.IC_CONTROLS else "lobes"}.get(it["category"], it["category"])


def planned_runs():
    """PLAN §3's queue in the loop's order (report/plan.py), then the refinement candidates the rules of PLAN §4 may
    add (seeds 3-7 of the pair at the two finest grids of each primary stratum). Score: higher first, following
    the order (information per GPU-minute by the orchestrator's categories)."""
    import plan
    q = plan.queue()
    for st in S.PRIMARY:
        for N in S.LADDER_GRIDS[1:]:
            for ic in ("p", "n", "p_med"):
                for s in range(3, S.SEEDS_REFINE):
                    q.append(plan.item("refine", ic, st, N, s, block="Q6", why="8 seeds per kind (H0 support; grade B)"))
    out = []
    for i, it in enumerate(q):
        if it.get("hold"):                      # held (a hold, not an exclusion): not asked for
            continue
        out.append({**it, "stratum": S.stratum_id(it["stratum"]), "grid": it["N"], "category": _category(it),
                    "score": round(1000.0 / (1 + i), 4)})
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
                rtf = P.fnum(r.get("ratio_to_floor"))
                if not r["synthetic"] and rtf is not None and rtf == rtf and r["metric"] in ("w999", "s999", "D_sh", "Z"):
                    c = conf.setdefault(r["stratum"], {})
                    c["chaos_margin_min"] = min(c.get("chaos_margin_min", math.inf), rtf)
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
            res = [P.fnum(r["residual"]) for r in tables["mirror"] if not r["synthetic"] and P.fnum(r["residual"]) is not None]
            dist = max(res) if res else None
        if gid == "R9":
            lt = [P.fnum(r["t_life_median"]) for r in tables["lifetimes"] if not r["synthetic"] and r["ic"] in ("uuu", "ddd")
                  and P.fnum(r["t_life_median"])]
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
    # instrument checks the morning report must read correctly (PREREG §7.4, A30/A31)
    mt = [r for r in tables["mirror"] if not r["synthetic"]]
    inst = {"mirror_growth_definition": build.get("mirror_growth_definition"),
            "mirror_growth": {"new_definition": {str(k): sum(1 for r in mt if r.get("grows_faster_than_chaos") is k) for k in (True, False, None)},
                              "old_definition": {str(k): sum(1 for r in mt if r.get("grows_old_definition") is k) for k in (True, False, None)}},
            "strata_failing_mirror_growth": {k: v for k, v in (build.get("mirror_growth_fail") or {}).items() if v},
            "mirror_precision_test": {k: v["status"] for k, v in (build.get("mirror_precision_test") or {}).items()},
            "scaled_box_p_med": {"A-005 as written (D_sh in fm)": build.get("pmed_scaled_explains"),
                                 "A-007 (own box units)": build.get("pmed_scaled_explains_a007"),
                                 "A-007 detail": build.get("a007_detail")},
            "unexplained": build.get("unexplained")}
    doc_inst = inst
    doc = {"header": P.header(rows=[{"synthetic": p["status"] != "real"} for p in prods]), "products": prods, "gaps": gaps,
           "instrument_checks": doc_inst,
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
    L += ["", "## Instrument checks", "",
          f"- mirror residual growing faster than chaos (PREREG §7.4; A31 definition in build.json): new definition "
          f"{inst['mirror_growth']['new_definition']}, old definition {inst['mirror_growth']['old_definition']} (rows True/False/None)",
          f"- strata whose PREREG cells read instrument_check_failed for it: {inst['strata_failing_mirror_growth'] or 'none'}",
          f"- float64 precision test (n/n_bar, p/p_bar at N 96): {inst['mirror_precision_test'] or 'not run yet'}",
          f"- scaled-box p_med explains the negative control: A-005 as written {inst['scaled_box_p_med']['A-005 as written (D_sh in fm)']}; "
          f"A-007 {inst['scaled_box_p_med']['A-007 (own box units)']}",
          f"- unexplained, no verdict: {inst['unexplained'] or 'none'}"]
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
