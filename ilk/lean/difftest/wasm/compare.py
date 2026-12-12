#!/usr/bin/env python3
"""compare: the verdict of the WebAssembly differential test (README.md beside this file).

    python3 compare.py 'out/cases.*' 'out/lean.*' 'out/wt.*' 'out/v8.*' ... [--min-random N] [--phase P] [--json OUT]

Each `*` is a shard's suffix: for out/cases.3 the outputs are out/lean.3, out/wt.3, .... The files are read in step,
one module per line, so memory stays small however many cases there are. Per case, first the engines among
themselves (each against the first), then the model against every engine:
  * trapped or not; the results, exactly, except that a NaN result is compared as the spec allows it (4.3.3): a
    JavaScript engine shows only that it is a NaN (its numbers need not keep the payload), and on Wasmtime, which shows
    the bits, a NaN the model gives must be met by an arithmetic NaN (quiet bit set);
  * the window's bytes; the pages; the globals;
  * memory outside the window: every byte an engine changed there (nonzero; all of it was zero before) must be a byte
    the model says it stored, with that value, and every nonzero byte the model stored there must be the engine's.
A module an engine refuses, or the model cannot decode, fails the run. So does a model verdict of `invalid` or out of
fuel, and an instruction of the phase's list (gen.PHASE1, 2, 3) with fewer than --min-random cases (const counts
each of a function's 16 values). Exit 0 only with no disagreement and full coverage.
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
    return bits & NAN_EXP == NAN_EXP and bits & ((1 << 52) - 1) != 0


def same_result(a, b, js, exact=False):
    """exact: the instruction's NaN results are deterministic (f64.const, f64.reinterpret_i64 keep the bits), so the
    bits must match where both sides show them."""
    if a == b:
        return True
    if exact and not js:
        return False
    ta, va = a.split(":")
    tb, vb = b.split(":")
    if ta != "f64" or tb != "f64":
        return False
    x, y = int(va), int(vb)
    if is_nan(x) and is_nan(y):
        return js or (x & QUIET != 0 and y & QUIET != 0)
    return False


def same_memory(m, e):
    stored = dict((a, b) for a, b in m)
    changed = dict((a, b) for a, b in e)
    return all(stored.get(a) == b for a, b in changed.items()) and all(not b or changed.get(a) == b for a, b in stored.items())


class Verdict:
    def __init__(self):
        self.cover, self.verdicts = Counter(), Counter()
        self.bad_engines, self.bad_model, self.errors = [], [], []
        self.engine_cases = 0

    def module(self, t, mo, outs, names):
        mid = t["id"]
        exact = "f64.trunc" not in t["subjects"]
        for ci, c in enumerate(t["cases"]):
            k = 16 if t["family"] == "const" else 1
            for s in t["subjects"]:
                self.cover[s] += k
            ref = outs[0]["out"][ci]
            for nm, o in zip(names[1:], outs[1:]):
                e = o["out"][ci]
                js = not ("wasmtime" in nm and "wasmtime" in names[0])
                self.engine_cases += 1
                if not (e[0] == ref[0] and len(e[1]) == len(ref[1]) and all(same_result(x, y, js, exact) for x, y in zip(ref[1], e[1]))
                        and e[2] == ref[2] and same_memory(ref[3], e[3]) and e[4:] == ref[4:]):
                    if len(self.bad_engines) < 50:
                        self.bad_engines.append({"id": mid, "case": ci, "c": c, names[0]: ref, nm: e, "subjects": t["subjects"]})
                    self.verdicts["engine disagreement"] += 1
            m = mo["out"][ci]
            self.verdicts[{0: "returned", 1: "trapped", 2: "invalid", 3: "out of fuel"}[m[0]]] += 1
            why = None
            if m[0] != ref[0]:
                why = "trap"
            else:
                for nm, o in zip(names, outs):
                    e = o["out"][ci]
                    js = "wasmtime" not in nm
                    if len(e[1]) != len(m[1]) or not all(same_result(x, y, js, exact) for x, y in zip(m[1], e[1])):
                        why = f"results ({nm})"
                        break
                if why is None and m[2] != ref[2]:
                    why = "window"
                if why is None and not same_memory(m[3], ref[3]):
                    why = "memory outside the window"
                if why is None and m[4] != ref[4]:
                    why = "pages"
                if why is None and m[5] != ref[5]:
                    why = "globals"
            if why:
                self.verdicts["model disagreement"] += 1
                if len(self.bad_model) < 50:
                    self.bad_model.append({"id": mid, "case": ci, "why": why, "c": c, "model": m, names[0]: ref,
                                           "subjects": t["subjects"]})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("model")
    ap.add_argument("engines", nargs="+")
    ap.add_argument("--min-random", type=int, default=100000)
    ap.add_argument("--phase", choices=("1", "2", "3", "all"), default="1")
    ap.add_argument("--json")
    ap.add_argument("--partial", action="store_true")
    ap.add_argument("--wat", action="store_true", help="print the first disagreeing module's text")
    a = ap.parse_args()
    v = Verdict()
    names = None
    shards = sorted(Path(a.cases).parent.glob(Path(a.cases).name))
    for cp in shards:
        suffix = cp.name.split(".", 1)[1]
        hs = [open(f.replace("*", suffix)) for f in [a.model] + a.engines]
        for line in open(cp):
            if not line.strip():
                continue
            t = json.loads(line)
            got = [json.loads(h.readline() or "null") for h in hs]
            mo, outs = got[0], got[1:]
            if names is None:
                names = [o["engine"] if o else "?" for o in outs]
            broken = False
            for nm, o in zip(["model"] + names, got):
                if o is None or o.get("id") != t["id"] or "error" in o:
                    v.errors.append(f"{t['id']}: {nm}: {o.get('error') if o else 'missing'}")
                    broken = True
            if not broken:
                v.module(t, mo, outs, names)
    phases = {"1": gen.PHASE1, "2": gen.PHASE2, "3": gen.PHASE3,
              "all": gen.PHASE1 + gen.PHASE2 + gen.PHASE3}
    want = phases[a.phase]
    short = {s: v.cover[s] for s in want if v.cover[s] < a.min_random}
    ok = (not v.bad_engines and not v.bad_model and not v.errors and not short and not v.verdicts["invalid"]
          and not v.verdicts["out of fuel"] and shards and names and len(set(names)) == 4)
    rep = {"engines": names, "cases": sum(n for k, n in v.verdicts.items() if "disagreement" not in k),
           "engine_comparisons": v.engine_cases, "verdicts": dict(v.verdicts), "errors": v.errors[:20],
           "short_coverage": short, "first_engine_disagreements": v.bad_engines[:10],
           "first_model_disagreements": v.bad_model[:10], "coverage": dict(sorted(v.cover.items())),
           "verdict": "WASM DIFFTEST PARTIAL" if ok and (a.partial or a.min_random < 100000) else "WASM DIFFTEST PASS" if ok else "WASM DIFFTEST FAIL"}
    print(json.dumps({k: x for k, x in rep.items() if k != "coverage"}, indent=1)[:8000])
    print(rep["verdict"])
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
