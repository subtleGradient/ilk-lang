/-! # The `bias` law, bound to the AArch64 cell (`law_aarch64`)

`bias.ilk.lean` states the law's shapes with no machine in them. This file binds them to one call of the cell
`mayaz:bias/aarch64` in ILK's AArch64 model (`ilk/lean/IlkLean/A64`), following the HOOK in that file and the
ratification procedure v2 ("Clauses": `law_<T>`). `ilk prove` splices it after the cell's words, inside the law's
namespace. It is the only law text that names a machine model. Draft: nothing here is ratified.

It claims all three shapes of the run that returns: `footprint` (verdict L1), `functional` (L4) and `returns`.
The `functional` conjunct was added on 2026-12-11 by [task-lawdd-bias-functional], which the procedure counts as a
strengthening.

The binding, as the generated `ilk.h` passes the arguments (AAPCS64):
`bg bl posA segA L Lq ld` are `x0 … x6` at entry, read as unsigned 64-bit numbers; `sp` is SP at entry; `pos i` is the
little-endian i32 at `posA + 4·i` in the entry memory, read as a signed number, and `seg i` the same at
`segA + 4·i`; `word a` is the little-endian 32-bit word at `a` in the exit memory; memory before and after is the
entry and exit states' bytes; `reads`/`writes` are the bytes of the data accesses the run reported (not instruction fetches).

The statement says the call returns: for every entry state that meets the precondition there IS a run that reaches
the return address, and the laws hold of it. A statement about "every run that returns" alone would also be true of a
cell that never returns. Nothing is lost by the existential: a call is unique (`IlkLean.A64.returns_unique`), so the
laws hold of every run that `Returns` describes.

**The stack (2026-12-11, [task-lawdd-aarch64-abi-gaps]).** The model has no interrupts, so a run cannot show that a
signal handler overwrote memory below SP. The law therefore states the rule that keeps a run safe from one, with the
shapes every AArch64 cell shares (`IlkLean.A64`, Abi.lean; item numbers are the AAPCS64 checklist's):
- `limit` is the thread's stack limit (items 39-42). It is not machine state, so the law holds for every number that
  leaves room for the frame (`stackRoom`) and has no buffer in the inactive region below the entry SP
  (`outsideStack`, items 41 and 43: nobody may access that region, so a caller cannot pass a pointer into it);
- `respectsStack`: the run accesses no byte of the inactive region `[limit, SP)`, SP being read at the instruction
  that makes the access (item 43; Apple keeps only 128 bytes below SP, item 47);
- `holdsFrame`: for each byte of the scratch, SP stays at or below it from the cell's first access to it to the
  last, so what the cell stored there is what it loads back.

**Named assumptions** (anchors of the same names in bias.ratify/anchors.toml). The law cannot state them, because
the model has no such state:
- `a64-untagged`: pointers carry no tag (items 10, 11, 36). The five `untagged` lines ask for a zero top byte on
  every address the law names; with tagged addressing two different numbers could name one byte, and "these
  buffers do not overlap" would mean nothing. The proof does not use them: they narrow the law to where the model
  is faithful.
- `a64-fpcr`: the cell neither reads nor writes FPCR or FPSR (items 26-30). None of the admitted encodings does; the
  model has no such register, so "NEP is zero at return, reserved bits unmodified" is not a conjunct.
- `a64-streaming`: the cell is called with PSTATE.SM = 0 (items 33, 34: a non-streaming interface). The model runs
  it with Advanced SIMD enabled; in streaming mode its NEON instructions would trap.

Added by this binding, beyond `pre` and `pre_aarch64` (each is a fact about the machine, not about `bias`):
- the entry PC is the cell's first word (`Returns` requires it);
- the return address in `x30` is not inside the cell. A call "returns" when the PC first equals the entry `x30`
  (`Returns`). If that address were one of the cell's own words the run would stop there, before SP is restored, and the
  return law would be false. A caller's return address is in the caller, so this costs nothing real. -/
open IlkLean.A64

--@ law_aarch64: m:spec a64-call aapcs64 a64-stack a64-stack-limit a64-untagged a64-fpcr a64-streaming no-intent
def law_aarch64 : Prop :=
  ∀ (base : BitVec 64) (s₀ : State) (limit : Nat),
    let bg := (s₀.xn 0).toNat
    let bl := (s₀.xn 1).toNat
    let posA := (s₀.xn 2).toNat
    let segA := (s₀.xn 3).toNat
    let L := (s₀.xn 4).toNat
    let Lq := (s₀.xn 5).toNat
    let ld := (s₀.xn 6).toNat
    let sp := s₀.sp.toNat
    let pos : Nat → Int := fun i => (s₀.wordAt (posA + 4 * i)).toInt
    let seg : Nat → Int := fun i => (s₀.wordAt (segA + 4 * i)).toInt
    s₀.pc = base →
    pre bg bl posA segA L Lq ld pos →
    pre_aarch64 bg bl posA segA L Lq ld sp →
    4 * Cell.MayazBiasAarch64.words.length ≤ (s₀.xn 30 - base).toNat →
    -- the stack (AAPCS64 39-43): room for the frame above the thread's limit, and no buffer in the inactive region
    stackRoom limit sp (8 * Lq) →
    outsideStack limit sp bg (4 * (Lq * ld)) →
    outsideStack limit sp bl (4 * (Lq * ld)) →
    outsideStack limit sp posA (4 * L) →
    outsideStack limit sp segA (4 * L) →
    -- untagged pointers (AAPCS64 10, 11, 36): every address the law names has a zero top byte
    untagged bg (4 * (Lq * ld)) →
    untagged bl (4 * (Lq * ld)) →
    untagged posA (4 * L) →
    untagged segA (4 * L) →
    untagged (sp - 8 * Lq) (8 * Lq) →
    ∃ (n : Nat) (s₁ : State) (log : List Access),
      Returns { base := base, code := Cell.MayazBiasAarch64.words, allow := allowAll } s₀ n s₁ log ∧
      footprint bg bl posA segA L Lq ld sp (8 * Lq) (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional bg bl L Lq ld pos seg s₁.wordAt ∧
      returns s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      -- the stack again: no access to the inactive region [limit, SP), and SP stays at or below every byte of the
      -- frame while that byte is in use
      respectsStack limit (events { base := base, code := Cell.MayazBiasAarch64.words, allow := allowAll } n s₀) ∧
      holdsFrame (sp - 8 * Lq) sp
        (events { base := base, code := Cell.MayazBiasAarch64.words, allow := allowAll } n s₀)
