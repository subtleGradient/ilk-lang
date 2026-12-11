#!/usr/bin/env python3
"""conform_mutants: the black-box test against the real server with one mutated cell built in, for each blind mutant.

    python3 proto/tick.ilk/ref/conform_mutants.py [--cells parse,render,slots] [--jobs 4] [--run qemu-aarch64-static]

For each mutant of laws/<cell>_bounded.py (MUTANTS: the blind mutants, translated), this builds the server as it would be
with that cell: the three cell listings and the program are copied into a temp tree, the one cell edited by
bounded.mutate, the program re-synced (`ilk elf --sync`) and built (`ilk elf`). Then conform runs against it (all
checks but cap; the cap build is separate and the cells do not touch it) inside its own `unshare -rn` (a private
loopback, so several run at once on ports 8080-8087). Results: ref/results/mutants-conform/<mutant>.json and
summary.json. A mutant is `caught` when conform exits nonzero; the failing checks are listed. Test code.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
ROOT = PKG.parent.parent
sys.path[:0] = [str(ROOT / "ilk"), str(ROOT / "ilk" / "mc"), str(ROOT / "ilk" / "bounded")]
import bounded  # noqa: E402
import elf  # noqa: E402
import mclist  # noqa: E402

OUT = HERE / "results" / "mutants-conform"


def mutants(cell):
    spec = importlib.util.spec_from_file_location(f"{cell}_bounded", PKG / "laws" / f"{cell}_bounded.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.MUTANTS


def build(cell, name, edits, tmp: Path) -> Path:
    (tmp / "impl" / "aarch64").mkdir(parents=True)
    (tmp / "demo").mkdir()
    for c in ("parse", "render", "slots"):
        src = PKG / "impl" / "aarch64" / f"{c}.ilk.a64.htm"
        text = bounded.mutate(src, edits) if c == cell else src.read_text(encoding="utf-8")
        (tmp / "impl" / "aarch64" / src.name).write_text(text, encoding="utf-8")
    prog = tmp / "demo" / "tick.linux.ilk.a64.htm"
    shutil.copy(PKG / "demo" / prog.name, prog)
    quiet = dict(stdout=subprocess.DEVNULL, check=True)
    subprocess.run([sys.executable, str(ROOT / "ilk" / "ilk.py"), "fmt", str(tmp)], **quiet)   # prologues name the viewer by path
    elf.sync(prog)
    out = tmp / "tick"
    elf.build(prog, out)
    return out


def one(cell, name, m, run, extra):
    with tempfile.TemporaryDirectory(prefix=f"tick-{name}-") as tmp:
        exe = build(cell, name, m["edits"], Path(tmp))
        js = OUT / f"{name}.json"
        script = (f"ip link set lo up; ulimit -n $(ulimit -Hn); {run} {exe} >/dev/null 2>&1 & s=$!; sleep 2; "
                  f"python3 -I {HERE / 'conform.py'} 127.0.0.1:8080 --nports 8 --skip cap --json {js} {extra}; r=$?; "
                  f"kill $s 2>/dev/null; wait $s 2>/dev/null; exit $r")
        r = subprocess.run(["unshare", "-rn", "bash", "-c", script], capture_output=True, text=True)
    failed = []
    try:
        failed = [c["check"] for c in json.loads(js.read_text())["checks"] if not c["ok"]]
    except (OSError, ValueError, KeyError):
        failed = ["(no report)"]
    lines = [l for l in r.stdout.splitlines() if l.startswith("FAIL")]
    return {"cell": cell, "mutant": name, "verdict": "caught" if r.returncode else "slips", "failed": failed,
            "first_fail": lines[0][:300] if lines else ""}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", default="parse,render,slots")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--run", default="qemu-aarch64-static", help="prefix for the binary; '' on an AArch64 host")
    ap.add_argument("--extra", default="", help="more conform arguments")
    ap.add_argument("--out", default=str(OUT), help="results folder")
    a = ap.parse_args()
    global OUT
    OUT = Path(a.out)
    OUT.mkdir(parents=True, exist_ok=True)
    todo = [(c, n, m) for c in a.cells.split(",") for n, m in mutants(c).items()]
    rows = []
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        for row in ex.map(lambda t: one(*t, a.run, a.extra), todo):
            rows.append(row)
            print(f"{row['cell']:7} {row['mutant']:28} {row['verdict']:7} {','.join(row['failed'])}  {row['first_fail']}", flush=True)
    (OUT / "summary.json").write_text(json.dumps(rows, indent=1) + "\n")
    print(f"conform caught {sum(r['verdict'] == 'caught' for r in rows)} of {len(rows)}")


if __name__ == "__main__":
    main()
