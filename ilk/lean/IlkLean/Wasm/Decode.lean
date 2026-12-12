-- ILK's WebAssembly model: bytes to instructions (binary format, 5.4), for the admitted instructions only.
-- Definitions only; core Lean only.
--
-- `admitted` is the list of instructions the model may decode, by their text-format names. It must equal
-- subset.toml's `[wasm]` list (ilk/test_ilk.py), and each name is admitted by an ADMISSIONS.md entry whose engine
-- differential test (ilk/lean/difftest/wasm/) passed. Every arm of `decodeOne` names its instruction, and an arm whose
-- name is not admitted decodes to nothing, so admitting is a change to this list alone.
--
-- What is checked here is the binary format's own rules (5.2.2: LEB128 lengths and unused bits; the reserved memory
-- index bytes; the block structure), as ilk/mc/wasm.py checks them. Validation (types, indices, alignment hints) is
-- not: a body that decodes may still not validate, and the semantics then says `invalid` where it would go wrong.
import IlkLean.Wasm.Syntax

namespace IlkLean.Wasm

abbrev Bytes := List (BitVec 8)

-- The instructions the model may decode (the text-format names of ilk/mc/wasm.toml).
def admitted : List String := [
  "unreachable", "block", "loop", "if", "else", "end", "br", "br_if", "br_table", "return", "call",
  "select", "local.get", "local.set", "global.get", "global.set",
  "i32.load", "i64.load", "i32.load8_u", "i32.load16_u", "i32.store", "i32.store8", "i32.store16",
  "memory.size", "memory.grow", "memory.copy", "memory.fill",
  "i32.const", "i64.const",
  "i32.clz", "i32.ctz", "i32.popcnt", "i32.add", "i32.sub", "i32.mul", "i32.and", "i32.or", "i32.shl", "i32.shr_u",
  "i64.add", "i64.sub", "i64.mul", "i64.div_u", "i64.and", "i64.or", "i64.shl", "i64.shr_s", "i64.shr_u",
  "i32.eqz", "i32.eq", "i32.ne", "i32.lt_s", "i32.lt_u", "i32.gt_s", "i32.gt_u", "i32.le_s", "i32.ge_s", "i32.ge_u",
  "i64.eqz", "i64.ne", "i64.lt_s", "i64.gt_u", "i64.le_u", "i64.ge_u",
  "i32.wrap_i64", "i64.extend_i32_s", "i64.extend_i32_u",
  "v128.load", "v128.store", "v128.const", "i8x16.eq", "i8x16.lt_s", "i8x16.lt_u", "i8x16.ge_u",
  "v128.or", "v128.any_true", "i8x16.bitmask",
  "f64.const", "f64.reinterpret_i64", "f64.eq", "f64.lt", "f64.trunc", "i64.trunc_f64_u"
]

-- An unsigned LEB128 number of at most `n` bits (5.2.2): at most ceil(n/7) bytes, and no bit set at or above bit n.
def ulebGo (n shift acc left : Nat) : Bytes → Option (Nat × Bytes)
  | [] => none
  | b :: bs =>
    let acc' := acc + b.toNat % 128 * 2 ^ shift
    if b.toNat < 128 then (if acc' < 2 ^ n then some (acc', bs) else none)
    else if left ≤ 1 then none
    else ulebGo n (shift + 7) acc' (left - 1) bs

def uleb (n : Nat) (bs : Bytes) : Option (Nat × Bytes) :=
  ulebGo n 0 0 ((n + 6) / 7) bs

-- A signed LEB128 number of at most `n` bits: at most ceil(n/7) bytes, and its value in [-2^(n-1), 2^(n-1)).
def slebGo (n shift acc left : Nat) : Bytes → Option (Int × Bytes)
  | [] => none
  | b :: bs =>
    let acc' := acc + b.toNat % 128 * 2 ^ shift
    if b.toNat < 128 then
      let v : Int := if b.toNat ≥ 64 then (acc' : Int) - 2 ^ (shift + 7) else acc'
      if -(2 ^ (n - 1) : Int) ≤ v ∧ v < 2 ^ (n - 1) then some (v, bs) else none
    else if left ≤ 1 then none
    else slebGo n (shift + 7) acc' (left - 1) bs

def sleb (n : Nat) (bs : Bytes) : Option (Int × Bytes) :=
  slebGo n 0 0 ((n + 6) / 7) bs

-- `n` bytes, and the rest.
def takeN : Nat → Bytes → Option (Bytes × Bytes)
  | 0, bs => some ([], bs)
  | _ + 1, [] => none
  | k + 1, b :: bs => (takeN k bs).map (fun (h, r) => (b :: h, r))

-- Bytes read as a little-endian number.
def leNat : Bytes → Nat
  | [] => 0
  | b :: bs => b.toNat + 256 * leNat bs

def valTyOf (b : Nat) : Option ValTy :=
  if b = 0x7F then some .i32 else if b = 0x7E then some .i64 else if b = 0x7D then some .f32
  else if b = 0x7C then some .f64 else if b = 0x7B then some .v128 else if b = 0x70 then some .funcref
  else if b = 0x6F then some .externref else none

-- A block type (5.4.1): 0x40, a value type, or a type index as a non-negative s33.
def blockType : Bytes → Option (BlockType × Bytes)
  | [] => none
  | b :: bs =>
    if b.toNat = 0x40 then some (.empty, bs)
    else match valTyOf b.toNat with
      | some t => some (.val t, bs)
      | none => (sleb 33 (b :: bs)).bind fun (v, r) => if v < 0 then none else some (.idx v.toNat, r)

-- A memory argument (5.4.6): the alignment's log2 (below 64; from 64 on it would name a memory, which the model
-- does not have) and the offset, each an unsigned LEB128 of 32 bits. The alignment is a hint and is dropped.
def memarg (bs : Bytes) : Option (Nat × Bytes) :=
  (uleb 32 bs).bind fun (a, r) => if a < 64 then uleb 32 r else none

-- A memory index that must be 0 (memory.size, memory.grow, memory.copy, memory.fill).
def mem0 (bs : Bytes) : Option Bytes :=
  (uleb 32 bs).bind fun (m, r) => if m = 0 then some r else none

def labelsGo : Nat → Bytes → Option (List Nat × Bytes)
  | 0, bs => some ([], bs)
  | k + 1, bs => (uleb 32 bs).bind fun (l, r) => (labelsGo k r).map (fun (ls, r') => (l :: ls, r'))

-- The instruction, if it is admitted.
def ok (name : String) (i : Instr) (r : Bytes) : Option (Instr × Bytes) :=
  if admitted.contains name then some (i, r) else none

def okIdx (name : String) (f : Nat → Instr) (bs : Bytes) : Option (Instr × Bytes) :=
  (uleb 32 bs).bind fun (x, r) => ok name (f x) r

def okMem (name : String) (f : Nat → Instr) (bs : Bytes) : Option (Instr × Bytes) :=
  (memarg bs).bind fun (o, r) => ok name (f o) r

-- The instructions after the prefix 0xFC (5.4.6): the sub-opcode is an unsigned LEB128 of 32 bits.
def decodeFC (bs : Bytes) : Option (Instr × Bytes) :=
  (uleb 32 bs).bind fun (sub, r) =>
    if sub = 10 then (mem0 r).bind fun r1 => (mem0 r1).bind fun r2 => ok "memory.copy" .memoryCopy r2
    else if sub = 11 then (mem0 r).bind fun r1 => ok "memory.fill" .memoryFill r1
    else none

-- The vector instructions after the prefix 0xFD (5.4.8).
def decodeFD (bs : Bytes) : Option (Instr × Bytes) :=
  (uleb 32 bs).bind fun (sub, r) =>
    if sub = 0x00 then okMem "v128.load" (.load .v128) r
    else if sub = 0x0B then okMem "v128.store" (.store .v128) r
    else if sub = 0x0C then (takeN 16 r).bind fun (v, r') => ok "v128.const" (.v128Const (BitVec.ofNat 128 (leNat v))) r'
    else if sub = 0x23 then ok "i8x16.eq" (.vRel .eq) r
    else if sub = 0x25 then ok "i8x16.lt_s" (.vRel .ltS) r
    else if sub = 0x26 then ok "i8x16.lt_u" (.vRel .ltU) r
    else if sub = 0x2C then ok "i8x16.ge_u" (.vRel .geU) r
    else if sub = 0x50 then ok "v128.or" .vOr r
    else if sub = 0x53 then ok "v128.any_true" .vAnyTrue r
    else if sub = 0x64 then ok "i8x16.bitmask" .vBitmask r
    else none

-- One instruction (5.4), with the bytes after it. Block, if and else carry index 0 until `resolve` fills them in.
def decodeOne : Bytes → Option (Instr × Bytes)
  | [] => none
  | b :: r =>
    let op := b.toNat
    if op = 0x00 then ok "unreachable" .unreachable r
    else if op = 0x02 then (blockType r).bind fun (t, r') => ok "block" (.block t 0) r'
    else if op = 0x03 then (blockType r).bind fun (t, r') => ok "loop" (.loop t) r'
    else if op = 0x04 then (blockType r).bind fun (t, r') => ok "if" (.if_ t 0 0) r'
    else if op = 0x05 then ok "else" (.else_ 0) r
    else if op = 0x0B then ok "end" .end_ r
    else if op = 0x0C then okIdx "br" .br r
    else if op = 0x0D then okIdx "br_if" .brIf r
    else if op = 0x0E then (uleb 32 r).bind fun (n, r1) => (labelsGo n r1).bind fun (ls, r2) =>
      (uleb 32 r2).bind fun (d, r3) => ok "br_table" (.brTable ls d) r3
    else if op = 0x0F then ok "return" .ret r
    else if op = 0x10 then okIdx "call" .call r
    else if op = 0x1B then ok "select" .select r
    else if op = 0x20 then okIdx "local.get" .localGet r
    else if op = 0x21 then okIdx "local.set" .localSet r
    else if op = 0x23 then okIdx "global.get" .globalGet r
    else if op = 0x24 then okIdx "global.set" .globalSet r
    else if op = 0x28 then okMem "i32.load" (.load .i32) r
    else if op = 0x29 then okMem "i64.load" (.load .i64) r
    else if op = 0x2D then okMem "i32.load8_u" (.load .i32_8u) r
    else if op = 0x2F then okMem "i32.load16_u" (.load .i32_16u) r
    else if op = 0x36 then okMem "i32.store" (.store .i32) r
    else if op = 0x3A then okMem "i32.store8" (.store .i32_8) r
    else if op = 0x3B then okMem "i32.store16" (.store .i32_16) r
    else if op = 0x3F then (mem0 r).bind fun r' => ok "memory.size" .memorySize r'
    else if op = 0x40 then (mem0 r).bind fun r' => ok "memory.grow" .memoryGrow r'
    else if op = 0x41 then (sleb 32 r).bind fun (v, r') => ok "i32.const" (.i32Const (BitVec.ofInt 32 v)) r'
    else if op = 0x42 then (sleb 64 r).bind fun (v, r') => ok "i64.const" (.i64Const (BitVec.ofInt 64 v)) r'
    else if op = 0x44 then (takeN 8 r).bind fun (v, r') => ok "f64.const" (.f64Const (BitVec.ofNat 64 (leNat v))) r'
    else if op = 0x45 then ok "i32.eqz" (.iEqz .w32) r
    else if op = 0x46 then ok "i32.eq" (.iRel .w32 .eq) r
    else if op = 0x47 then ok "i32.ne" (.iRel .w32 .ne) r
    else if op = 0x48 then ok "i32.lt_s" (.iRel .w32 .ltS) r
    else if op = 0x49 then ok "i32.lt_u" (.iRel .w32 .ltU) r
    else if op = 0x4A then ok "i32.gt_s" (.iRel .w32 .gtS) r
    else if op = 0x4B then ok "i32.gt_u" (.iRel .w32 .gtU) r
    else if op = 0x4C then ok "i32.le_s" (.iRel .w32 .leS) r
    else if op = 0x4E then ok "i32.ge_s" (.iRel .w32 .geS) r
    else if op = 0x4F then ok "i32.ge_u" (.iRel .w32 .geU) r
    else if op = 0x50 then ok "i64.eqz" (.iEqz .w64) r
    else if op = 0x52 then ok "i64.ne" (.iRel .w64 .ne) r
    else if op = 0x53 then ok "i64.lt_s" (.iRel .w64 .ltS) r
    else if op = 0x56 then ok "i64.gt_u" (.iRel .w64 .gtU) r
    else if op = 0x58 then ok "i64.le_u" (.iRel .w64 .leU) r
    else if op = 0x5A then ok "i64.ge_u" (.iRel .w64 .geU) r
    else if op = 0x61 then ok "f64.eq" .f64Eq r
    else if op = 0x63 then ok "f64.lt" .f64Lt r
    else if op = 0x67 then ok "i32.clz" (.iUn .w32 .clz) r
    else if op = 0x68 then ok "i32.ctz" (.iUn .w32 .ctz) r
    else if op = 0x69 then ok "i32.popcnt" (.iUn .w32 .popcnt) r
    else if op = 0x6A then ok "i32.add" (.iBin .w32 .add) r
    else if op = 0x6B then ok "i32.sub" (.iBin .w32 .sub) r
    else if op = 0x6C then ok "i32.mul" (.iBin .w32 .mul) r
    else if op = 0x71 then ok "i32.and" (.iBin .w32 .and) r
    else if op = 0x72 then ok "i32.or" (.iBin .w32 .or) r
    else if op = 0x74 then ok "i32.shl" (.iBin .w32 .shl) r
    else if op = 0x76 then ok "i32.shr_u" (.iBin .w32 .shrU) r
    else if op = 0x7C then ok "i64.add" (.iBin .w64 .add) r
    else if op = 0x7D then ok "i64.sub" (.iBin .w64 .sub) r
    else if op = 0x7E then ok "i64.mul" (.iBin .w64 .mul) r
    else if op = 0x80 then ok "i64.div_u" (.iBin .w64 .divU) r
    else if op = 0x83 then ok "i64.and" (.iBin .w64 .and) r
    else if op = 0x84 then ok "i64.or" (.iBin .w64 .or) r
    else if op = 0x86 then ok "i64.shl" (.iBin .w64 .shl) r
    else if op = 0x87 then ok "i64.shr_s" (.iBin .w64 .shrS) r
    else if op = 0x88 then ok "i64.shr_u" (.iBin .w64 .shrU) r
    else if op = 0x9D then ok "f64.trunc" .f64Trunc r
    else if op = 0xA7 then ok "i32.wrap_i64" .i32WrapI64 r
    else if op = 0xAC then ok "i64.extend_i32_s" (.i64ExtendI32 true) r
    else if op = 0xAD then ok "i64.extend_i32_u" (.i64ExtendI32 false) r
    else if op = 0xB1 then ok "i64.trunc_f64_u" .i64TruncF64U r
    else if op = 0xBF then ok "f64.reinterpret_i64" .f64ReinterpretI64 r
    else if op = 0xFC then decodeFC r
    else if op = 0xFD then decodeFD r
    else none

-- Instructions until the bytes run out. Each instruction takes at least one byte, so `fuel` = the byte count suffices.
def decodeSeq : Nat → Bytes → Option (List Instr)
  | _, [] => some []
  | 0, _ :: _ => none
  | fuel + 1, bs => (decodeOne bs).bind fun (i, r) => (decodeSeq fuel r).map (i :: ·)

-- The matching of block structure: each `block` and `if` gets the index of its `end`, an `if` the index of its `else`
-- (its `end` when it has none), and an `else` the index of its `end`. The stack holds the indices of the open blocks.
-- The body's own `end` closes nothing and must be its last instruction (5.4.9: a body is an expression, ended by `end`).
def resolveGo (n : Nat) : Nat → Nat → List Nat → List Instr → Option (List Instr)
  | 0, _, _, _ => none
  | fuel + 1, i, stack, is =>
    if i ≥ n then none
    else match is[i]?, stack with
      | some (.block _ _), _ => resolveGo n fuel (i + 1) (i :: stack) is
      | some (.loop _), _ => resolveGo n fuel (i + 1) (i :: stack) is
      | some (.if_ _ _ _), _ => resolveGo n fuel (i + 1) (i :: stack) is
      | some (.else_ _), o :: _ =>
        match is[o]? with
        | some (.if_ bt 0 _) => resolveGo n fuel (i + 1) stack (is.set o (.if_ bt i 0))
        | _ => none
      | some (.else_ _), [] => none                          -- an else outside every block (found by decode_parity.py)
      | some .end_, [] => if i + 1 = n then some is else none
      | some .end_, o :: rest =>
        match is[o]? with
        | some (.block bt _) => resolveGo n fuel (i + 1) rest (is.set o (.block bt i))
        | some (.loop _) => resolveGo n fuel (i + 1) rest is
        | some (.if_ bt 0 _) => resolveGo n fuel (i + 1) rest (is.set o (.if_ bt i i))
        | some (.if_ bt e _) => resolveGo n fuel (i + 1) rest ((is.set o (.if_ bt e i)).set e (.else_ i))
        | _ => none
      | some _, _ => resolveGo n fuel (i + 1) stack is
      | none, _ => none

-- A function body's instructions (5.5.13, after its local declarations), structure resolved; `none` if a byte or
-- an instruction is outside the admitted set or the blocks do not nest.
def decodeBody (bs : Bytes) : Option (List Instr) :=
  (decodeSeq bs.length bs).bind fun is => resolveGo is.length (is.length + 1) 0 [] is

end IlkLean.Wasm
