-- bias.ilk.lean
def win : Nat := 64




def padPos (pos : Nat → Int) (L i : Nat) : Int := if i < L then pos i else 0

def padSeg (seg : Nat → Int) (L i : Nat) : Int := if i < L then seg i else -1




abbrev sees (s : Nat → Int) (m j : Nat) : Prop :=
  m = j ∨ (0 ≤ s m ∧ 0 ≤ s j ∧ (s m = 0 ∨ s j = 0 ∨ s m = s j))



abbrev near (p s : Nat → Int) (m j : Nat) : Prop :=
  sees s m j ∧ ((p m - p j).natAbs ≤ win ∨ m = j)



def zero32 : BitVec 32 := 0x00000000#32

def negInf32 : BitVec 32 := 0xFF800000#32



def maskWord (ok : Prop) [Decidable ok] : BitVec 32 := if ok then zero32 else negInf32




def maskBias (pos seg : Nat → Int) (L : Nat) (isLocal : Bool) (m j : Nat) : BitVec 32 :=
  if isLocal then maskWord (near (padPos pos L) (padSeg seg L) m j)
  else maskWord (sees (padSeg seg L) m j)




abbrev within (a base len : Nat) : Prop := base ≤ a ∧ a < base + len

abbrev disjoint (b₁ n₁ b₂ n₂ : Nat) : Prop := b₁ + n₁ ≤ b₂ ∨ b₂ + n₂ ≤ b₁




abbrev inCells (a base Lq ld : Nat) : Prop := ∃ m, m < Lq ∧ within a (base + 4 * (ld * m)) (4 * Lq)




abbrev inScratch (a sp n : Nat) : Prop := within a (sp - n) n







def pre (bg bl posA segA L Lq ld : Nat) (pos : Nat → Int) : Prop :=


  (∀ i, i < L → 0 ≤ pos i ∧ pos i < 1073741824) ∧


  L ≤ Lq ∧

  Lq ≤ ld ∧


  bg % 4 = 0 ∧

  bl % 4 = 0 ∧

  posA % 4 = 0 ∧

  segA % 4 = 0 ∧


  bg + 4 * (Lq * ld) ≤ 2 ^ 64 ∧

  bl + 4 * (Lq * ld) ≤ 2 ^ 64 ∧

  posA + 4 * L ≤ 2 ^ 64 ∧

  segA + 4 * L ≤ 2 ^ 64 ∧


  disjoint bg (4 * (Lq * ld)) bl (4 * (Lq * ld)) ∧

  disjoint bg (4 * (Lq * ld)) posA (4 * L) ∧

  disjoint bg (4 * (Lq * ld)) segA (4 * L) ∧

  disjoint bl (4 * (Lq * ld)) posA (4 * L) ∧

  disjoint bl (4 * (Lq * ld)) segA (4 * L)



def pre_aarch64 (bg bl posA segA L Lq ld sp : Nat) : Prop :=


  Lq % 4 = 0 ∧

  4 ≤ Lq ∧


  sp % 16 = 0 ∧


  8 * Lq ≤ sp ∧

  disjoint (sp - 8 * Lq) (8 * Lq) bg (4 * (Lq * ld)) ∧

  disjoint (sp - 8 * Lq) (8 * Lq) bl (4 * (Lq * ld)) ∧

  disjoint (sp - 8 * Lq) (8 * Lq) posA (4 * L) ∧

  disjoint (sp - 8 * Lq) (8 * Lq) segA (4 * L)



















def functional (bg bl L Lq ld : Nat) (pos seg : Nat → Int) (word : Nat → BitVec 32) : Prop :=
  ∀ m j, m < Lq → j < Lq →
    word (bg + 4 * (ld * m + j)) = maskBias pos seg L false m j ∧
    word (bl + 4 * (ld * m + j)) = maskBias pos seg L true m j





def footprint (bg bl posA segA L Lq ld sp scratch : Nat) (reads writes : Nat → Prop) (mem₀ mem₁ : Nat → BitVec 8) :
    Prop :=
  (∀ a, reads a → within a posA (4 * L) ∨ within a segA (4 * L) ∨ inScratch a sp scratch) ∧
  (∀ a, writes a → inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp scratch) ∧
  (∀ a, ¬ (inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp scratch) → mem₁ a = mem₀ a)





def returns (x₀ x₁ d₀ d₁ : Nat → BitVec 64) (sp₀ sp₁ pc₁ : Nat) : Prop :=
  pc₁ = (x₀ 30).toNat ∧ sp₁ = sp₀ ∧
  (∀ r, 18 ≤ r → r ≤ 30 → x₁ r = x₀ r) ∧ (∀ r, 8 ≤ r → r ≤ 15 → d₁ r = d₀ r)








def exPos (i : Nat) : Int := [0, 1, 65].getD i 0

def exSeg (i : Nat) : Int := [0, 1, 2].getD i 0

def grid4 (f : Nat → Nat → BitVec 32) : List (List (BitVec 32)) :=
  (List.range 4).map fun m => (List.range 4).map (f m)


def worked_example : Prop :=
  let o := zero32
  let X := negInf32
  grid4 (maskBias exPos exSeg 3 false) =
    [[o, o, o, X],
     [o, o, X, X],
     [o, X, o, X],
     [X, X, X, o]] ∧
  grid4 (maskBias exPos exSeg 3 true) =
    [[o, o, X, X],
     [o, o, X, X],
     [X, X, o, X],
     [X, X, X, o]]
