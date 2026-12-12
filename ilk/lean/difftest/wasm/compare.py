#!/usr/bin/env python3
"""compare: the verdict of the WebAssembly differential test (README.md beside this file).

    python3 compare.py CASES MODEL.out ENGINE.out... [--min-random N] [--phase P] [--json OUT]

Per case, first the engines among themselves, then the model against them:
  * trapped or not; the results, exactly, except that a NaN result is compared as the spec allows it (4.3.3: a
    canonical NaN where every NaN input is canonical, else an arithmetic one; a JavaScript engine shows only that it
    is a NaN, since its numbers may not keep the payload); the window's bytes; the pages; the globals;
  * memory outside the window: every byte an engine changed (nonzero there; all of it was zero before) must be a byte
    the model says it stored, with the same value, and every byte the model stored there must be the engine's (a
    stored 0 leaves no trace on either side).
A module an engine refuses, or the model cannot decode, fails the run. So does an admitted instruction (subset.toml
[wasm], the phase's list) with fewer than --min-random cases (const counts each value), or a family with a model
verdict of `invalid` or out of fuel. Exit 0 only with no disagreement and full coverage.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen  # noqa: E402

NAN_EXP = 0x7FF << 52
QUIET = 1 << 51


def is_nan(bits):
    return bits & NAN_EXP == NAN_EXP and bits & ((1 << 52) - 1)


def same_result(a, b, js):
    """a: the reference side (model or engine) and b an engine; both typed strings."""
    if a == b:
        return True
    ta, va = a.split(":")
    tb, vb = b.split(":")
    if ta != "f64" or tb != "f64":
        return False
    x, y = int(va), int(vb)
    if is_nan(x) and is_nan(y):
        return js or (x & QUIET and y & QUIET)            # JS engines: any NaN; else both arithmetic (the spec's set)
    return False


def load(path):
    out = {}
    for line in open(path):
        if line.strip():
            d = json.loads(line)
            out[d["id"]] = d
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("model")
    ap.add_argument("engines", nargs="+")
    ap.add_argument("--min-random", type=int, default=100000)
    ap.add_argument("--phase", default="1")
    ap.add_argument("--json")
    ap.add_argument("--partial", action="store_true")
    a = ap.parse_args()
    model = load(a.model)
    engines = [load(p) for p in a.engines]
    names = []
    for e in engines:
        names.append(next((d["engine"] for d in e.values()), "?"))
    cover, verdicts = Counter(), Counter()
    bad_engines, bad_model, errors = [], [], []
    for line in open(a.cases):
        if not line.strip():
            continue
        t = json.loads(line)
        mid = t["id"]
        outs = [e.get(mid) for e in engines]
        mo = model.get(mid)
        for nm, o in zip(names, outs):
            if o is None or "error" in o:
                errors.append(f"{mid}: {nm}: {o and o.get('error') or 'missing'}")
        if mo is None or "error" in mo:
            errors.append(f"{mid}: model: {mo and mo.get('error') or 'missing'}")
        if any(o is None or "error" in o for o in outs) or mo is None or "error" in mo:
            continue
        for ci, c in enumerate(t["cases"]):
            k = 16 if t["family"] == "const" else 1
            for s in t["subjects"]:
                cover[s] += k
            ref = outs[0]["out"][ci]
            for nm, o in zip(names[1:], outs[1:]):
                e = o["out"][ci]
                js = not ("wasmtime" in nm and "wasmtime" in names[0])      # a JS engine on either side: NaN as a class
                if not (e[0] == ref[0] and len(e[1]) == len(ref[1]) and all(same_result(x, y, js) for x, y in zip(ref[1], e[1]))
                        and e[2:] == ref[2:]):
                    bad_engines.append({"id": mid, "case": ci, "c": c, names[0]: ref, nm: e})
            m = mo["out"][ci]
            verdicts[{0: "returned", 1: "trapped", 2: "invalid", 3: "out of fuel"}[m[0]]] += 1
            why = None
            if m[0] != ref[0]:
                why = "trap"
            else:
                for nm, o in zip(names, outs):
                    e = o["out"][ci]
                    js = "wasmtime" not in nm
                    if len(e[1]) != len(m[1]) or not all(same_result(x, y, js) for x, y in zip(m[1], e[1])):
                        why = f"results ({nm})"
                        break
                    if "wasmtime" in nm:                     # the spec's NaN set, on the one engine that shows the bits
                        for x, y in zip(m[1], e[1]):
                            if x.startswith("f64:") and is_nan(int(x[4:])) and not int(y[4:]) & QUIET:
                                why = f"non-arithmetic NaN ({nm})"
                if why is None and m[2] != ref[2]:
                    why = "window"
                if why is None:
                    stored = {aa: b for aa, b in m[3]}
                    changed = {aa: b for aa, b in ref[3]}
                    if any(stored.get(aa) != b for aa, b in changed.items()) or any(b and changed.get(aa) != b for aa, b in stored.items()):
                        why = "memory outside the window"
                if why is None and m[4] != ref[4]:
                    why = "pages"
                if why is None and m[5] != ref[5]:
                    why = "globals"
            if why:
                bad_model.append({"id": mid, "case": ci, "why": why, "c": c, "model": m, names[0]: ref,
                                  "wat_hint": t["subjects"]})
    phases = {"1": gen.PHASE1, "2": gen.PHASE1 + gen.PHASE2, "3": gen.PHASE1 + gen.PHASE2 + gen.PHASE3}
    want = phases.get(a.phase, gen.PHASE1)
    short = {s: cover[s] for s in want if cover[s] < a.min_random}
    ok = not bad_engines and not bad_model and not errors and not short and not verdicts["invalid"] and not verdicts["out of fuel"]
    rep = {"engines": names, "cases": sum(verdicts.values()), "model_verdicts": dict(verdicts),
           "engine_disagreements": len(bad_engines), "model_disagreements": len(bad_model), "errors": errors[:20],
           "short_coverage": short, "coverage": dict(sorted(cover.items())),
           "first_engine_disagreements": bad_engines[:10], "first_model_disagreements": bad_model[:10],
           "verdict": ("WASM DIFFTEST PASS" if ok and not a.partial else "WASM DIFFTEST PARTIAL" if ok else "WASM DIFFTEST FAIL")}
    print(json.dumps({k: v for k, v in rep.items() if k not in ("coverage",)}, indent=1)[:6000])
    print(rep["verdict"])
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
