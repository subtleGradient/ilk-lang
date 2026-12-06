"""lawfast: fast feedback on Mayaz laws (prototype; see notes/2026-12-06-near-instant-law-checks.md).

    python ilk/lawfast.py quick PKG [--col a,b] [--tier t,u]     partial feedback, usually well under a second
    python ilk/lawfast.py sweep PKG --col gelu [--tier t,u] [--no-memo] [-j N]
                                                                  the exhaustive lines, exactly, in parallel

Two kinds of output, never mixed:

* EVIDENCE: what `ilk build` accepts. Only `ilk check` writes it to ledger.json. `quick` *reads* it: a cell
  whose ledger record passed at its current cell_hash and the current toolchain pin is REUSED, with no build.
* PARTIAL: everything else `quick` prints. It runs the rand lines in full, the first `golden` line, and a
  sentinel sample of each `exh` line (stratified bit patterns, specials, the near-misses the last sweep
  saw). It goes to build/lawfast/partial.json and never into the ledger; `ilk build` cannot see it.

`sweep` runs an `exh` line over its whole domain for every checked tier at once. Each chunk's reference is
computed once for all tiers, the comparison is run_exh's, and a chunk whose output bits (blake2b digest) a
previous sweep already judged under the same law, evidence line, checker and reference libraries reuses that
verdict. The native code always runs, so writes outside the buffer and GPU canaries are still checked.
A sweep reports what run_exh would; it does not write the ledger.
"""
import contextlib, functools, ctypes, hashlib, inspect, json, math, os, re, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
print = functools.partial(print, flush=True)  # noqa: A001
import ilk  # noqa: E402

CHUNK = 1 << 20          # floats per sweep chunk (memory: ~70 MB per worker)
STRIDE = 1 << 12         # quick: one float32 bit pattern in 4096 (~1M for gelu, ~270k for expneg)
WITNESS = 4              # near-misses kept per chunk and output digest


def out_dir(prog) -> Path:
    d = prog.root / "build" / "lawfast"
    d.mkdir(parents=True, exist_ok=True)
    return d


def verdict_pin(pin: dict) -> str:
    """The toolchain entries a verdict depends on beyond the cell hash: the interpreter, the law's libraries,
    the kernel and host (GPU drivers). Not the whole of ilk.py: its checker region is in the cell hash already,
    and its other code changes with every unrelated edit."""
    return json.dumps({k: v for k, v in pin.items() if k != "ilk.py"}, sort_keys=True)


def law_versions() -> str:
    """The libraries a law's right-hand side is evaluated with."""
    import numpy
    v = {"numpy": numpy.__version__}
    with contextlib.suppress(ImportError):
        import scipy
        v["scipy"] = scipy.__version__
    return json.dumps(v, sort_keys=True)


# ------------------------------------------------------------------------------------------- exh domain and compare

def exh_domain(ev):
    dom = " ".join([ev["kind"]] + ev["domain"])
    m = re.search(r"\[([^,\]]+),\s*([^\]]+)\]", dom)
    return (float(m.group(1)), float(m.group(2))) if m else (-math.inf, math.inf)


def judge(xs, got32, c, ev, ns):
    """run_exh's comparison for one block of inputs: returns the verdict and the figures run_exh reports."""
    import numpy as np
    lhs, _, rhs = c.cell("law").strip().splitlines()[0].partition("=")
    tol = ev["tol"]
    got = got32.astype(np.float64)
    want = np.asarray(eval(rhs.strip().replace("[:n]", ""), {}, dict(ns, x=xs.astype(np.float64))), np.float64)
    with np.errstate(invalid="ignore"):
        err = np.abs(got - want)
        t = tol["abs"] + tol["rel"] * np.where(np.isfinite(want), np.abs(want), 0.0)
        ok = (err <= t) | ((got == want) & np.isinf(want))
    margin = np.where(np.isfinite(err), err - t, np.where(ok, -np.inf, np.inf))
    fin = np.isfinite(err)
    ulp = np.spacing(np.abs(want).astype(np.float32)).astype(np.float64)
    big = fin & (np.abs(want) > tol["abs"])
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_ = np.where(big & (want != 0), err / np.abs(want), 0.0)
        ul = np.where(big & (ulp > 0), err / ulp, 0.0)
    bad = np.flatnonzero(~ok)
    with np.errstate(divide="ignore", invalid="ignore"):         # near-misses: the largest share of the tolerance used
        used = np.where(np.isfinite(err), err / np.maximum(t, 1e-300), np.where(ok, 0.0, np.inf))
    near = np.argpartition(used, -WITNESS)[-WITNESS:] if used.size > WITNESS else range(used.size)
    k = int(np.argmax(rel_)) if rel_.size else 0
    return {"n": int(xs.size), "worst": float(margin.max()) if margin.size else -math.inf, "nbad": int(bad.size),
            "fail": (f"x={float(xs[bad[0]])!r}: got {got[bad[0]]!r} want {want[bad[0]]!r}" if bad.size else None),
            "max_abs": float(np.where(fin, err, 0.0).max()) if err.size else 0.0,
            "max_rel": float(rel_.max()) if rel_.size else 0.0, "at": float(xs[k]) if xs.size else None,
            "max_ulp": float(ul.max()) if ul.size else 0.0, "nan": int(np.isnan(got).sum()),
            "near": [float(xs[i]) for i in near]}


def merge(results):
    """Fold per-block judgements, in domain order, into run_exh's figures."""
    tot = {"n": 0, "worst": -math.inf, "nbad": 0, "fails": [], "max_abs": 0.0, "max_rel": 0.0, "at": None,
           "max_ulp": 0.0, "nan": 0}
    for r in results:
        tot["n"] += r["n"]; tot["nbad"] += r["nbad"]; tot["nan"] += r["nan"]
        tot["worst"] = max(tot["worst"], r["worst"])
        tot["max_abs"] = max(tot["max_abs"], r["max_abs"]); tot["max_ulp"] = max(tot["max_ulp"], r["max_ulp"])
        if r["max_rel"] > tot["max_rel"]:
            tot["max_rel"], tot["at"] = r["max_rel"], r["at"]
        if r["fail"] and len(tot["fails"]) < 3:
            tot["fails"].append(r["fail"])
    return tot


def ev_key(c, ev) -> str:
    """What a chunk verdict depends on besides the chunk and the output bits: the law, the evidence line, the
    comparison, the namespace the law is evaluated in, and the libraries behind it."""
    h = hashlib.sha256(ilk.checker_identity())
    for part in (c.cell("law"), ev["line"], inspect.getsource(judge), inspect.getsource(exh_domain),
                 law_versions(), str(CHUNK)):
        h.update(part.encode() + b"\0")
    return h.hexdigest()[:16]


def native(fn, xs, lock):
    """Run the cell on a padded, guarded copy of xs; returns (output, wrote-outside-buffer?)."""
    import numpy as np
    n = xs.size
    pad = (-n) % 4
    xa = ilk.Arr((n + pad,), np.float32, fill=0.0)
    xa.a[:n] = xs
    if pad:
        xa.a[n:] = xs[0]
    y = ilk.Arr((n + pad,), np.float32)
    with lock:
        fn(y.ptr(), xa.ptr(), ctypes.c_long(n + pad))
    return y.a[:n].copy(), not y.guards_ok()


# ------------------------------------------------------------------------------------------------------------ sweep

def cmd_sweep(prog, only, tiers, memo_on=True, jobs=None):
    import numpy as np
    eff = ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog)))
    t0 = time.perf_counter()
    libs = ilk.write_build(prog, eff, out_dir(prog) / "build")
    tb = time.perf_counter() - t0
    ns = ilk.law_namespace()
    print(f"build {tb:.1f}s")
    rc = 0
    for c in prog.columns:
        if only and c.name not in only:
            continue
        ts = [t for t in ilk.checked_tiers(prog) if c.impl(t) and (not tiers or t in tiers)]
        for ev in ilk.parse_ev(c.cell("ev")):
            if not ev["kind"].startswith("exh"):
                continue
            rc |= sweep_line(prog, c, ev, ts, libs, ns, memo_on, jobs or os.cpu_count())
    return rc


def sweep_line(prog, c, ev, ts, libs, ns, memo_on, jobs):
    import numpy as np
    key = ev_key(c, ev)
    mpath = out_dir(prog) / f"memo-{c.name}-{key}.json"
    memo = json.loads(mpath.read_text()) if memo_on and mpath.exists() else {}
    lo, hi = exh_domain(ev)
    fns, locks = {}, {}
    for t in ts:
        fns[t] = getattr(ilk.lib_for(libs, t), f"ilk_{c.name}__{t}")
        fns[t].restype = None
        # device cells: one call at a time per process (spec.ilk: decide_gpu's cap); CPU cells are leaves
        locks[t] = threading.Lock() if prog.tiers[t].kind == "device" else contextlib.nullcontext()
    glock = threading.Lock()
    stat = {"judged": 0, "reused": 0, "native": 0.0, "judge": 0.0}

    def one(start):
        x = np.arange(start, start + CHUNK, dtype=np.uint64).astype(np.uint32).view(np.float32)
        with np.errstate(invalid="ignore"):
            xs = x[np.isfinite(x) & (x >= lo) & (x <= hi)]
        if xs.size == 0:
            return start, {}
        seen = memo.setdefault(str(start), {})
        out = {}
        for t in ts:
            a = time.perf_counter()
            y, outside = native(fns[t], xs, locks[t])
            dig = hashlib.blake2b(y.tobytes(), digest_size=12).hexdigest()
            b = time.perf_counter()
            if dig in seen:
                r = seen[dig]; reused = True
            else:
                r = judge(xs, y, c, ev, ns); reused = False
                seen[dig] = r
            e = time.perf_counter()
            with glock:
                stat["native"] += b - a; stat["judge"] += e - b
                stat["reused" if reused else "judged"] += 1
            out[t] = dict(r, outside=outside, digest=dig)
        return start, out

    t0 = time.perf_counter()
    with ThreadPoolExecutor(jobs) as ex:
        res = dict(ex.map(one, range(0, 1 << 32, CHUNK)))
    dt = time.perf_counter() - t0
    if memo_on:                                    # every output ever judged for a chunk, newest last, at most 8
        mpath.write_text(json.dumps({k: dict(list(v.items())[-8:]) for k, v in memo.items() if v}))
    w = out_dir(prog) / f"witness-{c.name}-{key}.json"
    near = set(json.loads(w.read_text())["x"]) if w.exists() else set()
    near |= {x for per in res.values() for r in per.values() for x in r["near"]}
    near = sorted(near)
    w.write_text(json.dumps({"ev": ev["line"], "x": near}))
    print(f"sweep {c.name}: {ev['line'][:60]}… {dt:.1f}s wall, {jobs} threads · chunk verdicts judged "
          f"{stat['judged']}, reused {stat['reused']} · thread-time native+digest {stat['native']:.1f}s, judge "
          f"{stat['judge']:.1f}s · {len(near)} near-miss witnesses kept")
    rc = 0
    for t in ts:
        tot = merge(res[s][t] for s in sorted(res) if res[s])
        if any(res[s][t]["outside"] for s in res if res[s]):
            tot["fails"].insert(0, "wrote outside y")
        status = "FAIL" if tot["fails"] or tot["nbad"] else "PASS"
        rc |= status == "FAIL"
        print(f"  {status} {c.name}/{t:8s} {tot['n']} floats · worst excess {tot['worst']:+.2e} · max abs "
              f"{tot['max_abs']:.3g} · max rel {tot['max_rel']:.3g} (x={tot['at']}) · max {tot['max_ulp']:.1f} ulp · "
              f"{tot['nan']} NaN · {tot['nbad']} out of tolerance")
        for f in tot["fails"][:3]:
            print(f"       {f}")
    return rc


# ------------------------------------------------------------------------------------------------------------ quick

def cell_lib(prog, c, tier) -> Path:
    """A library holding one CPU cell and nothing else, cached by cell hash. Not the build `ilk check` judges."""
    d = out_dir(prog) / "cells"
    gen = out_dir(prog) / "gen"
    gen.mkdir(exist_ok=True)
    d.mkdir(exist_ok=True)
    h = ilk.cell_hash(prog, c, tier)
    so = d / f"{c.name}__{tier}-{h}{ilk.SO}"
    if so.exists():
        return so
    (gen / "ilk.h").write_text(ilk.gen_ilk_h(prog))
    imp = c.impl(tier)
    T = prog.tiers[tier]
    if imp.kind == "c":
        src = d / f"{c.name}__{tier}.c"
        src.write_text(f'#include "ilk.h"\n#include "{imp.files[0]}"\n')
    else:
        src = d / f"{c.name}__{tier}.s"
        src.write_text(f'.text\n.include "{imp.files[0]}"\n')
    inc = [f"-I{gen}", f"-I{T.dir}", f"-I{prog.tiers[ilk.BASE].dir}"] + ([] if ilk.DARWIN else [f"-Wa,-I{T.dir}"])
    ilk._run(["gcc", *ilk.cflags(), *inc, "-o", so, src, "-lm"], f"cell {c.name}/{tier}")
    return so


def dev_build(prog, eff):
    """write_build, cached by what it reads: every file under impl/, the signatures, the binding, the build identity."""
    h = hashlib.sha256(ilk.build_identity() + json.dumps(eff, sort_keys=True).encode())
    h.update(json.dumps([[p.__dict__ for p in c.sig] + [c.ret] for c in prog.columns]).encode())
    for f in sorted(p for p in (prog.path / "impl").rglob("*") if p.is_file()):
        h.update(ilk.rel(prog, f).encode() + b"\0" + f.read_bytes())
    out = out_dir(prog) / "dev" / h.hexdigest()[:16]
    if (out / "libs.json").exists():
        j = json.loads((out / "libs.json").read_text())
        return {"cpu": Path(j["cpu"]), "device": {k: Path(v) for k, v in j["device"].items()}}
    libs = ilk.write_build(prog, eff, out)
    (out / "libs.json").write_text(json.dumps({"cpu": str(libs["cpu"]), "device": {k: str(v) for k, v in libs["device"].items()}}))
    return libs


def sentinels(prog, c, ev):
    """Inputs for a partial exh check: every STRIDE-th float32 bit pattern in the domain, its edges and
    specials, and the near-misses the last sweep of this column kept."""
    import numpy as np
    lo, hi = exh_domain(ev)
    bits = np.arange(0, 1 << 32, STRIDE, dtype=np.uint64).astype(np.uint32)
    bits = np.concatenate([bits, bits + 1, bits + STRIDE // 2 + 7])         # three phases per stride
    spec = [0.0, -0.0, 1.0, -1.0, lo, hi, np.float32(lo), np.float32(hi), 1.1754944e-38, -1.1754944e-38, 1e-45, -1e-45]
    xs = np.concatenate([bits.view(np.float32), np.array(spec, np.float32)])
    for w in out_dir(prog).glob(f"witness-{c.name}-*.json"):   # near-misses of every sweep of this column, under
        xs = np.concatenate([xs, np.array(json.loads(w.read_text())["x"], np.float32)])   # any tolerance: cheap to rerun
    with np.errstate(invalid="ignore"):
        xs = xs[np.isfinite(xs) & (xs >= lo) & (xs <= hi)]
    return np.unique(xs)


def cmd_quick(prog, only, tiers):
    T0 = time.perf_counter()
    led = ilk.load_ledger(prog)
    pin = ilk._sha(verdict_pin(ilk.toolchain()).encode())[:12]
    ppath = out_dir(prog) / "partial.json"
    partial = json.loads(ppath.read_text()) if ppath.exists() else {}
    eff = None
    devlibs = None
    ns = None
    counts = {"reused": 0, "partial-cached": 0, "partial-pass": 0, "fail": 0}
    rc = 0
    for c in prog.columns:
        if only and c.name not in only:
            continue
        for tier in ilk.checked_tiers(prog):
            if c.impl(tier) is None or (tiers and tier not in tiers):
                continue
            t0 = time.perf_counter()
            h = ilk.cell_hash(prog, c, tier)
            key = ilk.lkey(c, tier)
            rec = led["cells"].get(key, {})
            was = led.get("toolchains", {}).get(rec.get("toolchain"), {})
            if rec.get("status") == "pass" and rec.get("hash") == h and verdict_pin(was) == verdict_pin(ilk.toolchain()):
                counts["reused"] += 1
                continue                                   # EVIDENCE, reused: ilk check judged exactly this
            pk = f"{key}#{h}#{pin}"
            if pk in partial and partial[pk]["status"] == "pass":
                counts["partial-cached"] += 1
                print(f"PARTIAL pass (cached) {key:28s} pending: {', '.join(partial[pk]['pending'])}")
                continue
            if ns is None:
                ns = ilk.law_namespace()
            if prog.tiers[tier].kind == "device" or ilk.end_to_end(c):   # drivers call the bound cells
                if devlibs is None:
                    eff = eff or ilk.effective(prog, ilk.binding(prog, led))
                    devlibs = dev_build(prog, eff)
                lib = ilk.lib_for(devlibs, tier) if prog.tiers[tier].kind == "device" else ctypes.CDLL(str(devlibs["cpu"]))
            else:
                lib = ctypes.CDLL(str(cell_lib(prog, c, tier)))
            tb = time.perf_counter() - t0
            fails, ran, pending = [], [], []
            for i, ev in enumerate(ilk.parse_ev(c.cell("ev"))):
                kind = ev["kind"]
                if kind.startswith("rand"):
                    n, w, f = ilk.run_cell(lib, c, tier, ev, ns, seed=1000 + i, guarded=c.impl(tier).kind == "kernel")
                    fails += f; ran.append(f"{kind} ({n} cases, full)")
                elif kind.startswith("exh"):
                    import numpy as np
                    xs = sentinels(prog, c, ev)
                    fn = getattr(lib, f"ilk_{c.name}__{tier}"); fn.restype = None
                    y, outside = native(fn, xs, contextlib.nullcontext())
                    r = judge(xs, y, c, ev, ns)
                    fails += ([r["fail"]] if r["fail"] else []) + (["wrote outside y"] if outside else [])
                    ran.append(f"exh sample ({xs.size} floats, worst {r['worst']:+.1e})")
                    pending.append(f"{kind.split(':')[0]} (the other floats)")
                elif kind.split()[0] == "golden":
                    f = ilk.golden_check(lib, prog, c, tier, ev)
                    fails += f["fails"]; ran.append("golden")
                else:
                    pending.append(kind.split()[0])
            status = "fail" if fails else "pass"
            partial[pk] = {"status": status, "ran": ran, "pending": pending, "fails": fails[:3],
                           "at": time.strftime("%Y-%m-%d %H:%M:%S")}
            counts["partial-pass" if status == "pass" else "fail"] += 1
            rc |= bool(fails)
            print(f"PARTIAL {status:4s} {key:28s} {time.perf_counter() - t0:5.2f}s (build {tb:.2f}s) ran: {'; '.join(ran)}"
                  + (f" · pending: {', '.join(pending)}" if pending else ""))
            for f in fails[:3]:
                print(f"     {f}")
    ppath.write_text(json.dumps(partial, indent=1))
    print(f"quick: {counts['reused']} cells reused as evidence (ledger, same hash and toolchain) · "
          f"{counts['partial-pass']} partial passes · {counts['partial-cached']} partial (cached) · {counts['fail']} failing"
          f" · {time.perf_counter() - T0:.2f}s. Partial results are not evidence: run `ilk check` before `ilk build`.")
    return rc


def main(argv):
    if len(argv) < 3 or argv[1] not in ("quick", "sweep"):
        print(__doc__)
        return 2
    prog = ilk.parse(argv[2])
    errs = ilk.align(prog)
    if errs:
        print("\n".join(errs), file=sys.stderr)
        return 2
    only = argv[argv.index("--col") + 1].split(",") if "--col" in argv else None
    tiers = argv[argv.index("--tier") + 1].split(",") if "--tier" in argv else None
    if argv[1] == "quick":
        return cmd_quick(prog, only, tiers)
    jobs = int(argv[argv.index("-j") + 1]) if "-j" in argv else None
    return cmd_sweep(prog, only, tiers, memo_on="--no-memo" not in argv, jobs=jobs)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
