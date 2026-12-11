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
MUTANTS = {   # name: (find, replace), applied once to bias.s
    "window-63": ("movi    v30.4s, #64", "movi    v30.4s, #63"),
    "cmgt-window": ("cmge    v5.4s, v30.4s, v5.4s", "cmgt    v5.4s, v30.4s, v5.4s"),
    "cmgt-seg": ("cmge    v7.4s, v4.4s, #0", "cmgt    v7.4s, v4.4s, #0"),
}


def rand_cases(exe):
    """(cases run, cases that differ from mask_bias) over the `\\ev rand` cases."""
    bad = n = 0
    for _label, pos, seg, L, Lq in bb.xc.ev_cases():
        out = subprocess.run([str(exe), "dump", str(L), str(Lq), str(Lq), *map(str, pos), *map(str, seg)],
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
        n, bad = rand_cases(bb.build(bb.CELL, tmp / "real"))
        if bad:
            print(f"FAIL the real cell differs from mask_bias on {bad} of {n} `\\ev rand` cases")
            return 1
        print(f"real cell: equal to mask_bias on all {n} `\\ev rand` cases")
        for name, (a, b) in MUTANTS.items():
            assert text.count(a) == 1, f"mutation anchor for {name!r} not unique"
            d = tmp / name
            d.mkdir()
            (d / "bias.s").write_text(text.replace(a, b))
            exe = bb.build(d / "bias.s", d)
            n, bad = rand_cases(exe)
            t0 = time.time()
            r = subprocess.run([str(exe), "run"], capture_output=True, text=True)
            first = (r.stderr.splitlines() or [""])[0]
            rows[name] = {"mutation": f"{a} -> {b}", "rand_cases": n, "rand_cases_differing": bad,
                          "rand": "caught" if bad else "slips", "bounded": "caught" if r.returncode else "slips",
                          "bounded_seconds": round(time.time() - t0, 1), "bounded_first_report": first}
            print(f"{name}: rand {rows[name]['rand']} ({bad} of {n} cases differ); "
                  f"bounded {rows[name]['bounded']} ({rows[name]['bounded_seconds']} s) {first}")
    RESULT.write_text(json.dumps({"kind": "mutant-evidence", "cell": "mayaz:bias/aarch64", "platform": bb.ilk.os_arch(),
                                  "mutants": rows}, indent=1) + "\n")
    print(f"wrote {RESULT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
