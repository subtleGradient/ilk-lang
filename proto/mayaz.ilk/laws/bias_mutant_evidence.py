"""bias_mutant_evidence: would the cell's existing evidence have caught the mutants the functional proof rejects?

    tools/ilk-remote cake -- ilk-python proto/mayaz.ilk/laws/bias_mutant_evidence.py
    (aarch64 only; never gold. A mutant the bounded run does not catch costs its full run, about 3 minutes.)

For each mutant of impl/aarch64/bias.s in MUTANTS (the functional ones of ilk/lean/test/bias_mutants.py), built and
run natively the way bias_bounded.py builds the real cell:

  rand     the column's `\\ev rand` cases exactly as `ilk check` draws them (bias.ratify/xcheck.py, ev_cases), each
           output compared bit for bit with the NumPy reference `mask_bias`. "slips" = every case equal.
  bounded  the exhaustive run of bias_bounded.c on its stated domain (Lq = 4). "slips" = exit 0.

It prints one line per mutant and writes bias_mutant_evidence.result.json. Nothing here is evidence for the cell: it
measures what the `\\ev` lines and the bounded run can see, to say what the proof adds."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bias_bounded as bb  # noqa: E402  (its build, its NumPy reference, the ev cases)

RESULT = HERE / "bias_mutant_evidence.result.json"
MUTANTS = {   # name: [(find, replace), ...], each applied once to bias.s
    "window-63": [("movi    v30.4s, #64", "movi    v30.4s, #63")],
    "cmgt-window": [("cmge    v5.4s, v30.4s, v5.4s", "cmgt    v5.4s, v30.4s, v5.4s")],
    "cmgt-seg": [("cmge    v7.4s, v4.4s, #0", "cmgt    v7.4s, v4.4s, #0")],
    # The stack mutant of ilk/lean/test/bias_mutants.py: the scratch is used without lowering SP. Its outputs, its
    # footprint and its registers at return are the real cell's, so no test of those can see it.
    "no-frame": [("sub     sp, sp, x6", "sub     x7, sp, x6"), ("mov     x7, sp", "mov     x7, x7"),
                 ("        add     sp, sp, x6\n", "        mov     x6, x6\n")],
    # Not asked for by the task: a mutant built to lie outside what the evidence samples. The column's position is
    # cut to its low byte before the window test, so it is wrong only where some pos >= 256. `\ev rand` draws
    # pos < 140 and the bounded domain stops at 130.
    "pos-low-byte": [("movi    v28.4s, #4", "movi    v28.4s, #4\n        movi    v27.4s, #0xff"),
                     ("ld1     {v5.4s}, [x15], #16", "ld1     {v5.4s}, [x15], #16\n        and     v5.16b, v5.16b, v27.16b")],
}
# An input inside `pre` on which the mutant must differ from mask_bias (L, Lq, pos, seg); None = the evidence finds one.
WITNESS = {"pos-low-byte": (2, 4, [0, 300], [0, 0])}


def differs(exe, L, Lq, pos, seg):
    out = subprocess.run([str(exe), str(L), str(Lq), str(Lq), *map(str, pos), *map(str, seg)],
                         capture_output=True, text=True, check=True).stdout.splitlines()
    pos, seg = np.array(pos, np.int32), np.array(seg, np.int32)
    for loc, line in enumerate(out):
        got = np.array([int(w, 16) for w in line.split()], np.uint32).reshape(Lq, Lq)
        ref = bb.mask_bias(pos, seg, L, Lq, bool(loc)).astype(np.float32).view(np.uint32)[:Lq, :Lq]
        if not np.array_equal(got, ref):
            return True
    return False


# Calls the cell once and prints bg then bl (columns < Lq), one line each. bias_bounded.c's `dump` prints its C port
# of the reference, not the cell, so it cannot be used here.
DRIVER = r"""
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
extern void ilk_bias__aarch64(float *bg, float *bl, const int32_t *pos, const int32_t *seg, long L, long Lq, long ld);
int main(int argc, char **argv) {
  int L = atoi(argv[1]), Lq = atoi(argv[2]), ld = atoi(argv[3]);
  if (argc != 4 + 2 * L) return 2;
  int32_t *pos = calloc(L + 1, 4), *seg = calloc(L + 1, 4);
  for (int i = 0; i < L; i++) { pos[i] = atoi(argv[4 + i]); seg[i] = atoi(argv[4 + L + i]); }
  float *b[2] = { calloc((size_t)Lq * ld, 4), calloc((size_t)Lq * ld, 4) };
  ilk_bias__aarch64(b[0], b[1], pos, seg, L, Lq, ld);
  for (int loc = 0; loc < 2; loc++, puts(""))
    for (int m = 0; m < Lq; m++) for (int j = 0; j < Lq; j++) {
      uint32_t w; memcpy(&w, &b[loc][(size_t)m * ld + j], 4); printf("%08x ", w);
    }
  return 0;
}
"""


def build_driver(cell: Path, out: Path):
    """The cell assembled as bias_bounded.build does, linked with DRIVER."""
    wrap, src, exe = out / "cell_d.s", out / "driver.c", out / "driver"
    wrap.write_text(".text\n" + (".set ILK_MACHO, 1\n" if bb.ilk.DARWIN else "") + f'.include "{cell}"\n')
    src.write_text(DRIVER)
    prog = bb.ilk.parse(bb.PKG)
    dirs = bb.ilk.tier_dirs(prog, bb.ilk.cpu_chain(prog))
    inc = [f"-I{d}" for d in dirs] + ([] if bb.ilk.DARWIN else [f"-Wa,-I{d}" for d in dirs])
    r = subprocess.run(["cc", "-O2", *inc, "-o", str(exe), str(src), str(wrap)], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"driver build failed:\n{r.stderr}")
    return exe


def rand_cases(exe):
    """(cases run, cases that differ from mask_bias) over the `\\ev rand` cases, by running the cell."""
    bad = n = 0
    for _label, pos, seg, L, Lq in bb.xc.ev_cases():
        out = subprocess.run([str(exe), str(L), str(Lq), str(Lq), *map(str, pos), *map(str, seg)],
                             capture_output=True, text=True, check=True).stdout.splitlines()
        same = True
        for loc, line in enumerate(out):
            got = np.array([int(w, 16) for w in line.split()], np.uint32).reshape(Lq, Lq)
            ref = bb.mask_bias(pos, seg, L, Lq, bool(loc)).astype(np.float32).view(np.uint32)[:Lq, :Lq]
            same = same and np.array_equal(got, ref)
        n += 1
        bad += not same
    return n, bad


def main() -> int:
    text = bb.CELL.read_text()
    rows = {}
    with tempfile.TemporaryDirectory(prefix="bias-mutant-evidence-") as tmp:
        tmp = Path(tmp)
        (tmp / "real").mkdir()
        n, bad = rand_cases(build_driver(bb.CELL, tmp / "real"))
        if bad:
            print(f"FAIL the real cell differs from mask_bias on {bad} of {n} `\\ev rand` cases")
            return 1
        print(f"real cell: equal to mask_bias on all {n} `\\ev rand` cases")
        real = build_driver(bb.CELL, tmp / "real")
        for name, edits in MUTANTS.items():
            mutated = text
            for a, b in edits:
                assert mutated.count(a) == 1, f"mutation anchor for {name!r} not unique"
                mutated = mutated.replace(a, b)
            d = tmp / name
            d.mkdir()
            (d / "bias.s").write_text(mutated)
            exe = bb.build(d / "bias.s", d)
            drv = build_driver(d / "bias.s", d)
            n, bad = rand_cases(drv)
            wit = WITNESS.get(name)
            if wit:
                assert not differs(real, *wit), "the real cell differs from mask_bias on the witness"
                assert differs(drv, *wit), f"{name}: the witness does not show the mutant wrong"
            t0 = time.time()
            r = subprocess.run([str(exe), "run"], capture_output=True, text=True)
            first = (r.stderr.splitlines() or [""])[0]
            rows[name] = {"mutation": "; ".join(f"{a} -> {b}" for a, b in edits), "rand_cases": n,
                          "witness_wrong_on": (dict(zip(("L", "Lq", "pos", "seg"), wit)) if wit else None), "rand_cases_differing": bad,
                          "rand": "caught" if bad else "slips", "bounded": "caught" if r.returncode else "slips",
                          "bounded_seconds": round(time.time() - t0, 1), "bounded_first_report": first}
            print(f"{name}: rand {rows[name]['rand']} ({bad} of {n} cases differ); "
                  f"bounded {rows[name]['bounded']} ({rows[name]['bounded_seconds']} s) {first}"
                  + (f"; wrong on L={wit[0]} Lq={wit[1]} pos={wit[2]} seg={wit[3]} (the real cell is right there)" if wit else ""))
    RESULT.write_text(json.dumps({"kind": "mutant-evidence", "cell": "mayaz:bias/aarch64", "platform": bb.ilk.os_arch(),
                                  "mutants": rows}, indent=1) + "\n")
    print(f"wrote {RESULT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
