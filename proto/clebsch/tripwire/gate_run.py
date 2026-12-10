"""Gate run: score what exists, write the reports and the graveyard records. Heavy: run on tosh (AGENTS.md).

    python3 gate_run.py models OUTDIR                 # spec-d1, spec-d1-tether, m02-bare through every gate (torch)
    python3 gate_run.py states OUTDIR [--jobs J]      # zoo free + blocks (latest rounds), the live relax cache
    python3 gate_run.py bury OUTDIR                   # graveyard records from OUTDIR's reports (gold, light)

`models` and `states` need the reserved file (TRIPWIRE_RESERVED) for the gate split; `states` uses dev items only
(paths never see reserved items). Reports: OUTDIR/model-<name>.json, OUTDIR/states-<lane>.json.
"""
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tripwire as T  # noqa: E402

WALL = T.ROOT / "proto" / "clebsch" / "wallchart" / "data"
ELEMENT = None


def nuclide_label(Z, N):
    """'4He' style label for (Z, N); star nuclides use the catalogue's own label."""
    global ELEMENT
    if ELEMENT is None:
        d = json.loads((WALL / "assemblies.json").read_text())
        ELEMENT = {(n["Z"], n["N"]): n["id"] for n in d["nuclides"]}
    return ELEMENT.get((Z, N), f"Z{Z}N{N}")


def cmd_models(out):
    import contestants as CT
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for m in CT.models():
        print(f"== {m.name}", flush=True)
        rep = T.gate(m, split="all", out_path=out / f"model-{m.name}.json", findings=True,
                     log=lambda s: print("  " + s, flush=True))
        print(f"== {m.name}: pass={rep['pass']} ({rep['seconds']} s)", flush=True)


def _one(args):
    lane, path = args
    st = T.load_state_file(path)
    d = json.loads(Path(path).read_text())
    Z = d.get("Z", st["kinds"].count("p"))
    N = d.get("N", st["kinds"].count("n"))
    nuc = nuclide_label(Z, N)
    t0 = time.time()
    res = T.check_state(nuc, st, "dev", stop_at_first=False)
    bad = [r for r in res if not r["ok"]]
    return {"lane": lane, "file": str(Path(path).relative_to(T.ROOT)), "nuclide": nuc, "Z": Z, "N": N,
            "A": len(st["kinds"]), "ok": not bad,
            "first": None if not bad else {"item": bad[0]["item"], "deviation": bad[0]["deviation"],
                                           "detail": bad[0]["detail"]},
            "failed_items": [r["item"] for r in bad],
            "items": {r["item"]: r["value"] for r in res if not isinstance(r["value"], dict)},
            "seconds": round(time.time() - t0, 2)}


def cmd_states(out, jobs):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    lanes = {
        "zoo-free": sorted((WALL / "zoo" / "best").glob("*.json")),
        "zoo-blocks": sorted((WALL / "zoo-blocks" / "best").glob("*.json")),
        "live-relax": sorted((WALL / "live-relaxed").glob("*.json")),
    }
    meta = {
        "zoo-free": json.loads((WALL / "zoo" / "best.json").read_text())["round"] if (WALL / "zoo" / "best.json").exists() else None,
        "zoo-blocks": json.loads((WALL / "zoo-blocks" / "best.json").read_text())["round"] if (WALL / "zoo-blocks" / "best.json").exists() else None,
    }
    for lane, files in lanes.items():
        if not files:
            print(f"{lane}: no files", flush=True)
            continue
        # light ones first, heavy last, so progress shows
        files.sort(key=lambda p: p.stat().st_size)
        t0 = time.time()
        with ProcessPoolExecutor(jobs) as ex:
            rows = list(ex.map(_one, [(lane, p) for p in files], chunksize=4))
        for p, r in zip(files, rows):
            if lane == "live-relax":
                d = json.loads(p.read_text())
                r["version"], r["V_placement"], r["V_quench"] = d.get("version"), d.get("V_placement"), d.get("V_quench")
                r["source"] = d.get("key", "").split(":")[-2] if d.get("key") else None
        summ = {"lane": lane, "round": meta.get(lane), "judge": T.identity(), "n": len(rows),
                "ok": sum(r["ok"] for r in rows), "seconds": round(time.time() - t0, 1),
                "first_fail_by_item": {}, "fail_by_item": {}}
        for r in rows:
            if r["first"]:
                summ["first_fail_by_item"][r["first"]["item"]] = summ["first_fail_by_item"].get(r["first"]["item"], 0) + 1
            for i in r["failed_items"]:
                summ["fail_by_item"][i] = summ["fail_by_item"].get(i, 0) + 1
        (out / f"states-{lane}.json").write_text(json.dumps({"summary": summ, "rows": rows}, indent=1,
                                                            default=float) + "\n")
        print(json.dumps(summ), flush=True)


def cmd_bury(out):
    out = Path(out)
    gate_id = out.name
    made = []
    for p in sorted(out.glob("model-*.json")):
        rep = json.loads(p.read_text())
        if rep["pass"]:
            continue
        fails = {g: rep[g].get("fails") or [r for r in rep[g].get("rows", []) if not r.get("pass", r.get("ok", True))]
                 for g in ("G0_manifest", "G1_constants", "G2_laws", "G3_ansatz_fitness", "G4_rankings", "G5_claims")
                 if not rep[g]["pass"]}
        g3 = rep["G3_ansatz_fitness"]
        ev = {"summary": "; ".join(f"{g}: {len(v)} failing" for g, v in fails.items()),
              "report": str(p.relative_to(T.ROOT)), "report_sha256": T.sha256_file(p), "judge": rep["judge"],
              "model_identity": rep["model_identity"], "G0": rep["G0_manifest"]["fails"],
              "G0_counts": {"ours_terms": rep["G0_manifest"]["ours_terms"], "his_terms": rep["G0_manifest"]["his_terms"],
                            "parameters": rep["G0_manifest"]["parameters"]},
              "G2": rep["G2_laws"]["fails"], "G3": f"{g3['passed']}/{g3['of']} placements held in his ansatz",
              "G3_fails_dev": [{"item": r["item"], "deviation": r.get("deviation"), "tolerance": r.get("tolerance")}
                               for r in g3["rows"] if not r["pass"] and r.get("split") != "reserved"],
              "G3_fails_reserved": sum(1 for r in g3["rows"] if not r["pass"] and r.get("split") == "reserved"),
              "G4": rep["G4_rankings"]["fails"]}
        rec = T.bury({"item": "gate", "contestant": rep["model"]}, category="invalidated",
                     contestant={"name": rep["model"], "family": "trefoil dynamics", "identity": rep["model_identity"]},
                     test=f"tripwire gate {gate_id} ({rep['judge']}, split {rep['split']})",
                     rule="tripwire: a model passes only by reproducing his calculated results from its own "
                          "equations, every gate (manifest, constants, Lean laws, his ansatz optima, his rankings)",
                     rid=f"{time.strftime('%Y-%m-%d')}-tripwire-{gate_id}-{rep['model']}")
        rp = T.ROOT / rec
        r = json.loads(rp.read_text())
        r["evidence"] = ev
        rp.write_text(json.dumps(r, indent=1) + "\n")
        made.append(str(rec))
    for p in sorted(out.glob("states-*.json")):
        d = json.loads(p.read_text())
        s = d["summary"]
        if s["ok"] == s["n"]:
            continue
        lane = s["lane"]
        worst = [r for r in d["rows"] if not r["ok"] and r["nuclide"] in {it["nuclide"] for it in
                                                                           T.curated("dev", "placement")}]
        ev = {"summary": f"{s['n'] - s['ok']} of {s['n']} states out of tolerance (first failing item: "
                         f"{s['first_fail_by_item']})",
              "round": s.get("round"), "report": str(p.relative_to(T.ROOT)), "report_sha256": T.sha256_file(p),
              "judge": s["judge"], "fail_by_item": s["fail_by_item"],
              "his_nuclides": [{"nuclide": r["nuclide"], "file": r["file"], "first": r["first"]} for r in worst]}
        rec = T.bury({"item": "states", "path": lane}, category="tripped",
                     contestant={"name": lane, "family": "refinement path",
                                 "model": {"zoo-free": "Module 02 static V, free nucleons (zoo.py C1-C5)",
                                           "zoo-blocks": "Module 02 static V, rigid M02 blocks (zoo.py blocks lane)",
                                           "live-relax": "SPEC draft 1 quench (dyn.py, kappa 1, K_W 2000)"}[lane]},
                     test=f"tripwire gate {gate_id}: every state of the lane against the dev state items",
                     rid=f"{time.strftime('%Y-%m-%d')}-tripwire-{gate_id}-{lane}")
        rp = T.ROOT / rec
        r = json.loads(rp.read_text())
        r["evidence"] = ev
        rp.write_text(json.dumps(r, indent=1) + "\n")
        T.LOCKS.mkdir(exist_ok=True)
        T.lock_file(lane).write_text(json.dumps({"path": lane, "model": r["contestant"]["model"],
                                                 "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "grave": str(rec),
                                                 "item": next(iter(s["first_fail_by_item"]), None)}, indent=1) + "\n")
        made.append(str(rec))
    print("\n".join(made))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "models":
        cmd_models(a[1])
    elif a[0] == "states":
        cmd_states(a[1], int(a[a.index("--jobs") + 1]) if "--jobs" in a else os.cpu_count())
    elif a[0] == "bury":
        cmd_bury(a[1])
    else:
        sys.exit(__doc__)
