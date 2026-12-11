-- status: UNRATIFIED
/-! # The formal law for `mayaz:bias`

`bias` writes two additive attention masks, `bg` (global layers) and `bl` (local layers). Cell `[m, j]` is `0`
when token `m` may look at token `j`, and `−∞` when it may not. Shared tokens (segment 0) see everything; an
option sees the shared text and itself; local layers also stay within 64 positions; padding sees only itself.

Sources: `\in`, `\law`, `\cap` of `bias` in `../spec.ilk`, and the NumPy reference `mask_bias`
(`../hooks.py`, which calls `masks` in `proto/ref/spec.py`). Cross-check: `bias_xcheck.py` beside this file.

This file only states things. It holds no proofs. Every number here is a mathematical `Nat` or `Int`.
An address is a register's value read as an unsigned number, and a size counts bytes or elements as named. -/

/-! ## The reference: which token may look at which -/

/-- Local layers let two tokens meet when their positions are at most this far apart. -/
def win : Nat := 64

/-- The padded inputs. Token `i < L` keeps its position and segment. A padding slot (`i ≥ L`) gets position 0
and segment −1, so it sees nothing but itself. -/
def padPos (pos : Nat → Int) (L i : Nat) : Int := if i < L then pos i else 0
def padSeg (seg : Nat → Int) (L i : Nat) : Int := if i < L then seg i else -1

/-- Global layers: `m` sees `j` if they are the same slot, or if both are real (segment ≥ 0) and either is
shared (segment 0) or both are in the same option. -/
abbrev sees (s : Nat → Int) (m j : Nat) : Prop :=
  m = j ∨ (0 ≤ s m ∧ 0 ≤ s j ∧ (s m = 0 ∨ s j = 0 ∨ s m = s j))

/-- Local layers: as global, and also at most `win` positions apart (a slot always sees itself). -/
abbrev near (p s : Nat → Int) (m j : Nat) : Prop :=
  sees s m j ∧ ((p m - p j).natAbs ≤ win ∨ m = j)

/-- The IEEE-754 single bit patterns the masks hold: `+0.0` and `−∞`. -/
def zero32 : BitVec 32 := 0x00000000#32
def negInf32 : BitVec 32 := 0xFF800000#32

/-- An additive mask cell: `+0.0` where looking is allowed, `−∞` where it is not. -/
def maskWord (ok : Prop) [Decidable ok] : BitVec 32 := if ok then zero32 else negInf32

/-- `mask_bias(pos, seg, L, Lq, isLocal)[m, j]` as a bit pattern. It is defined for every `m, j`; the laws use it
only for `m, j < Lq`. -/
def maskBias (pos seg : Nat → Int) (L : Nat) (isLocal : Bool) (m j : Nat) : BitVec 32 :=
  if isLocal then maskWord (near (padPos pos L) (padSeg seg L) m j)
  else maskWord (sees (padSeg seg L) m j)

/-! ## Memory regions (byte addresses, half-open `[base, base + len)`) -/

abbrev within (a base len : Nat) : Prop := base ≤ a ∧ a < base + len
abbrev disjoint (b₁ n₁ b₂ n₂ : Nat) : Prop := b₁ + n₁ ≤ b₂ ∨ b₂ + n₂ ≤ b₁

/-- `a` is a byte of a cell the law defines: row `m < Lq`, column `j < Lq` of a float matrix at `base` whose
rows are `ld` floats apart. Columns `Lq ..< ld` of each row are not in it. -/
abbrev inCells (a base Lq ld : Nat) : Prop := ∃ m, m < Lq ∧ within a (base + 4 * (ld * m)) (4 * Lq)

/-- The stack scratch: the `8 · Lq` bytes just below the entry stack pointer (padded copies of pos and seg). -/
def scratchBytes (Lq : Nat) : Nat := 8 * Lq
abbrev inScratch (a sp Lq : Nat) : Prop := within a (sp - scratchBytes Lq) (scratchBytes Lq)

/-! ## Preconditions

Arguments, as the generated `ilk.h` passes them: `bg bl posA segA` are the buffer addresses, `L Lq ld` the
sizes, `sp` the stack pointer at entry, and `pos i` the i32 at `posA + 4·i`. The first line comes from `\cap`;
everything after it was added by the drafter (each is listed, with its reason, in the ratification item). -/
def pre (bg bl posA segA L Lq ld sp : Nat) (pos : Nat → Int) : Prop :=
  -- \cap: Lq a multiple of 4, and 0 ≤ pos < 2^30 for every real token
  Lq % 4 = 0 ∧ (∀ i, i < L → 0 ≤ pos i ∧ pos i < 1073741824) ∧
  -- sizes: at least one 4-column step (both loops run once before testing), no more tokens than rows,
  -- and rows that do not overlap
  4 ≤ Lq ∧ L ≤ Lq ∧ Lq ≤ ld ∧
  -- alignment: 4-byte elements, AAPCS64 stack
  bg % 4 = 0 ∧ bl % 4 = 0 ∧ posA % 4 = 0 ∧ segA % 4 = 0 ∧ sp % 16 = 0 ∧
  -- every region fits in the 64-bit address space without wrapping (the scratch lies above address 0)
  bg + 4 * (Lq * ld) ≤ 2 ^ 64 ∧ bl + 4 * (Lq * ld) ≤ 2 ^ 64 ∧
  posA + 4 * L ≤ 2 ^ 64 ∧ segA + 4 * L ≤ 2 ^ 64 ∧ scratchBytes Lq ≤ sp ∧
  -- no overlap between bg, bl, the inputs and the scratch (pos and seg may overlap each other: both only read)
  disjoint bg (4 * (Lq * ld)) bl (4 * (Lq * ld)) ∧
  disjoint bg (4 * (Lq * ld)) posA (4 * L) ∧ disjoint bg (4 * (Lq * ld)) segA (4 * L) ∧
  disjoint bl (4 * (Lq * ld)) posA (4 * L) ∧ disjoint bl (4 * (Lq * ld)) segA (4 * L) ∧
  disjoint (sp - scratchBytes Lq) (scratchBytes Lq) bg (4 * (Lq * ld)) ∧
  disjoint (sp - scratchBytes Lq) (scratchBytes Lq) bl (4 * (Lq * ld)) ∧
  disjoint (sp - scratchBytes Lq) (scratchBytes Lq) posA (4 * L) ∧
  disjoint (sp - scratchBytes Lq) (scratchBytes Lq) segA (4 * L)

/-! ## The laws, as shapes over one run of the cell

HOOK (lawdd-a64): the machine-level statement instantiates these from a run of the cell's words, from an entry
state `s₀` to the state `s₁` in which the run first returns to the address in `s₀`'s `x30`. Roughly:

    ∀ s₀ s₁, <running the cell from s₀ first returns in s₁> →
      pre bg bl posA segA L Lq ld sp pos →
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
def functional (bg bl L Lq ld : Nat) (pos seg : Nat → Int) (word : Nat → BitVec 32) : Prop :=
  ∀ m j, m < Lq → j < Lq →
    word (bg + 4 * (ld * m + j)) = maskBias pos seg L false m j ∧
    word (bl + 4 * (ld * m + j)) = maskBias pos seg L true m j

/-- Footprint law: the cell reads only `pos[0:L]`, `seg[0:L]` and its scratch; writes only the law's cells of
`bg` and `bl` and its scratch; and every other byte of memory is the same after the run as before it. -/
def footprint (bg bl posA segA L Lq ld sp : Nat) (reads writes : Nat → Prop) (mem₀ mem₁ : Nat → BitVec 8) :
    Prop :=
  (∀ a, reads a → within a posA (4 * L) ∨ within a segA (4 * L) ∨ inScratch a sp Lq) ∧
  (∀ a, writes a → inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp Lq) ∧
  (∀ a, ¬ (inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp Lq) → mem₁ a = mem₀ a)

/-- Return law (AAPCS64, as Linux and Apple use it): the run ends at the return address with SP restored and
`x18`–`x30` and `d8`–`d15` (the low halves of `v8`–`v15`) unchanged. `x18` is the platform register; Apple
forbids touching it. -/
def returns (x₀ x₁ d₀ d₁ : Nat → BitVec 64) (sp₀ sp₁ pc₁ : Nat) : Prop :=
  pc₁ = (x₀ 30).toNat ∧ sp₁ = sp₀ ∧
  (∀ r, 18 ≤ r → r ≤ 30 → x₁ r = x₀ r) ∧ (∀ r, 8 ≤ r → r ≤ 15 → d₁ r = d₀ r)

/-! ## A worked example (a closed law: the reference on one small case, for the reader to check by eye)

Three tokens and one padding slot (`L = 3`, `Lq = 4`). Token 0 is shared text (segment 0, position 0); token 1
is option 1 (position 1); token 2 is option 2 at position 65, too far from token 0 for a local layer. `o` is
`+0.0`, `X` is `−∞`. -/

def exPos (i : Nat) : Int := [0, 1, 65].getD i 0
def exSeg (i : Nat) : Int := [0, 1, 2].getD i 0
def grid4 (f : Nat → Nat → BitVec 32) : List (List (BitVec 32)) :=
  (List.range 4).map fun m => (List.range 4).map (f m)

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
