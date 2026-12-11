/-
The Lean half of the bulk product test of FMUL. Not a proof file and not part of the library: nothing here is
trusted by a proof. It imports the model's float definitions (IlkLean/A64/Float.lean) and nothing else.

Reads the stream `a64native --fmul` writes on cake (or fmul_numpy.py on an x86-64 host): per case four pairs of
float32 operands, the four products the hardware gave, and FPCR as read before and after the multiply. For
every lane it requires `fpMul32 a b` = the hardware's word, bit for bit; for every case FPCR = 0 before and after.

    fmuldiff [--min N] [--show K] [--nan-any] < stream

Exit 0 only with zero differing products, FPCR 0 throughout, and at least `--min` lane products (default
10000000). `--nan-any` accepts any NaN where the model says NaN (NumPy on x86-64: its NaN payloads and the sign
of its default NaN are Intel's, not Arm's). The last line is `FMUL BULK PASS` or `FMUL BULK FAIL`.
-/
import IlkLean.A64.Float

open IlkLean.A64

def hex8 (n : Nat) : String :=
  let s := String.ofList (Nat.toDigits 16 n)
  String.ofList (List.replicate (8 - s.length) '0') ++ s

def readExact (h : IO.FS.Stream) (n : Nat) : IO ByteArray := do
  let mut buf := ByteArray.empty
  while buf.size < n do
    let chunk ← h.read (USize.ofNat (n - buf.size))
    if chunk.size == 0 then throw (IO.userError s!"stream ended after {buf.size} of {n} bytes")
    buf := buf ++ chunk
  return buf

def u32 (b : ByteArray) (o : Nat) : Nat :=
  (b.get! o).toNat + ((b.get! (o + 1)).toNat <<< 8) + ((b.get! (o + 2)).toNat <<< 16) + ((b.get! (o + 3)).toNat <<< 24)

def u64 (b : ByteArray) (o : Nat) : Nat := u32 b o + (u32 b (o + 4) <<< 32)

def isNaNWord (w : Nat) : Bool := (w >>> 23) % 256 == 255 && w % 2 ^ 23 != 0

def main (args : List String) : IO UInt32 := do
  let mut minProducts := 10000000
  let mut show_ := 5
  let mut nanAny := false
  let mut rest := args
  while !rest.isEmpty do
    match rest with
    | "--min" :: n :: t => minProducts := n.toNat!; rest := t
    | "--show" :: n :: t => show_ := n.toNat!; rest := t
    | "--nan-any" :: t => nanAny := true; rest := t
    | a :: _ => throw (IO.userError s!"unknown argument {a}")
    | [] => pure ()
  let h ← IO.getStdin
  let hd ← readExact h 12
  if u32 hd 0 != 0x46343641 || u32 hd 4 != 1 then throw (IO.userError "not an FMUL bulk stream")
  let cases := u32 hd 8
  let mut done := 0
  let mut bad := 0
  let mut fpcrSet := 0     -- cases whose FPCR was not 0 before the multiply
  let mut fpcrMoved := 0   -- cases whose FPCR after the multiply was not what it was before
  -- classes of the hardware's results: zero, subnormal, normal, infinite, NaN
  let mut nZero := 0
  let mut nSub := 0
  let mut nNormal := 0
  let mut nInf := 0
  let mut nNaN := 0
  while done < cases do
    let k := min 4096 (cases - done)
    let b ← readExact h (64 * k)
    for i in [0:k] do
      let o := 64 * i
      if u64 b (o + 48) != 0 then fpcrSet := fpcrSet + 1
      if u64 b (o + 56) != u64 b (o + 48) then fpcrMoved := fpcrMoved + 1
      for j in [0:4] do
        let a := u32 b (o + 4 * j)
        let c := u32 b (o + 16 + 4 * j)
        let y := u32 b (o + 32 + 4 * j)
        let m := (fpMul32 (BitVec.ofNat 32 a) (BitVec.ofNat 32 c)).toNat
        let e := (y >>> 23) % 256
        let f := y % 2 ^ 23
        if e == 255 && f == 0 then nInf := nInf + 1
        else if e == 255 then nNaN := nNaN + 1
        else if e == 0 && f == 0 then nZero := nZero + 1
        else if e == 0 then nSub := nSub + 1
        else nNormal := nNormal + 1
        if !(m == y || (nanAny && isNaNWord m && isNaNWord y)) then
          if bad < show_ then IO.eprintln s!"MISMATCH {hex8 a} * {hex8 c}: model {hex8 m}, hardware {hex8 y}"
          bad := bad + 1
    done := done + k
  let products := 4 * cases
  IO.println s!"FMUL bulk: {products} lane products, {bad} differ from the model{if nanAny then " (any NaN accepted for a NaN)" else ""}"
  IO.println s!"  hardware results: {nZero} zero, {nSub} subnormal, {nNormal} normal, {nInf} infinite, {nNaN} NaN"
  IO.println s!"  FPCR: {cases} cases, {fpcrSet} not 0 before the multiply, {fpcrMoved} changed by it"
  let ok := bad == 0 && fpcrSet == 0 && fpcrMoved == 0 && products ≥ minProducts
  if products < minProducts then IO.println s!"  too few: {products} lane products, need {minProducts}"
  IO.println (if ok then "FMUL BULK PASS" else "FMUL BULK FAIL")
  return if ok then 0 else 1
