-- bias.ilk.lean
/-! # The formal law for `mayaz:bias`

`bias` writes two additive attention masks, `bg` (global layers) and `bl` (local layers). Cell `[m, j]` is `0`
when token `m` may look at token `j`, and `−∞` when it may not. Shared tokens (segment 0) see everything; an
option sees the shared text and itself; local layers also stay within 64 positions; padding sees only itself.

Sources: `\in`, `\law`, `\cap` of `bias` in `../spec.ilk`, and the NumPy reference `mask_bias`
(`../hooks.py`, which calls `masks` in `proto/ref/spec.py`). The user has never stated an intent for this column.
A `--@ clause: …` line names what the clause rests on; the anchors and `ilk ratify`'s other inputs are in `bias.ratify/`.

This file only states things. It holds no proofs. Every number here is a mathematical `Nat` or `Int`.
An address is a register's value read as an unsigned number, and a size counts bytes or elements as named. -/

/-! ## The reference: which token may look at which -/

/-- Local layers let two tokens meet when their positions are at most this far apart. -/
--@ win: onnx-mask items m:ref:../ref/spec.py
def win : Nat := 64

/-- The padded inputs. Token `i < L` keeps its position and segment. A padding slot (`i ≥ L`) gets position 0
and segment −1, so it sees nothing but itself. -/
--@ padPos: render m:ref:hooks.py
def padPos (pos : Nat → Int) (L i : Nat) : Int := if i < L then pos i else 0
--@ padSeg: render m:ref:hooks.py golden-blind
def padSeg (seg : Nat → Int) (L i : Nat) : Int := if i < L then seg i else -1

/-- Global layers: `m` sees `j` if they are the same slot, or if both are real (segment ≥ 0) and either is
shared (segment 0) or both are in the same option. -/
--@ sees: onnx-mask items render m:ref:../ref/spec.py golden-blind
abbrev sees (s : Nat → Int) (m j : Nat) : Prop :=
  m = j ∨ (0 ≤ s m ∧ 0 ≤ s j ∧ (s m = 0 ∨ s j = 0 ∨ s m = s j))

/-- Local layers: as global, and also at most `win` positions apart (a slot always sees itself). -/
--@ near: onnx-mask items m:ref:../ref/spec.py golden-blind
abbrev near (p s : Nat → Int) (m j : Nat) : Prop :=
  sees s m j ∧ ((p m - p j).natAbs ≤ win ∨ m = j)

/-- The IEEE-754 single bit patterns the masks hold: `+0.0` and `−∞`. -/
--@ zero32: onnx-mask m:ref:hooks.py
def zero32 : BitVec 32 := 0x00000000#32
--@ negInf32: onnx-mask m:ref:hooks.py
def negInf32 : BitVec 32 := 0xFF800000#32

/-- An additive mask cell: `+0.0` where looking is allowed, `−∞` where it is not. -/
--@ maskWord: onnx-mask m:ref:hooks.py
def maskWord (ok : Prop) [Decidable ok] : BitVec 32 := if ok then zero32 else negInf32

/-- `mask_bias(pos, seg, L, Lq, isLocal)[m, j]` as a bit pattern. It is defined for every `m, j`; the laws use it
only for `m, j < Lq`. -/
--@ maskBias: onnx-mask items m:ref:hooks.py
def maskBias (pos seg : Nat → Int) (L : Nat) (isLocal : Bool) (m j : Nat) : BitVec 32 :=
  if isLocal then maskWord (near (padPos pos L) (padSeg seg L) m j)
  else maskWord (sees (padSeg seg L) m j)

/-! ## Memory regions (byte addresses, half-open `[base, base + len)`) -/

--@ within: layout
abbrev within (a base len : Nat) : Prop := base ≤ a ∧ a < base + len
--@ disjoint: layout
abbrev disjoint (b₁ n₁ b₂ n₂ : Nat) : Prop := b₁ + n₁ ≤ b₂ ∨ b₂ + n₂ ≤ b₁

/-- `a` is a byte of a cell the law defines: row `m < Lq`, column `j < Lq` of a float matrix at `base` whose
rows are `ld` floats apart. Columns `Lq ..< ld` of each row are not in it. -/
--@ inCells: m:spec layout
abbrev inCells (a base Lq ld : Nat) : Prop := ∃ m, m < Lq ∧ within a (base + 4 * (ld * m)) (4 * Lq)

/-- `a` is one of the `n` bytes just below the entry stack pointer: stack scratch. How many bytes a tier may use is
that tier's own number, so it is said in `pre_<T>` and `law_<T>`, not here. -/
--@ inScratch: frame
abbrev inScratch (a sp n : Nat) : Prop := within a (sp - n) n

/-! ## Preconditions

Arguments, as the generated `ilk.h` passes them: `bg bl posA segA` are the buffer addresses, `L Lq ld` the
sizes, and `pos i` the i32 at `posA + 4·i`. The first conjunct comes from `\cap`; the drafter added the rest.
`pre` is what every tier may ask of a caller. What only one tier's cell needs is in `pre_<T>` below. -/

def pre (bg bl posA segA L Lq ld : Nat) (pos : Nat → Int) : Prop :=
  -- \cap: 0 ≤ pos < 2^30 for every real token
  --@ pre.1: m:drafted pos-bound
  (∀ i, i < L → 0 ≤ pos i ∧ pos i < 1073741824) ∧
  -- sizes: no more tokens than rows, and rows that do not overlap
  --@ pre.2: m:ref:hooks.py
  L ≤ Lq ∧
  --@ pre.3: rows-apart
  Lq ≤ ld ∧
  -- alignment: 4-byte elements
  --@ pre.4: c-alignment
  bg % 4 = 0 ∧
  --@ pre.5: c-alignment
  bl % 4 = 0 ∧
  --@ pre.6: c-alignment
  posA % 4 = 0 ∧
  --@ pre.7: c-alignment
  segA % 4 = 0 ∧
  -- every buffer fits in the 64-bit address space without wrapping
  --@ pre.8: no-wrap
  bg + 4 * (Lq * ld) ≤ 2 ^ 64 ∧
  --@ pre.9: no-wrap
  bl + 4 * (Lq * ld) ≤ 2 ^ 64 ∧
  --@ pre.10: no-wrap
  posA + 4 * L ≤ 2 ^ 64 ∧
  --@ pre.11: no-wrap
  segA + 4 * L ≤ 2 ^ 64 ∧
  -- no overlap between bg, bl and the inputs (pos and seg may overlap each other: both are only read)
  --@ pre.12: no-alias
  disjoint bg (4 * (Lq * ld)) bl (4 * (Lq * ld)) ∧
  --@ pre.13: no-alias
  disjoint bg (4 * (Lq * ld)) posA (4 * L) ∧
  --@ pre.14: no-alias
  disjoint bg (4 * (Lq * ld)) segA (4 * L) ∧
  --@ pre.15: no-alias
  disjoint bl (4 * (Lq * ld)) posA (4 * L) ∧
  --@ pre.16: no-alias
  disjoint bl (4 * (Lq * ld)) segA (4 * L)

/-- What the `aarch64` cell needs beyond `pre`; `sp` is the stack pointer at entry. No other tier's cell has these
limits. The cell's scratch is the `8 · Lq` bytes just below `sp` (padded copies of pos and seg). -/
def pre_aarch64 (bg bl posA segA L Lq ld sp : Nat) : Prop :=
  -- \cap, `pre (t8103)`: the cell writes 4 columns per step; both its loops run once before they test
  --@ pre_aarch64.1: m:drafted a64-columns
  Lq % 4 = 0 ∧
  --@ pre_aarch64.2: a64-columns
  4 ≤ Lq ∧
  -- the AAPCS64 stack
  --@ pre_aarch64.3: a64-stack
  sp % 16 = 0 ∧
  -- the scratch lies above address 0 and overlaps no buffer
  --@ pre_aarch64.4: a64-scratch
  8 * Lq ≤ sp ∧
  --@ pre_aarch64.5: a64-scratch
  disjoint (sp - 8 * Lq) (8 * Lq) bg (4 * (Lq * ld)) ∧
  --@ pre_aarch64.6: a64-scratch
  disjoint (sp - 8 * Lq) (8 * Lq) bl (4 * (Lq * ld)) ∧
  --@ pre_aarch64.7: a64-scratch
  disjoint (sp - 8 * Lq) (8 * Lq) posA (4 * L) ∧
  --@ pre_aarch64.8: a64-scratch
  disjoint (sp - 8 * Lq) (8 * Lq) segA (4 * L)

/-! ## The laws, as shapes over one run of the cell

HOOK (lawdd-a64): the machine-level statement instantiates these from a run of the cell's words, from an entry
state `s₀` to the state `s₁` in which the run first returns to the address in `s₀`'s `x30`. Roughly:

    ∀ s₀ s₁, <running the cell from s₀ first returns in s₁> →
      pre bg bl posA segA L Lq ld pos → pre_aarch64 bg bl posA segA L Lq ld sp →
        footprint … ∧ functional … ∧ returns …

with `bg bl posA segA L Lq ld` = `x0 … x6` of `s₀` (unsigned), `sp` = `s₀`'s SP, `pos i` / `seg i` = the
little-endian i32 at `posA + 4·i` / `segA + 4·i` in `s₀`'s memory (as a signed number), `word a` = the
little-endian 32-bit word at `a` in `s₁`'s memory, `mem₀`/`mem₁` = the bytes of `s₀`/`s₁`, and `reads`/`writes`
= the bytes the run's loads/stores touched (data accesses only, not instruction fetches). The exact `IlkLean.A64`
names are that lane's to choose; nothing here depends on them.

The statement itself, for the AArch64 cell, is `law_aarch64` in `bias.aarch64.ilk.lean`. Unlike the sketch above it
also says that the run returns. -/

/-- Functional law: every cell in rows and columns `< Lq` holds `mask_bias`, bit for bit. Columns `L ..< Lq`
(padding) are written too; columns `Lq ..< ld` are left alone (see `footprint`). -/
--@ functional: m:spec onnx-mask m:ref:hooks.py layout no-intent
def functional (bg bl L Lq ld : Nat) (pos seg : Nat → Int) (word : Nat → BitVec 32) : Prop :=
  ∀ m j, m < Lq → j < Lq →
    word (bg + 4 * (ld * m + j)) = maskBias pos seg L false m j ∧
    word (bl + 4 * (ld * m + j)) = maskBias pos seg L true m j

/-- Footprint law: the cell reads only `pos[0:L]`, `seg[0:L]` and its scratch; writes only the law's cells of
`bg` and `bl` and its scratch; and every other byte of memory is the same after the run as before it. The scratch is
the `scratch` bytes below `sp`; `law_<T>` fills in the tier's number (`8 * Lq` for aarch64). -/
--@ footprint: m:spec m:drafted layout frame no-intent
def footprint (bg bl posA segA L Lq ld sp scratch : Nat) (reads writes : Nat → Prop) (mem₀ mem₁ : Nat → BitVec 8) :
    Prop :=
  (∀ a, reads a → within a posA (4 * L) ∨ within a segA (4 * L) ∨ inScratch a sp scratch) ∧
  (∀ a, writes a → inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp scratch) ∧
  (∀ a, ¬ (inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp scratch) → mem₁ a = mem₀ a)

/-- Return law (AAPCS64, as Linux and Apple use it): the run ends at the return address with SP restored and
`x18`–`x30` and `d8`–`d15` (the low halves of `v8`–`v15`) unchanged. `x18` is the platform register; Apple
forbids touching it. -/
--@ returns: aapcs64 no-intent
def returns (x₀ x₁ d₀ d₁ : Nat → BitVec 64) (sp₀ sp₁ pc₁ : Nat) : Prop :=
  pc₁ = (x₀ 30).toNat ∧ sp₁ = sp₀ ∧
  (∀ r, 18 ≤ r → r ≤ 30 → x₁ r = x₀ r) ∧ (∀ r, 8 ≤ r → r ≤ 15 → d₁ r = d₀ r)

/-! ## A worked example (a closed law: the reference on one small case, for the reader to check by eye)

Three tokens and one padding slot (`L = 3`, `Lq = 4`). Token 0 is shared text (segment 0, position 0); token 1
is option 1 (position 1); token 2 is option 2 at position 65, too far from token 0 for a local layer. `o` is
`+0.0`, `X` is `−∞`. -/

--@ exPos: example
def exPos (i : Nat) : Int := [0, 1, 65].getD i 0
--@ exSeg: example
def exSeg (i : Nat) : Int := [0, 1, 2].getD i 0
--@ grid4: example
def grid4 (f : Nat → Nat → BitVec 32) : List (List (BitVec 32)) :=
  (List.range 4).map fun m => (List.range 4).map (f m)

--@ worked_example: example onnx-mask m:ref:hooks.py
def worked_example : Prop :=
  let o := zero32
  let X := negInf32
  grid4 (maskBias exPos exSeg 3 false) =
    [[o, o, o, X],    -- shared text sees every real token
     [o, o, X, X],    -- option 1 sees the shared text and itself
     [o, X, o, X],    -- option 2 likewise
     [X, X, X, o]] ∧  -- padding sees only itself
  grid4 (maskBias exPos exSeg 3 true) =
    [[o, o, X, X],    -- local: token 2 is 65 positions from token 0
     [o, o, X, X],
     [X, X, o, X],
     [X, X, X, o]]
-- bias.aarch64.ilk.lean
/-! # The `bias` law, bound to the AArch64 cell (`law_aarch64`)

`bias.ilk.lean` states the law's shapes with no machine in them. This file binds them to one call of the cell
`mayaz:bias/aarch64` in ILK's AArch64 model (`ilk/lean/IlkLean/A64`), following the HOOK in that file and the
ratification procedure v2 ("Clauses": `law_<T>`). `ilk prove` splices it after the cell's words, inside the law's
namespace. It is the only law text that names a machine model. Draft: nothing here is ratified.

**Today it claims the footprint and the return (verdict L1) only.** The functional law (`functional`, L4) is not a
conjunct yet; [task-lawdd-bias-functional] adds it, which the procedure counts as a strengthening.

The binding, as the generated `ilk.h` passes the arguments (AAPCS64):
`bg bl posA segA L Lq ld` are `x0 … x6` at entry, read as unsigned 64-bit numbers; `sp` is SP at entry; `pos i` is the
little-endian i32 at `posA + 4·i` in the entry memory, read as a signed number; memory before and after is the entry
and exit states' bytes; `reads`/`writes` are the bytes of the data accesses the run reported (not instruction fetches).

The statement says the call returns: for every entry state that meets the precondition there IS a run that reaches
the return address, and the laws hold of it. A statement about "every run that returns" alone would also be true of a
cell that never returns. Nothing is lost by the existential: a call is unique (`IlkLean.A64.returns_unique`), so the
laws hold of every run that `Returns` describes.

Added by this binding, beyond `pre` and `pre_aarch64` (each is a fact about the machine, not about `bias`):
- the entry PC is the cell's first word (`Returns` requires it);
- the return address in `x30` is not inside the cell. A call "returns" when the PC first equals the entry `x30`
  (`Returns`). If that address were one of the cell's own words the run would stop there, before SP is restored, and the
  return law would be false. A caller's return address is in the caller, so this costs nothing real. -/
open IlkLean.A64

--@ law_aarch64: m:spec a64-call aapcs64 no-intent
def law_aarch64 : Prop :=
  ∀ (base : BitVec 64) (s₀ : State),
    let bg := (s₀.xn 0).toNat
    let bl := (s₀.xn 1).toNat
    let posA := (s₀.xn 2).toNat
    let segA := (s₀.xn 3).toNat
    let L := (s₀.xn 4).toNat
    let Lq := (s₀.xn 5).toNat
    let ld := (s₀.xn 6).toNat
    let sp := s₀.sp.toNat
    let pos : Nat → Int := fun i => (s₀.wordAt (posA + 4 * i)).toInt
    s₀.pc = base →
    pre bg bl posA segA L Lq ld pos →
    pre_aarch64 bg bl posA segA L Lq ld sp →
    4 * Cell.MayazBiasAarch64.words.length ≤ (s₀.xn 30 - base).toNat →
    ∃ (n : Nat) (s₁ : State) (log : List Access),
      Returns { base := base, code := Cell.MayazBiasAarch64.words, allow := allowAll } s₀ n s₁ log ∧
      footprint bg bl posA segA L Lq ld sp (8 * Lq) (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      returns s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat
