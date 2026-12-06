"""lawprof: time every phase of `ilk check` without writing the ledger.

    python ilk/lawprof.py mayaz.ilk [--col a,b] [--tier t] [--exh-frac F] [--skip-golden]

Prints one line per (column, tier, evidence line) with wall time. Exhaustive sweeps can be sampled
(--exh-frac 0.0625 runs every 16th chunk) and are split into native / reference / compare time, then
extrapolated to the full sweep. Diagnostic only: nothing here is evidence.
"""
import ctypes, math, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ilk  # noqa: E402


def exh_split(lib, c, impl, ev, ns, frac):
    import numpy as np
    dom = " ".join([ev["kind"]] + ev["domain"])
    import re
    m = re.search(r"\[([^,\]]+),\s*([^\]]+)\]", dom)
    lo, hi = (float(m.group(1)), float(m.group(2))) if m else (-np.inf, np.inf)
    fn = getattr(lib, f"ilk_{c.name}__{impl}")
    fn.restype = None
    lhs, _, rhs = c.cell("law").strip().splitlines()[0].partition("=")
    tol = ev["tol"]
    chunk = 1 << 24
    step = max(1, round(1 / frac))
    t = {"gen": 0.0, "native": 0.0, "ref": 0.0, "cmp": 0.0, "stats": 0.0}
    seen = total = 0
    y = ilk.Arr((chunk,), np.float32)
    for k, start in enumerate(range(0, 1 << 32, chunk)):
        x = np.arange(start, start + chunk, dtype=np.uint64).astype(np.uint32).view(np.float32)
        with np.errstate(invalid="ignore"):
            nsel = int((np.isfinite(x) & (x >= lo) & (x <= hi)).sum())
        total += nsel
        if k % step or nsel == 0:
            continue
        t0 = time.perf_counter()
        with np.errstate(invalid="ignore"):
            sel = np.isfinite(x) & (x >= lo) & (x <= hi)
        xs = x[sel]
        n = xs.size
        pad = (-n) % 4
        xa = ilk.Arr((n + pad,), np.float32, fill=0.0)
        xa.a[:n] = xs
        if pad:
            xa.a[n:] = xs[0]
        t1 = time.perf_counter()
        fn(y.ptr(), xa.ptr(), ctypes.c_long(n + pad))
        t2 = time.perf_counter()
        got = y.a[:n].astype(np.float64)
        want = np.asarray(eval(rhs.strip().replace("[:n]", ""), {}, dict(ns, x=xs.astype(np.float64))), np.float64)
        t3 = time.perf_counter()
        with np.errstate(invalid="ignore"):
            err = np.abs(got - want)
            tt = tol["abs"] + tol["rel"] * np.where(np.isfinite(want), np.abs(want), 0.0)
            ok = (err <= tt) | ((got == want) & np.isinf(want))
        margin = np.where(np.isfinite(err), err - tt, np.where(ok, -np.inf, np.inf))
        float(margin.max())
        t4 = time.perf_counter()
        fin = np.isfinite(err)
        ulp = np.spacing(np.abs(want).astype(np.float32)).astype(np.float64)
        big = fin & (np.abs(want) > tol["abs"])
        with np.errstate(divide="ignore", invalid="ignore"):
            rel_ = np.where(big & (want != 0), err / np.abs(want), 0.0)
            ul = np.where(big & (ulp > 0), err / ulp, 0.0)
        float(rel_.max()), float(ul.max())
        t5 = time.perf_counter()
        for kk, a, b in (("gen", t0, t1), ("native", t1, t2), ("ref", t2, t3), ("cmp", t3, t4), ("stats", t4, t5)):
            t[kk] += b - a
        seen += n
    scale = total / max(seen, 1)
    return {k: v * scale for k, v in t.items()}, total, seen


def main(argv):
    prog = ilk.parse(argv[1])
    only = argv[argv.index("--col") + 1].split(",") if "--col" in argv else None
    tiers = argv[argv.index("--tier") + 1].split(",") if "--tier" in argv else None
    frac = float(argv[argv.index("--exh-frac") + 1]) if "--exh-frac" in argv else 1.0
    skip_golden = "--skip-golden" in argv
    T0 = time.perf_counter()
    led = ilk.load_ledger(prog)
    ilk.toolchain()
    t = time.perf_counter(); print(f"setup  toolchain() {t - T0:6.2f}s")
    bind = ilk.binding(prog, led); eff = ilk.effective(prog, bind)
    t1 = time.perf_counter(); print(f"setup  binding+hashes {t1 - t:6.2f}s"); t = t1
    unit = ilk.unit_hash(prog, eff)
    t1 = time.perf_counter(); print(f"setup  unit_hash {t1 - t:6.2f}s"); t = t1
    libs = ilk.write_build(prog, eff, prog.root / "build" / "lawprof")
    t1 = time.perf_counter(); print(f"setup  write_build {t1 - t:6.2f}s"); t = t1
    spaces = {}                                      # law namespaces per package owning a contract
    t1 = time.perf_counter(); print(f"setup  law_namespace {t1 - t:6.2f}s"); t = t1
    rows = []
    for c in prog.columns:
        if only and c.name not in only:
            continue
        ns = spaces.get(c.home) or spaces.setdefault(c.home, ilk.law_namespace(c.home))
        for tier in ilk.checked_tiers(prog):
            if c.impl(tier) is None or (tiers and tier not in tiers):
                continue
            lib = ilk.lib_for(libs, tier)
            guarded = c.impl(tier).kind == "kernel"
            th = time.perf_counter(); ilk.cell_hash(prog, c, tier); th = time.perf_counter() - th
            for i, ev in enumerate(ilk.parse_ev(c.cell("ev"))):
                kind = ev["kind"]; t0 = time.perf_counter(); note = ""
                if kind.startswith("rand"):
                    n, w, f = ilk.run_cell(lib, c, tier, ev, ns, seed=1000 + i, guarded=guarded)
                elif kind.startswith("exh"):
                    sp, n, seen = exh_split(lib, c, tier, ev, ns, frac)
                    f = []
                    note = "extrapolated from %d/%d floats: " % (seen, n) + " ".join(f"{k} {v:.1f}" for k, v in sp.items())
                    dt = sum(sp.values())
                    print(f"{c.name:12s} {tier:8s} {kind.split()[0]:16s} {dt:8.2f}s  {note}", flush=True)
                    rows.append((c.name, tier, kind.split()[0], dt)); continue
                elif kind.startswith(("golden", "pairs")):
                    if skip_golden:
                        continue
                    f = ilk.golden_check(lib, prog, c, tier, ev)["fails"]
                dt = time.perf_counter() - t0
                print(f"{c.name:12s} {tier:8s} {kind.split()[0]:16s} {dt:8.2f}s  fails={len(f)} hash {th*1e3:.0f}ms", flush=True)
                rows.append((c.name, tier, kind.split()[0], dt))
    by = {}
    for col, tier, kind, dt in rows:
        k = kind if kind in ("exh", "golden", "golden-poisoned", "pairs") else "rand"
        by[k] = by.get(k, 0) + dt
    print("by kind: " + " · ".join(f"{k} {v:.1f}s" for k, v in by.items()) + f" · total {sum(by.values()):.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
