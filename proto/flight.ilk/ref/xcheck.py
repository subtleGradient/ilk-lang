#!/usr/bin/env python3
"""xcheck: the Lean laws against the Python reference, by evaluation, plus a second, independent shortest-digits
algorithm. Run from the repo root on a host with Lean (tosh):

    python3 proto/flight.ilk/ref/xcheck.py [--arenas N] [--numbers M] [--out proto/flight.ilk/ref/results/xcheck.json]

1. Lean's `Flight.encode` and `Flight.wellFormedArena` (../laws/_flight.ilk.lean) on the hand-made arenas, N generated
   ones and some broken ones equal flight_ref.encode and flight_ref.validate.
2. Lean's `Flight.numberText` on M numbers (conform's number generator, plus every hand-made one) equals
   flight_ref.number_text.
3. flight_ref.number_text equals `repr_text`: Python's own float repr (David Gay's shortest, correctly rounded digits),
   reformatted by Number::toString's steps 6-10. A different algorithm for the digits, so a shared mistake in the
   search would have to be made twice.

The driver is a scratch Lean file with #eval that reads its cases from a binary file, written to ilk/lean/ and
removed after; it is tooling, not a law, so the subset's rules do not apply to it. Exit 0 when everything agrees.
"""
from __future__ import annotations

import argparse
import json
import os
import random
import re
import struct
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "ilk"))
import conform as C  # noqa: E402
import flight_ref as F  # noqa: E402


def repr_text(bits: int) -> bytes:
    """Number::toString from Python's repr digits (finite, nonzero)."""
    x = struct.unpack("<d", struct.pack("<Q", bits))[0]
    r = repr(abs(x))
    mant, _, ex = r.partition("e")
    ip, _, fp = mant.partition(".")
    digits = (ip + fp).lstrip("0")
    lead_zeros = len(ip + fp) - len((ip + fp).lstrip("0"))
    n = len(ip) - lead_zeros + (int(ex) if ex else 0)
    digits = digits.rstrip("0")
    return (b"-" if x < 0 else b"") + F.to_string(int(digits), n)


DRIVER = r'''
open IlkLean.Linux

def rd32 (b : ByteArray) (i : Nat) : Nat :=
  (b.get! i).toNat + 256 * (b.get! (i+1)).toNat + 65536 * (b.get! (i+2)).toNat + 16777216 * (b.get! (i+3)).toNat

def slice (b : ByteArray) (i n : Nat) : Bytes := (b.extract i (i + n)).toList

def runArenas (path : String) : IO Unit := do
  let b ← IO.FS.readBinFile path
  let mut i := 0
  let mut n := 0
  let mut badEnc := 0
  let mut badWf := 0
  while i < b.size do
    let la := rd32 b i
    let a := slice b (i + 4) la
    let le := rd32 b (i + 4 + la)
    let e := slice b (i + 8 + la) le
    let wf := (b.get! (i + 8 + la + le)).toNat == 1
    i := i + 9 + la + le
    if Flight.wellFormedArena a != wf then
      badWf := badWf + 1
      if badWf ≤ 5 then IO.println s!"BADWF {n}"
    if wf && Flight.encode a != e then
      badEnc := badEnc + 1
      if badEnc ≤ 5 then IO.println s!"BADENC {n} {Flight.encode a}"
    n := n + 1
  IO.println s!"ARENAS {n} {badEnc} {badWf}"

def runNumbers (path : String) : IO Unit := do
  let b ← IO.FS.readBinFile path
  let mut i := 0
  let mut n := 0
  let mut bad := 0
  while i < b.size do
    let bits := rd32 b i + 4294967296 * rd32 b (i + 4)
    let le := (b.get! (i + 8)).toNat
    let e := slice b (i + 9) le
    i := i + 9 + le
    if Flight.numberText bits != e then
      bad := bad + 1
      if bad ≤ 5 then IO.println s!"BADNUM {bits} {Flight.numberText bits}"
    n := n + 1
  IO.println s!"NUMBERS {n} {bad}"
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arenas", type=int, default=3000)
    ap.add_argument("--numbers", type=int, default=30000)
    ap.add_argument("--seed", default="xcheck-1")
    ap.add_argument("--out")
    a = ap.parse_args()
    t0 = time.time()
    r = random.Random(a.seed)
    vals = C.hand() + C.gen(a.seed, a.arenas)
    arenas = [F.arena(v) for v in vals]
    # broken arenas: flip one byte of a valid one, or cut it short
    valid = list(arenas)
    for _ in range(a.arenas // 3):
        x = bytearray(r.choice(valid))
        if r.random() < 0.5:
            x[r.randrange(len(x))] = r.randrange(256)
        else:
            x = x[:r.randrange(len(x))]
        arenas.append(bytes(x))
    rec = bytearray()
    nwf = 0
    for x in arenas:
        ok = F.validate(x) is None
        nwf += ok
        e = F.encode(x) if ok else b""
        rec += struct.pack("<I", len(x)) + x + struct.pack("<I", len(e)) + e + bytes([ok])
    nums = [n.bits if isinstance(n, F.Num) else F.f64_bits(n) for n in C.hand_numbers()]
    nums += [(lambda v: v.bits if isinstance(v, F.Num) else F.f64_bits(v))(C.gen_number(r)) for _ in range(a.numbers)]
    nrec = bytearray()
    repr_bad = []
    for bits in nums:
        e = F.number_text(bits)
        nrec += struct.pack("<Q", bits) + bytes([len(e)]) + e
        E = (bits >> 52) & 0x7FF
        if E != 0x7FF and bits & ((1 << 63) - 1):
            if repr_text(bits) != e and len(repr_bad) < 10:
                repr_bad.append((hex(bits), e.decode(), repr_text(bits).decode()))
    lean_dir = ROOT / "ilk" / "lean"
    tag = os.getpid()
    fa, fn, fl = lean_dir / f"xcheck_flight_{tag}.arenas", lean_dir / f"xcheck_flight_{tag}.nums", \
        lean_dir / f"xcheck_flight_{tag}.lean"
    fa.write_bytes(rec)
    fn.write_bytes(nrec)
    defs = (HERE.parent / "laws" / "_flight.ilk.lean").read_text()
    fl.write_text("import IlkLean\n" + defs + DRIVER + f'\n#eval runArenas "{fa}"\n#eval runNumbers "{fn}"\n')
    import prove
    lake = prove.find_tool("lake")
    try:
        out = subprocess.run([lake, "env", "lean", str(fl)], cwd=lean_dir, capture_output=True, text=True)
    finally:
        for f in (fa, fn, fl):
            f.unlink()
    text = out.stdout + out.stderr
    m1 = re.search(r"ARENAS (\d+) (\d+) (\d+)", text)
    m2 = re.search(r"NUMBERS (\d+) (\d+)", text)
    res = {"date": time.strftime("%Y-%m-%d %H:%M:%S %z"), "seed": a.seed,
           "arenas": len(arenas), "well_formed": nwf,
           "lean_arenas": m1 and {"n": int(m1.group(1)), "encode_differs": int(m1.group(2)),
                                  "wellformed_differs": int(m1.group(3))},
           "lean_numbers": m2 and {"n": int(m2.group(1)), "differs": int(m2.group(2))},
           "repr_numbers": len(nums), "repr_differs": repr_bad,
           "lean_messages": [ln for ln in text.splitlines() if re.match(r"BAD|.*error", ln)][:10],
           "seconds": round(time.time() - t0, 1)}
    ok = (m1 and m2 and m1.group(1) == str(len(arenas)) and m1.group(2) == "0" and m1.group(3) == "0"
          and m2.group(2) == "0" and not repr_bad)
    res["verdict"] = "agree" if ok else "DIFFER"
    s = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(s + "\n")
    print(s)
    if not (m1 and m2):
        print(text[-3000:])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
