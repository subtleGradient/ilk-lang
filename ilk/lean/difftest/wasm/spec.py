#!/usr/bin/env python3
"""spec: the WebAssembly specification's own tests, run through the model (the proof note's step 2).

    eval "$(tools/wasm-toolchain env)"; python3 spec.py [--phase 1|2|3] [--suite DIR] [--wasmdiff PATH] [--json OUT]

The suite is WebAssembly/testsuite at the commit tools/wasm-toolchain pins (its core .wast files: the spec authors'
own assertions, which every engine also runs). `wasm-tools json-from-wast` turns each file into modules and commands.
A module enters when the model can hold it: no imports, globals initialised by constants, active data segments at
constant offsets. An `assert_return`, `assert_trap` or `action` is run when the function it invokes, and every
function that one can call, uses only admitted instructions; the others get a stub that is never reached. Calls on one
instance run in order on one state (`wasmdiff --script`). After a call is left out, the later calls on a module with a
memory or a mutable global are not counted, since their state would no longer be the spec's. Results are compared
with the expected values: integers exactly, a float's bits exactly, `nan:canonical` and `nan:arithmetic` as the spec
defines them. Exit 0 only if every assertion run agrees.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "ilk/mc"))
sys.path.insert(0, str(HERE))
import wasm  # noqa: E402
import gen  # noqa: E402
import decode_parity  # noqa: E402

FILES = {
    "1": "address block br br_if br_table call endianness fac forward global i32 i64 if int_exprs int_literals labels "
         "left-to-right load local_get local_set loop memory memory_copy memory_fill memory_grow memory_size memory_trap "
         "return select stack store switch traps unreachable unwind conversions const bulk".split(),
    "2": "simd_address simd_load simd_store simd_bitwise simd_boolean simd_i8x16_cmp simd_const".split(),
    "3": "f64_cmp f64 conversions float_literals const float_misc".split(),
}
SUITE_SHA = "5d0c1b450fa8c1adfe2224a045c84f04156b08b2"
QUIET, EXP, FRAC = 1 << 51, 0x7FF << 52, (1 << 52) - 1


def suite_dir(arg):
    if arg:
        return Path(arg)
    d = Path(os.environ.get("ILK_WASM", Path.home() / ".local/opt/ilk-wasm")) / f"testsuite-{SUITE_SHA[:12]}"
    if not d.is_dir():
        raise SystemExit(f"spec: no suite at {d}; `tools/wasm-toolchain install` puts it there")
    return d


def admissible(m, admitted):
    """Indices of the functions whose instructions, and whose callees' (transitively), are all admitted."""
    funcs = m.funcs()
    own = [all(decode_parity.name(i.op) in admitted for i in f.body) and f.rest is None for f in funcs]
    calls = [{i.imm[0] for i in f.body if i.op.name == "call"} for f in funcs]
    ok = set()
    changed = True
    good = {k for k, o in enumerate(own) if o}
    while changed:
        changed = False
        for k in list(good):
            if not calls[k] <= good:
                good.discard(k)
                changed = True
    return good


def lean_module(b, good):
    lm = gen.lean_module(b)
    for k, f in enumerate(lm["funcs"]):
        if k not in good:
            f["body"] = "000b"
    return lm


def arg_val(a):
    t, v = a["type"], a["value"]
    if t == "v128":
        w = {"i8": 8, "i16": 16, "i32": 32, "i64": 64, "f32": 32, "f64": 64}[a["lane_type"]]
        n = sum((int(x) & ((1 << w) - 1)) << (w * i) for i, x in enumerate(v))
        return ["v128", str(n)]
    if t in ("i32", "f32"):
        return [t, str(int(v) & 0xFFFFFFFF)]
    return [t, str(int(v) & 0xFFFFFFFFFFFFFFFF)]       # i64, f64: the spec's JSON writes integers signed


def matches(exp, got):
    """exp: a json-from-wast expected value; got: the model's typed string."""
    t = exp["type"]
    gt, gv = got.split(":", 1)
    if gt != t:
        return False
    if t in ("i32", "i64"):
        return int(exp["value"]) & ((1 << (32 if t == "i32" else 64)) - 1) == int(gv)
    if t in ("f32", "f64"):
        g = int(gv)
        v = exp["value"]
        if v == "nan:canonical":
            return g & ~(1 << 63) == EXP | QUIET
        if v == "nan:arithmetic":
            return g & EXP == EXP and g & QUIET != 0
        return int(v) & ((1 << (32 if t == "f32" else 64)) - 1) == g
    if t == "v128":
        return int(arg_val(exp)[1]) == int(gv)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", default="1")
    ap.add_argument("--suite")
    ap.add_argument("--wasmdiff", default=str(HERE.parent / ".lake/build/bin/wasmdiff"))
    ap.add_argument("--json")
    a = ap.parse_args()
    admitted = decode_parity.admitted()
    suite = suite_dir(a.suite)
    files = [f for p in ("1", "2", "3") if p <= a.phase for f in FILES[p]] if a.phase in "123" else FILES["1"]
    files = list(dict.fromkeys(files))
    per = {}
    fails = []
    total = Counter()
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        scripts, expects = [], []
        for name in files:
            src = suite / f"{name}.wast"
            if not src.is_file():
                per[name] = {"missing": True}
                continue
            wd = td / name
            wd.mkdir()
            r = subprocess.run(["wasm-tools", "json-from-wast", str(src), "-o", str(wd / "x.json"), "--wasm-dir", str(wd)],
                               capture_output=True, text=True)
            if r.returncode:
                per[name] = {"error": r.stderr[:200]}
                continue
            cmds = json.loads((wd / "x.json").read_text())["commands"]
            st = Counter()
            cur = None          # [id, module, good, stateful, calls, expects, broken]
            named = {}

            def flush():
                if cur and cur[4]:
                    scripts.append({"id": cur[0], "lean": cur[1], "calls": cur[4]})
                    expects.append((name, cur[0], cur[5]))
            for c in cmds:
                if c["type"] == "module":
                    flush()
                    cur = None
                    st["modules"] += 1
                    try:
                        b = (wd / c["filename"]).read_bytes()
                        m = wasm.decode(b)
                        if m.of("import") or m.of("start"):
                            raise ValueError("imports or start")
                        good = admissible(m, admitted)
                        lm = lean_module(b, good)
                    except Exception as ex:
                        st["modules left out"] += 1
                        continue
                    stateful = bool(m.of("memory")) or any(g.v[1] for g in m.of("global"))
                    cur = [f"{name}:{c['line']}", lm, good, stateful, [], [], False]
                    if c.get("name"):
                        named[c["name"]] = cur
                    st["modules run"] += 1
                    continue
                if c["type"] not in ("assert_return", "assert_trap", "action"):
                    continue
                act = c["action"]
                if act.get("type") != "invoke":
                    continue
                target = named.get(act.get("module")) if act.get("module") else cur
                st["assertions"] += 1
                if target is None or target is not cur:
                    st["left out: module"] += 1
                    continue
                f = cur[1]["exports"].get(act["field"])
                plain = all(x["type"] in ("i32", "i64", "f32", "f64", "v128") for x in act["args"] + c.get("expected", []))
                if f is None or f not in cur[2] or (cur[6] and cur[3]) or not plain:
                    st["left out: instructions"] += 1
                    cur[6] = True
                    continue
                cur[4].append({"f": f, "args": [arg_val(x) for x in act["args"]]})
                cur[5].append((c["type"], c.get("expected", []), c["line"], act["field"]))
                st["run"] += 1
            flush()
            per[name] = dict(st)
            total.update(st)
        inp, outp = td / "scripts", td / "out"
        inp.write_text("\n".join(json.dumps(s) for s in scripts) + "\n")
        subprocess.run([a.wasmdiff, "--script", str(inp), str(outp)], check=True)
        outs = {json.loads(l)["id"]: json.loads(l) for l in outp.read_text().splitlines() if l}
        passed = 0
        for name, mid, exps in expects:
            o = outs.get(mid)
            if o is None or "error" in o:
                fails.append({"file": name, "module": mid, "error": o and o.get("error")})
                continue
            for (kind, exp, line, field), (t, vals) in zip(exps, o["out"]):
                ok = (t == 1) if kind == "assert_trap" else (t == 0 and (kind == "action" or (
                    len(vals) == len(exp) and all(matches(e, g) for e, g in zip(exp, vals)))))
                if ok:
                    passed += 1
                else:
                    fails.append({"file": name, "line": line, "invoke": field, "kind": kind, "model": [t, vals],
                                  "expected": exp})
    rep = {"suite": f"WebAssembly/testsuite@{SUITE_SHA}", "phase": a.phase, "files": per, "totals": dict(total),
           "passed": passed, "failed": len(fails), "first_failures": fails[:20],
           "verdict": "SPEC TESTS PASS" if not fails and total["run"] else "SPEC TESTS FAIL"}
    print(json.dumps({k: v for k, v in rep.items() if k != "files"}, indent=1)[:5000])
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    return 0 if not fails and total["run"] else 1


if __name__ == "__main__":
    sys.exit(main())
