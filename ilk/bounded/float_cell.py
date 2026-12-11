"""float_cell: the bounded run of a cell that rounds (bounded.py does the run; float_cell.h has the judge and its bins).

run(PKG, COL, domain=, planted=, port=, exh=, pin=) adds to bounded.run:
  - the mutants: `planted` (the harness author's own), then laws/<col>_blind.json if it's there;
  - `tolerance` in the result: per bin, the tolerance, the worst error the real cell made and the proposed tighter one;
  - per mutant: `exh`, whether the column's own exhaustive \\ev line catches it (`exh` names the part that is the same inputs
    and tolerance); `tight`, whether the domain catches it under the proposed tolerance; and, for one that slips,
    `damage`: its worst error per bin.
  `pin` is the hash of this file and float_cell.h. `ilk` versions bounded.py and laws/<col>_bounded.*, and can't see
  these two; a harness that names their hash changes when they do, so its record is voided as it should be.

    ilk-python ilk/bounded/float_cell.py record PKG COL...     ilk check, then ilk bounded, from the committed result
    python3 ilk/bounded/float_cell.py pin                      print the hash"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pin_now() -> str:
    return hashlib.sha256(b"".join((HERE / f).read_bytes() for f in ("float_cell.h", "float_cell.py"))).hexdigest()[:16]


@contextmanager
def environment(**kv):
    os.environ.update(kv)
    try:
        yield
    finally:
        for k in kv:
            os.environ.pop(k)


def run(pkg, col, domain, planted, port=(), exh=None, pin="", timeout=3600) -> int:
    import bounded
    if pin != pin_now():
        sys.exit(f"{col}_bounded.py pins float_cell {pin}; it is {pin_now()}. Update the pin: the record must be redone")
    pkg = Path(pkg).resolve()
    blind = pkg / "laws" / f"{col}_blind.json"
    mutants = {f"planted:{k}": v for k, v in planted.items()}
    if blind.is_file() and "--quick" not in sys.argv:
        mutants |= {f"blind:{k}": v for k, v in json.loads(blind.read_text(encoding="utf-8")).items()}
    prog, listing = bounded.ilk.parse(pkg), pkg / "impl" / bounded.TIER / f"{col}.ilk.a64.htm"
    out = pkg / "laws" / f"{col}_bounded.result.json"
    with tempfile.TemporaryDirectory(prefix=f"{col}-float-") as tmp:
        tmp = Path(tmp)
        stats = tmp / "stats.json"
        with environment(ILK_STATS=str(stats)):
            rc = bounded.run(pkg, col, domain, mutants, port, timeout)     # the real cell is the last to run
        if rc:
            return rc
        res = json.loads(out.read_text(encoding="utf-8"))
        res["tolerance"] = json.loads(stats.read_text())
        for name, m in mutants.items():
            row = res["mutants"][name]
            exe, _ = bounded.build(prog, col, bounded.mutate(listing, m["edits"]), listing, tmp / name.replace(":", "-"))
            if exh:
                with environment(ILK_PARTS=exh):
                    row["exh"] = bounded.verdict([exe], timeout)
            if row["bounded"]["verdict"] == "slips":
                with environment(ILK_MODE="tight", ILK_STATS=str(stats)):
                    row["tight"] = bounded.verdict([exe], timeout)
                with environment(ILK_MODE="measure", ILK_STATS=str(stats)):
                    bounded.verdict([exe], timeout)
                row["damage"] = [{k: b[k] for k in ("bin", "used", "used_tight", "max_abs", "max_rel", "at_used")}
                                 for b in json.loads(stats.read_text())]
            said = [f"{k} {row[k]['verdict']}" + (f" ({row[k]['report']})" if row[k]["report"] else "") for k in ("exh", "tight") if k in row]
            if said:
                print(f"mutant {name}: " + "; ".join(said), flush=True)
    for b in res["tolerance"]:
        print(f"  {b['bin']:38s} {b['outputs']:>11d} outputs · worst {float(b['used']):.3g} of today's tolerance, "
              f"{float(b['used_tight']):.3g} of the proposed · max abs {float(b['max_abs']):.3g}, rel {float(b['max_rel']):.3g}")
    res["float_cell"] = pin
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


def record(pkg, cols) -> int:
    """`ilk check`, then `ilk bounded`, in one process tree: `ilk merge` takes a host's records only when its check is newer."""
    for col in cols:
        art = f"{pkg}/laws/{col}_bounded.result.json"
        res = json.loads(Path(art).read_text(encoding="utf-8"))
        for argv in (["check", pkg, "--col", col],
                     ["bounded", pkg, "--col", col, "--tier", "aarch64", "--domain", res["domain"], "--count", str(res["cases"]),
                      "--artifact", art]):
            rc = subprocess.run([sys.executable, str(HERE.parent / "ilk.py"), *argv]).returncode
            if rc:
                return rc
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["pin"]:
        print(pin_now())
    elif len(sys.argv) > 3 and sys.argv[1] == "record":
        sys.exit(record(sys.argv[2], sys.argv[3:]))
    else:
        sys.exit(__doc__)
