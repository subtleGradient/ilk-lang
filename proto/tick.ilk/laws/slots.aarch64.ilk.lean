/-! # The `slots` law, bound to the AArch64 cell (`law_aarch64`)

`slots.ilk.lean` states the shapes. This file binds them to one call of `tick:slots/aarch64` in ILK's AArch64 model,
the way [gather's binding](../../dllm.ilk/laws/gather.aarch64.ilk.lean) does. Draft, not ratified.

In words: from every entry state that meets `pre`, the call returns, having read only the table's first `n` slots,
written only the count, left the count of serving slots in `out`, kept the registers AAPCS64 protects, and stayed
out of the stack below SP.

The binding (the cell's listing): `tblA`, `out`, `n` are `x0`, `x1`, `x2` at entry, as unsigned 64-bit numbers. The
table is read from the entry memory, the count from the exit memory.

Added for this tier, as in gather's binding, and none of it about counting: the run starts at the cell's first word and
returns to an address outside the cell; `limit` is the thread's stack limit, any number at or below SP that leaves no
buffer in the inactive region; no buffer's address has a tag. The cell has no frame. -/
open IlkLean.A64 IlkLean.Linux Tick

def law_aarch64 : Prop :=
  ∀ (base : BitVec 64) (s₀ : State) (limit : Nat),
    let tblA := (s₀.xn 0).toNat
    let out := (s₀.xn 1).toNat
    let n := (s₀.xn 2).toNat
    let sp := s₀.sp.toNat
    let env : Env := { base := base, code := Cell.TickSlotsAarch64.words, allow := allowAll }
    pre tblA out n →
    -- the call: entered at the first word, returning to an address outside the cell
    s₀.pc = base →
    4 * Cell.TickSlotsAarch64.words.length ≤ (s₀.xn 30 - base).toNat →
    -- the stack (AAPCS64): SP is at or above the limit, and no buffer is in the inactive region
    stackRoom limit sp 0 →
    outsideStack limit sp tblA (16 * n) →
    outsideStack limit sp out 4 →
    -- untagged pointers
    untagged tblA (16 * n) →
    untagged out 4 →
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns env s₀ k s₁ log ∧
      footprint tblA out n (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional tblA out n s₀.wordAt s₁.wordAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events env k s₀)
