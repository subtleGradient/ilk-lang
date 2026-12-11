-- What AAPCS64 asks of a call: the registers it leaves alone, and the stack. Definitions only; core Lean only.
--
-- These are the shapes every AArch64 cell's `law_aarch64` states, so they live here and not in one package's law
-- file. A law is only as meaningful as they are: like `Returns` and the views in State.lean, they are trusted.
-- Each cites the checklist ilk/lean/anchors/aapcs64.toml by item number.
--
-- The model has no interrupts, so nothing in a run can show that a byte below SP was overwritten. What can be
-- said is the rule that makes a run safe when a signal handler may use the stack below SP at any instruction
-- boundary: an `Event` records SP before and after each instruction, next to the access it made.
--
-- Not statable here, because the model has no such state (a law names them as assumptions, citing the items):
--   * FPCR and FPSR (items 26-30). None of the admitted encodings reads or writes either.
--   * PSTATE.SM, streaming mode (items 33, 34). The model runs a cell with Advanced SIMD enabled.
import IlkLean.A64.Sem

namespace IlkLean.A64

-- One instruction of a run, as a law about the stack sees it.
structure Event where
  sp     : BitVec 64         -- SP before the instruction
  spNext : BitVec 64         -- SP after it
  acc    : Option Access     -- the data access it made, if any

-- The events of exactly `n` instructions from `s`, in order. For a run that `run` completes, this is one event per
-- instruction, and their accesses are `run`'s log (Run.lean: `log_events`). After a fault there are no more.
def events (env : Env) : Nat → State → List Event
  | 0, _ => []
  | n + 1, s =>
    match step env s with
    | .error _ => []
    | .ok (s', acc) => { sp := s.sp, spNext := s'.sp, acc := acc } :: events env n s'

-- The instruction loaded, or stored, the byte at address `a` (a natural number, as laws write addresses).
def Event.loads (e : Event) (a : Nat) : Prop :=
  a < 2 ^ 64 ∧ ∃ acc, e.acc = some acc ∧ acc.store = false ∧ acc.touches (BitVec.ofNat 64 a)

def Event.stores (e : Event) (a : Nat) : Prop :=
  a < 2 ^ 64 ∧ ∃ acc, e.acc = some acc ∧ acc.store = true ∧ acc.touches (BitVec.ofNat 64 a)

def Event.touches (e : Event) (a : Nat) : Prop :=
  e.loads a ∨ e.stores a

-- Items 39-42: the stack runs from `limit` up to its base, and SP lies between. A cell that lowers SP by `frame`
-- bytes needs that much room above the limit. `limit` is not machine state: a law takes it as a number.
def stackRoom (limit sp frame : Nat) : Prop :=
  frame ≤ sp ∧ limit ≤ sp - frame

-- Items 41, 43: nobody may access the inactive region [limit, SP), so a buffer the caller passes is not in it.
def outsideStack (limit sp base len : Nat) : Prop :=
  base + len ≤ limit ∨ sp ≤ base

-- Item 43 (and 47: Apple keeps only 128 bytes below SP): the run accesses no byte of the inactive region. A load
-- reads only at or above SP as it was before the instruction; a store leaves its byte at or above SP as it is
-- after the instruction. (So a push that moves SP down and stores at the new SP is allowed, and so is a pop.)
def respectsStack (limit : Nat) (ev : List Event) : Prop :=
  ∀ e, e ∈ ev → ∀ a, limit ≤ a →
    (e.loads a → e.sp.toNat ≤ a) ∧ (e.stores a → e.spNext.toNat ≤ a)

-- The same rule across time, for the bytes [lo, hi) of the cell's own frame: all accesses to a byte lie in one
-- stretch of the run, and from the boundary after that stretch's first instruction to the boundary before its
-- last, SP is at or below the byte. So what the cell stored there is what it loads back, whatever a signal
-- handler did below SP in between.
def holdsFrame (lo hi : Nat) (ev : List Event) : Prop :=
  ∀ a, lo ≤ a → a < hi →
    ∃ pre mid post, ev = pre ++ (mid ++ post) ∧ (∀ x, x ∈ pre → ¬ x.touches a) ∧ (∀ x, x ∈ post → ¬ x.touches a) ∧
      ∀ x, x ∈ mid.drop 1 → x.sp.toNat ≤ a

-- Items 1, 14-17, 19, 20, 25: what a call leaves as it found it. The run ends at the return address (the entry
-- x30), with SP restored and x18-x30 and d8-d15 (the low halves of v8-v15) unchanged. AAPCS64 asks for x19-x29,
-- SP and d8-d15; x18 is the platform's register (Apple reserves it), and a leaf cell has no reason to change x30.
-- The arguments are a law's views of the entry and exit states: `xn`, `dn`, SP and PC as numbers.
def returnsAapcs64 (x₀ x₁ d₀ d₁ : Nat → BitVec 64) (sp₀ sp₁ pc₁ : Nat) : Prop :=
  pc₁ = (x₀ 30).toNat ∧ sp₁ = sp₀ ∧
  (∀ r, 18 ≤ r → r ≤ 30 → x₁ r = x₀ r) ∧ (∀ r, 8 ≤ r → r ≤ 15 → d₁ r = d₀ r)

-- Items 10, 11, 36: with tagged addressing the top eight bits of an address are ignored, so two different numbers
-- can name one byte, and a law's "these buffers do not overlap" would mean nothing. The model has no tags: a law
-- asks that every address it names has a zero top byte.
def untagged (base len : Nat) : Prop :=
  base + len ≤ 2 ^ 56

end IlkLean.A64
