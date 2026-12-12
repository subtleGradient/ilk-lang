-- status: UNRATIFIED
/-! # The laws of `tick:slots` (draft, 2026-12-11)

The slot table is a fixed array of `N` slots, one per client, allocated at start. A slot is free (mode 0), waiting for
its client's request (mode 1), or serving (mode 2). The table cell finds a free slot, frees one, and counts the slots
serving; it makes no system call. The table is how the loop keeps the trace laws of `loop.ilk.lean`: a slot is in mode 2
exactly when its fd is `served` there, so the count it gives is `tickCount`. Here the table is a list of modes;
HOOK (task-tick-a64): `law_aarch64` reads it from the slots' bytes.

Sources: the user's words in `.tasks/task-tick.md` (rank 3: “the number of connected clients”, “the most concurrent
clients with the least resources”) and the README's decisions. -/

open IlkLean.Linux Tick

def free : Nat := 0
def waiting : Nat := 1
def serving : Nat := 2

/-! ## Shapes, for the cell -/

/-- Alloc: a free slot when there is one, and `none` only when every slot is in use. -/
def AllocLaw (tbl : List Nat) (r : Option Nat) : Prop :=
  match r with
  | none => ∀ i, i < tbl.length → tbl.getD i free ≠ free
  | some i => i < tbl.length ∧ tbl.getD i free = free

/-- Free: slot `i` becomes free and no other slot changes. -/
def FreeLaw (tbl : List Nat) (i : Nat) (tbl' : List Nat) : Prop := tbl' = tbl.set i free

/-- Count: the number of slots serving. -/
def CountLaw (tbl : List Nat) (c : Nat) : Prop := c = (tbl.filter fun m => m == serving).length

/-- Fixed size: the table always has `N` slots. -/
def Size (tbl : List Nat) : Prop := tbl.length = N

/-! ## The count cell: shapes over one run (bound to a machine in `slots.<tier>.ilk.lean`)

The cell gets the table's address `tblA`, how many slots `n` to look at, and the address `out` of a u32 for the count.
Slot `i` is 16 bytes at `tblA + 16·i`; its mode is the little-endian u32 at its start. Addresses are natural numbers;
`word a` is the u32 at `a`, `mem a` the byte at `a`. -/

abbrev within (a base len : Nat) : Prop := base ≤ a ∧ a < base + len

/-- The first `n` slots as the law's list of modes. -/
def modes (word : Nat → BitVec 32) (tblA n : Nat) : List Nat :=
  (List.range n).map fun i => (word (tblA + 16 * i)).toNat

/-- The count fits its u32, and neither buffer runs past the end of the address space. `out` may lie anywhere, inside
the table too: the table is read before the count is written. -/
def pre (tblA out n : Nat) : Prop := n < 2 ^ 32 ∧ tblA + 16 * n ≤ 2 ^ 64 ∧ out + 4 ≤ 2 ^ 64

/-- Functional law: the u32 at `out` after the run is `CountLaw`'s count of the table as it was before the run. -/
def functional (tblA out n : Nat) (word₀ word₁ : Nat → BitVec 32) : Prop :=
  CountLaw (modes word₀ tblA n) (word₁ out).toNat

/-- Footprint law: the run reads only the first `n` slots, writes only the four bytes of the count, and leaves every
other byte of memory as it was. -/
def footprint (tblA out n : Nat) (reads writes : Nat → Prop) (mem₀ mem₁ : Nat → BitVec 8) : Prop :=
  (∀ a, reads a → within a tblA (16 * n)) ∧ (∀ a, writes a → within a out 4) ∧
  (∀ a, ¬ within a out 4 → mem₁ a = mem₀ a)

/-! ## Closed laws (proved in `../impl/aarch64/slots.ilk.lean`) -/

/-- A small table: slot 1 is the free one, one slot serves, and with every slot in use there is none to give. -/
def ex_slots : Prop :=
  AllocLaw [waiting, free, serving] (some 1) ∧ CountLaw [waiting, free, serving] 1 ∧
  AllocLaw [waiting, serving] none ∧ FreeLaw [waiting, serving] 0 [free, serving]
