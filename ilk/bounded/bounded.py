"""bounded: what every `bounded` run of an AArch64 listing cell shares. A cell's own script, laws/<col>_bounded.py, gives
the domain's text and the mutants; laws/<col>_bounded.c gives the domain's loops and the law in C (a64_call.h has the
guarded arrays and the hostile call). Run on cake, never on gold; needs NumPy.

run(PKG, COL, domain=, mutants=, port=) does, in order:
  1. build the committed listing's words (mcgate.listing_source, as ilk's unity build does) with the harness;
  2. port check: run `ilk_<col>__ref`, the harness's C law, under ilk's own checker (run_cell) against the spec's \\law, on
     the column's \\ev rand lines and the `port` lines (\\ev syntax: the bounded domain's shapes);
  3. for each mutant: does `\\ev rand`, drawn, called and judged exactly as `ilk check` does (its empty sizes and, on
     AArch64, its sentinel call included), catch it? Does the bounded run?
     A crash or a hang counts as caught, and the table says so;
  4. the bounded run of the real cell;
  5. write laws/<col>_bounded.result.json, and print the `ilk bounded` command that records it.
A mutant edits the listing's own lines (an anchor is matched on whole lines and must occur once) and is read back by
mclist, so it's always a listing somebody could have committed: {name: {"why": text, "edits": [(old, new), ...]}}.
`expect` in a mutant, (rand, bounded), is what the author predicts, if anything; a wrong prediction is printed, not fatal.
A child's last line of output is its report, so a harness may print progress on stderr before its verdict.
Exit 0: steps 1, 2 and 4 passed. The mutants measure the evidence; they don't gate it."""
from __future__ import annotations

import ctypes
import json
import shlex
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ILK = HERE.parent
sys.path[:0] = [str(ILK), str(ILK / "mc")]
import ilk  # noqa: E402
import mcgate  # noqa: E402
import mclist  # noqa: E402

TIER = "aarch64"


def column(prog, col):
    return next(c for c in prog.columns if c.name == col)


def mutate(listing: Path, edits) -> str:
    """The listing's text with each edit applied once, refused unless mclist reads it."""
    text = listing.read_text(encoding="utf-8")
    for old, new in edits:
        n = ("\n" + text).count("\n" + old)
        if n != 1:
            sys.exit(f"mutant anchor {old!r} occurs {n} times")
        text = ("\n" + text).replace("\n" + old, "\n" + new, 1)[1:]
    mclist.read_listing(text, listing)
    return text


def build(prog, col: str, text: str, listing: Path, out: Path):
    """The cell from this listing text, with the harness. Returns (program, library)."""
    out.mkdir()
    lst = mclist.read_listing(text, listing)
    tmp = out / listing.name
    tmp.write_text(mclist.render_listing(tmp, lst.cell, lst.words, lst.kinds), encoding="utf-8")
    cell = out / "cell.s"
    cell.write_text(".text\n" + (".set ILK_MACHO, 1\n" if ilk.DARWIN else "") + mcgate.listing_source(tmp, col, TIER))
    dirs = ilk.tier_dirs(prog, ilk.cpu_chain(prog))
    inc = [f"-I{HERE}"] + ([f"-I{d}" for d in dirs] if ilk.DARWIN else [f"-Wa,-I{d}" for d in dirs])
    src = [str(prog.path / "laws" / f"{col}_bounded.c"), str(cell)]
    exe, lib = out / "bounded", out / f"cell{ilk.SO}"
    for extra, to in (([], exe), (["-shared", "-fPIC"], lib)):
        r = subprocess.run(["cc", "-O2", "-Wall", *extra, *inc, "-o", str(to), *src], capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"build failed:\n{r.stderr}")
    return exe, lib


def rand(pkg, col, lib, impl, extra=()) -> tuple:
    """(cases, failures) of the column's `\\ev rand` lines and the extra ones: ilk's generator, law and judge."""
    prog = ilk.parse(pkg)
    c = column(prog, col)
    ns, so, n, fails = ilk.law_namespace(c.home), ctypes.CDLL(str(lib)), 0, []
    for i, ev in enumerate(ilk.parse_ev(c.cell("ev")) + ilk.parse_ev("\n".join(extra))):
        if ev["kind"].startswith("rand"):
            k, _, f = ilk.run_cell(so, c, impl, ev, ns, seed=1000 + i, call_kind="cpu")   # check's seed and call for line i
            n, fails = n + k, fails + f
    k, _, f, _ = ilk.run_empty(so, c, TIER, impl, ilk.parse_ev(c.cell("ev")), ns, call_kind="cpu")   # and its empty sizes
    return n + k, fails + f


def verdict(argv, timeout) -> dict:
    """Run a child; a nonzero exit, a signal or a hang is `caught`."""
    t0 = time.time()
    try:
        r = subprocess.run([str(a) for a in argv], capture_output=True, text=True, timeout=timeout)
        how = "" if r.returncode == 0 else (f"killed by signal {-r.returncode}: " if r.returncode < 0 else "")
        rc, said = r.returncode, (r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or [""])[-1]
    except subprocess.TimeoutExpired:
        rc, how, said = 1, f"no return in {timeout} s", ""
    return {"verdict": "caught" if rc else "slips", "report": (how + said)[:240] if rc else "", "seconds": round(time.time() - t0, 1)}


def run(pkg, col: str, domain: str, mutants: dict, port=(), timeout=3600) -> int:
    pkg = Path(pkg).resolve()
    prog = ilk.parse(pkg)
    listing = pkg / "impl" / TIER / f"{col}.ilk.a64.htm"
    chash = ilk.cell_hash(prog, column(prog, col), TIER)
    real = listing.read_text(encoding="utf-8")
    table = {}
    with tempfile.TemporaryDirectory(prefix=f"{col}-bounded-") as tmp:
        tmp = Path(tmp)
        exe, lib = build(prog, col, real, listing, tmp / "real")
        ported, fails = rand(pkg, col, lib, "ref", port)
        if fails or not ported:
            print(f"the harness's C law differs from \\law: {fails[:1]}")
            return 1
        print(f"port check: ilk_{col}__ref == \\law on {ported} cases", flush=True)
        for name, m in mutants.items():
            mexe, mlib = build(prog, col, mutate(listing, m["edits"]), listing, tmp / name)
            row = {"why": m["why"], "edits": [" -> ".join(e).replace("\n", " ⏎ ") for e in m["edits"]],
                   "rand": verdict([sys.executable, __file__, "rand", pkg, col, mlib], 300), "bounded": verdict([mexe], timeout)}
            got = (row["rand"]["verdict"], row["bounded"]["verdict"])
            expect = tuple(m.get("expect") or got)
            row["predicted"] = list(m["expect"]) if m.get("expect") else None
            table[name] = row
            print(f"mutant {name}: \\ev rand {got[0]} ({row['rand']['report'] or 'all equal'}); bounded {got[1]} "
                  f"({row['bounded']['report'] or 'all equal'})" + ("" if got == expect else f"  PREDICTED {expect}"),
                  flush=True)
        t0 = time.time()
        r = subprocess.run([str(exe)], capture_output=True, text=True)
        wall = time.time() - t0
        print((r.stdout + r.stderr).strip())
        if r.returncode:
            return 1
    f = dict(kv.split("=") for kv in r.stdout.split()[1:])
    res = {"kind": "bounded", "cell": f"{prog.name}:{col}/{TIER}", "platform": ilk.os_arch(), "cell_hash": chash, "domain": domain,
           "cases": int(f["cases"]), "seconds": round(wall, 1), "port_check_cases": ported, "mutants": table,
           "toolchain": ilk.toolchain()}
    out = pkg / "laws" / f"{col}_bounded.result.json"
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    rel = out.relative_to(pkg.parent.parent)
    print(f"cell {chash} on {res['platform']}. Record it (after `ilk check`):\nilk bounded {pkg.relative_to(pkg.parent.parent)} "
          f"--col {col} --tier {TIER} --domain {shlex.quote(domain)} --count {res['cases']} --artifact {rel}")
    return 0


if __name__ == "__main__":                        # the child process of `verdict`: a mutant may crash or hang it
    if len(sys.argv) != 5 or sys.argv[1] != "rand":
        sys.exit(__doc__)
    cases, bad = rand(sys.argv[2], sys.argv[3], sys.argv[4], TIER)
    print(bad[0] if bad else f"{cases} cases equal")
    sys.exit(1 if bad or not cases else 0)
