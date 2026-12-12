#!/usr/bin/env python3
"""conform_mutants: does conform (the machine code against React, byte for byte) see each blind mutant? Test code.

    python3 conform_mutants.py build OUTDIR            # tosh: one ELF per mutant (and `base`, unmutated)
    python3 conform_mutants.py run   OUTDIR [--count N] [--seed S] [--out JSON]    # renegade (AArch64, Node, React)

build: for each mutant of laws/<cell>_bounded.py (MUTANTS, the blind ones, translated), a temp copy of impl/ and demo/,
the one listing edited by bounded.mutate, the program re-synced (ref/embed.py's own steps: for number, quote and textrow
the cell into encode's embedded copy and into the program; for encode only encode's words into the program, because
the mutants in encode's copies of a cell are mutants of encode and must not be overwritten from the cell), then
`ilk elf`'s build. `base` is the same steps with no edit; it must equal bin/linux-aarch64/flight.

run: the corpus is conform's own (hand-made values, then N generated ones, seed S), turned into arenas; React's bytes
once (encode.mjs, production, server.node). Each ELF then encodes every arena (op 4 of the program, which is what the
encoder ships as) and its bytes (or a refusal) are compared with React's. The cells' own ops are also run for a
number, quote or textrow mutant (cells.py, against the reference, which equals React on 1 000 163 conform values)
so that a mutant that conform's trees never reach through encode is still seen at cell level. A hang past TIMEOUT s
counts as caught.
"""
from __future__ import annotations

import argparse
import base64
import json
import pickle
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
ROOT = PKG.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "ilk"), str(ROOT / "ilk" / "mc"), str(ROOT / "ilk" / "bounded")]

CELLS = ("number", "quote", "textrow", "encode")
TIMEOUT = 900


def mutants(cell):
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{cell}_bounded", PKG / "laws" / f"{cell}_bounded.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.MUTANTS


def build_one(cell, edits, out: Path):
    import bounded
    import elf
    import embed
    import mclist
    with tempfile.TemporaryDirectory(prefix="flight-mut-") as t:
        t = Path(t) / "proto" / "flight.ilk"
        (t / "impl" / "aarch64").mkdir(parents=True)
        (t / "demo").mkdir()
        for f in (PKG / "impl" / "aarch64").glob("*.htm"):
            shutil.copy(f, t / "impl" / "aarch64" / f.name)
        prog = t / "demo" / "flight.linux.ilk.a64.htm"
        shutil.copy(PKG / "demo" / prog.name, prog)
        subprocess.run([sys.executable, str(ROOT / "ilk" / "ilk.py"), "fmt", str(t)], stdout=subprocess.DEVNULL, check=True)
        if edits:
            f = t / "impl" / "aarch64" / f"{cell}.ilk.a64.htm"
            f.write_text(bounded.mutate(f, edits), encoding="utf-8")
        embed.ENCODE, embed.PROGRAM = t / "impl" / "aarch64" / "encode.ilk.a64.htm", prog
        if cell != "encode":
            elf.sync(embed.ENCODE)
        embed.sync_program()
        if mclist.cmd_fmt([str(prog)]):
            raise SystemExit("fmt failed")
        elf.build(prog, out)


def cmd_build(a):
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    build_one("encode", [], out / "base")
    committed = (PKG / "bin" / "linux-aarch64" / "flight").read_bytes()
    same = (out / "base").read_bytes() == committed
    print("base == bin/linux-aarch64/flight:", same, flush=True)
    if not same:
        return 1
    base = committed
    for c in CELLS:
        for n, m in mutants(c).items():
            build_one(c, m["edits"], out / f"{c}-{n}")
            b = (out / f"{c}-{n}").read_bytes()
            diff = sum(x != y for x, y in zip(b, base)) if len(b) == len(base) else -1
            print(f"{c}-{n}: {len(b)} bytes, {diff} bytes differ from base", flush=True)
    return 0


# ------------------------------------------------------------------------------------------------------------- run
def one(binary, corpus):
    """Child: encode the corpus with the program and compare with React's bytes."""
    import cells
    with open(corpus, "rb") as f:
        arenas, react = pickle.load(f)
    p = cells.Prog("", binary)
    diff, first, t0 = 0, None, time.time()
    for i, (ar, rb) in enumerate(zip(arenas, react)):
        st, got = p.encode(ar)
        if st != 0 or got != rb:
            diff += 1
            if first is None:
                first = {"i": i, "arena": ar.hex()[:600], "status": st, "got": got[:200].decode("utf-8", "replace"),
                         "react": rb[:200].decode("utf-8", "replace")}
    p.close()
    print(json.dumps({"values": len(arenas), "differ": diff, "first": first, "seconds": round(time.time() - t0, 1)}))


def cmd_run(a):
    import conform as C
    import flight_ref as F
    out = Path(a.outdir)
    # Regenerate the oracle each run; a seed alone doesn't identify React or the generator.
    with tempfile.NamedTemporaryFile(dir=out) as corpus:
        t0 = time.time()
        vals = C.hand() + C.gen(a.seed, a.count)
        arenas = [F.arena(v) for v in vals]
        b64 = [base64.b64encode(x).decode() for x in arenas]
        react = [base64.b64decode(x) for x in C.run_node(["encode.mjs", "node"], ("\n".join(b64) + "\n").encode(), True).decode().split()]
        assert len(react) == len(arenas)
        pickle.dump((arenas, react), corpus)
        corpus.flush()
        print(f"corpus: {len(arenas)} arenas, React's bytes in {time.time() - t0:.0f} s", flush=True)
        del vals, arenas, react, b64
        return compare(a, out, corpus.name)


def compare(a, out, corpus):
    res = {"date": time.strftime("%Y-%m-%d %H:%M:%S %z"), "seed": a.seed, "count": a.count, "host": subprocess.run(
        ["uname", "-nmr"], capture_output=True, text=True).stdout.strip(), "mutants": {}}
    bins = sorted(out / f"{c}-{n}" for c in CELLS for n in mutants(c))
    for b in [out / "base", *bins]:
        if not b.is_file():
            raise FileNotFoundError(b)
        row = {}
        try:
            r = subprocess.run([sys.executable, __file__, "one", str(b), str(corpus)], capture_output=True, text=True, timeout=TIMEOUT)
            row["conform"] = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 else {
                "differ": None, "crash": (r.stderr.strip().splitlines() or ["?"])[-1][:200], "rc": r.returncode}
        except subprocess.TimeoutExpired:
            row["conform"] = {"differ": None, "crash": f"no answer in {TIMEOUT} s"}
        cell = b.name.split("-")[0]
        if b.name == "base" and row["conform"]["differ"] != 0:
            raise RuntimeError(f"base failed: {row}")
        if cell in CELLS or b.name == "base":
            only = cell if cell != "base" else "number,quote,textrow,encode"
            js = out / f"cells-{b.name}.json"
            js.unlink(missing_ok=True)
            try:
                r = subprocess.run([sys.executable, str(HERE / "cells.py"), "--bin", str(b), "--only", only, "--count", str(a.cells_count),
                                    "--out", str(js)], capture_output=True, text=True, timeout=TIMEOUT)
                j = json.loads(js.read_text()) if js.exists() else {}
                row["cells"] = {k: {"n": v["n"], "differ": v["differ"], "first": v["first"][:2]} for k, v in j.items()
                                if isinstance(v, dict) and "differ" in v}
                if r.returncode and not row["cells"]:
                    row["cells"] = {"crash": (r.stderr.strip().splitlines() or ["?"])[-1][:200]}
            except subprocess.TimeoutExpired:
                row["cells"] = {"crash": f"no answer in {TIMEOUT} s"}
            except Exception as ex:  # noqa: BLE001
                row["cells"] = {"crash": repr(ex)[:200]}
        res["mutants"][b.name] = row
        c = row["conform"]
        counts = {k: v["differ"] if isinstance(v, dict) else v for k, v in row["cells"].items()}
        print(f"{b.name:36} conform differ {c.get('differ')} {c.get('crash', '')}  cells {counts}", flush=True)
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["build", "run", "one"])
    ap.add_argument("outdir")
    ap.add_argument("corpus", nargs="?")
    ap.add_argument("--count", type=int, default=100000)
    ap.add_argument("--cells-count", type=int, default=20000)
    ap.add_argument("--seed", default="a64-mutants")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.mode == "build":
        return cmd_build(a)
    if a.mode == "one":
        return one(a.outdir, a.corpus)
    return cmd_run(a)


if __name__ == "__main__":
    sys.exit(main())
