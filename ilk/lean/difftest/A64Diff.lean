/-
The Lean half of the AArch64 differential test. Not a proof file and not part of the library: nothing here
is trusted by a proof, and it is free to use what the subset forbids. The test as a whole is what admits an
instruction (README.md).

Reads the stream a64native writes (one record per case: the word, the pre-state, the state the hardware
left, the next PC), runs the same word on the same pre-state in the model (`step`), and compares:

  - X0-X30, SP, N Z C V, V0-V31, FPCR, the whole 256-byte sandbox, the next PC;
  - nothing outside the sandbox is written (64 bytes on each side stay 0, the model's pre-state);
  - the access log: a load or a store of 1, 4, 16 or 64 bytes exactly where the instruction class says, inside the
    sandbox, and every byte the hardware changed lies inside a reported store;
  - the word decodes to the encoding the generator named.

Every encoding of the library's table must appear in the stream, with the edge set and at least
`--min-random` random cases (default 100000), or the run fails: an instruction cannot be admitted without
passing. Exit 0 only with zero mismatches and full coverage.

    a64diff [--min-random N] [--partial] [--shard I N] [--show K]   < stream

With `--shard I N` only the encodings whose index in the table is I modulo N are expected in the stream
(a64native --shard I N), and only those rows are reported.
-/
import IlkLean.A64.Setup

open IlkLean.A64

def hex (n : Nat) : String := String.ofList (Nat.toDigits 16 n)

def readExact (h : IO.FS.Stream) (n : Nat) : IO ByteArray := do
  let mut buf := ByteArray.empty
  while buf.size < n do
    let chunk ← h.read (USize.ofNat (n - buf.size))
    if chunk.size == 0 then throw (IO.userError s!"stream ended after {buf.size} of {n} bytes")
    buf := buf ++ chunk
  return buf

def le (b : ByteArray) (o n : Nat) : Nat := Id.run do
  let mut v := 0
  for i in [0:n] do
    v := v + ((b.get! (o + i)).toNat <<< (8 * i))
  return v

-- One machine image as the harness wrote it (C struct Img: x[31], sp, nzcv, fpcr, v[32][16], mem[256]).
structure Img where
  x    : Array (BitVec 64)
  sp   : BitVec 64
  nzcv : Nat
  fpcr : BitVec 64
  v    : Array (BitVec 128)
  mem  : ByteArray

def Img.parse (b : ByteArray) (o : Nat) : Img :=
  { x := (Array.range 31).map (fun i => BitVec.ofNat 64 (le b (o + 8 * i) 8))
    sp := BitVec.ofNat 64 (le b (o + 248) 8)
    nzcv := le b (o + 256) 8 >>> 28
    fpcr := BitVec.ofNat 64 (le b (o + 264) 8)
    v := (Array.range 32).map (fun i => BitVec.ofNat 128 (le b (o + 272 + 16 * i) 16))
    mem := b.extract (o + 784) (o + 1040) }

def Img.flags (i : Img) : Flags :=
  { n := i.nzcv &&& 8 != 0, z := i.nzcv &&& 4 != 0, c := i.nzcv &&& 2 != 0, v := i.nzcv &&& 1 != 0 }

-- The pre-state as the model's State. The sandbox is memory; every other address holds 0.
def Img.toState (i : Img) (buf pc : BitVec 64) : State :=
  { x := fun r => i.x[r.val]!
    sp := i.sp
    pc := pc
    nzcv := i.flags
    v := fun r => i.v[r.toNat]!
    fpcr := i.fpcr
    mem := fun a =>
      let d := (a - buf).toNat
      if d < 256 then BitVec.ofNat 8 (i.mem.get! d).toNat else 0 }

structure Counts where
  edge  : Nat := 0
  rand  : Nat := 0
  bad   : Nat := 0
  faults : Nat := 0     -- cases where the hardware faulted (SP alignment), included in edge and rand
  deriving Inhabited

-- What class of access the instruction makes: (is a store, bytes), or none.
def expectAcc : Inst → Option (Bool × Nat)
  | .ldrW .. => some (false, 4)
  | .strW .. => some (true, 4)
  | .ld1Post4s .. => some (false, 16)
  | .st1Post4s .. => some (true, 16)
  | .ld1Four4s .. => some (false, 64)
  | .ld1FourPost4s .. => some (false, 64)
  | .st1FourPost4s .. => some (true, 64)
  | .ldrb .. => some (false, 1)
  | .strb .. => some (true, 1)
  | _ => none

def decodeId (w : BitVec 32) : Option String :=
  (encodings.find? (fun e => w &&& e.mask == e.value)).map (·.id)

-- Run one record through the model; the list of differences (empty: the model agrees with the hardware).
def check (id : String) (word : BitVec 32) (hwFault : Bool) (pc buf nextpc : BitVec 64) (pre post : Img) : List String := Id.run do
  let mut d : List String := []
  let extra := setupExtra.contains word
  match (if extra then some ("word" ++ toString word.toNat) else decodeId word) with
  | some i => if i != id then d := s!"decode: the word is {i}, the generator said {id}" :: d
  | none => d := "decode: no table entry matches" :: d
  let inst := decode word
  let s := pre.toState buf pc
  let env : Env := { base := pc, code := [word], allow := allowAll }
  match (if extra then setupExec word s else step env s) with
  | .error f =>
    let what := match f with
      | .fetch _ => "fetch" | .unsupported _ _ => "unsupported" | .reserved _ => "reserved"
      | .access _ _ => "access" | .spAlign _ _ => "spAlign" | .fpcr _ _ => "fpcr"
    match f with
    | .spAlign _ _ =>
      if !hwFault then d := "model faulted: spAlign, the hardware did not" :: d
      else
        -- the hardware took its SP-alignment fault before doing anything: the state is the pre-state
        if post.x != pre.x || post.sp != pre.sp || post.nzcv != pre.nzcv || post.v != pre.v ||
            post.fpcr != pre.fpcr || post.mem.data != pre.mem.data then
          d := "harness: the state changed across a faulting instruction" :: d
    | _ => d := s!"model faulted: {what}" :: d
  | .ok (s', acc) =>
    if hwFault then d := "the hardware faulted (SP alignment), the model did not" :: d
    if s'.pc != nextpc then d := s!"pc: model {hex s'.pc.toNat}, hardware {hex nextpc.toNat}" :: d
    for i in [0:31] do
      if s'.xn i != post.x[i]! then
        d := s!"x{i}: model {hex (s'.xn i).toNat}, hardware {hex post.x[i]!.toNat}" :: d
    if s'.sp != post.sp then d := s!"sp: model {hex s'.sp.toNat}, hardware {hex post.sp.toNat}" :: d
    if s'.nzcv.n != post.flags.n || s'.nzcv.z != post.flags.z || s'.nzcv.c != post.flags.c ||
        s'.nzcv.v != post.flags.v then
      d := s!"nzcv: model {s'.nzcv.n}{s'.nzcv.z}{s'.nzcv.c}{s'.nzcv.v}, hardware {post.flags.n}{post.flags.z}{post.flags.c}{post.flags.v}" :: d
    if s'.fpcr != post.fpcr then d := s!"fpcr: model {hex s'.fpcr.toNat}, hardware {hex post.fpcr.toNat}" :: d
    for i in [0:32] do
      if s'.getV (BitVec.ofNat 5 i) != post.v[i]! then
        d := s!"v{i}: model {hex (s'.getV (BitVec.ofNat 5 i)).toNat}, hardware {hex post.v[i]!.toNat}" :: d
    -- the sandbox, byte by byte
    let mut bad := 0
    for j in [0:256] do
      if s'.mem (buf + BitVec.ofNat 64 j) != BitVec.ofNat 8 (post.mem.get! j).toNat then
        bad := bad + 1
        if bad ≤ 3 then d := s!"mem[{j}]: model {hex (s'.mem (buf + BitVec.ofNat 64 j)).toNat}, hardware {hex (post.mem.get! j).toNat}" :: d
    if bad > 3 then d := s!"mem: {bad} bytes differ" :: d
    -- nothing written beside the sandbox
    for j in [0:64] do
      if s'.mem (buf - BitVec.ofNat 64 (j + 1)) != 0 || s'.mem (buf + BitVec.ofNat 64 (256 + j)) != 0 then
        d := s!"mem: model wrote outside the sandbox (byte {j} away)" :: d
    -- the access log
    let expected := if !extra then expectAcc inst else
      match word.toNat >>> 22 with
      | 0x2e4 => some (true,4)
      | 0x3e4 => some (true,8)
      | 0x3e5 => some (false,8)
      | _ => none
    match expected, acc with
    | none, none => pure ()
    | some (st, n), some a =>
      if a.store != st || a.bytes != n then d := s!"access: model reports store={a.store} bytes={a.bytes}, class says store={st} bytes={n}" :: d
      let off := (a.addr - buf).toNat
      if off + a.bytes > 256 then d := s!"access: model address {hex a.addr.toNat} is outside the sandbox" :: d
      else if st then
        for j in [0:256] do
          if pre.mem.get! j != post.mem.get! j && !(off ≤ j && j < off + a.bytes) then
            d := s!"access: hardware changed byte {j}, outside the model's store [{off}, {off + a.bytes})" :: d
      else if pre.mem.data != post.mem.data then d := "access: a load changed memory" :: d
    | some _, none => d := "access: the model reports none for a load or store" :: d
    | none, some _ => d := "access: the model reports one for a non-memory instruction" :: d
  return d.reverse

partial def loop (h : IO.FS.Stream) (ids : Array String) (counts : Array Counts) (show_ : Nat) : IO (Array Counts) := do
  let b ← readExact h 2112
  let enc := le b 0 2
  if enc == 0xffff then return counts
  let mode := le b 2 2 &&& 1
  let hwFault := (le b 2 2 &&& 2) != 0
  let word := BitVec.ofNat 32 (le b 4 4)
  let pc := BitVec.ofNat 64 (le b 8 8)
  let buf := BitVec.ofNat 64 (le b 16 8)
  let nextpc := BitVec.ofNat 64 (le b 24 8)
  let pre := Img.parse b 32
  let post := Img.parse b (32 + 1040)
  let id := ids[enc]!
  let diffs := check id word hwFault pc buf nextpc pre post
  let mut c := counts[enc]!
  if mode == 0 then c := { c with edge := c.edge + 1 } else c := { c with rand := c.rand + 1 }
  if hwFault then c := { c with faults := c.faults + 1 }
  if !diffs.isEmpty then
    if c.bad < show_ then
      IO.eprintln s!"MISMATCH {id} word {hex word.toNat} ({if mode == 0 then "edge" else "random"} case):"
      for x in diffs.take 8 do IO.eprintln s!"    {x}"
    c := { c with bad := c.bad + 1 }
  loop h ids (counts.set! enc c) show_

def main (args : List String) : IO UInt32 := do
  let mut minRandom := 100000
  let mut partial_ := false
  let mut setup := false
  let mut show_ := 5
  let mut shard := 0
  let mut nshard := 1
  let mut rest := args
  while !rest.isEmpty do
    match rest with
    | "--min-random" :: n :: t => minRandom := n.toNat!; rest := t
    | "--show" :: n :: t => show_ := n.toNat!; rest := t
    | "--partial" :: t => partial_ := true; rest := t
    | "--setup" :: t => setup := true; rest := t
    | "--shard" :: i :: k :: t => shard := i.toNat!; nshard := k.toNat!; rest := t
    | a :: _ => throw (IO.userError s!"unknown argument {a}")
    | [] => pure ()
  let h ← IO.getStdin
  let hd ← readExact h 12
  if le hd 0 4 != 0x44343641 || le hd 4 4 != 1 then throw (IO.userError "not an a64native stream")
  let n := le hd 8 4
  let mut ids : Array String := #[]
  for _ in [0:n] do
    let l ← readExact h 1
    let s ← readExact h (l.get! 0).toNat
    ids := ids.push (String.fromUTF8! s)
  let counts ← loop h ids (Array.replicate n {}) show_
  -- report
  let mut fail := false
  let mut totalCases := 0
  let mut totalBad := 0
  IO.println "encoding                  edge set   random   mismatches   (SP faults)"
  let mut nrep := 0
  for i in [0:n] do
    if i % nshard != shard then continue
    nrep := nrep + 1
    let c := counts[i]!
    let id := ids[i]!
    totalCases := totalCases + c.edge + c.rand
    totalBad := totalBad + c.bad
    let pad (s : String) (w : Nat) : String := String.ofList (List.replicate (w - s.length) ' ') ++ s
    IO.println s!"{id}{String.ofList (List.replicate (26 - id.length) ' ')}{pad (toString c.edge) 7}  {pad (toString c.rand) 7}  {pad (toString c.bad) 7}      ({c.faults})"
    if c.bad > 0 then fail := true
    if !partial_ && (c.rand < minRandom || c.edge == 0) then
      IO.println s!"  FAIL {id}: {c.rand} random cases (need {minRandom}), {c.edge} edge cases"
      fail := true
  -- every encoding of the library's table was in the stream
  if !partial_ then
    let expected := if setup then setupExtra.map (fun w => "word" ++ toString w.toNat) else encodings.map (·.id)
    for id in expected do
      if !ids.contains id then
        IO.println s!"  FAIL {id} is in the model's table and not in the stream"
        fail := true
    for id in ids do
      if !expected.contains id then
        IO.println s!"  FAIL {id} is in the stream and not in the model's table"
        fail := true
  IO.println s!"SUMMARY {nrep} {totalCases} {totalBad} {if fail then 1 else 0}"
  return if fail then 1 else 0
