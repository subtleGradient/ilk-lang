-- ILK's WebAssembly model: the abstract syntax of the admitted instructions and of a module. Definitions only; core
-- Lean (Init) only. Independent of IlkLean.A64.
--
-- The model covers what the Flight encoder (proto/flight.ilk/impl/wasm) uses, instruction by instruction, as admitted
-- in ilk/lean/ADMISSIONS.md; the decoder (Decode.lean) refuses the rest. References are to the WebAssembly
-- specification, release 2.0 (W3C, 2022) with the corrections of 3.0 (2025) where they agree; section numbers of 2.0.
namespace IlkLean.Wasm

-- Value types (2.3.4): the decoder reads all of these in local declarations and block types; the semantics only ever
-- makes values of the types the admitted instructions produce.
inductive ValTy where
  | i32 | i64 | f32 | f64 | v128 | funcref | externref

-- A value (4.2.1). Floating-point values are their bits: no admitted instruction does arithmetic on them that needs more.
inductive Val where
  | i32 (v : BitVec 32)
  | i64 (v : BitVec 64)
  | f32 (v : BitVec 32)
  | f64 (v : BitVec 64)
  | v128 (v : BitVec 128)
  | ref (null : Bool) (idx : Nat)

-- The default value of a local of type t (4.2.1): zero, or a null reference.
def ValTy.zero : ValTy → Val
  | .i32 => .i32 0
  | .i64 => .i64 0
  | .f32 => .f32 0
  | .f64 => .f64 0
  | .v128 => .v128 0
  | .funcref => .ref true 0
  | .externref => .ref true 0

-- A block type (2.4.8): no params and no results, one result, or the params and results of a function type.
inductive BlockType where
  | empty
  | val (t : ValTy)
  | idx (i : Nat)

inductive Width where
  | w32 | w64

-- Integer operators of the admitted instructions (2.4.1). Which pairs of width and operator exist is the decoder's business.
inductive IUn where
  | clz | ctz | popcnt

inductive IBin where
  | add | sub | mul | divU | and | or | shl | shrS | shrU

inductive IRel where
  | eq | ne | ltS | ltU | gtS | gtU | leS | leU | geS | geU

inductive LoadOp where
  | i32 | i64 | i32_8u | i32_16u | v128

inductive StoreOp where
  | i32 | i32_8 | i32_16 | v128

-- Lane-wise byte comparisons of i8x16 (2.4.2): eq, lt_s, lt_u, ge_u.
inductive VRel where
  | eq | ltS | ltU | geU

-- One instruction of a function body, as the decoder gives it. Structured control is kept flat: a body is a list of
-- instructions, and `block`, `if` and `else` carry the index (in that list) of their matching `end` (and `if` of its
-- `else`, which is its `end` when it has none). This is the spec's structured control (4.4.8) with the matching
-- worked out once, at decoding; the semantics (Sem.lean) branches to indices.
inductive Instr where
  | unreachable
  | block (bt : BlockType) (endAt : Nat)
  | loop (bt : BlockType)
  | if_ (bt : BlockType) (elseAt : Nat) (endAt : Nat)
  | else_ (endAt : Nat)
  | end_
  | br (l : Nat)
  | brIf (l : Nat)
  | brTable (ls : List Nat) (dflt : Nat)
  | ret
  | call (f : Nat)
  | select
  | localGet (i : Nat)
  | localSet (i : Nat)
  | globalGet (i : Nat)
  | globalSet (i : Nat)
  | load (op : LoadOp) (offset : Nat)
  | store (op : StoreOp) (offset : Nat)
  | memorySize
  | memoryGrow
  | memoryCopy
  | memoryFill
  | i32Const (v : BitVec 32)
  | i64Const (v : BitVec 64)
  | f64Const (v : BitVec 64)
  | v128Const (v : BitVec 128)
  | iUn (w : Width) (op : IUn)
  | iEqz (w : Width)
  | iBin (w : Width) (op : IBin)
  | iRel (w : Width) (op : IRel)
  | i32WrapI64
  | i64ExtendI32 (signed : Bool)
  | i64TruncF64U
  | f64ReinterpretI64
  | f64Trunc
  | f64Eq
  | f64Lt
  | vRel (op : VRel)
  | vOr
  | vAnyTrue
  | vBitmask

-- A function of the module: its type, its locals beyond the params, and its body (decoded; the last instruction is the
-- body's own `end`).
structure Func where
  params  : List ValTy
  results : List ValTy
  locals  : List ValTy
  body    : List Instr

-- What a run needs of a module: its function types (for block types), its functions in index order (a module with
-- imported functions is outside the model), and its memory's limits in 64 KiB pages. Globals and the memory's
-- contents are part of the state (Sem.lean). The rest of a module (exports, start, data segments, element
-- segments) is the host's: whoever builds the first state has applied it.
structure Module where
  types    : List (List ValTy × List ValTy)
  funcs    : List Func
  maxPages : Nat

end IlkLean.Wasm
