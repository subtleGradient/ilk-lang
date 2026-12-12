-- The driver supplies litBytes from the checked module. Function 6 does not call
-- another function, so leave the rest of the module arbitrary.
namespace Lit
open IlkLean.Wasm

def leaf : Func :=
  ⟨[.i32, .i32, .i32], [.i32], [], (decodeBody litBytes).getD []⟩

def install (m : Module) (a b c d e f : Func) : Module :=
  { m with funcs := a :: b :: c :: d :: e :: f :: leaf :: m.funcs }

def result : RunResult × List Store → Option (BitVec 32)
  | (.done [.i32 v] _, _) => some v
  | _ => none

theorem witness (m : Module) (a b c d e f : Func) (mem : Mem) :
    result (invoke (install m a b c d e f) 6 [.i32 100, .i32 200, .i32 3]
      ⟨[], [], [], mem, 1⟩ 8) = some 103 := rfl

abbrev Word := BitVec 32

def args (dst src n : Word) : List Val := [.i32 dst, .i32 src, .i32 n]

def moved (mem : Mem) (dst src n : Word) : Mem :=
  fun x => if dst.toNat ≤ x ∧ x < dst.toNat + n.toNat
           then mem (src.toNat + (x - dst.toNat)) else mem x

def writes (dst n : Word) : List Store :=
  if n.toNat = 0 then [] else [⟨dst.toNat, n.toNat⟩]

def atCopy (s : State) (dst src n : Word) : State :=
  { s with stack := [.i32 n, .i32 src, .i32 dst],
           frames := [⟨6, 3, args dst src n, [], 0, 1⟩] }

def afterCopy (s : State) (dst src n : Word) : State :=
  { s with stack := [], frames := [⟨6, 4, args dst src n, [], 0, 1⟩],
           mem := moved s.mem dst src n }

def fits (s : State) (dst src n : Word) : Bool :=
  inBounds s src.toNat n.toNat && inBounds s dst.toNat n.toNat

theorem copyStep (m : Module) (a b c d e f : Func) (s : State) (dst src n : Word) :
    step (install m a b c d e f) (atCopy s dst src n) =
      if fits s dst src n then .next (afterCopy s dst src n) (writes dst n)
      else .trap "out of bounds memory.copy" := rfl

def finish (s : State) (dst src n : Word) : RunResult × List Store :=
  (.done [.i32 (dst + n)]
    { s with stack := [.i32 (dst + n)], frames := [], mem := moved s.mem dst src n },
    writes dst n)

theorem run (m : Module) (a b c d e f : Func) (s : State) (dst src n : Word) :
    invoke (install m a b c d e f) 6 (args dst src n) s 8 =
      if fits s dst src n then finish s dst src n
      else (.trap "out of bounds memory.copy" (atCopy s dst src n), []) := by
  have start : invoke (install m a b c d e f) 6 (args dst src n) s 8 =
      runGo (install m a b c d e f) 5 (atCopy s dst src n) [] := rfl
  cases h : fits s dst src n <;> cases hw : n.toNat <;>
    simp only [start, runGo, copyStep, h, finish, writes, hw, Nat.succ_ne_zero,
      Bool.false_eq_true, ite_false, ite_true] <;>
    refine rfl

end Lit
