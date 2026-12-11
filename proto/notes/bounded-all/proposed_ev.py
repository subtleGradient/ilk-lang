"""proposed_ev: the \\ev lines proposed in .tasks/task-ilk-bounded-all.md, run without touching spec.ilk or the ledger.
Kept as the record of that run: the lines were adopted on 2026-12-11, so its "keep" no longer means the line it meant then.

    tools/ilk-remote --no-merge cake -- ilk-python proto/notes/bounded-all/proposed_ev.py [COL...]     c99, aarch64, metal; and the mutants
    tools/ilk-remote --no-merge tosh -- ilk-python proto/notes/bounded-all/proposed_ev.py [COL...]     c99, x86_64_v3, vulkan

Every line runs as `ilk check` would run it (run_cell, run_exh, check's seeds) on every tier the host checks. On AArch64, every
mutant (planted or blind) that slips past today's \\ev is then run against the proposed lines."""
import ctypes
import importlib.util
import json
import platform
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ilk" / "bounded"))
import bounded  # noqa: E402

ilk = bounded.ilk
BIG = "3.4028235e38"
NEW = {   # column: every \ev line after the change. "keep": today's line at this place, or today's last one if the list grew past it
    "expneg": [f"exh f32 [-{BIG}, 0]: every float32 in the range · tol abs 0, rel 2.5e-7",
               "rand 8: n ∈ {0, 4, 64, 4096}; x ~ U(-200, 0) · tol abs 0, rel 2.5e-7"],
    "gelu": [f"exh f32 [-1, {BIG}]: every float32 in the range · tol abs 2e-38, rel 6e-7",
             "exh f32 [-2, -1]: every float32 in the range · tol abs 0, rel 8e-7",
             "exh f32 [-4, -2]: every float32 in the range · tol abs 0, rel 2e-6",
             "exh f32 [-6, -4]: every float32 in the range · tol abs 0, rel 4.2e-6",
             "exh f32 [-10, -6]: every float32 in the range · tol abs 0, rel 9e-6",
             f"exh f32 [-{BIG}, -10]: every float32 in the range · tol abs 1e-37, rel 1.7e-5",
             "keep"],
    "softmax": ["keep",
                "rand 10: M ∈ {2, 32, 300}; L ∈ {17, 96}; ld = (L + 15) // 16 * 16; s ~ Nmask(0, 12, 0.2) · tol abs 0, rel 6e-6",
                "rand 8: M ∈ {2, 8}; L ∈ {17, 96}; ld = (L + 15) // 16 * 16; s ~ U(-2, 0) · tol abs 0, rel 6e-7"],
    "ln": ["rand 40: L ∈ {1, 3, 4, 31, 32, 33, 96, 571}; ld = (L + 7) // 8 * 8; x ~ N(0.5, 3); g ~ U(0.5, 1.5); b ∈ {null, rand} · tol abs 1e-6, rel 1e-6",
           "keep", "keep",
           "rand 4: L ∈ {8, 96}; ld = (L + 7) // 8 * 8; x ~ N(0, 0.003); g ~ U(0.5, 1.5); b ∈ {null, rand} · tol abs 1e-6, rel 1e-6"],
    "rope": ["rand 24: L ∈ {1, 5, 32, 33, 300}; ld = (L + 7) // 8 * 8; cs ~ U(-1, 1); sn ~ U(-1, 1) · tol abs 7e-7, rel 0"],
    "geglu": ["keep", "keep", "keep",
              "rand 8: L ∈ {5, 96}; ld = (L + 3) // 4 * 4; gu ~ N(0, 10) · tol abs 1.3e-35, rel 1.7e-5",
              "rand 8: L ∈ {5, 96}; ld = (L + 3) // 4 * 4; gu ~ U(-1, 3) · tol abs 0, rel 7e-7"]}
PKGS = {"common": ["expneg", "gelu", "softmax"], "mayaz": ["ln", "rope", "geglu"]}


def share(lib, c, tier, line, ns, seed, kind, guarded):
    """(cases, failures) of one line; a rand line goes through run_cell, an exh line through run_exh."""
    ev = ilk.parse_ev(line)[0]
    if ev["kind"].startswith("rand"):
        n, _, f = ilk.run_cell(lib, c, tier, ev, ns, seed=seed, guarded=guarded, call_kind=kind)
        return n, f
    n, _, f, st = ilk.run_exh({tier: (lib, guarded, kind == "device")}, c, ev, ns)[tier]
    return n, f + [] if f else []


bad = 0
for pkg, cols in PKGS.items():
    prog = ilk.parse(ROOT / "proto" / f"{pkg}.ilk")
    b = ilk.bench(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), [])
    for col in cols:
        if sys.argv[1:] and col not in sys.argv[1:]:
            continue
        c = next(c for c in prog.columns if c.name == col)
        ns = ilk.law_names(b, c)
        today = c.cell("ev").splitlines()
        lines = [today[min(i, len(today) - 1)] if x == "keep" else x for i, x in enumerate(NEW[col])]
        for t in ilk.checked_tiers(prog):
            if c.impl(t) is None:
                continue
            got = [share(b.lib(t), c, t, line, ns, 1000 + i, prog.tiers[t].kind, c.impl(t).kind == "kernel") for i, line in enumerate(lines)]
            fails = [(i, f[0]) for i, (_, f) in enumerate(got) if f]
            bad += bool(fails)
            print(f"{col}/{t}: " + ("pass" if not fails else f"FAIL {fails}") + f" ({', '.join(str(n) for n, _ in got)} cases)", flush=True)
        if platform.machine() not in ("arm64", "aarch64"):
            continue
        res = json.loads((prog.path / "laws" / f"{col}_bounded.result.json").read_text(encoding="utf-8"))["mutants"]
        blind = json.loads((prog.path / "laws" / f"{col}_blind.json").read_text(encoding="utf-8"))
        spec = importlib.util.spec_from_file_location(f"{col}_bounded", prog.path / "laws" / f"{col}_bounded.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        edits = {f"planted:{k}": v["edits"] for k, v in mod.PLANTED.items()} | {f"blind:{k}": v["edits"] for k, v in blind.items()}
        listing = prog.path / "impl" / "aarch64" / f"{col}.ilk.a64.htm"
        with tempfile.TemporaryDirectory() as d:
            for name, row in res.items():
                if row["rand"]["verdict"] == "caught" or row.get("exh", {}).get("verdict") == "caught":
                    continue
                lib = ctypes.CDLL(str(bounded.build(prog, col, bounded.mutate(listing, edits[name]), listing, Path(d) / name.replace(":", "-"))[1]))
                hit = next((i for i, line in enumerate(lines) if share(lib, c, "aarch64", line, ns, 1000 + i, "cpu", False)[1]), None)
                print(f"    {name}, which slips past today's lines: " + (f"caught by line {hit + 1}" if hit is not None else "SLIPS"), flush=True)
sys.exit(bad != 0)
