/-
Tests of the AArch64 model on the cell mayaz:bias/aarch64. Not a proof file and not part of the library:
nothing here is trusted, and it is free to use what the subset forbids.

    ilk/lean/test/run.sh            builds this file natively (test/lakefile.toml) and runs it in test/
    ilk/lean/test/run.sh table      prints the decoder's table, for test/a64_encodings.py

1. Decoder against objdump: every word of the cell, printed in objdump's syntax, equals objdump's own text
   (test/MayazBias.objdump.txt, written by a64cell.py from the library ilk builds).
2. The decoder's table has no two overlapping entries.
3. Step function against the law's NumPy reference: the cell runs in the model on each case of
   test/MayazBias.vectors.txt (written by test/gen_bias_vectors.py from `mask_bias`) and bg, bl must
   equal the reference bit for bit. Also: every byte outside the columns the law names keeps its canary,
   SP and the callee-saved registers come back, and nothing faults with exactly the law's regions declared.
4. Faults: a region one row, one stack slot or one input element too small stops the run with a fault,
   and so does a word that is not admitted.
-/
import IlkLean.A64
import IlkLean.A64.Cell.MayazBias

open IlkLean.A64

-- ---------------------------------------------------------------------------- objdump's syntax

def hex (n : Nat) : String := String.ofList (Nat.toDigits 16 n)

def xr (r : BitVec 5) : String := if r == 31 then "xzr" else s!"x{r.toNat}"
def xsp (r : BitVec 5) : String := if r == 31 then "sp" else s!"x{r.toNat}"
def wr (r : BitVec 5) : String := if r == 31 then "wzr" else s!"w{r.toNat}"
def wsp (r : BitVec 5) : String := if r == 31 then "wsp" else s!"w{r.toNat}"
def vr (r : BitVec 5) : String := s!"v{r.toNat}"

def condName (c : BitVec 4) : String :=
  ["eq", "ne", "cs", "cc", "mi", "pl", "vs", "vc", "hi", "ls", "ge", "lt", "gt", "le", "al", "nv"].getD c.toNat "?"

def lslBy (n : Nat) : String := if n == 0 then "" else s!", lsl #{n}"

def target (off : Nat) (rel : BitVec 64) : String :=
  s!"0x{hex (BitVec.ofNat 64 off + rel).toNat}"

/-- The instruction at cell offset `off`, as objdump prints it. Exact for the alias forms the cell uses
(lsl, mov, cmp, mul, csetm); other forms of an admitted encoding get the plain mnemonic. -/
def pr (off : Nat) : Inst → String
  | .addImm sh imm12 rn rd =>
    if !sh && imm12 == 0 && (rd == 31 || rn == 31) then s!"mov {xsp rd}, {xsp rn}"
    else s!"add {xsp rd}, {xsp rn}, #0x{hex imm12.toNat}" ++ (if sh then ", lsl #12" else "")
  | .subsImmW sh imm12 rn rd =>
    (if rd == 31 then s!"cmp {wsp rn}" else s!"subs {wr rd}, {wsp rn}") ++ s!", #0x{hex imm12.toNat}" ++
      (if sh then ", lsl #12" else "")
  | .ubfm immr imms rn rd =>
    if imms != 63 && imms.toNat + 1 == immr.toNat then s!"lsl {xr rd}, {xr rn}, #{63 - imms.toNat}"
    else s!"ubfm {xr rd}, {xr rn}, #{immr.toNat}, #{imms.toNat}"
  | .andImm n immr imms rn rd =>
    match decodeBitMasks n imms immr true with
    | some (imm, _) => s!"and {xsp rd}, {xr rn}, #0x{hex imm.toNat}"
    | none => "and <reserved>"
  | .addExt rm imm3 rn rd =>
    s!"add {xsp rd}, {xsp rn}, {xr rm}" ++
      (if rd == 31 || rn == 31 then lslBy imm3.toNat else s!", uxtx #{imm3.toNat}")
  | .subExt rm imm3 rn rd =>
    s!"sub {xsp rd}, {xsp rn}, {xr rm}" ++
      (if rd == 31 || rn == 31 then lslBy imm3.toNat else s!", uxtx #{imm3.toNat}")
  | .addShift rm imm6 rn rd => s!"add {xr rd}, {xr rn}, {xr rm}" ++ lslBy imm6.toNat
  | .subsShift rm imm6 rn rd =>
    (if rd == 31 then s!"cmp {xr rn}, {xr rm}" else s!"subs {xr rd}, {xr rn}, {xr rm}") ++ lslBy imm6.toNat
  | .orrShift rm imm6 rn rd =>
    if rn == 31 && imm6 == 0 then s!"mov {xr rd}, {xr rm}"
    else s!"orr {xr rd}, {xr rn}, {xr rm}" ++ lslBy imm6.toNat
  | .movz sf hw imm16 rd =>
    if imm16 == 0 && hw != 0 then s!"movz {if sf then xr rd else wr rd}, #0x0, lsl #{16 * hw.toNat}"
    else s!"mov {if sf then xr rd else wr rd}, #0x{hex (imm16.toNat <<< (16 * hw.toNat))}"
  | .movnW hw imm16 rd => s!"mov {wr rd}, #0x{hex (~~~(imm16.setWidth 32 <<< (16 * hw.toNat))).toNat}"
  | .madd rm ra rn rd =>
    if ra == 31 then s!"mul {xr rd}, {xr rn}, {xr rm}" else s!"madd {xr rd}, {xr rn}, {xr rm}, {xr ra}"
  | .csinvW rm cond rn rd =>
    if rm == 31 && rn == 31 && cond.toNat < 14 then s!"csetm {wr rd}, {condName (cond ^^^ 1)}"
    else s!"csinv {wr rd}, {wr rn}, {wr rm}, {condName cond}"
  | .bCond imm19 cond => s!"b.{condName cond} {target off ((imm19 ++ (0 : BitVec 2)).signExtend 64)}"
  | .b imm26 => s!"b {target off ((imm26 ++ (0 : BitVec 2)).signExtend 64)}"
  | .ret rn => if rn == 30 then "ret" else s!"ret {xr rn}"
  | .ldrW rm sc rn rt => s!"ldr {wr rt}, [{xsp rn}, {xr rm}" ++ (if sc then ", lsl #2]" else "]")
  | .strW rm sc rn rt => s!"str {wr rt}, [{xsp rn}, {xr rm}" ++ (if sc then ", lsl #2]" else "]")
  | .dup4s rn rd => s!"dup {vr rd}.4s, {wr rn}"
  | .movi4s shift imm8 rd => s!"movi {vr rd}.4s, #0x{hex imm8.toNat}" ++ lslBy (8 * shift.toNat)
  | .insS index rn rd => s!"mov {vr rd}.s[{index.toNat}], {wr rn}"
  | .orrV rm rn rd =>
    if rm == rn then s!"mov {vr rd}.16b, {vr rn}.16b" else s!"orr {vr rd}.16b, {vr rn}.16b, {vr rm}.16b"
  | .andV rm rn rd => s!"and {vr rd}.16b, {vr rn}.16b, {vr rm}.16b"
  | .bicV rm rn rd => s!"bic {vr rd}.16b, {vr rn}.16b, {vr rm}.16b"
  | .ld1Post4s rn rt => "ld1 {" ++ s!"{vr rt}.4s}, [{xsp rn}], #16"
  | .st1Post4s rn rt => "st1 {" ++ s!"{vr rt}.4s}, [{xsp rn}], #16"
  | .cmeqZ4s rn rd => s!"cmeq {vr rd}.4s, {vr rn}.4s, #0"
  | .cmgeZ4s rn rd => s!"cmge {vr rd}.4s, {vr rn}.4s, #0"
  | .cmeq4s rm rn rd => s!"cmeq {vr rd}.4s, {vr rn}.4s, {vr rm}.4s"
  | .cmge4s rm rn rd => s!"cmge {vr rd}.4s, {vr rn}.4s, {vr rm}.4s"
  | .sub4s rm rn rd => s!"sub {vr rd}.4s, {vr rn}.4s, {vr rm}.4s"
  | .add4s rm rn rd => s!"add {vr rd}.4s, {vr rn}.4s, {vr rm}.4s"
  | .abs4s rn rd => s!"abs {vr rd}.4s, {vr rn}.4s"
  | .unsupported w => s!"unsupported 0x{hex w.toNat}"

def isUnsupported : Inst → Bool
  | .unsupported _ => true
  | _ => false

def hexNat? (s : String) : Option Nat :=
  s.toList.foldlM (fun acc c =>
    if c.isDigit then some (16 * acc + (c.toNat - '0'.toNat))
    else if 'a' ≤ c ∧ c ≤ 'f' then some (16 * acc + (c.toNat - 'a'.toNat + 10))
    else none) 0

/-- Test 1. Returns the number of words checked. -/
def checkObjdump (path : String) : IO Nat := do
  let text ← IO.FS.readFile path
  let rows := (text.splitOn "\n").filter (fun l => l != "" && !l.startsWith "#")
  let mut i := 0
  for row in rows do
    match row.splitOn "\t" with
    | [offS, wordS, want] =>
      let some off := hexNat? offS | throw (IO.userError s!"bad offset in: {row}")
      let some word := hexNat? wordS | throw (IO.userError s!"bad word in: {row}")
      unless off == 4 * i do throw (IO.userError s!"offset {offS} is not word {i}")
      unless Cell.MayazBias.words[i]? == some (BitVec.ofNat 32 word) do
        throw (IO.userError s!"word {i}: objdump has {wordS}, the generated cell term does not")
      let inst := decode (BitVec.ofNat 32 word)
      if isUnsupported inst then throw (IO.userError s!"{offS}: {wordS} `{want}` decodes to unsupported")
      let got := pr off inst
      unless got == want do
        throw (IO.userError s!"{offS}: {wordS} objdump `{want}`, decoder `{got}`")
      i := i + 1
    | _ => throw (IO.userError s!"bad row: {row}")
  unless i == Cell.MayazBias.words.length do
    throw (IO.userError s!"objdump has {i} words, the cell term {Cell.MayazBias.words.length}")
  unless Cell.MayazBias.lines.length == i do
    throw (IO.userError s!"the cell term has {Cell.MayazBias.lines.length} line entries for {i} words")
  return i

/-- Test 2. Two entries overlap unless some bit that both fix differs. -/
def checkDisjoint : IO Nat := do
  let rec go : List Enc → IO Unit
    | [] => pure ()
    | a :: rest => do
      unless (a.value &&& ~~~a.mask) == 0 do throw (IO.userError s!"{a.id}: value has bits outside mask")
      for b in rest do
        if ((a.value ^^^ b.value) &&& (a.mask &&& b.mask)) == 0 then
          throw (IO.userError s!"decoder entries {a.id} and {b.id} overlap")
      go rest
  go encodings
  return encodings.length

-- ---------------------------------------------------------------------------- running the cell

structure Case where
  name : String
  L : Nat
  Lq : Nat
  ld : Nat
  pos : Array Int
  seg : Array Int
  bg : Array Nat
  bl : Array Nat

def parseCases (text : String) : Except String (Array Case) := do
  let rows := ((text.splitOn "\n").filter (· != "")).toArray
  let nums (row tag : String) : Except String (Array Int) :=
    match row.splitOn " " with
    | t :: rest =>
      if t != tag then .error s!"expected a `{tag}` row, got `{t}`"
      else (rest.filter (· != "")).toArray.mapM (fun w => (w.toInt?).elim (.error s!"bad number {w}") .ok)
    | [] => .error "empty row"
  let mut out := #[]
  let mut i := 0
  while i + 4 < rows.size do
    match rows[i]!.splitOn " " with
    | ["case", name, l, lq, ld] =>
      let some L := l.toNat? | .error s!"bad L {l}"
      let some Lq := lq.toNat? | .error s!"bad Lq {lq}"
      let some ld := ld.toNat? | .error s!"bad ld {ld}"
      let pos ← nums rows[i+1]! "pos"
      let seg ← nums rows[i+2]! "seg"
      let bg ← nums rows[i+3]! "bg"
      let bl ← nums rows[i+4]! "bl"
      unless pos.size == L && seg.size == L && bg.size == Lq * Lq && bl.size == Lq * Lq do
        .error s!"case {name}: wrong sizes"
      out := out.push { name, L, Lq, ld, pos, seg, bg := bg.map Int.toNat, bl := bl.map Int.toNat }
      i := i + 5
    | _ => .error s!"expected a case row, got `{rows[i]!}`"
  return out

-- Where the test puts things. Any non-overlapping, 16-byte-aligned choice would do.
def codeBase : BitVec 64 := 0x0000000000400000
def retAddr  : BitVec 64 := 0x0000000000500000     -- the caller's return address: outside the cell
def posBase  : Nat := 0x10000000
def segBase  : Nat := 0x20000000
def bgBase   : Nat := 0x30000000
def blBase   : Nat := 0x40000000
def spTop    : Nat := 0x7ffffff0
def canary   : BitVec 8 := 0xA5
def canary32 : BitVec 32 := 0xA5A5A5A5

def byteOf (w : BitVec 32) (k : Nat) : BitVec 8 := w.extractLsb' (8 * k) 8

/-- Initial memory: pos and seg as little-endian int32 arrays, the canary byte everywhere else. -/
def memOf (c : Case) : Mem := fun a =>
  let n := a.toNat
  if posBase ≤ n ∧ n < posBase + 4 * c.L then byteOf (BitVec.ofInt 32 (c.pos[(n - posBase) / 4]!)) ((n - posBase) % 4)
  else if segBase ≤ n ∧ n < segBase + 4 * c.L then byteOf (BitVec.ofInt 32 (c.seg[(n - segBase) / 4]!)) ((n - segBase) % 4)
  else canary

/-- The cell's entry state under the C ABI: bg bl pos seg L Lq ld in x0-x6, the return address in x30.
Every other register holds a value of its own, so nothing can rely on a zero it did not write. -/
def entry (c : Case) : State :=
  { x := fun i =>
      match i.val with
      | 0 => BitVec.ofNat 64 bgBase | 1 => BitVec.ofNat 64 blBase
      | 2 => BitVec.ofNat 64 posBase | 3 => BitVec.ofNat 64 segBase
      | 4 => BitVec.ofNat 64 c.L | 5 => BitVec.ofNat 64 c.Lq | 6 => BitVec.ofNat 64 c.ld
      | 30 => retAddr
      | k => BitVec.ofNat 64 (0x1111111111111111 * (k + 1))
    sp := BitVec.ofNat 64 spTop
    pc := codeBase
    nzcv := { n := true, z := true, c := true, v := true }
    v := fun r => BitVec.ofNat 128 (0x0123456789abcdef0123456789abcdef * (r.toNat + 1))
    mem := memOf c }

/-- The stack the cell may use: 8 Lq bytes rounded up to 16, just below the entry SP. -/
def stackBytes (c : Case) : Nat := (8 * c.Lq + 15) / 16 * 16

/-- Exactly what the law lets the cell touch. The `short*` arguments shrink one region, for the fault tests. -/
def envOf (c : Case) (code : List (BitVec 32)) (shortOut shortStack shortIn : Nat := 0) : Env :=
  { base := codeBase
    code := code
    regions := [
      { base := BitVec.ofNat 64 posBase, size := 4 * c.L, writable := false },
      { base := BitVec.ofNat 64 segBase, size := 4 * c.L - shortIn, writable := false },
      { base := BitVec.ofNat 64 bgBase, size := 4 * c.Lq * c.ld, writable := true },
      { base := BitVec.ofNat 64 blBase, size := 4 * c.Lq * c.ld - shortOut, writable := true },
      { base := BitVec.ofNat 64 (spTop - stackBytes c + shortStack), size := stackBytes c - shortStack,
        writable := true } ] }

def showFault : Fault → String
  | .fetch pc => s!"fetch fault at pc 0x{hex pc.toNat}"
  | .unsupported pc w => s!"unsupported word 0x{hex w.toNat} at pc 0x{hex pc.toNat}"
  | .reserved pc => s!"reserved instruction value at pc 0x{hex pc.toNat}"
  | .load pc a n => s!"load of {n} bytes at 0x{hex a.toNat} outside the regions, pc 0x{hex pc.toNat}"
  | .store pc a n => s!"store of {n} bytes at 0x{hex a.toNat} outside the writable regions, pc 0x{hex pc.toNat}"
  | .spAlign pc sp => s!"sp 0x{hex sp.toNat} misaligned at pc 0x{hex pc.toNat}"
  | .fuel pc => s!"out of fuel at pc 0x{hex pc.toNat}"

def fuel : Nat := 200000

/-- Test 3 for one case. -/
def checkCase (c : Case) : IO Unit := do
  let s0 := entry c
  match runTo (envOf c Cell.MayazBias.words) retAddr fuel s0 with
  | .error f => throw (IO.userError s!"case {c.name}: {showFault f}")
  | .ok s =>
    unless s.sp == s0.sp do throw (IO.userError s!"case {c.name}: SP not restored")
    for r in [19:30] do
      unless s.getX (BitVec.ofNat 5 r) == s0.getX (BitVec.ofNat 5 r) do
        throw (IO.userError s!"case {c.name}: callee-saved x{r} changed")
    for r in [8:16] do
      unless s.getV (BitVec.ofNat 5 r) == s0.getV (BitVec.ofNat 5 r) do
        throw (IO.userError s!"case {c.name}: callee-saved v{r} changed")
    for (base, want, what) in [(bgBase, c.bg, "bg"), (blBase, c.bl, "bl")] do
      for row in [0:c.Lq] do
        for col in [0:c.ld] do
          let got := read32 s.mem (BitVec.ofNat 64 (base + 4 * (row * c.ld + col)))
          let exp : BitVec 32 := if col < c.Lq then BitVec.ofNat 32 want[row * c.Lq + col]! else canary32
          unless got == exp do
            throw (IO.userError
              s!"case {c.name}: {what}[{row}, {col}] is 0x{hex got.toNat}, the reference says 0x{hex exp.toNat}")
    -- one word past each output, and the inputs, are as they were
    for a in [bgBase + 4 * c.Lq * c.ld, blBase + 4 * c.Lq * c.ld, spTop, spTop - stackBytes c - 4] do
      unless read32 s.mem (BitVec.ofNat 64 a) == canary32 do
        throw (IO.userError s!"case {c.name}: the word at 0x{hex a} changed")

/-- Test 4. Each shrunken or changed environment must fault, in the way named. -/
def checkFaults (c : Case) : IO Nat := do
  let words := Cell.MayazBias.words
  let expect (what : String) (env : Env) (ok : Fault → Bool) : IO Unit :=
    match runTo env retAddr fuel (entry c) with
    | .ok _ => throw (IO.userError s!"fault test `{what}` on {c.name}: the run finished")
    | .error f =>
      if ok f then pure () else throw (IO.userError s!"fault test `{what}` on {c.name}: got {showFault f}")
  expect "bl one row short" (envOf c words (shortOut := 4 * c.ld)) (fun | .store .. => true | _ => false)
  expect "stack 16 bytes short" (envOf c words (shortStack := 16)) (fun | .store .. => true | _ => false)
  expect "seg one element short" (envOf c words (shortIn := 4)) (fun | .load .. => true | _ => false)
  -- the cell with its first word replaced by one outside the admitted set (ADD W6, W6, #15: sf = 0)
  expect "unadmitted word" (envOf c (0x11003cc6 :: words.drop 1)) (fun | .unsupported .. => true | _ => false)
  -- the cell without its last word: the return falls off the end
  expect "fetch past the end" (envOf c (words.take (words.length - 1))) (fun | .fetch .. => true | _ => false)
  return 5

def main (args : List String) : IO UInt32 := do
  if args == ["table"] then
    for e in encodings do
      IO.println s!"{e.id} {hex e.mask.toNat} {hex e.value.toNat}"
    return 0
  let n ← checkObjdump "MayazBias.objdump.txt"
  IO.println s!"PASS decoder = objdump on all {n} words of {Cell.MayazBias.symbol}"
  let k ← checkDisjoint
  IO.println s!"PASS the {k} decoder entries are pairwise disjoint"
  let cases ← IO.ofExcept ((parseCases (← IO.FS.readFile "MayazBias.vectors.txt")).mapError IO.userError)
  for c in cases do
    let t0 ← IO.monoMsNow
    checkCase c
    IO.println s!"PASS run = mask_bias bit for bit: {c.name} (L={c.L} Lq={c.Lq} ld={c.ld}), {(← IO.monoMsNow) - t0} ms"
  match cases.find? (fun c => c.L ≥ 2 && c.Lq ≥ 8) with
  | some c =>
    let f ← checkFaults c
    IO.println s!"PASS {f} fault cases on {c.name}"
  | none => throw (IO.userError "no case large enough for the fault tests")
  return 0
