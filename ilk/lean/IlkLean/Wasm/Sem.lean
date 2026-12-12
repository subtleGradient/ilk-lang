-- ILK's WebAssembly model: the machine state and the step function of the admitted instructions (4.4, "Instructions";
-- 4.5.5, function calls). Definitions only; core Lean only.
--
-- How it differs in form, not meaning, from the spec's small-step rules: the spec reduces structured instructions
-- (a block becomes a label around its body), and the model keeps a program counter into the decoded body and a stack
-- of labels, each with the index to continue at, its arity and the operand-stack height at its entry. For a body that
-- validates the two agree instruction for instruction; the engines' differential test (difftest/wasm/) is the
-- evidence that they do for the admitted instructions.
--
-- Assumed, not modelled: a body that validates (the model says `invalid` where an unvalidated one would go wrong, and
-- does not check every type); one memory, never shared; no imported functions; no stack exhaustion (an engine may
-- trap on deep recursion where the model goes on). `memory.grow` succeeds exactly when the new size is within the
-- module's maximum: the spec lets it fail at any time (4.4.7.12), and engines do only when out of memory, so a proof
-- that depends on a grow succeeding holds on an engine with that memory to give.
import IlkLean.Wasm.Syntax
import IlkLean.Wasm.Num

namespace IlkLean.Wasm

-- A label (4.2.13): where a branch to it continues, how many values it carries, and the operand-stack height below them.
structure Label where
  cont   : Nat
  arity  : Nat
  height : Nat

-- An activation of a function (4.2.13): which function, the next instruction, its locals, its open labels (innermost
-- first), the operand-stack height at its entry, and how many results it returns.
structure Frame where
  func   : Nat
  pc     : Nat
  locals : List Val
  labels : List Label
  height : Nat
  arity  : Nat

-- Byte-addressed memory: every address has a byte. Bytes at or beyond `pages * 65536` are not accessible, and stay 0:
-- no store reaches them, and `memory.grow` makes them accessible as they are.
abbrev Mem := Nat → BitVec 8

-- The machine state: the operand stack (top first), the call stack (current frame first), the globals, the memory and
-- its size in 64 KiB pages.
structure State where
  stack   : List Val
  frames  : List Frame
  globals : List Val
  mem     : Mem
  pages   : Nat

-- One store: `len` bytes at address `addr`. Every step reports the stores it makes, so that a test can see that a
-- byte the engine changed is one the model says it wrote.
structure Store where
  addr : Nat
  len  : Nat

-- What one step comes to.
inductive Outcome where
  | next (s : State) (stores : List Store)
  | done (results : List Val) (s : State)       -- the outermost function returned
  | trap (why : String)
  | invalid (why : String)                      -- the body went wrong in a way validation rules out

def blockSig (m : Module) : BlockType → Nat × Nat     -- (params, results)
  | .empty => (0, 0)
  | .val _ => (0, 1)
  | .idx i => match m.types[i]? with
    | some (ps, rs) => (ps.length, rs.length)
    | none => (0, 0)

-- The bytes [a, a + n) of memory, and a memory with bytes written at a.
def readBytes (mem : Mem) (a : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => (mem a).toNat + 256 * readBytes mem (a + 1) n

def writeBytes (mem : Mem) (a n v : Nat) : Mem :=
  fun x => if a ≤ x ∧ x < a + n then BitVec.ofNat 8 (v / 2 ^ (8 * (x - a))) else mem x

def inBounds (s : State) (a n : Nat) : Bool := decide (a + n ≤ s.pages * 65536)

def loadSize : LoadOp → Nat
  | .i32 => 4 | .i64 => 8 | .i32_8u => 1 | .i32_16u => 2 | .v128 => 16

def storeSize : StoreOp → Nat
  | .i32 => 4 | .i32_8 => 1 | .i32_16 => 2 | .v128 => 16

def loadVal (op : LoadOp) (v : Nat) : Val :=
  match op with
  | .i64 => .i64 (BitVec.ofNat 64 v)
  | .v128 => .v128 (BitVec.ofNat 128 v)
  | _ => .i32 (BitVec.ofNat 32 v)

-- The natural number a store writes, if the value has the type the store takes.
def storeNat (op : StoreOp) : Val → Option Nat
  | .i32 v => match op with | .v128 => none | _ => some v.toNat
  | .v128 v => match op with | .v128 => some v.toNat | _ => none
  | _ => none

-- A branch to label l of frame f (4.4.8.6): keep the label's arity of values, drop the stack to its height, leave every
-- label up to and including it, and continue at its index. A branch to the label count is a return (the body's own
-- label, 4.4.8.10).
inductive BrTo where
  | label (f : Frame) (stack : List Val)
  | ret

def branch (f : Frame) (stack : List Val) (l : Nat) : Option BrTo :=
  if l = f.labels.length then some .ret
  else match f.labels[l]? with
    | some lab =>
      if stack.length < lab.height + lab.arity then none
      else some (.label { f with pc := lab.cont, labels := f.labels.drop (l + 1) }
                        (stack.take lab.arity ++ stack.drop (stack.length - lab.height)))
    | none => none

-- Leave the current function (4.4.10.3): its arity of values go to the caller's stack, at the frame's entry height.
def leave (s : State) (f : Frame) (rest : List Frame) : Outcome :=
  if s.stack.length < f.height + f.arity then .invalid "return: too few values"
  else
    let st := s.stack.take f.arity ++ s.stack.drop (s.stack.length - f.height)
    match rest with
    | [] => .done (st.take f.arity).reverse { s with stack := st, frames := [] }     -- first result first; the stack is top first
    | _ => .next { s with stack := st, frames := rest } []

def push (s : State) (f : Frame) (rest : List Frame) (vs : List Val) (stack : List Val) : Outcome :=
  .next { s with stack := vs ++ stack, frames := { f with pc := f.pc + 1 } :: rest } []

-- The step function: run the current function's next instruction.
def step (m : Module) (s : State) : Outcome :=
  match s.frames with
  | [] => .invalid "no frame"
  | f :: rest =>
    match m.funcs[f.func]? with
    | none => .invalid "no function"
    | some fn =>
    match fn.body[f.pc]? with
    | none => .invalid "pc past the body"
    | some i =>
    let st := s.stack
    let go (vs : List Val) (stack : List Val) : Outcome := push s f rest vs stack
    match i, st with
    | .unreachable, _ => .trap "unreachable"
    | .block bt e, _ =>
      let (p, r) := blockSig m bt
      .next { s with frames := { f with pc := f.pc + 1,
                                        labels := { cont := e + 1, arity := r, height := st.length - p } :: f.labels } :: rest } []
    | .loop bt, _ =>
      let (p, _) := blockSig m bt
      .next { s with frames := { f with pc := f.pc + 1,
                                        labels := { cont := f.pc, arity := p, height := st.length - p } :: f.labels } :: rest } []
    | .if_ bt el e, .i32 c :: st' =>
      let (p, r) := blockSig m bt
      let lab : Label := { cont := e + 1, arity := r, height := st'.length - p }
      if c ≠ 0 then .next { s with stack := st', frames := { f with pc := f.pc + 1, labels := lab :: f.labels } :: rest } []
      else if el = e then .next { s with stack := st', frames := { f with pc := e + 1 } :: rest } []
      else .next { s with stack := st', frames := { f with pc := el + 1, labels := lab :: f.labels } :: rest } []
    -- the end of a then-branch leaves its label and goes past the end (4.4.8.5)
    | .else_ e, _ => .next { s with frames := { f with pc := e + 1, labels := f.labels.drop 1 } :: rest } []
    | .end_, _ =>
      match f.labels with
      | [] => leave s f rest
      | _ :: ls => .next { s with frames := { f with pc := f.pc + 1, labels := ls } :: rest } []
    | .br l, _ =>
      match branch f st l with
      | some (.label f' st') => .next { s with stack := st', frames := f' :: rest } []
      | some .ret => leave s f rest
      | none => .invalid "br"
    | .brIf l, .i32 c :: st' =>
      if c = 0 then .next { s with stack := st', frames := { f with pc := f.pc + 1 } :: rest } []
      else match branch f st' l with
        | some (.label f' st'') => .next { s with stack := st'', frames := f' :: rest } []
        | some .ret => leave { s with stack := st' } f rest
        | none => .invalid "br_if"
    | .brTable ls d, .i32 c :: st' =>
      let l := (ls[c.toNat]?).getD d
      match branch f st' l with
      | some (.label f' st'') => .next { s with stack := st'', frames := f' :: rest } []
      | some .ret => leave { s with stack := st' } f rest
      | none => .invalid "br_table"
    | .ret, _ => leave s f rest
    | .call g, _ =>
      match m.funcs[g]? with
      | none => .invalid "call: no function"
      | some callee =>
        let n := callee.params.length
        if st.length < n then .invalid "call: too few arguments"
        else
          let args := (st.take n).reverse
          let below := st.drop n
          let callerF := { f with pc := f.pc + 1 }
          .next { s with stack := below,
                         frames := { func := g, pc := 0, locals := args ++ callee.locals.map ValTy.zero, labels := [],
                                     height := below.length, arity := callee.results.length } :: callerF :: rest } []
    | .select, .i32 c :: v2 :: v1 :: st' => go [if c ≠ 0 then v1 else v2] st'
    | .localGet x, _ =>
      match f.locals[x]? with
      | some v => go [v] st
      | none => .invalid "local.get"
    | .localSet x, v :: st' =>
      if x < f.locals.length then
        .next { s with stack := st', frames := { f with pc := f.pc + 1, locals := f.locals.set x v } :: rest } []
      else .invalid "local.set"
    | .globalGet x, _ =>
      match s.globals[x]? with
      | some v => go [v] st
      | none => .invalid "global.get"
    | .globalSet x, v :: st' =>
      if x < s.globals.length then
        .next { s with stack := st', globals := s.globals.set x v, frames := { f with pc := f.pc + 1 } :: rest } []
      else .invalid "global.set"
    -- t.load memarg (4.4.7.1): the effective address is the operand plus the offset, as integers, with no wrap
    | .load op off, .i32 a :: st' =>
      let ea := a.toNat + off
      if inBounds s ea (loadSize op) then go [loadVal op (readBytes s.mem ea (loadSize op))] st'
      else .trap "out of bounds load"
    | .store op off, v :: .i32 a :: st' =>
      match storeNat op v with
      | none => .invalid "store: operand type"
      | some n =>
        let ea := a.toNat + off
        let k := storeSize op
        if inBounds s ea k then
          .next { s with stack := st', mem := writeBytes s.mem ea k n, frames := { f with pc := f.pc + 1 } :: rest }
                [{ addr := ea, len := k }]
        else .trap "out of bounds store"
    | .memorySize, _ => go [.i32 (BitVec.ofNat 32 s.pages)] st
    | .memoryGrow, .i32 d :: st' =>
      if s.pages + d.toNat ≤ m.maxPages then
        .next { s with stack := .i32 (BitVec.ofNat 32 s.pages) :: st', pages := s.pages + d.toNat,
                       frames := { f with pc := f.pc + 1 } :: rest } []
      else go [.i32 (BitVec.ofInt 32 (-1))] st'
    -- memory.copy (4.4.7.15): both ranges in bounds, or a trap before any byte moves; overlapping ranges copy as if
    -- through a buffer
    | .memoryCopy, .i32 n :: .i32 src :: .i32 dst :: st' =>
      if inBounds s src.toNat n.toNat && inBounds s dst.toNat n.toNat then
        let mem := s.mem
        let d := dst.toNat
        let sr := src.toNat
        let k := n.toNat
        .next { s with stack := st', frames := { f with pc := f.pc + 1 } :: rest,
                       mem := fun x => if d ≤ x ∧ x < d + k then mem (sr + (x - d)) else mem x }
              (if k = 0 then [] else [{ addr := d, len := k }])
      else .trap "out of bounds memory.copy"
    -- memory.fill (4.4.7.14): the low byte of the value
    | .memoryFill, .i32 n :: .i32 v :: .i32 dst :: st' =>
      if inBounds s dst.toNat n.toNat then
        let mem := s.mem
        let d := dst.toNat
        let k := n.toNat
        .next { s with stack := st', frames := { f with pc := f.pc + 1 } :: rest,
                       mem := fun x => if d ≤ x ∧ x < d + k then BitVec.ofNat 8 v.toNat else mem x }
              (if k = 0 then [] else [{ addr := d, len := k }])
      else .trap "out of bounds memory.fill"
    | .i32Const v, _ => go [.i32 v] st
    | .i64Const v, _ => go [.i64 v] st
    | .f64Const v, _ => go [.f64 v] st
    | .v128Const v, _ => go [.v128 v] st
    | .iUn .w32 op, .i32 x :: st' => go [.i32 (iun op x)] st'
    | .iUn .w64 op, .i64 x :: st' => go [.i64 (iun op x)] st'
    | .iEqz .w32, .i32 x :: st' => go [.i32 (boolI32 (decide (x = 0)))] st'
    | .iEqz .w64, .i64 x :: st' => go [.i32 (boolI32 (decide (x = 0)))] st'
    | .iBin .w32 op, .i32 y :: .i32 x :: st' =>
      match ibin op x y with
      | some z => go [.i32 z] st'
      | none => .trap "integer divide by zero"
    | .iBin .w64 op, .i64 y :: .i64 x :: st' =>
      match ibin op x y with
      | some z => go [.i64 z] st'
      | none => .trap "integer divide by zero"
    | .iRel .w32 op, .i32 y :: .i32 x :: st' => go [.i32 (boolI32 (irel op x y))] st'
    | .iRel .w64 op, .i64 y :: .i64 x :: st' => go [.i32 (boolI32 (irel op x y))] st'
    | .i32WrapI64, .i64 x :: st' => go [.i32 (x.setWidth 32)] st'
    | .i64ExtendI32 true, .i32 x :: st' => go [.i64 (x.signExtend 64)] st'
    | .i64ExtendI32 false, .i32 x :: st' => go [.i64 (x.setWidth 64)] st'
    | .i64TruncF64U, .f64 x :: st' =>
      match f64TruncU64 x with
      | some z => go [.i64 z] st'
      | none => .trap "invalid conversion to integer"
    | .f64ReinterpretI64, .i64 x :: st' => go [.f64 x] st'
    | .f64Trunc, .f64 x :: st' => go [.f64 (f64Trunc x)] st'
    | .f64Eq, .f64 y :: .f64 x :: st' => go [.i32 (boolI32 (f64Eq x y))] st'
    | .f64Lt, .f64 y :: .f64 x :: st' => go [.i32 (boolI32 (f64Lt x y))] st'
    | .vRel op, .v128 y :: .v128 x :: st' => go [.v128 (vrel op x y)] st'
    | .vOr, .v128 y :: .v128 x :: st' => go [.v128 (x ||| y)] st'
    | .vAnyTrue, .v128 x :: st' => go [.i32 (boolI32 (decide (x ≠ 0)))] st'
    | .vBitmask, .v128 x :: st' => go [.i32 (vbitmask x)] st'
    | _, _ => .invalid "operand types"

-- What a run comes to: the results, or a trap, or an invalid body, or out of fuel, with the state then (a step that
-- traps changes nothing, so a trap's state holds every store before it, as an engine's memory does); and the stores
-- it made, in order.
inductive RunResult where
  | done (results : List Val) (s : State)
  | trap (why : String) (s : State)             -- the state before the instruction that trapped: it changed nothing
  | invalid (why : String) (s : State)
  | fuel (s : State)

def runGo (m : Module) : Nat → State → List Store → RunResult × List Store
  | 0, s, log => (.fuel s, log)
  | k + 1, s, log =>
    match step m s with
    | .next s' st => runGo m k s' (log ++ st)
    | .done vs s' => (.done vs s', log)
    | .trap w => (.trap w s, log)
    | .invalid w => (.invalid w s, log)

-- Invoke function g with arguments `args` (first argument first) on globals, memory and size `s0` gives (4.5.5),
-- for at most `fuel` steps.
def invoke (m : Module) (g : Nat) (args : List Val) (s0 : State) (fuel : Nat) : RunResult × List Store :=
  match m.funcs[g]? with
  | none => (.invalid "no function" s0, [])
  | some fn =>
    runGo m fuel { s0 with stack := [],
                           frames := [{ func := g, pc := 0, locals := args ++ fn.locals.map ValTy.zero, labels := [],
                                        height := 0, arity := fn.results.length }] } []

end IlkLean.Wasm
