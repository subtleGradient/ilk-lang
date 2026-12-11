"""bias_bounded: earn `bounded` for bias/aarch64 by running its real cell on every input of a stated domain.

    tools/ilk-remote cake -- ilk-python proto/mayaz.ilk/laws/bias_bounded.py
    (aarch64 only; never gold. Heavy: minutes.)

Steps, in order, each of which must pass:
  1. build the cell the way ilk's unity build includes it (`.set ILK_MACHO, 1` on macOS, then `.include` of
     impl/aarch64/bias.s, with the tier's include dirs), and link it with bias_bounded.c;
  2. port check: the C port of `maskBias` in bias_bounded.c against the NumPy reference `mask_bias` (hooks.py),
     which bias.ratify/xcheck.py ties to the Lean `maskBias`, on that file's `\\ev` and edge cases plus seeded random
     cases (every mask bit for both layers);
  3. mutations: five assembled mutants of the cell, each of which the harness must reject (window 63; a clobbered
     x19; a clobbered d8; a stack write below the scratch; a write one float before bg);
  4. the exhaustive run on the real cell (domain printed by the harness; stated in bias_bounded.c).
The result is written to proto/mayaz.ilk/laws/bias_bounded.result.json: domain, count, wall time, cell hash.
Exit 0 = every step passed. This is evidence of kind `bounded` (a native run for every input up to stated
sizes); it is not a proof and holds nowhere outside the domain."""
from __future__ import annotations

import importlib.util
import json
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
ROOT = PKG.parent.parent
CELL = PKG / "impl" / "aarch64" / "bias.s"
RESULT = HERE / "bias_bounded.result.json"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


sys.path.insert(0, str(ROOT / "ilk"))   # xcheck imports ilk/prove.py, which imports its siblings
ilk = load("ilk_tool", ROOT / "ilk" / "ilk.py")
xc = load("bias_ratify_xcheck", HERE / "bias.ratify" / "xcheck.py")   # its ev_cases and edge_cases
mask_bias = load("ilk_hooks_mayaz", PKG / "hooks.py").law_helpers(np)["mask_bias"]

MUTANTS = {   # name: (find, replace) applied once to bias.s; "before ret" inserts ahead of the final `add sp, sp, x6`
    "window 63": ("movi    v30.4s, #64", "movi    v30.4s, #63"),
    "clobber x19": ("        add     sp, sp, x6\n        ret", "        mov     x19, x6\n        add     sp, sp, x6\n        ret"),
    "clobber d8": ("        add     sp, sp, x6\n        ret", "        movi    v8.4s, #1\n        add     sp, sp, x6\n        ret"),
    "stack write below scratch": ("        add     sp, sp, x6\n        ret", "        str     xzr, [sp, #-8]\n        add     sp, sp, x6\n        ret"),
    "write before bg": ("        add     sp, sp, x6\n        ret", "        str     wzr, [x0, #-4]\n        add     sp, sp, x6\n        ret"),
}


def build(cell: Path, out: Path, extra=()):
    """Assemble `cell` as ilk's unity build does, and link it with the harness. Returns the executable."""
    wrap = out / "cell.s"
    wrap.write_text(("// ilk's unity build: .text, then ILK_MACHO on macOS, then the cell\n.text\n"
                     + (".set ILK_MACHO, 1\n" if ilk.DARWIN else "") + f'.include "{cell}"\n'))
    prog = ilk.parse(PKG)
    dirs = ilk.tier_dirs(prog, ilk.cpu_chain(prog))
    inc = [f"-I{d}" for d in dirs] + ([] if ilk.DARWIN else [f"-Wa,-I{d}" for d in dirs])
    exe = out / "bias_bounded"
    r = subprocess.run(["cc", "-O2", "-Wall", "-Wno-unused-function", *extra, *inc, "-o", str(exe), str(HERE / "bias_bounded.c"), str(wrap)],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"build failed:\n{r.stderr}")
    return exe


def port_check() -> int:
    cases = xc.ev_cases() + xc.edge_cases()
    rs = np.random.default_rng(7)
    for k in range(400):
        Lq = int(rs.choice([4, 8, 12, 16]))
        L = int(rs.integers(0, Lq + 1))
        cases.append((f"port{k}", rs.integers(0, 200, L).astype(np.int32), rs.integers(-3, 4, L).astype(np.int32), L, Lq))
    n = 0
    exe = port_check.exe
    for label, pos, seg, L, Lq in cases:
        out = subprocess.run([str(exe), "dump", str(L), str(Lq), str(Lq), *map(str, pos), *map(str, seg)],
                             capture_output=True, text=True, check=True).stdout.splitlines()
        for loc, line in enumerate(out):
            got = np.array([int(w, 16) for w in line.split()], np.uint32).reshape(Lq, Lq)
            ref = mask_bias(pos, seg, L, Lq, bool(loc)).astype(np.float32).view(np.uint32)[:Lq, :Lq]
            if not np.array_equal(got, ref):
                print(f"port differs from NumPy mask_bias: {label} layer={'local' if loc else 'global'}")
                return -1
        n += 1
    return n


def main() -> int:
    prog = ilk.parse(PKG)
    col = next(c for c in prog.columns if c.name == "bias")
    chash = ilk.cell_hash(prog, col, "aarch64")
    extra = []
    with tempfile.TemporaryDirectory(prefix="bias-bounded-") as tmp:
        tmp = Path(tmp)
        (tmp / "real").mkdir()
        exe = build(CELL, tmp / "real", extra)
        port_check.exe = exe
        n = port_check()
        if n < 0:
            return 1
        print(f"port check: C maskBias port == NumPy mask_bias on {n} cases (both layers, every cell)")
        text = CELL.read_text()
        for name, (a, b) in MUTANTS.items():
            assert text.count(a) == 1, f"mutation anchor for {name!r} not unique"
            d = tmp / name.replace(" ", "_")
            d.mkdir()
            (d / "bias.s").write_text(text.replace(a, b))
            m = build(d / "bias.s", d, extra)
            r = subprocess.run([str(m), "run"], capture_output=True, text=True)
            first = (r.stderr.splitlines() or [""])[0]
            print(f"mutant {name!r}: {'CAUGHT' if r.returncode else 'NOT CAUGHT'} {first}")
            if not r.returncode:
                return 1
        t0 = time.time()
        r = subprocess.run([str(exe), "run"], capture_output=True, text=True)
        wall = time.time() - t0
        sys.stderr.write(r.stderr)
        print(r.stdout.strip())
        if r.returncode:
            return 1
        fields = dict(kv.split("=") for kv in r.stdout.split()[1:])
        res = {"kind": "bounded", "cell": "mayaz:bias/aarch64", "platform": ilk.os_arch(), "cell_hash": chash,
               "domain": ("Lq=4; ld in {4,5,8}; L in 0..4; seg in {-1,0,1,2}^L; L<=3: pos in 0..130 every value; "
                          "L=4: pos in Q^4, Q={0,1,2,3,31,32,33,62,63,64,65,66,67,96,127,128,129,130}"),
               "checks": ["output == C port of maskBias (verified against NumPy mask_bias)", "guard bytes around bg bl pos seg",
                          "padding columns Lq..ld-1 untouched", "alt stack below 8*Lq scratch and above entry SP untouched",
                          "SP, x18, x19-x29, d8-d15 preserved"],
               "cases": int(fields["cases"]), "seconds_harness": float(fields["seconds"]), "seconds_wall": round(wall, 1),
               "mutants_caught": list(MUTANTS), "port_check_cases": n, "toolchain": ilk.toolchain()}
        RESULT.write_text(json.dumps(res, indent=1) + "\n")
        print(f"bounded: {res['cases']} cases in {res['seconds_harness']}s on {res['platform']}, cell {chash}; wrote {RESULT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
