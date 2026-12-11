-- status: UNRATIFIED
/-! # The formal law for `dllm:gather`

`gather` copies chosen columns of a matrix side by side. Row `r` of `y` is `x[r, cols 0], x[r, cols 1], …`, one
word for each of the `n` entries of `cols`, and then `+0.0` up to the row's end.

Sources: the signature, `\in`, `\law` and `\cap` of `gather` in `../spec.ilk`. The user has never stated an intent for
this column. A `--@ clause: …` line names what the clause rests on; the anchors are in `gather.ratify/`.

This file only states things. It holds no proofs and names no machine. Every size and address is a `Nat`: an
address is a register's value read as an unsigned number. A float is its 32 bits: the law copies words and never
rounds, so a NaN keeps its payload and `-0.0` its sign. -/

/-! ## The reference -/

/-- The bits of `+0.0`. -/
--@ zero32: m:spec
def zero32 : BitVec 32 := 0x00000000#32

/-- `y[r, t]`: the word of `x` in row `r` and column `cols t`, or `+0.0` past the `n` chosen columns. -/
--@ gathered: m:spec
def gathered (x : Nat → Nat → BitVec 32) (cols : Nat → Int) (n r t : Nat) : BitVec 32 :=
  if t < n then x r (cols t).toNat else zero32

/-! ## Memory regions (byte addresses, half-open `[base, base + len)`)

Restated from `mayaz:bias`'s law: these two have no shared home yet. -/

--@ within: layout
abbrev within (a base len : Nat) : Prop := base ≤ a ∧ a < base + len
--@ disjoint: layout
abbrev disjoint (b₁ n₁ b₂ n₂ : Nat) : Prop := b₁ + n₁ ≤ b₂ ∨ b₂ + n₂ ≤ b₁

/-! ## Preconditions

`y x colsA` are the buffers' addresses and `cols t` is the i32 at `colsA + 4·t`. The first conjunct is `\cap`'s;
the drafter added the rest. `R = 0` and `n = 0` are allowed. Alignment is not asked for: nothing here needs it. -/

def pre (y x colsA R n ldx ldy : Nat) (cols : Nat → Int) : Prop :=
  -- \cap: every chosen column exists
  --@ pre.1: m:drafted
  (∀ t, t < n → 0 ≤ cols t ∧ cols t < ldx) ∧
  -- the chosen columns fit in a row of y
  --@ pre.2: fits
  n ≤ ldy ∧
  -- no buffer runs past the end of the 64-bit address space
  --@ pre.3: no-wrap
  y + 4 * (R * ldy) ≤ 2 ^ 64 ∧
  --@ pre.4: no-wrap
  x + 4 * (R * ldx) ≤ 2 ^ 64 ∧
  --@ pre.5: no-wrap
  colsA + 4 * n ≤ 2 ^ 64 ∧
  -- y overlaps neither input (x and cols are only read, so they may overlap each other)
  --@ pre.6: no-alias
  disjoint y (4 * (R * ldy)) x (4 * (R * ldx)) ∧
  --@ pre.7: no-alias
  disjoint y (4 * (R * ldy)) colsA (4 * n)

/-! ## The laws, as shapes over one run of a cell

`law_<T>` (for AArch64, in `gather.aarch64.ilk.lean`) fills them in from a run. -/

/-- Functional law: after the run, every word of `y[0:R, 0:ldy]` is the reference's, bit for bit. `word a` is the
32-bit word at address `a` after the run; `x` and `cols` are the inputs as they were before it. -/
--@ functional: m:spec layout no-intent
def functional (y R n ldy : Nat) (x : Nat → Nat → BitVec 32) (cols : Nat → Int) (word : Nat → BitVec 32) : Prop :=
  ∀ r t, r < R → t < ldy → word (y + 4 * (ldy * r + t)) = gathered x cols n r t

/-- Footprint law: the run reads only `cols[0:n]` and `x[0:R, 0:ldx]`, writes only `y[0:R, 0:ldy]`, and leaves every
other byte of memory as it was. There is no stack in it: `\cap` grants none. A read of a cell of `x` that no
column chose is allowed, because `\cap` says `reads x`. -/
--@ footprint: m:spec m:drafted layout frame no-intent
def footprint (y x colsA R n ldx ldy : Nat) (reads writes : Nat → Prop) (mem₀ mem₁ : Nat → BitVec 8) : Prop :=
  (∀ a, reads a → within a colsA (4 * n) ∨ within a x (4 * (R * ldx))) ∧
  (∀ a, writes a → within a y (4 * (R * ldy))) ∧
  (∀ a, ¬ within a y (4 * (R * ldy)) → mem₁ a = mem₀ a)

/-! ## A worked example (a closed law, for the reader to check by eye)

`x[r, c]` holds the number `10·r + c`, and `cols = [2, 0, 2]`: columns may repeat and come in any order. Rows of `y` are
five words long, so two words of padding follow. -/

--@ worked_example: example m:spec
def worked_example : Prop :=
  let x := fun r c => BitVec.ofNat 32 (10 * r + c)
  let cols : Nat → Int := fun t => [2, 0, 2].getD t 0
  let row := fun r => (List.range 5).map (gathered x cols 3 r)
  row 0 = [2, 0, 2, 0, 0] ∧
  row 1 = [12, 10, 12, 0, 0]
