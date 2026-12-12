/-! # The `render` law, bound to the AArch64 cell (`law_aarch64`)

`render.ilk.lean` states the shapes. This file binds them to one call of `tick:render/aarch64` in ILK's AArch64 model,
the way [slots' binding](slots.aarch64.ilk.lean) does. Draft, not ratified.

In words: from every entry state that meets `pre`, the call returns, having read only the cell's own 48 bytes of
constant data, written only the 48 bytes of `out`, left `Tick.render t c` and a zero byte there, kept the registers
AAPCS64 protects, and stayed out of the stack below SP.

The binding (the cell's listing): `out`, `t`, `c` are `x0`, `x1`, `x2` at entry, as unsigned 64-bit numbers.

**`t` is unsigned, every 64-bit value** (the blind mutant R8, task-tick-a64). The Lean law's `t : Nat` is the register
as it is, so the statement covers `t ≥ 2^63` too, where a signed divide gives other digits. spec.ilk's `\cap` said
`t ≥ 0` of a signed long, which is the narrower contract (and all the server needs: K-clock gives `tv_sec ≥ 0`); it
is the side that changed, to say what is proved here.

**No request byte reaches the output: where it is stated.** `functional` gives the 48 output bytes as a function of
the two registers alone, and `footprint`'s first conjunct says the run reads no byte outside the cell's own constant
data. Both are conjuncts of `law_aarch64` below.

**The constant data is the cell's own words.** The model keeps code out of data memory (`Env.code`), and the cell
reads its template with `adr` and a load. So the binding says what a loader gives: the data memory where words 29 to
40 of the cell lie holds those words (`tpl` is the cell's address + 116), for a cell that does not wrap past the end
of the address space; and `pre` keeps `out` off them.

Added for this tier, as in slots' binding: the run starts at the cell's first word and returns to an address outside
the cell; `limit` is the thread's stack limit, with neither buffer in the inactive region; no tagged addresses. -/
open IlkLean.A64 IlkLean.Linux Tick

def law_aarch64 : Prop :=
  ∀ (base : BitVec 64) (s₀ : State) (limit : Nat),
    let out := (s₀.xn 0).toNat
    let t := (s₀.xn 1).toNat
    let c := (s₀.xn 2).toNat
    let sp := s₀.sp.toNat
    let tpl := base.toNat + 116
    let env : Env := { base := base, code := Cell.TickRenderAarch64.words, allow := allowAll }
    pre out tpl →
    -- the cell's constant data is where the cell is: the data memory at word 29 + j of the cell holds that word
    (∀ j, j < 12 → s₀.wordAt (tpl + 4 * j) = Cell.TickRenderAarch64.words.getD (29 + j) 0) →
    -- the call: entered at the first word, returning to an address outside the cell
    s₀.pc = base →
    4 * Cell.TickRenderAarch64.words.length ≤ (s₀.xn 30 - base).toNat →
    -- the stack (AAPCS64): SP is at or above the limit, and neither region is in the inactive part
    stackRoom limit sp 0 →
    outsideStack limit sp out 48 →
    outsideStack limit sp tpl 48 →
    -- untagged pointers
    untagged out 48 →
    untagged tpl 48 →
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns env s₀ k s₁ log ∧
      footprint out tpl (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional out t c s₁.byteAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events env k s₀)
