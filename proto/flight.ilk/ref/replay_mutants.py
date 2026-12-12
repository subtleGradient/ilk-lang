"""Replay the ordinary check samples and frozen number counterexamples on Linux AArch64.

Run `python3 replay_mutants.py > replay.json` with NumPy and a static C toolchain.
Keep this separate from the full bounded result: it tests membership witnesses,
not the entire number domain. The child can fail even on an invalid output length.
"""
import json
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

import bounded_remote as b
from conform_mutants import CELLS, mutants

# Use the frozen harness's own one(), including its guards, with a small subset
# of its loops. A: signed zero; B: exponent 2047, fraction 1; D: 10^e itself.
WITNESSES = r"""
#define main full_domain
#include "number_bounded.c"
#undef main
int main(void) {
    fb_start();
    region_init(&O, 64);
    if (one(1ull << 63) || one(0x7ff0000000000001ull)) return 1;
    const char *powers[] = {"1e20", "1e-7", "1e8", "1e2", "1e-10", "1e23"};
    for (unsigned i = 0; i < sizeof powers / sizeof *powers; i++)
        if (one(bits_of(strtod(powers[i], NULL)))) return 1;
    return 0;
}
"""


def replay(tmp):
    prog = b.ilk.parse(b.PKG)
    includes = [f"-Wa,-I{d}" for d in b.ilk.tier_dirs(prog, b.ilk.cpu_chain(prog))]
    result = {"host": platform.node(), "platform": b.ilk.os_arch(), "toolchain": b.ilk.toolchain(), "cells": {}}
    for col in CELLS:
        listing = b.PKG / "impl" / b.TIER / f"{col}.ilk.a64.htm"
        rows = result["cells"][col] = {}
        for name, m in {"base": {}, **mutants(col)}.items():
            d = tmp / f"{col}-{name}"
            text = b.bounded.mutate(listing, m["edits"]) if m else listing.read_text()
            _, lib = b.build(prog, col, text, listing, d)
            r = subprocess.run([sys.executable, b.bounded.__file__, "rand", b.PKG, col, lib],
                               capture_output=True, text=True, errors="backslashreplace", timeout=300)
            if not m and (r.returncode or "cases equal" not in r.stdout):
                raise RuntimeError(r)
            row = rows[name] = {"rand_rc": r.returncode, "rand": r.stdout.strip() or r.stderr.strip().splitlines()[-1]}
            if col == "number":
                exe = d / "witness"
                subprocess.run(["cc", "-static", "-O2", *includes, "-I", b.ROOT / "ilk/bounded", "-I", b.PKG / "laws",
                                "-x", "c", "-", "-x", "assembler", d / "cell.s", "-lm", "-o", exe],
                               input=WITNESSES, text=True, check=True)
                r = subprocess.run([exe], capture_output=True, timeout=60)
                if r.returncode != int(bool(m)) or (m and not r.stderr.startswith(b"FAIL ")):
                    raise RuntimeError(r)
                row["bounded_witness"] = r.stderr.decode("ascii", "backslashreplace").strip() or "8 equal"
    return result


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as t:
        print(json.dumps(replay(Path(t)), indent=1))
