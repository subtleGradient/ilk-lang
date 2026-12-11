-- Reading memory after writing it. Lemmas only; core Lean only; nothing here is trusted.
--
-- A 32-bit load after a store to the same address reads what was stored; after a store somewhere else it reads
-- what was there before. The same for `store4`, the 16-byte store of ST1 (four lanes). Addresses are given the way
-- invariants hold them: as natural numbers, with the access known not to wrap past 2^64.
import IlkLean.A64.Vec
import IlkLean.A64.Frame

namespace IlkLean.A64

-- The four bytes of a word, put back together.
theorem bytes_eq (w : BitVec 32) :
    w.extractLsb' 24 8 ++ w.extractLsb' 16 8 ++ w.extractLsb' 8 8 ++ w.extractLsb' 0 8 = w := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  simp only [BitVec.getLsbD_append, BitVec.getLsbD_extractLsb']
  refine (Decidable.em (i < 8)).elim (fun c0 ↦ ?_) (fun c0 ↦ ?_)
  · simp only [c0, ↓reduceIte, decide_true, Bool.true_and, Nat.zero_add]
  · refine (Decidable.em (i < 16)).elim (fun c1 ↦ ?_) (fun c1 ↦ ?_)
    · have d1 : i - 8 < 8 := by omega
      have e1 : 8 + (i - 8) = i := by omega
      simp only [c0, d1, e1, ↓reduceIte, decide_true, Bool.true_and]
    · refine (Decidable.em (i < 24)).elim (fun c2 ↦ ?_) (fun c2 ↦ ?_)
      · have d1 : ¬ (i - 8 < 8) := by omega
        have d2 : i - 8 - 8 < 8 := by omega
        have e2 : 16 + (i - 8 - 8) = i := by omega
        simp only [c0, d1, d2, e2, ↓reduceIte, decide_true, Bool.true_and]
      · have d1 : ¬ (i - 8 < 8) := by omega
        have d2 : ¬ (i - 8 - 8 < 8) := by omega
        have d3 : i - 8 - 8 - 8 < 8 := by omega
        have e3 : 24 + (i - 8 - 8 - 8) = i := by omega
        simp only [c0, d1, d2, d3, e3, ↓reduceIte, decide_true, Bool.true_and]

theorem add_ne (a : BitVec 64) (j k : Nat) (hj : j < 2 ^ 64) (hk : k < 2 ^ 64) (h : j ≠ k) :
    a + BitVec.ofNat 64 j ≠ a + BitVec.ofNat 64 k := by
  refine fun e ↦ ?_
  have ha := a.isLt
  have e' := congrArg BitVec.toNat e
  simp only [BitVec.toNat_add, BitVec.toNat_ofNat] at e'
  omega

-- A load from the address just stored to reads the stored word.
theorem read32_write32_same (m : Mem) (a : BitVec 64) (w : BitVec 32) : read32 (write32 m a w) a = w := by
  have z : a = a + BitVec.ofNat 64 0 := (BitVec.add_zero a).symm
  have n10 : a + 1 ≠ a := fun e ↦ add_ne a 1 0 (by omega) (by omega) (by omega) (e.trans z)
  have n20 : a + 2 ≠ a := fun e ↦ add_ne a 2 0 (by omega) (by omega) (by omega) (e.trans z)
  have n30 : a + 3 ≠ a := fun e ↦ add_ne a 3 0 (by omega) (by omega) (by omega) (e.trans z)
  have n21 : a + 2 ≠ a + 1 := add_ne a 2 1 (by omega) (by omega) (by omega)
  have n31 : a + 3 ≠ a + 1 := add_ne a 3 1 (by omega) (by omega) (by omega)
  have n32 : a + 3 ≠ a + 2 := add_ne a 3 2 (by omega) (by omega) (by omega)
  have n01 : a ≠ a + 1 := fun e ↦ n10 e.symm
  have n02 : a ≠ a + 2 := fun e ↦ n20 e.symm
  have n03 : a ≠ a + 3 := fun e ↦ n30 e.symm
  have n12 : a + 1 ≠ a + 2 := fun e ↦ n21 e.symm
  have n13 : a + 1 ≠ a + 3 := fun e ↦ n31 e.symm
  have n23 : a + 2 ≠ a + 3 := fun e ↦ n32 e.symm
  simp only [read32, write32, write8, n01, n02, n03, n12, n13, n23, ↓reduceIte]
  refine bytes_eq w

-- A load whose four bytes lie outside a store's four bytes reads what was there before.
theorem read32_write32_far (m : Mem) (a b : BitVec 64) (w : BitVec 32) (ha : a.toNat + 4 ≤ 2 ^ 64)
    (hb : b.toNat + 4 ≤ 2 ^ 64) (h : b.toNat + 4 ≤ a.toNat ∨ a.toNat + 4 ≤ b.toNat) :
    read32 (write32 m a w) b = read32 m b := by
  have h0 : write32 m a w b = m b := write32_other m a b w (by
    simp only [BitVec.toNat_sub]
    omega)
  have h1 : write32 m a w (b + 1) = m (b + 1) := write32_other m a (b + 1) w (by
    simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
    omega)
  have h2 : write32 m a w (b + 2) = m (b + 2) := write32_other m a (b + 2) w (by
    simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
    omega)
  have h3 : write32 m a w (b + 3) = m (b + 3) := write32_other m a (b + 3) w (by
    simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
    omega)
  simp only [read32, h0, h1, h2, h3]

-- The same two facts with the load's address a natural number.
theorem read32_write32_at (m : Mem) (a : BitVec 64) (w : BitVec 32) (n : Nat) (hn : a.toNat = n) :
    read32 (write32 m a w) (BitVec.ofNat 64 n) = w := by
  simp only [← eq_ofNat_of_toNat hn]
  refine read32_write32_same m a w

theorem read32_write32_off (m : Mem) (a : BitVec 64) (w : BitVec 32) (n : Nat) (ha : a.toNat + 4 ≤ 2 ^ 64)
    (hn : n + 4 ≤ 2 ^ 64) (h : n + 4 ≤ a.toNat ∨ a.toNat + 4 ≤ n) :
    read32 (write32 m a w) (BitVec.ofNat 64 n) = read32 m (BitVec.ofNat 64 n) := by
  have e : (BitVec.ofNat 64 n).toNat = n := by
    simp only [BitVec.toNat_ofNat]
    omega
  refine read32_write32_far m a _ w ha (by omega) (by omega)

-- A store inside the bytes [lo, lo + len) leaves a word inside [b, b + l) as it was, when the two ranges are apart.
-- This is how an invariant says "the inputs still hold their entry values while the output is being written".
theorem read32_write32_apart (m : Mem) (a : BitVec 64) (w : BitVec 32) (k lo len b l : Nat) (h0 : lo ≤ a.toNat)
    (h1 : a.toNat + 4 ≤ lo + len) (hlen : lo + len ≤ 2 ^ 64) (k0 : b ≤ k) (k1 : k + 4 ≤ b + l)
    (hl : b + l ≤ 2 ^ 64) (hd : lo + len ≤ b ∨ b + l ≤ lo) :
    read32 (write32 m a w) (BitVec.ofNat 64 k) = read32 m (BitVec.ofNat 64 k) :=
  read32_write32_off m a w k (by omega) (by omega)
    (hd.elim (fun h ↦ Or.inr (by omega)) (fun h ↦ Or.inl (by omega)))

/-! ## ST1's sixteen bytes -/

theorem read32_store4_off (m : Mem) (a : BitVec 64) (v : BitVec 128) (n : Nat) (ha : a.toNat + 16 ≤ 2 ^ 64)
    (hn : n + 4 ≤ 2 ^ 64) (h : n + 4 ≤ a.toNat ∨ a.toNat + 16 ≤ n) :
    read32 (store4 m a v) (BitVec.ofNat 64 n) = read32 m (BitVec.ofNat 64 n) := by
  have e4 : (a + 4).toNat = a.toNat + 4 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]
    omega
  have e8 : (a + 8).toNat = a.toNat + 8 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]
    omega
  have e12 : (a + 12).toNat = a.toNat + 12 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]
    omega
  simp only [store4]
  simp only [read32_write32_off _ (a + 12) _ n (by omega) hn (by omega),
    read32_write32_off _ (a + 8) _ n (by omega) hn (by omega),
    read32_write32_off _ (a + 4) _ n (by omega) hn (by omega),
    read32_write32_off _ a _ n (by omega) hn (by omega)]

-- Lane l of the stored vector is the word at the store's address + 4 l.
theorem read32_store4_at (m : Mem) (a : BitVec 64) (v : BitVec 128) (n l : Nat) (ha : a.toNat + 16 ≤ 2 ^ 64)
    (hl : l < 4) (hn : n = a.toNat + 4 * l) : read32 (store4 m a v) (BitVec.ofNat 64 n) = lane v l := by
  have e4 : (a + 4).toNat = a.toNat + 4 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]
    omega
  have e8 : (a + 8).toNat = a.toNat + 8 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]
    omega
  have e12 : (a + 12).toNat = a.toNat + 12 := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat]
    omega
  simp only [store4]
  refine (Decidable.em (l = 0)).elim (fun c0 ↦ ?_) (fun c0 ↦ ?_)
  · cases c0
    simp only [read32_write32_off _ (a + 12) _ n (by omega) (by omega) (by omega),
      read32_write32_off _ (a + 8) _ n (by omega) (by omega) (by omega),
      read32_write32_off _ (a + 4) _ n (by omega) (by omega) (by omega),
      read32_write32_at _ a _ n (by omega)]
  · refine (Decidable.em (l = 1)).elim (fun c1 ↦ ?_) (fun c1 ↦ ?_)
    · cases c1
      simp only [read32_write32_off _ (a + 12) _ n (by omega) (by omega) (by omega),
        read32_write32_off _ (a + 8) _ n (by omega) (by omega) (by omega),
        read32_write32_at _ (a + 4) _ n (by omega)]
    · refine (Decidable.em (l = 2)).elim (fun c2 ↦ ?_) (fun c2 ↦ ?_)
      · cases c2
        simp only [read32_write32_off _ (a + 12) _ n (by omega) (by omega) (by omega),
          read32_write32_at _ (a + 8) _ n (by omega)]
      · have c3 : l = 3 := by omega
        cases c3
        simp only [read32_write32_at _ (a + 12) _ n (by omega)]

/-! ## The law's view of a word -/

theorem wordAt_eq (s : State) (n : Nat) (h : n + 4 ≤ 2 ^ 64) : s.wordAt n = read32 s.mem (BitVec.ofNat 64 n) := by
  have h0 : n < 2 ^ 64 := by omega
  have h1 : n + 1 < 2 ^ 64 := by omega
  have h2 : n + 2 < 2 ^ 64 := by omega
  have h3 : n + 3 < 2 ^ 64 := by omega
  simp only [State.wordAt, State.byteAt, h0, h1, h2, h3, ↓reduceIte, BitVec.ofNat_add]
  refine rfl

end IlkLean.A64
