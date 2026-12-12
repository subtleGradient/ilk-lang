/-! # The `parse` law, bound to the AArch64 cell (`law_aarch64`)

`parse.ilk.lean` states the shapes. This file binds them to one call of `tick:parse/aarch64` in ILK's AArch64 model,
the way [render's binding](render.aarch64.ilk.lean) does. Draft, not ratified.

In words: from every entry state that meets `pre`, the call returns, having read only the state word, the `len`
bytes of the read and the cell's own 16 bytes of constant data, written only the state word and the verdict word,
left there `Tick.feed` of the old state over the bytes and `Tick.verdict` of the result, kept the registers AAPCS64
protects, and stayed out of the stack below SP. Every u32 as the old state, every byte string, every `len`.

The binding (the cell's listing): `stA`, `vA`, `buf`, `len` are `x0 … x3` at entry, as unsigned 64-bit numbers.

**No request byte reaches any output: where it is stated.** `footprint`'s second conjunct: the only stores are the
state word and the verdict word. `functional`: those two words are `feed` and `verdict`, a position in the request
and one of four numbers, for every input. And the closed law `feed_small` bounds the state from the server's start
state. The cell cannot copy a byte of the request anywhere, and what it keeps of the request is not bytes.

**The constant data is the cell's own words**, as in render's binding: the data memory where words 69 to 72 of the
cell lie holds those words, here byte by byte (little-endian), because the cell reads them with `ldrb`. `tbl` is the
cell's address + 276.

Added for this tier, as in slots' binding: the run starts at the cell's first word and returns to an address outside
the cell; `limit` is the thread's stack limit, with no buffer in the inactive region; no tagged addresses. -/
open IlkLean.A64 IlkLean.Linux Tick

def law_aarch64 : Prop :=
  ∀ (base : BitVec 64) (s₀ : State) (limit : Nat),
    let stA := (s₀.xn 0).toNat
    let vA := (s₀.xn 1).toNat
    let buf := (s₀.xn 2).toNat
    let len := (s₀.xn 3).toNat
    let sp := s₀.sp.toNat
    let tbl := base.toNat + 276
    let env : Env := { base := base, code := Cell.TickParseAarch64.words, allow := allowAll }
    pre stA vA buf len tbl →
    -- the cell's constant data is where the cell is: byte i of the table is byte i % 4 of word 69 + i / 4
    (∀ i, i < 16 →
      s₀.byteAt (tbl + i) = (Cell.TickParseAarch64.words.getD (69 + i / 4) 0).extractLsb' (8 * (i % 4)) 8) →
    -- the call: entered at the first word, returning to an address outside the cell
    s₀.pc = base →
    4 * Cell.TickParseAarch64.words.length ≤ (s₀.xn 30 - base).toNat →
    -- the stack (AAPCS64): SP is at or above the limit, and no buffer is in the inactive region
    stackRoom limit sp 0 →
    outsideStack limit sp stA 4 →
    outsideStack limit sp vA 4 →
    outsideStack limit sp buf len →
    outsideStack limit sp tbl 16 →
    -- untagged pointers
    untagged stA 4 →
    untagged vA 4 →
    untagged buf len →
    untagged tbl 16 →
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns env s₀ k s₁ log ∧
      footprint stA vA buf len tbl (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional stA vA buf len s₀.wordAt s₁.wordAt s₀.byteAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events env k s₀)
