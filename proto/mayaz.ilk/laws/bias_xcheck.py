"""Cross-check: the Lean reference `maskBias` in bias.ilk.lean equals the NumPy `mask_bias`, bit for bit.

    python3 proto/mayaz.ilk/laws/bias_xcheck.py        # needs NumPy and Lean (PATH or ~/.elan/bin); e.g. on tosh:
    tools/ilk-remote tosh -- ilk-python proto/mayaz.ilk/laws/bias_xcheck.py

Cases: the `rand` lines of bias's `\\ev`, generated the way `ilk check` generates them (same seeds, same order of
draws), then hand-picked edges (no tokens, no padding, the window boundary, pos near 2^30, extreme i32 segments)
and seeded random cases over more segment values. For each case it writes a Lean driver (the law file inside
`namespace mayaz.bias`, then `#eval`s; drivers live in a temp dir, never in the package, since law and proof files
may not hold `#eval`), runs it with `lake env lean` in ilk/lean, and compares every cell of both masks as IEEE
single bit patterns. Exit 0 = all equal."""
from __future__ import annotations

import importlib.util
import random
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
ROOT = PKG.parent.parent
LAW = HERE / "bias.ilk.lean"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


ilk = load("ilk_tool", ROOT / "ilk" / "ilk.py")
prove = load("ilk_prove", ROOT / "ilk" / "prove.py")
mask_bias = load("ilk_hooks_mayaz", PKG / "hooks.py").law_helpers(np)["mask_bias"]


def ev_cases():
    """bias's `\\ev rand` cases as run_cell (ilk.py) draws them: (label, pos, seg, L, Lq). Only the domain forms
    bias uses are handled (int sets, derived ints, int distributions); anything else is an error, not a skip."""
    prog = ilk.parse(PKG)
    col = next(c for c in prog.columns if c.name == "bias")
    out = []
    for i, ev in enumerate(ilk.parse_ev(col.cell("ev"))):
        assert ev["kind"].startswith("rand"), ev["kind"]
        n = int(ev["kind"].split()[1])
        rng, pyr = np.random.default_rng(1000 + i), random.Random(1000 + i)
        enum, derived, dists = {}, [], {}
        for d in ev["domain"]:
            if "∈" in d:
                k, v = d.split("∈")
                enum[k.strip()] = [eval(x, {}) for x in v.strip().strip("{}").split(",")]
            elif "~" in d:
                k, v = d.split("~")
                fn, args = v.strip()[:-1].split("(")
                dists[k.strip()] = ilk.DIST[fn](*[float(a) for a in args.split(",")])
            else:
                k, v = d.split("=", 1)
                derived.append((k.strip(), v.strip()))
        size = int(np.prod([len(v) for v in enum.values()]))
        if size <= n:
            import itertools
            plan = [dict(zip(enum, combo)) for combo in itertools.product(*enum.values())]
        else:
            orders = {k: pyr.sample(v, len(v)) for k, v in enum.items()}
            plan = [{k: orders[k][j % len(orders[k])] for k in enum} for j in range(n)]
        for j, case in enumerate(plan):
            env = dict(case)
            for k, v in derived:
                env[k] = eval(v, {}, env)
            arrs = {}
            for p in col.sig:                     # signature order: the order run_cell draws in
                if p.kind == "in":
                    shape = tuple(int(eval(d, {}, env)) for d in p.dims)
                    arrs[p.name] = dists[p.name](rng, shape).astype(np.int32)
            out.append((f"ev{i}.{j} L={env['L']} Lq={env['Lq']}", arrs["pos"], arrs["seg"], env["L"], env["Lq"]))
    return out


def edge_cases():
    i32 = lambda xs: np.array(xs, np.int32)  # noqa: E731
    top = 2 ** 30 - 1
    cases = [
        ("no tokens L=0 Lq=4", i32([]), i32([]), 0, 4),
        ("no padding L=Lq=4, all shared", i32([0, 1, 2, 3]), i32([0, 0, 0, 0]), 4, 4),
        ("window boundary 63/64/65", i32([0, 63, 64, 65, 129, 128]), i32([0] * 6), 6, 8),
        ("pos near 2^30", i32([top, top - 64, top - 65, 0, 64, top]), i32([0, 0, 0, 0, 0, 1]), 6, 8),
        ("extreme segments", i32([5] * 7), i32([-2 ** 31, 2 ** 31 - 1, -1, 0, 5, 5, -7]), 7, 8),
        ("one option, negatives", i32([3, 3, 3, 3, 3]), i32([1, -1, 1, -2, 0]), 5, 12),
    ]
    rs = np.random.default_rng(2026_12_09)
    for k in range(24):
        Lq = int(rs.choice([4, 8, 12, 16, 36, 64]))
        L = int(rs.integers(0, Lq + 1))
        cases.append((f"rand{k} L={L} Lq={Lq}", rs.integers(0, 200, L).astype(np.int32),
                      rs.integers(-3, 4, L).astype(np.int32), L, Lq))
    return cases


def lean_arr(a):
    return "(#[" + ", ".join(str(int(x)) for x in a) + "] : Array Int)"


def driver(cases):
    law = LAW.read_text()
    lines = [prove.PRELUDE.strip(), "namespace mayaz.bias", law, "end mayaz.bias", "open mayaz.bias", "",
             "def dump (pos seg : Array Int) (L Lq : Nat) (isLocal : Bool) : String :=",
             "  \" \".intercalate ((List.range Lq).flatMap fun m => (List.range Lq).map fun j =>",
             "    toString (maskBias (fun i => pos.getD i 0) (fun i => seg.getD i 0) L isLocal m j).toNat)"]
    for _, pos, seg, L, Lq in cases:
        for loc in ("false", "true"):
            lines.append(f"#eval IO.println (dump {lean_arr(pos)} {lean_arr(seg)} {L} {Lq} {loc})")
    return "\n".join(lines) + "\n"


def main():
    cases = ev_cases()
    n_ev = len(cases)
    cases += edge_cases()
    lake = prove.find_tool("lake")
    if not lake:
        print("bias_xcheck: Lean not found (PATH or ~/.elan/bin)", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="bias-xcheck-") as tmp:
        f = Path(tmp) / "bias_xcheck.lean"
        f.write_text(driver(cases))
        subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, check=True, capture_output=True)
        r = subprocess.run([lake, "env", "lean", str(f)], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout + r.stderr, file=sys.stderr)
        return 1
    rows = r.stdout.splitlines()
    assert len(rows) == 2 * len(cases), (len(rows), len(cases))
    bad = 0
    for k, (label, pos, seg, L, Lq) in enumerate(cases):
        for w, loc in enumerate((False, True)):
            want = np.asarray(mask_bias(pos.astype(np.int64), seg.astype(np.int64), L, Lq, loc), np.float32)
            want = want.view(np.uint32).reshape(-1)
            got = np.array([int(x) for x in rows[2 * k + w].split()], np.uint64).astype(np.uint32)
            if got.shape != want.shape or not np.array_equal(got, want):
                bad += 1
                print(f"  DIFF  {label} {'bl' if loc else 'bg'}")
    seen = sorted({int(x) for row in rows for x in row.split()})
    print(f"bias_xcheck: {len(cases)} cases ({n_ev} from \\ev, {len(cases) - n_ev} edge/extra), 2 masks each, "
          f"{sum(c[4] ** 2 for c in cases) * 2} cells; bit patterns seen: {[hex(x) for x in seen]}; "
          f"{'ALL EQUAL' if not bad else f'{bad} DIFFER'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
