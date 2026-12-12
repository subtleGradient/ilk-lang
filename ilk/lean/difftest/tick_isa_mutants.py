#!/usr/bin/env python3
"""Plant bugs in the model's ADR, UDIV, MSUB, LDRB and STRB (admission A-0013); show the hardware test catches each.

    tools/ilk-remote cake -- python3 ilk/lean/difftest/tick_isa_mutants.py      (cake: runs the hardware again)
    tools/ilk-remote tosh -- python3 ilk/lean/difftest/tick_isa_mutants.py --streams=DIR
                                         (any Lean host: replays what a hardware run kept, run-remote.sh --keep DIR)

Each mutant is one text substitution in IlkLean/A64/Sem.lean. For each, the file is rewritten, the comparator
rebuilt, and the encoding's edge set and 2,000 random cases are compared again (a64diff --partial): run natively
once more on cake, or read from DIR/<encoding>.stream, the records another machine's CPU wrote (the hardware's
answers do not change with the model, so a replay tests the same thing). A mutant is caught when the test reports
at least one mismatch. The file is put back afterwards, whatever happens. Exit 0 only when every mutant is caught.
Without --streams, run run.sh first (it builds build/a64native). Like fmul_mutants.py."""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEM = HERE.parent / "IlkLean" / "A64" / "Sem.lean"

LDRB = """    let addr := s.getXSP rn + s.getX rm
    loadStep addr 1 (s.setW rt ((s.mem addr).setWidth 32)).next"""
STRB = """    let addr := s.getXSP rn + s.getX rm
    storeStep addr 1 { s with mem := write8 s.mem addr ((s.getX rt).setWidth 8) }.next"""
LDRB_HEAD = """  | .ldrb rm rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
"""
DIV = "BitVec.ofNat 64 ((s.getX rn).toNat / (s.getX rm).toNat)"
MSUB = "pureStep (s.setX rd (s.getX ra - s.getX rn * s.getX rm)).next"
ADR = "(immhi ++ immlo).signExtend 64"

# (name, what the bug is, old text, new text, the encoding whose run must show it)
MUTANTS = [
    ("adr-zero-extended", "ADR's immediate is zero-extended", ADR, "(immhi ++ immlo).setWidth 64", "ADR_only_pcreladdr"),
    ("adr-fields-swapped", "ADR's immediate is immlo:immhi", ADR, "(immlo ++ immhi).signExtend 64", "ADR_only_pcreladdr"),
    ("adr-next-pc", "ADR adds to the next instruction's address", "s.pc + " + ADR, "s.pc + 4 + " + ADR, "ADR_only_pcreladdr"),
    ("adr-as-adrp", "ADR's immediate is shifted by 12 (ADRP without the page mask)", ADR, "((immhi ++ immlo).signExtend 64 <<< 12)",
     "ADR_only_pcreladdr"),
    ("udiv-by-zero-ones", "UDIV by zero gives all ones (the RISC-V answer)", "if s.getX rm = 0 then 0\n", "if s.getX rm = 0 then 0xFFFFFFFFFFFFFFFF\n",
     "UDIV_64_dp_2src"),
    ("udiv-signed", "UDIV divides as signed numbers (SDIV)", DIV, "BitVec.ofInt 64 ((s.getX rn).toInt.tdiv (s.getX rm).toInt)",
     "UDIV_64_dp_2src"),
    ("udiv-swapped", "UDIV divides Xm by Xn", DIV, "BitVec.ofNat 64 ((s.getX rm).toNat / (s.getX rn).toNat)", "UDIV_64_dp_2src"),
    ("udiv-rounds-up", "UDIV rounds the quotient up", DIV,
     "BitVec.ofNat 64 (((s.getX rn).toNat + (s.getX rm).toNat - 1) / (s.getX rm).toNat)", "UDIV_64_dp_2src"),
    ("udiv-32-bit", "UDIV divides the low halves (the W form)", DIV,
     "BitVec.ofNat 64 ((s.getX rn).toNat % 2 ^ 32 / ((s.getX rm).toNat % 2 ^ 32))", "UDIV_64_dp_2src"),
    ("msub-adds", "MSUB adds the product (MADD)", MSUB, "pureStep (s.setX rd (s.getX ra + s.getX rn * s.getX rm)).next", "MSUB_64A_dp_3src"),
    ("msub-from-xn", "MSUB computes Xn - Xa * Xm", MSUB, "pureStep (s.setX rd (s.getX rn - s.getX ra * s.getX rm)).next", "MSUB_64A_dp_3src"),
    ("msub-reversed", "MSUB computes Xn * Xm - Xa", MSUB, "pureStep (s.setX rd (s.getX rn * s.getX rm - s.getX ra)).next", "MSUB_64A_dp_3src"),
    ("msub-32-bit-product", "MSUB multiplies the low halves", MSUB,
     "pureStep (s.setX rd (s.getX ra - ((s.getX rn).setWidth 32).setWidth 64 * ((s.getX rm).setWidth 32).setWidth 64)).next",
     "MSUB_64A_dp_3src"),
    ("ldrb-sign-extended", "LDRB sign-extends the byte (LDRSB)", LDRB, LDRB.replace("(s.mem addr).setWidth 32", "(s.mem addr).signExtend 32"),
     "LDRB_32BL_ldst_regoff"),
    ("ldrb-keeps-upper-half", "LDRB leaves the upper 32 bits of Xt as they were", LDRB,
     LDRB.replace("(s.setW rt ((s.mem addr).setWidth 32))", "(s.setX rt ((s.mem addr).setWidth 64 ||| (s.getX rt &&& 0xFFFFFFFF00000000)))"),
     "LDRB_32BL_ldst_regoff"),
    ("ldrb-index-scaled", "LDRB shifts the index left by one", LDRB, LDRB.replace("s.getXSP rn + s.getX rm", "s.getXSP rn + (s.getX rm <<< 1)"),
     "LDRB_32BL_ldst_regoff"),
    ("ldrb-next-byte", "LDRB loads the byte after the one addressed", LDRB, LDRB.replace("(s.mem addr)", "(s.mem (addr + 1))"),
     "LDRB_32BL_ldst_regoff"),
    ("ldrb-no-sp-check", "LDRB from a misaligned SP does not fault", LDRB_HEAD, "  | .ldrb rm rn rt =>\n", "LDRB_32BL_ldst_regoff"),
    ("ldrb-base-xzr", "LDRB reads register 31 as zero for the base (not SP)", LDRB, LDRB.replace("s.getXSP rn", "s.getX rn"),
     "LDRB_32BL_ldst_regoff"),
    ("strb-second-byte", "STRB stores bits 15:8 of Xt", STRB, STRB.replace("(s.getX rt).setWidth 8", "(s.getX rt >>> 8).setWidth 8"),
     "STRB_32BL_ldst_regoff"),
    ("strb-two-bytes", "STRB also clears the next byte (a half-word store)", STRB,
     STRB.replace("write8 s.mem addr ((s.getX rt).setWidth 8)", "write8 (write8 s.mem addr ((s.getX rt).setWidth 8)) (addr + 1) 0"),
     "STRB_32BL_ldst_regoff"),
    ("strb-reports-a-word", "STRB reports a 4-byte store", STRB, STRB.replace("storeStep addr 1", "storeStep addr 4"), "STRB_32BL_ldst_regoff"),
    ("strb-index-as-sp", "STRB reads register 31 as SP for the index (not zero)", STRB, STRB.replace("+ s.getX rm", "+ s.getXSP rm"),
     "STRB_32BL_ldst_regoff"),
    ("strb-stores-nothing", "STRB reports its store and writes nothing", STRB, STRB.replace("{ s with mem := write8 s.mem addr ((s.getX rt).setWidth 8) }", "s"),
     "STRB_32BL_ldst_regoff"),
]


def sh(cmd: str) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", "-c", f'export PATH="$HOME/.elan/bin:$PATH"; cd "{HERE}"; {cmd}'], capture_output=True, text=True)


def main() -> int:
    streams = next((Path(a.split("=", 1)[1]).resolve() for a in sys.argv[1:] if a.startswith("--streams=")), None)
    if streams is None and not (HERE / "build" / "a64native").exists():
        print("tick_isa_mutants: run run.sh first (it builds build/a64native), or pass --streams=DIR")
        return 2
    clean = SEM.read_text()
    rows, missed = [], 0
    for name, what, old, new, enc in MUTANTS:
        if clean.count(old) != 1:
            print(f"tick_isa_mutants: {name}: the text to replace occurs {clean.count(old)} times in Sem.lean, not once")
            return 2
    for name, what, old, new, enc in MUTANTS:
        try:
            SEM.write_text(clean.replace(old, new))
            b = sh("lake build a64diff 2>&1")
            if b.returncode != 0:
                print(f"tick_isa_mutants: {name}: the mutant does not build\n{b.stdout[-2000:]}")
                return 2
            r = (sh(f".lake/build/bin/a64diff --partial < '{streams / (enc + '.stream')}'") if streams else
                 sh(f"build/a64native -n 2000 --only {enc} ../test/encodings.txt 2>/dev/null | .lake/build/bin/a64diff --partial"))
            m = re.search(r"^SUMMARY \d+ (\d+) (\d+)", r.stdout, re.M)
            if not m:
                print(f"tick_isa_mutants: {name}: no verdict\n{r.stdout[-1000:]}\n{r.stderr[-1000:]}")
                return 2
            total, bad = int(m.group(1)), int(m.group(2))
            first = next((ln.strip() for ln in r.stderr.splitlines() if ln.startswith("    ")), "")
            missed += bad == 0
            rows.append((name, what, enc, bad, total, first))
            print(f"{'caught' if bad else 'MISSED'}  {name:24s} {bad:>6d} of {total:5d} cases  {what}  [{first[:80]}]", flush=True)
        finally:
            SEM.write_text(clean)
    b = sh("lake build a64diff 2>&1")
    print(f"{len(rows) - missed} of {len(rows)} planted bugs caught; the model's files are as they were"
          + ("" if b.returncode == 0 else "; THE CLEAN REBUILD FAILED"))
    return 1 if missed or b.returncode else 0


if __name__ == "__main__":
    sys.exit(main())
