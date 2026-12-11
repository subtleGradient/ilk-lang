"""margin: the smallest relative tolerance each rand line of a column's \\ev would pass at, per tier of this host (abs as in the line).

    tools/ilk-remote --no-merge cake -- ilk-python proto/notes/softmax-sum/margin.py common:softmax mayaz:ln ...
    (tosh the same. Never gold.) Runs the lines as `ilk check` does: its seeds, its draws, and SEEDS more sets of draws."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ilk"))
import ilk  # noqa: E402

SEEDS = 20
for arg in sys.argv[1:]:
    pkg, col = arg.split(":")
    prog = ilk.parse(Path(__file__).resolve().parents[2] / f"{pkg}.ilk")
    b = ilk.bench(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), [])
    c = next(c for c in prog.columns if c.name == col)
    for i, ev in enumerate(ilk.parse_ev(c.cell("ev"))):
        if not ev["kind"].startswith("rand"):
            continue
        key = "rel" if ev["tol"]["rel"] else "abs"
        said = []
        for t in ilk.checked_tiers(prog):
            if c.impl(t) is None:
                continue

            def ok(v, seeds):
                e = dict(ev, tol=dict(ev["tol"], **{key: v}))
                return all(not ilk.run_cell(b.lib(t), c, t, e, ilk.law_names(b, c), seed=s, **b.how(c, t))[2] for s in seeds)
            for name, seeds in (("its own draws", [1000 + i]), ("more", range(5000, 5000 + SEEDS))):
                lo, hi = 0.0, ev["tol"][key] * 2
                for _ in range(9):
                    mid = (lo + hi) / 2
                    lo, hi = (lo, mid) if ok(mid, seeds) else (mid, hi)
                said.append(f"{t} {hi:.2e}" if name != "more" else f"(more draws {hi:.2e})")
        print(f"{col} line {i + 1}, {key} {ev['tol'][key]:g}: " + " · ".join(said), flush=True)
