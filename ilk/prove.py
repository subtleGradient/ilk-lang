"""ilk prove: run Lean on a package's *.ilk.lean proof files. Stdlib only; writes nothing to the ledger.

    ilk.py prove PKG [--col C[,C2]]

Every `*.ilk.lean` under PKG is checked with `lake env lean FILE` from ilk/lean/ (the IlkLean library is
built first, so `import IlkLean...` works). `--col C` keeps files named `C.ilk.lean` or `C.<anything>.ilk.lean`.
Lean is found on PATH, then in ~/.elan/bin. Exit 0 when every file passes (and there is at least one), 1 when
a file fails, 2 on a usage or toolchain problem (no Lean, no files)."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

LEAN_DIR = Path(__file__).resolve().parent / "lean"


def find_tool(name):
    found = shutil.which(name)
    if found:
        return found
    cand = Path.home() / ".elan" / "bin" / name
    return str(cand) if cand.exists() else None


def proof_files(pkg, cols=None):
    files = sorted(Path(pkg).rglob("*.ilk.lean"))
    if cols:
        files = [f for f in files if any(f.name == f"{c}.ilk.lean" or f.name.startswith(f"{c}.") for c in cols)]
    return files


def run(pkg, cols=None):
    lake = find_tool("lake")
    if not lake:
        print("ilk prove: Lean not found (PATH or ~/.elan/bin); install elan and the pin in ilk/lean/lean-toolchain",
              file=sys.stderr)
        return 2
    files = proof_files(pkg, cols)
    if not files:
        print(f"ilk prove: no *.ilk.lean files in {pkg}" + (f" for {','.join(cols)}" if cols else ""), file=sys.stderr)
        return 2
    env = dict(os.environ)
    env["PATH"] = str(Path(lake).parent) + os.pathsep + env.get("PATH", "")
    t0 = time.monotonic()
    b = subprocess.run([lake, "build"], cwd=LEAN_DIR, env=env, capture_output=True, text=True)
    if b.returncode:
        print(b.stdout + b.stderr, file=sys.stderr)
        print("ilk prove: building the IlkLean library failed", file=sys.stderr)
        return 2
    print(f"prove: IlkLean library ready ({time.monotonic() - t0:.2f}s)")
    bad = 0
    for f in files:
        t = time.monotonic()
        r = subprocess.run([lake, "env", "lean", str(f.resolve())], cwd=LEAN_DIR, env=env, capture_output=True, text=True)
        dt = time.monotonic() - t
        out = (r.stdout + r.stderr).strip()
        # a `sorry` is only a warning to Lean; it is not a proof
        ok = r.returncode == 0 and "sorry" not in out
        print(f"  {'PASS' if ok else 'FAIL'}  {f.relative_to(Path(pkg))}  {dt:.2f}s")
        if not ok:
            bad += 1
            if out:
                print("\n".join("    " + ln for ln in out.splitlines()))
    print(f"prove: {len(files) - bad}/{len(files)} passed in {time.monotonic() - t0:.2f}s")
    return 1 if bad else 0
