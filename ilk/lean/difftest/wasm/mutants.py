#!/usr/bin/env python3
"""mutants: plant one bug at a time in the WebAssembly model and show that the differential test catches each.

    python3 mutants.py OUT_DIR [--only NAME...] [--jobs J] [--json RESULTS]

OUT_DIR holds a finished small run (run.sh with OUT=OUT_DIR: the cases and the four engines' outputs). For each
mutant, the library is copied, one line of the model is changed, `wasmdiff` is rebuilt in the copy and run on the same
cases, and compare.py's checks judge it against the engines' outputs, which do not change. A mutant is caught when the
model then disagrees with the engines on some case (or, for a decoder mutant, when decode_parity.py fails). Exit 0
only if every mutant is caught and the unmutated model passes the same cases.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEAN = HERE.parents[1]
sys.path.insert(0, str(HERE))
import compare  # noqa: E402

SEM, NUM, DEC = "IlkLean/Wasm/Sem.lean", "IlkLean/Wasm/Num.lean", "IlkLean/Wasm/Decode.lean"
# (name, file, the exact text, its replacement, phase): each a mistake a reader of the spec could make
MUTANTS = [
    ("i32 shift uses a 64-bit mask", NUM, "| .shl => some (x <<< (y.toNat % w))", "| .shl => some (x <<< (y.toNat % 64))", 1),
    ("shr_s shifts in zeros", NUM, "| .shrS => some (x.sshiftRight (y.toNat % w))", "| .shrS => some (x >>> (y.toNat % w))", 1),
    ("div_u by zero gives 0", NUM, "| .divU => if y = 0 then none", "| .divU => if y = 0 then some 0", 1),
    ("lt_s compares unsigned", NUM, "| .ltS => decide (x.toInt < y.toInt)", "| .ltS => decide (x.toNat < y.toNat)", 1),
    ("ge_u is strict", NUM, "| .geU => decide (x.toNat ≥ y.toNat)", "| .geU => decide (x.toNat > y.toNat)", 1),
    ("gt_s compares unsigned", NUM, "| .gtS => decide (x.toInt > y.toInt)", "| .gtS => decide (x.toNat > y.toNat)", 1),
    ("le_u is strict", NUM, "| .leU => decide (x.toNat ≤ y.toNat)", "| .leU => decide (x.toNat < y.toNat)", 1),
    ("clz of 0 is 0", NUM, "def iclz (w n : Nat) : Nat := if n = 0 then w", "def iclz (w n : Nat) : Nat := if n = 0 then 0", 1),
    ("ctz counts from 1", NUM, "| fuel + 1, n => if n % 2 = 1 then 0 else", "| fuel + 1, n => if n % 2 = 1 then 1 else", 1),
    ("popcnt misses the top bit", NUM, "def ipopcnt (w n : Nat) : Nat := popNat w n", "def ipopcnt (w n : Nat) : Nat := popNat (w - 1) n", 1),
    ("extend_s zero-extends", SEM, "| .i64ExtendI32 true, .i32 x :: st' => go [.i64 (x.signExtend 64)] st'",
     "| .i64ExtendI32 true, .i32 x :: st' => go [.i64 (x.setWidth 64)] st'", 1),
    ("wrap keeps the high half", SEM, "| .i32WrapI64, .i64 x :: st' => go [.i32 (x.setWidth 32)] st'",
     "| .i32WrapI64, .i64 x :: st' => go [.i32 ((x >>> 32).setWidth 32)] st'", 1),
    ("eqz inverted", SEM, "| .iEqz .w32, .i32 x :: st' => go [.i32 (boolI32 (decide (x = 0)))] st'",
     "| .iEqz .w32, .i32 x :: st' => go [.i32 (boolI32 (decide (x ≠ 0)))] st'", 1),
    ("load8_u reads two bytes", SEM, "| .i32 => 4 | .i64 => 8 | .i32_8u => 1", "| .i32 => 4 | .i64 => 8 | .i32_8u => 2", 1),
    ("store16 writes one byte", SEM, "| .i32 => 4 | .i32_8 => 1 | .i32_16 => 2", "| .i32 => 4 | .i32_8 => 1 | .i32_16 => 1", 1),
    ("bounds off by one", SEM, "decide (a + n ≤ s.pages * 65536)", "decide (a + n < s.pages * 65536)", 1),
    ("effective address wraps at 2^32", SEM, "      let ea := a.toNat + off\n      if inBounds s ea (loadSize op)",
     "      let ea := (a.toNat + off) % 2 ^ 32\n      if inBounds s ea (loadSize op)", 1),
    ("memory.copy checks the destination only", SEM, "if inBounds s src.toNat n.toNat && inBounds s dst.toNat n.toNat then",
     "if inBounds s dst.toNat n.toNat then", 1),
    ("memory.fill leaves the last byte", SEM,
     "mem := fun x => if d ≤ x ∧ x < d + k then BitVec.ofNat 8 v.toNat else mem x }",
     "mem := fun x => if d ≤ x ∧ x + 1 < d + k then BitVec.ofNat 8 v.toNat else mem x }", 1),
    ("memory.grow returns the new size", SEM, ".next { s with stack := .i32 (BitVec.ofNat 32 s.pages) :: st', pages := s.pages + d.toNat,",
     ".next { s with stack := .i32 (BitVec.ofNat 32 (s.pages + d.toNat)) :: st', pages := s.pages + d.toNat,", 1),
    ("memory.grow refuses reaching the maximum", SEM, "if s.pages + d.toNat ≤ m.maxPages then", "if s.pages + d.toNat < m.maxPages then", 1),
    ("select inverted", SEM, "go [if c ≠ 0 then v1 else v2] st'", "go [if c ≠ 0 then v2 else v1] st'", 1),
    ("br_table's default is label 0", SEM, "let l := (ls[c.toNat]?).getD d", "let l := (ls[c.toNat]?).getD 0", 1),
    ("a branch drops its values", SEM, "(stack.take lab.arity ++ stack.drop (stack.length - lab.height))",
     "(stack.drop (stack.length - lab.height))", 1),
    ("a loop's label continues after it", SEM, "labels := { cont := f.pc, arity := p, height := st.length - p } :: f.labels } :: rest } []",
     "labels := { cont := f.pc + 1, arity := p, height := st.length - p } :: f.labels } :: rest } []", 1),
    ("an if without else runs its end when false", SEM, "else if el = e then .next { s with stack := st', frames := { f with pc := e + 1 } :: rest } []",
     "else if el = e then .next { s with stack := st', frames := { f with pc := e } :: rest } []", 1),
    ("call takes the arguments reversed", SEM, "let args := (st.take n).reverse", "let args := st.take n", 1),
    ("results last first", SEM, "| [] => .done (st.take f.arity).reverse", "| [] => .done (st.take f.arity)", 1),
    ("global.set is lost", SEM, "globals := s.globals.set x v,", "globals := s.globals,", 1),
    ("negative i32.const read as 0", DEC, "(.i32Const (BitVec.ofInt 32 v))", "(.i32Const (BitVec.ofNat 32 v.toNat))", 1),
    ("LEB128's unused bits not checked", DEC, "if b.toNat < 128 then (if acc' < 2 ^ n then some (acc', bs) else none)",
     "if b.toNat < 128 then some (acc', bs)", 1),
    ("signed lanes compared unsigned", NUM, "laneS x < laneS y", "x < y", 2),
    ("true lane is one", NUM, "then 255 * 2 ^ (8 * i)", "then 1 * 2 ^ (8 * i)", 2),
    ("bitmask reverses lanes", NUM, "then 2 ^ i else 0", "then 2 ^ (15 - i) else 0", 2),
    ("float equality compares bits", NUM, "decide (f64Key a = f64Key b)", "decide (a = b)", 3),
    ("trunc loses negative zero", NUM, "if f64Sign b then 2 ^ 63 else 0", "0", 3),
    ("conversion traps at 2^63", NUM, "e ≥ 1087 then none", "e ≥ 1086 then none", 3),
]
DECODER_ONLY = {"LEB128's unused bits not checked"}     # engines refuse such modules, so only decode parity can see it

# Replay only the affected subjects after checking the entire unmutated corpus.
SUBJECTS = """i32.shl i64.shr_s i64.div_u i32.lt_s i64.ge_u i32.gt_s i64.le_u
i32.clz i32.ctz i32.popcnt i64.extend_i32_s i32.wrap_i64 i32.eqz i32.load8_u
i32.store16 i32.load i32.load memory.copy memory.fill memory.grow memory.grow
select br_table br_table loop if call i32.const global.set i32.const decoder
i8x16.lt_s i8x16.eq i8x16.bitmask f64.eq f64.trunc i64.trunc_f64_u""".split()
TARGET = dict(zip((m[0] for m in MUTANTS), SUBJECTS, strict=True))


def lean_env():
    import os
    return dict(os.environ, PATH=str(Path.home() / ".elan/bin") + ":" + os.environ.get("PATH", ""))


def run_one(name, rel, old, new, out_dir):
    with tempfile.TemporaryDirectory() as td:
        copy = Path(td) / "lean"
        shutil.copytree(LEAN, copy, symlinks=True, ignore=shutil.ignore_patterns("out", "results"))
        f = copy / rel
        src = f.read_text()
        if src.count(old) != 1:
            return {"mutant": name, "error": f"the text to change is found {src.count(old)} times"}
        f.write_text(src.replace(old, new))
        b = subprocess.run(["lake", "build", "wasmdiff"], cwd=copy / "difftest", capture_output=True, text=True, env=lean_env())
        if b.returncode:
            return {"mutant": name, "error": "does not build", "log": b.stdout[-400:]}
        exe = copy / "difftest/.lake/build/bin/wasmdiff"
        if name in DECODER_ONLY:
            import decode_parity
            # local.get with a nonzero unused bit in the last byte of a u32.
            body = "2080808080100b"
            inp, out = Path(td) / "body", Path(td) / "decoded"
            inp.write_text(body + "\n")
            subprocess.run([str(exe), "--decode", str(inp), str(out)], check=True)
            got = out.read_text().strip()
            return {"mutant": name, "caught": decode_parity.expect(bytes.fromhex(body)) == "none" and got not in ("", "none"),
                    "how": "decode parity", "body": body, "decoded": got}
        v = compare.Verdict()
        names = None
        for cp in sorted(Path(out_dir).glob("cases.*")):
            suf = cp.name.split(".", 1)[1]
            mo_path = Path(td) / f"lean.{suf}"
            focused = Path(td) / "focused"
            with focused.open("w") as out, cp.open() as src:
                for line in src:
                    if TARGET[name] in json.loads(line)["subjects"]:
                        out.write(line)
            subprocess.run([str(exe), str(focused), str(mo_path)], check=True)
            hs = [open(mo_path)] + [open(Path(out_dir) / f"{e}.{suf}") for e in ("wt", "v8", "sm", "jsc")]
            for line in open(cp):
                t = json.loads(line)
                if TARGET[name] not in t["subjects"]:
                    for h in hs[1:]:
                        h.readline()
                    continue
                got = [json.loads(h.readline()) for h in hs]
                if names is None:
                    names = [g["engine"] for g in got[1:]]
                if "error" in got[0]:
                    v.verdicts["model disagreement"] += len(t["cases"])
                    continue
                v.module(t, got[0], got[1:], names)
        n = v.verdicts["model disagreement"]
        first = v.bad_model[0] if v.bad_model else None
        return {"mutant": name, "caught": n > 0, "how": f"{n} cases differ", "first": first and {k: first[k] for k in ("id", "case", "why", "subjects")}}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--json")
    a = ap.parse_args()
    ms = [m for m in MUTANTS if not a.only or m[0] in a.only]
    if not ms or (a.only and set(a.only) - {m[0] for m in ms}):
        ap.error("unknown mutant")
    # Run the original as well. Only a real disagreement counts; a broken build or
    # a missing engine output must never give a mutant credit.
    with tempfile.TemporaryDirectory() as td:
        for cp in Path(a.out_dir).glob("cases.*"):
            subprocess.run([str(LEAN / "difftest/.lake/build/bin/wasmdiff"), str(cp),
                            str(Path(td) / cp.name.replace("cases.", "lean."))], check=True)
        subprocess.run([sys.executable, str(HERE / "compare.py"), str(Path(a.out_dir) / "cases.*"),
                        str(Path(td) / "lean.*"), *(str(Path(a.out_dir) / f"{e}.*") for e in ("wt", "v8", "sm", "jsc")),
                        "--phase", "all", "--min-random", "1"], check=True)
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda m: run_one(m[0], m[1], m[2], m[3], a.out_dir), ms))
    for r in res:
        print(("CAUGHT " if r.get("caught") else "MISSED ") + r["mutant"] + ": " + str(r.get("how") or r.get("error")))
    caught = sum(1 for r in res if r.get("caught"))
    print(f"{caught} of {len(res)} mutants caught")
    if a.json:
        Path(a.json).write_text(json.dumps({"mutants": len(res), "caught": caught, "results": res}, indent=1) + "\n")
    return 0 if caught == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
