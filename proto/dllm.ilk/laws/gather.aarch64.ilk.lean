/-! # The `gather` law, bound to the AArch64 cell (`law_aarch64`)

`gather.ilk.lean` states the shapes. This file binds them to one call of `dllm:gather/aarch64` in ILK's AArch64
model, the way [bias's binding](../../mayaz.ilk/laws/bias.aarch64.ilk.lean) does. `ilk prove` splices it after the
cell's words, inside the law's namespace. Draft: nothing here is ratified or proved.

In words: from every entry state that meets the preconditions, the call returns, having obeyed the footprint, left the
gathered matrix in `y`, kept the registers AAPCS64 protects, and stayed out of the stack below SP.

The binding (AAPCS64, the prototype in `ilk.h`): `y x cols R n ldx ldy` are `x0 … x6` at entry, as unsigned 64-bit
numbers. `cols t` is the little-endian i32 at `colsA + 4·t`, signed; `x[r, c]` is the word at `x + 4·(ldx·r + c)`.
Both are read from the entry memory, `word` from the exit memory.

**Added by the drafter for this tier.** The contract says none of it. Each is a fact about a call, not about `gather`:
- the run starts at the cell's first word, and the return address in `x30` is not inside the cell. `Returns` ends
  the run when the PC first equals `x30`; inside the cell, that would be too early;
- `limit` is the thread's stack limit, which is not machine state, so the law holds for every number at or below SP
  (`stackRoom` with no frame) that leaves no buffer in the inactive region `[limit, SP)` (`outsideStack`);
- no buffer has an address with a tag in its top byte (`untagged`), because the model has no tags.

There is no `pre_aarch64`: the cell sets no limit of its own on sizes, alignment or SP. There is no `holdsFrame` either:
it has no frame. What the model cannot express is assumed by name in `gather.ratify/anchors.toml`:
`a64-fpcr`, `a64-streaming`, `a64-untagged`, and in `a64-call` that no buffer overlaps the cell's own words. -/
open IlkLean.A64

--@ law_aarch64: m:spec a64-call aapcs64 a64-stack a64-stack-limit a64-untagged a64-fpcr a64-streaming no-intent
def law_aarch64 : Prop :=
  ∀ (base : BitVec 64) (s₀ : State) (limit : Nat),
    let y := (s₀.xn 0).toNat
    let x := (s₀.xn 1).toNat
    let colsA := (s₀.xn 2).toNat
    let R := (s₀.xn 3).toNat
    let n := (s₀.xn 4).toNat
    let ldx := (s₀.xn 5).toNat
    let ldy := (s₀.xn 6).toNat
    let sp := s₀.sp.toNat
    let cols : Nat → Int := fun t => (s₀.wordAt (colsA + 4 * t)).toInt
    let cell : Nat → Nat → BitVec 32 := fun r c => s₀.wordAt (x + 4 * (ldx * r + c))
    let env : Env := { base := base, code := Cell.DllmGatherAarch64.words, allow := allowAll }
    pre y x colsA R n ldx ldy cols →
    -- the call: entered at the first word, returning to an address outside the cell
    s₀.pc = base →
    4 * Cell.DllmGatherAarch64.words.length ≤ (s₀.xn 30 - base).toNat →
    -- the stack (AAPCS64 39-43): SP is at or above the limit, and no buffer is in the inactive region
    stackRoom limit sp 0 →
    outsideStack limit sp y (4 * (R * ldy)) →
    outsideStack limit sp x (4 * (R * ldx)) →
    outsideStack limit sp colsA (4 * n) →
    -- untagged pointers (AAPCS64 10, 11, 36)
    untagged y (4 * (R * ldy)) →
    untagged x (4 * (R * ldx)) →
    untagged colsA (4 * n) →
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns env s₀ k s₁ log ∧
      footprint y x colsA R n ldx ldy (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional y R n ldy cell cols s₁.wordAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events env k s₀)
