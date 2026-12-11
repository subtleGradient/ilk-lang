"""For the real cell and each blind mutant: what damage it does (diag.c), and whether the everyday gate catches it.

    tools/ilk-remote cake -- ilk-python proto/notes/colscale-blind/explain.py GATE     (aarch64; never gold)

GATE is a tree of another revision (its ilk/ and proto/common.ilk/): lane/check-registers, whose `ilk check` adds the
calling-convention and empty-size checks. Its own code judges the mutant's library: run_cell on every \\ev rand line with
check's seeds, then run_empty. The child's last line is the verdict."""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PKG = ROOT / "proto" / "common.ilk"

GATE = """
import ctypes, sys
from pathlib import Path
root, lib = Path(sys.argv[1]).resolve(), sys.argv[2]
sys.path[:0] = [str(root / "ilk"), str(root / "ilk" / "mc")]
import ilk
assert Path(ilk.__file__).resolve().is_relative_to(root)
prog = ilk.parse(root / "proto" / "common.ilk")
c = next(c for c in prog.columns if c.name == "colscale")
ns, so, evs = ilk.law_namespace(c.home), ctypes.CDLL(lib), ilk.parse_ev(c.cell("ev"))
n, fails = 0, []
for i, ev in enumerate(evs):
    k, _, f = ilk.run_cell(so, c, "aarch64", ev, ns, seed=1000 + i, call_kind="cpu")
    n, fails = n + k, fails + f
k, _, f, lines = ilk.run_empty(so, c, "aarch64", "aarch64", evs, ns, call_kind="cpu")
print(f"caught: {(fails + f)[0]}" if fails or f else f"slips: {n + k} cases, empty-size lines: {lines or 'none'}")
"""


def main():
    sys.path.insert(0, str(ROOT / "ilk" / "bounded"))
    import json

    import bounded
    prog = bounded.ilk.parse(PKG)
    listing = PKG / "impl" / "aarch64" / "colscale.ilk.a64.htm"
    blind = json.loads((PKG / "laws" / "colscale_blind.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        for name, edits in [("the real cell", [])] + [(k, v["edits"]) for k, v in blind.items()]:
            out = d / name.replace(" ", "-")
            _, lib = bounded.build(prog, "colscale", bounded.mutate(listing, edits), listing, out)
            subprocess.run(["cc", "-O2", "-Wall", f"-I{ROOT / 'ilk' / 'bounded'}", "-o", out / "diag", HERE / "diag.c", out / "cell.s"]
                           + [f"-I{t}" if bounded.ilk.DARWIN else f"-Wa,-I{t}" for t in bounded.ilk.tier_dirs(prog, bounded.ilk.cpu_chain(prog))],
                           check=True)
            print(f"== {name}", flush=True)
            for what, argv in (("damage", [out / "diag"]), ("gate", [sys.executable, "-c", GATE, sys.argv[1], lib])):
                try:
                    r = subprocess.run([str(a) for a in argv], capture_output=True, text=True, timeout=600)
                    said = r.stdout.rstrip() or f"  (exit {r.returncode}) {r.stderr.strip()[-300:] or 'no damage seen'}"
                except subprocess.TimeoutExpired:
                    said = "HANG: no return in 600 s"
                print(f"{what}:" + ("\n" if what == "damage" else " ") + said, flush=True)


main()
