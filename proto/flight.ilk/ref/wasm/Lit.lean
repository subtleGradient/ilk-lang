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

-- The specification speaks UInt8 lists, the machine speaks addresses and bits.
def holds (mem : Mem) (p : Nat) (bs : IlkLean.Linux.Bytes) : Prop :=
  ∀ i : Nat, i < bs.length → (mem (p + i)).toNat = Flight.byteAt bs i

def emitted (dst : Word) (bs : IlkLean.Linux.Bytes) : RunResult × List Store → Prop
  | (.done [.i32 v] s, _) => v = dst + BitVec.ofNat 32 bs.length ∧ holds s.mem dst.toNat bs
  | _ => False

theorem emit (m : Module) (a b c d e f : Func) (s : State) (dst src n : Word)
    (bs : IlkLean.Linux.Bytes) (size : n.toNat = bs.length)
    (bounds : fits s dst src n = true) (input : holds s.mem src.toNat bs) :
    emitted dst bs (invoke (install m a b c d e f) 6 (args dst src n) s 8) := by
  simp only [run, bounds, ite_true, finish, emitted]
  refine ⟨?_, fun i hi => ?_⟩
  · simp only [← size, BitVec.ofNat_toNat, BitVec.setWidth_eq]
  · have lt : i < n.toNat := size.symm ▸ hi
    have inside : dst.toNat ≤ dst.toNat + i ∧ dst.toNat + i < dst.toNat + n.toNat :=
      ⟨Nat.le_add_right _ _, Nat.add_lt_add_left lt _⟩
    simp only [moved, ite_eq_left inside, Nat.add_sub_cancel_left]
    refine input i hi

-- Only the tag is inspected on these four paths; the lists are tag probes,
-- not asserted to be well-formed arenas.
def token (tag : UInt8) : IlkLean.Linux.Bytes :=
  (Flight.scalar (List.replicate 16 0 ++ [tag]) 0 0).1

theorem table :
    litTable = token 0 ++ token 2 ++ token 1 ++ token 7 ++
      Flight.numberText 0x7ff8000000000000 ++ Flight.numberText 0x7ff0000000000000 ++
      Flight.numberText 0xfff0000000000000 ++ Flight.numberText 0x8000000000000000 := rfl

-- An internal call starts after `call` consumed the arguments. `s.stack`
-- is the saved operand stack and `caller` already points at the continuation.
def active (s : State) (caller : Frame) (dst src n : Word) (pc : Nat) : State :=
  { s with frames := ⟨6, pc, args dst src n, [], s.stack.length, 1⟩ :: caller :: s.frames }

def copying (s : State) (caller : Frame) (dst src n : Word) : State :=
  { active s caller dst src n 3 with stack := [.i32 n, .i32 src, .i32 dst] ++ s.stack }

def resume (s : State) (caller : Frame) (dst src n : Word) : State :=
  { s with mem := moved s.mem dst src n, stack := .i32 (dst + n) :: s.stack,
           frames := caller :: s.frames }

def exiting (s : State) (caller : Frame) (dst src n : Word) : State :=
  { active s caller dst src n 7 with
    stack := .i32 (dst + n) :: s.stack, mem := moved s.mem dst src n }

theorem pop (s : State) (caller : Frame) (dst src n : Word) :
    leave (exiting s caller dst src n)
      ⟨6, 7, args dst src n, [], s.stack.length, 1⟩ (caller :: s.frames) =
      .next (resume s caller dst src n) [] := by
  simp only [leave, List.length_cons, Nat.lt_irrefl, ite_false, Nat.add_sub_cancel_left,
    List.take_succ_cons, List.take_zero, List.drop_succ_cons, List.drop_zero, List.cons_append,
    List.nil_append, resume, active, exiting]

theorem returning (m : Module) (a b c d e f : Func) (s : State) (caller : Frame)
    (dst src n : Word) (fuel : Nat) (log : List Store) :
    runGo (install m a b c d e f) (fuel + 4)
      { active s caller dst src n 4 with mem := moved s.mem dst src n } log =
    runGo (install m a b c d e f) fuel (resume s caller dst src n) log := by
  have last : step (install m a b c d e f)
      (exiting s caller dst src n) = Outcome.next (resume s caller dst src n) [] :=
    pop s caller dst src n
  have three : runGo (install m a b c d e f) (fuel + 4)
      { active s caller dst src n 4 with mem := moved s.mem dst src n } log =
    runGo (install m a b c d e f) (fuel + 1)
      (exiting s caller dst src n) (((log ++ []) ++ []) ++ []) := rfl
  refine Eq.trans three ?_
  simp only [runGo, last, List.append_nil]

theorem internal (m : Module) (a b c d e f : Func) (s : State) (caller : Frame)
    (dst src n : Word) (fuel : Nat) (log : List Store) (bounds : fits s dst src n = true) :
    runGo (install m a b c d e f) (fuel + 8) (active s caller dst src n 0) log =
    runGo (install m a b c d e f) fuel (resume s caller dst src n) (log ++ writes dst n) := by
  have three : runGo (install m a b c d e f) (fuel + 8) (active s caller dst src n 0) log =
    runGo (install m a b c d e f) (fuel + 5) (copying s caller dst src n)
      (((log ++ []) ++ []) ++ []) := rfl
  have copy : step (install m a b c d e f) (copying s caller dst src n) =
      if fits s dst src n then
        .next { active s caller dst src n 4 with mem := moved s.mem dst src n } (writes dst n)
      else .trap "out of bounds memory.copy" := rfl
  have four : runGo (install m a b c d e f) (fuel + 5) (copying s caller dst src n) log =
      runGo (install m a b c d e f) (fuel + 4)
        { active s caller dst src n 4 with mem := moved s.mem dst src n } (log ++ writes dst n) := by
    simp only [runGo, copy, bounds, ite_true]
  simp only [three, List.append_nil, four, returning]

end Lit
