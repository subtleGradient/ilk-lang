#!/usr/bin/env python3
"""Plant bugs in the model's float multiply and four-register loads and stores; show the hardware tests catch each.

    tools/ilk-remote cake -- python3 ilk/lean/difftest/fmul_mutants.py      (cake only; about 3 minutes)

Each mutant is one text substitution in IlkLean/A64/Float.lean or Sem.lean. For each, the file is rewritten, the
comparator rebuilt, and the test rerun on what the hardware gave:
  bulk  the stream fmul.sh kept (build/fmul.stream: 12,000,000 lane products from cake's FMUL), through fmuldiff;
  step  2,000 random cases and the edge set of one encoding, run natively again, through a64diff.
A mutant is caught when the test reports at least one mismatch. The file is put back afterwards, whatever happens.
Exit 0 only when every mutant is caught. Run fmul.sh first (it writes the stream and builds a64native).
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
A64 = HERE.parent / "IlkLean" / "A64"

DOUBLE = """else
    let m := fpMant op1 * fpMant op2
    let d := m.log2 + 1 - 24
    let q := m >>> d
    let q1 := if 2 * (m % 2 ^ d) > 2 ^ d || (2 * (m % 2 ^ d) == 2 ^ d && q % 2 == 1) then q + 1 else q
    fpRound32 sign q1 (fpScale op1 + fpScale op2 + Int.ofNat d)"""

# (name, what the bug is, file, old text, new text, "bulk" or the encoding a step run exercises)
MUTANTS = [
    ("ties-up", "a tie always rounds up, not to even", "Float.lean",
     "(decide (2 * rest = 2 ^ below) && intMant % 2 == 1)", "decide (2 * rest = 2 ^ below)", "bulk"),
    ("ties-down", "a tie always rounds down", "Float.lean",
     " || (decide (2 * rest = 2 ^ below) && intMant % 2 == 1)", "", "bulk"),
    ("truncate", "no rounding up at all (round toward zero)", "Float.lean",
     "let intMant1 : Nat := if roundUp then intMant + 1 else intMant", "let intMant1 : Nat := intMant", "bulk"),
    ("flush-subnormal", "a result below the normal range becomes zero", "Float.lean",
     "if biasedExp2 ≥ 255 then fpPack sign 255 0 else fpPack sign biasedExp2 intMant2",
     "if biasedExp2 ≥ 255 then fpPack sign 255 0 else if biasedExp2 = 0 then fpPack sign 0 0 else fpPack sign biasedExp2 intMant2",
     "bulk"),
    ("double-rounding", "the product is rounded to 24 bits first, then again to the subnormal's fewer bits", "Float.lean",
     "else fpRound32 sign (fpMant op1 * fpMant op2) (fpScale op1 + fpScale op2)", DOUBLE, "bulk"),
    ("nan-operands-swapped", "the second operand's NaN is taken before the first's", "Float.lean",
     "if fpIsSNaN op1 then op1 ||| 0x00400000\n  else if fpIsSNaN op2 then op2 ||| 0x00400000\n  else if fpIsNaN op1 then op1\n  else if fpIsNaN op2 then op2",
     "if fpIsSNaN op2 then op2 ||| 0x00400000\n  else if fpIsSNaN op1 then op1 ||| 0x00400000\n  else if fpIsNaN op2 then op2\n  else if fpIsNaN op1 then op1",
     "bulk"),
    ("quiet-before-signalling", "the first operand's quiet NaN wins over the second's signalling one", "Float.lean",
     "if fpIsSNaN op1 then op1 ||| 0x00400000\n  else if fpIsSNaN op2 then op2 ||| 0x00400000\n  else if fpIsNaN op1 then op1",
     "if fpIsNaN op1 then op1 ||| 0x00400000\n  else if fpIsSNaN op2 then op2 ||| 0x00400000\n  else if fpIsNaN op1 then op1",
     "bulk"),
    ("snan-not-quieted", "a signalling NaN is passed on without its quiet bit", "Float.lean",
     "if fpIsSNaN op1 then op1 ||| 0x00400000", "if fpIsSNaN op1 then op1", "bulk"),
    ("inf-times-zero", "infinity times zero is zero, not the default NaN", "Float.lean",
     "(fpIsZero op1 && fpIsInf op2) then 0x7FC00000", "(fpIsZero op1 && fpIsInf op2) then fpPack sign 0 0", "bulk"),
    ("default-nan-sign", "the default NaN is negative (Intel's)", "Float.lean",
     "(fpIsZero op1 && fpIsInf op2) then 0x7FC00000", "(fpIsZero op1 && fpIsInf op2) then 0xFFC00000", "bulk"),
    ("overflow-late", "overflow starts one exponent too late", "Float.lean",
     "if biasedExp2 ≥ 255 then fpPack sign 255 0", "if biasedExp2 > 255 then fpPack sign 255 0", "bulk"),
    ("carry-lost", "rounding up to the next power of two does not raise the exponent", "Float.lean",
     "then biasedExp1 + 1 else biasedExp1", "then biasedExp1 else biasedExp1", "bulk"),
    ("no-promotion", "a subnormal that rounds up to the smallest normal keeps exponent 0", "Float.lean",
     "if roundUp && intMant1 == 2 ^ 23 then 1 else biasedExp", "if roundUp && intMant1 == 2 ^ 23 then 0 else biasedExp", "bulk"),
    ("denormal-scale", "a subnormal operand is scaled like a normal one (2^-150)", "Float.lean",
     "if fpExp w = 0 then -149 else", "if fpExp w = 0 then -150 else", "bulk"),
    ("sign-of-first", "the result takes the first operand's sign", "Float.lean",
     "let sign : Bool := op1.msb != op2.msb", "let sign : Bool := op1.msb", "bulk"),
    ("fmul-fpcr-ignored", "FMUL is defined for every FPCR (run with round toward zero)", "Sem.lean",
     "if s.fpcr = 0 then pureStep (s.setV rd (zip4 fpMul32", "if s.fpcr = s.fpcr then pureStep (s.setV rd (zip4 fpMul32",
     "FMUL_asimdsame_only --fpcr 0xc00000"),
    ("fmul-operands-swapped", "FMUL multiplies Vm by Vn (the NaN order shows it)", "Sem.lean",
     "(zip4 fpMul32 (s.getV rn) (s.getV rm))", "(zip4 fpMul32 (s.getV rm) (s.getV rn))", "FMUL_asimdsame_only"),
    ("ld1-third-register", "LD1 of four registers loads the third from the second's bytes", "Sem.lean",
     "loadStep addr 64 ((((s.setV rt (load4 s.mem addr)).setV (rt + 1) (load4 s.mem (addr + 16))).setV (rt + 2)\n      (load4 s.mem (addr + 32)))",
     "loadStep addr 64 ((((s.setV rt (load4 s.mem addr)).setV (rt + 1) (load4 s.mem (addr + 16))).setV (rt + 2)\n      (load4 s.mem (addr + 16)))",
     "LD1_asisdlse_R4_4v"),
    ("ld1-post-16", "LD1 of four registers, post-index: the base advances by 16, not 64", "Sem.lean",
     "(load4 s.mem (addr + 32))).setV (rt + 3) (load4 s.mem (addr + 48))).setXSP rn (addr + 64)).next",
     "(load4 s.mem (addr + 32))).setV (rt + 3) (load4 s.mem (addr + 48))).setXSP rn (addr + 16)).next",
     "LD1_asisdlsep_I4_i4"),
    ("st1-second-twice", "ST1 of four registers stores the second register where the third belongs", "Sem.lean",
     "(addr + 32) (s.getV (rt + 2))) (addr + 48)", "(addr + 32) (s.getV (rt + 1))) (addr + 48)", "ST1_asisdlsep_I4_i4"),
    ("st1-no-wrap", "ST1 of four registers: the fourth register number does not wrap (v31 + 1 is v31 again)", "Sem.lean",
     "(addr + 48) (s.getV (rt + 3)) }", "(addr + 48) (s.getV (if rt.toNat + 3 > 31 then 31 else rt + 3)) }",
     "ST1_asisdlsep_I4_i4"),
]


def sh(cmd: str) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", "-c", f'export PATH="$HOME/.elan/bin:$PATH"; cd "{HERE}"; {cmd}'], capture_output=True, text=True)


def main() -> int:
    if not (HERE / "build" / "fmul.stream").exists() or not (HERE / "build" / "a64native").exists():
        print("fmul_mutants: run fmul.sh first (it keeps build/fmul.stream and builds build/a64native)")
        return 2
    rows, missed = [], 0
    for name, what, file, old, new, how in MUTANTS:
        path = A64 / file
        clean = path.read_text()
        if clean.count(old) != 1:
            print(f"fmul_mutants: {name}: the text to replace occurs {clean.count(old)} times in {file}, not once")
            return 2
        try:
            path.write_text(clean.replace(old, new))
            exe = "fmuldiff" if how == "bulk" else "a64diff"
            b = sh(f"lake build {exe} 2>&1")
            if b.returncode != 0:
                print(f"fmul_mutants: {name}: the mutant does not build\n{b.stdout[-2000:]}")
                return 2
            if how == "bulk":
                r = sh(".lake/build/bin/fmuldiff < build/fmul.stream")
                m = re.search(r"lane products, (\d+) differ", r.stdout)
                total = "12000000 products"
            else:
                r = sh(f"build/a64native -n 2000 --only {how} ../test/encodings.txt 2>/dev/null | .lake/build/bin/a64diff --partial")
                m = re.search(r"^SUMMARY \d+ (\d+) (\d+)", r.stdout, re.M)
                total = f"{m.group(1)} cases" if m else "?"
                m = re.search(r"^SUMMARY \d+ \d+ (\d+)", r.stdout, re.M)
            if not m:
                print(f"fmul_mutants: {name}: no verdict\n{r.stdout[-1000:]}\n{r.stderr[-1000:]}")
                return 2
            bad = int(m.group(1))
            first = next((ln.strip() for ln in r.stderr.splitlines() if ln.startswith("MISMATCH")), "")
            if how != "bulk":
                first = next((ln.strip() for ln in r.stderr.splitlines() if ln.startswith("    ")), first)
            missed += bad == 0
            rows.append((name, what, how.split()[0], bad, total, first))
            print(f"{'caught' if bad else 'MISSED'}  {name:24s} {bad:>8d} of {total:18s} {first[:110]}", flush=True)
        finally:
            path.write_text(clean)
    b = sh("lake build fmuldiff a64diff 2>&1")
    print(f"{len(rows) - missed} of {len(rows)} planted bugs caught; the model's files are as they were"
          + ("" if b.returncode == 0 else "; THE CLEAN REBUILD FAILED"))
    return 1 if missed or b.returncode else 0


if __name__ == "__main__":
    sys.exit(main())
