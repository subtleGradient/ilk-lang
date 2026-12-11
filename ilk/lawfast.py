"""lawfast: partial feedback on Mayaz laws in about a second (see notes/2026-12-06-near-instant-law-checks.md).

    python ilk/lawfast.py quick PKG [--col a,b] [--tier t,u]

Two kinds of output, never mixed:

* EVIDENCE: what `ilk build` accepts. Only `ilk check` writes it to ledger.json (its exhaustive lines run as one
  memoised sweep shared by every tier: ilk.run_exh). `quick` *reads* it: a cell whose ledger record passed at its
  current cell_hash, under every check at its current version and the current verdict-relevant toolchain, is REUSED, with no build.
* PARTIAL: everything else `quick` prints. It runs the rand lines in full, the first `golden` line, and a
  sentinel sample of each `exh` line (stratified bit patterns, specials, and the near-misses `ilk check`'s sweeps
  remembered). It goes to build/lawfast/partial.json and never into the ledger; `ilk build` cannot see it.
"""
import contextlib, ctypes, functools, hashlib, json, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
print = functools.partial(print, flush=True)  # noqa: A001
import ilk  # noqa: E402

STRIDE = 1 << 12         # quick: one float32 bit pattern in 4096 (~1M for gelu, ~270k for expneg)


def out_dir(prog) -> Path:
    d = prog.root / "build" / "lawfast"
    d.mkdir(parents=True, exist_ok=True)
    return d


def verdict_pin(pin: dict) -> str:
    """The toolchain entries a verdict depends on beyond the cell hash: the interpreter, the law's libraries,
    the kernel and host (GPU drivers). Not the whole of ilk.py: the checks' versions cover the code that judges,
    and its other code changes with every unrelated edit."""
    return json.dumps({k: v for k, v in pin.items() if k != "ilk.py"}, sort_keys=True)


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
    inc = [f"-I{gen}"] + [f"-I{d}" for d in T.dirs + prog.tiers[ilk.BASE].dirs] + ([] if ilk.DARWIN else [f"-Wa,-I{d}" for d in T.dirs])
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
    lo, hi = ilk.exh_domain(ev)
    bits = np.arange(0, 1 << 32, STRIDE, dtype=np.uint64).astype(np.uint32)
    bits = np.concatenate([bits, bits + 1, bits + STRIDE // 2 + 7])         # three phases per stride
    spec = [0.0, -0.0, 1.0, -1.0, lo, hi, np.float32(lo), np.float32(hi), 1.1754944e-38, -1.1754944e-38, 1e-45, -1e-45]
    xs = np.concatenate([bits.view(np.float32), np.array(spec, np.float32)])
    for w in (prog.root / "build" / "exh-memo").glob(f"{c.name}-*.json"):    # near-misses ilk check's sweeps kept,
        near = [x for per in json.loads(w.read_text()).values() for r in per.values() for x in r.get("near", [])]
        xs = np.concatenate([xs, np.array(near, np.float32)])                   # under any tolerance: cheap to rerun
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
            if ilk.passed(prog, led, c, tier) and verdict_pin(was) == verdict_pin(ilk.toolchain()):
                counts["reused"] += 1
                import labels
                top, missing, _n = labels.earn_cell(rec, h, checks=ilk.needed_versions(c), bounded=ilk.bounded_identity(c))
                print(f"REUSED {key:28s} earns (from ilk check's record): {labels.describe(top, missing)}")
                continue                                   # EVIDENCE, reused: ilk check judged exactly this
            pk = f"{key}#{h}#{pin}#{'-'.join(ilk.needed_versions(c).values())}"
            if pk in partial and partial[pk]["status"] == "pass":
                counts["partial-cached"] += 1
                print(f"PARTIAL pass (cached) {key:28s} earns nothing new (partial) · pending: {', '.join(partial[pk]['pending'])}")
                continue
            if ns is None or ns.get("__home__") != c.home:    # law helpers belong to the contract's package
                ns = dict(ilk.law_namespace(c.home), __home__=c.home)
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
                    n, w, f = ilk.run_cell(lib, c, tier, ev, ns, seed=1000 + i, guarded=c.impl(tier).kind == "kernel",
                                           call_kind=prog.tiers[tier].kind)
                    fails += f; ran.append(f"{kind} ({n} cases, full)")
                elif kind.startswith("exh"):
                    xs = sentinels(prog, c, ev)
                    fn = getattr(lib, f"ilk_{c.name}__{tier}"); fn.restype = None
                    y, outside = native(fn, xs, contextlib.nullcontext())
                    r = ilk.exh_judge(xs, y, ilk.exh_want(c, ns, xs), ev["tol"])
                    fails += ([r["fail"]] if r["fail"] else []) + (["wrote outside y"] if outside else [])
                    ran.append(f"exh sample ({xs.size} floats, worst {r['worst']:+.1e})")
                    pending.append(f"{kind.split(':')[0]} (the other floats)")
                elif kind.split()[0] == "golden":
                    f = ilk.golden_check(lib, prog, c, tier, ev)
                    fails += f["fails"]; ran.append("golden")
                else:
                    pending.append(kind.split()[0])
            n, _, f, k = ilk.run_empty(lib, c, tier, tier, ilk.parse_ev(c.cell("ev")), ns,
                                       guarded=c.impl(tier).kind == "kernel", call_kind=prog.tiers[tier].kind)
            fails += f; ran += [f"{x} (full)" for x in k]
            status = "fail" if fails else "pass"
            partial[pk] = {"status": status, "ran": ran, "pending": pending, "fails": fails[:3],
                           "at": time.strftime("%Y-%m-%d %H:%M:%S")}
            counts["partial-pass" if status == "pass" else "fail"] += 1
            rc |= bool(fails)
            print(f"PARTIAL {status:4s} (earns nothing: partial) {key:28s} {time.perf_counter() - t0:5.2f}s (build {tb:.2f}s) ran: {'; '.join(ran)}"
                  + (f" · pending: {', '.join(pending)}" if pending else ""))
            for f in fails[:3]:
                print(f"     {f}")
    import labels
    import prove
    for col, tier, _f in prove.proof_files(prog.path, only):     # EVIDENCE or nothing: quick never runs Lean
        if not tiers or tier in tiers:
            key = labels.proof_key(prog.path, col, tier)
            held = prove.reusable(prog.path, col, tier)
            print(f"REUSED {key:28s} {held}" if held else
                  f"STALE  {key:28s} earns nothing: {labels.proof_earns(prog.path, col, tier, led['cells'].get(key))[1]}")
    ppath.write_text(json.dumps(partial, indent=1))
    print(f"quick: {counts['reused']} cells reused as evidence (ledger, same hash and toolchain) · "
          f"{counts['partial-pass']} partial passes · {counts['partial-cached']} partial (cached) · {counts['fail']} failing"
          f" · {time.perf_counter() - T0:.2f}s. Partial results are not evidence: run `ilk check` before `ilk build`.")
    return rc


def main(argv):
    if len(argv) < 3 or argv[1] != "quick":
        print(__doc__)
        return 2
    prog = ilk.parse(argv[2])
    errs = ilk.align(prog)
    if errs:
        print("\n".join(errs), file=sys.stderr)
        return 2
    only = argv[argv.index("--col") + 1].split(",") if "--col" in argv else None
    tiers = argv[argv.index("--tier") + 1].split(",") if "--tier" in argv else None
    return cmd_quick(prog, only, tiers)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
