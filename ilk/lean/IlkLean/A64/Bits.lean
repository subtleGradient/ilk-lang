-- Arithmetic facts about the model's operations, in the form proofs about cells use: what `AddWithCarry`
-- computes, what a compare-and-branch decides, and what the logical-immediate masks of the admitted cells do.
-- Core Lean only. Nothing here is trusted: the kernel checks each statement against Sem.lean and Decode.lean.
--
-- Core's own lemmas about `~~~` (`BitVec.toNat_not`, `getLsbD_not`, `neg_eq_not_add`, ...) depend on
-- `Classical.choice` in Lean 4.34, which the subset refuses. `toNat_not` below is proved without it.
import IlkLean.A64.Sem

namespace IlkLean.A64

-- The arithmetic of `ones_xor`'s induction step, with x standing for the exclusive-or: bit 0 and the rest.
theorem ones_xor_step {p q a x : Nat} (hp : q = 2 * p) (hd : x / 2 = p - 1 - a / 2) (h1 : (q - 1) % 2 = 1)
    (ha : a % 2 = 1) (hx : ¬ (x % 2 = 1)) (h : a < q) : x = q - 1 - a := by omega

theorem ones_xor_step' {p q a x : Nat} (hp : q = 2 * p) (hd : x / 2 = p - 1 - a / 2) (h1 : (q - 1) % 2 = 1)
    (ha : ¬ (a % 2 = 1)) (hx : x % 2 = 1) (h : a < q) : x = q - 1 - a := by omega

theorem not_iff_of {a b : Prop} [Decidable a] (h1 : a → ¬ b) (h2 : ¬ a → b) : ¬ (a ↔ b) :=
  fun h ↦ if ha : a then h1 ha (h.mp ha) else ha (h.mpr (h2 ha))

-- All ones, exclusive-or a: the complement, as a subtraction.
theorem ones_xor : ∀ (n a : Nat), a < 2 ^ n → (2 ^ n - 1) ^^^ a = 2 ^ n - 1 - a
  | 0, a, h => by
    have e : a = 0 := by omega
    cases e
    refine rfl
  | n + 1, a, h => by
    have hp : 2 ^ (n + 1) = 2 * 2 ^ n := by simp only [Nat.pow_succ, Nat.mul_comm]
    have hpos : 0 < 2 ^ n := Nat.two_pow_pos n
    have hh : (2 ^ (n + 1) - 1) / 2 = 2 ^ n - 1 := by omega
    have hd : ((2 ^ (n + 1) - 1) ^^^ a) / 2 = 2 ^ n - 1 - a / 2 := by
      simp only [Nat.xor_div_two, hh]
      refine ones_xor n (a / 2) (by omega)
    have h1 : (2 ^ (n + 1) - 1) % 2 = 1 := by omega
    have hm := @Nat.xor_mod_two_eq_one (2 ^ (n + 1) - 1) a
    -- `omega` is not given the ↔: with one in its hypotheses it reaches for Classical.choice (Lean 4.34).
    refine (Decidable.em (a % 2 = 1)).elim (fun ha ↦ ?_) (fun ha ↦ ?_)
    · have hx : ¬ ((2 ^ (n + 1) - 1 ^^^ a) % 2 = 1) := fun hx1 ↦ (hm.mp hx1) ⟨fun _ ↦ ha, fun _ ↦ h1⟩
      refine ones_xor_step hp hd h1 ha hx h
    · have hx : (2 ^ (n + 1) - 1 ^^^ a) % 2 = 1 := hm.mpr (fun hiff ↦ ha (hiff.mp h1))
      refine ones_xor_step' hp hd h1 ha hx h

theorem toNat_not {w : Nat} (x : BitVec w) : (~~~x).toNat = 2 ^ w - 1 - x.toNat := by
  simp only [BitVec.not_def, BitVec.toNat_xor, BitVec.toNat_allOnes]
  refine ones_xor w x.toNat x.isLt

-- AddWithCarry's result: an addition, and (with the complement and carry in) a subtraction.
theorem addWithCarry_add (x y : BitVec 64) : (addWithCarry x y false).1 = x + y := by
  refine BitVec.eq_of_toNat_eq ?_
  simp only [addWithCarry, BitVec.toNat_ofNat, BitVec.toNat_add, Bool.toNat_false, Nat.add_zero]

theorem addWithCarry_sub (x y : BitVec 64) : (addWithCarry x (~~~y) true).1 = x - y := by
  refine BitVec.eq_of_toNat_eq ?_
  have hx := x.isLt
  have hy := y.isLt
  simp only [addWithCarry, BitVec.toNat_ofNat, BitVec.toNat_sub, toNat_not, Bool.toNat_true]
  omega

-- GE and LT (signed) read N and V.
theorem cond_ge (f : Flags) : conditionHolds 10#4 f = (f.n == f.v) := rfl
theorem cond_lt (f : Flags) : conditionHolds 11#4 f = !(f.n == f.v) := rfl

-- A 64-bit value read as a signed number: itself, or itself less 2^64.
theorem toInt_cases (z : BitVec 64) :
    (2 * z.toNat < 2 ^ 64 ∧ z.toInt = (z.toNat : Int)) ∨ (2 ^ 64 ≤ 2 * z.toNat ∧ z.toInt = (z.toNat : Int) - 2 ^ 64) := by
  simp only [BitVec.toInt_eq_toNat_cond]
  refine (Decidable.em (2 * z.toNat < 2 ^ 64)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [h, ↓reduceIte]
    refine Or.inl ⟨trivial, trivial⟩
  · simp only [h, ↓reduceIte]
    refine Or.inr ⟨by omega, ?_⟩
    omega

-- After `CMP x, y` (SUBS: x + NOT(y) + 1), N = V exactly when x ≥ y as signed numbers.
theorem subs_n_eq_v (x y : BitVec 64) :
    ((addWithCarry x (~~~y) true).2.n = (addWithCarry x (~~~y) true).2.v) = (y.toInt ≤ x.toInt) := by
  have hx := x.isLt
  have hy := y.isLt
  have cx := toInt_cases x
  have cy := toInt_cases y
  have cn := toInt_cases (~~~y)
  have cr := toInt_cases (BitVec.ofNat 64 (x.toNat + (~~~y).toNat + true.toNat))
  simp only [BitVec.toNat_ofNat, toNat_not, Bool.toNat_true] at cn cr
  simp only [addWithCarry, BitVec.msb_eq_decide, BitVec.toNat_ofNat, toNat_not, Bool.toNat_true, decide_eq_decide,
    Int.ofNat_eq_natCast]
  -- No ↔ is ever among `omega`'s hypotheses (see ones_xor).
  refine (Decidable.em (y.toInt ≤ x.toInt)).elim (fun hle ↦ ?_) (fun hle ↦ ?_)
  · refine propext ⟨fun _ ↦ hle, fun _ ↦ ⟨fun h1 ↦ ?_, fun h2 ↦ ?_⟩⟩
    · omega
    · omega
  · refine propext ⟨?_, fun h ↦ absurd h hle⟩
    refine (fun k h ↦ absurd h k) ?_
    refine not_iff_of (fun h1 ↦ ?_) (fun h2 ↦ ?_)
    · omega
    · omega

-- `CMP x, y` then `B.GE` or `B.LT`: the branch is taken exactly when x ≥ y, or x < y, as signed numbers.
theorem cmp_ge (x y : BitVec 64) :
    (conditionHolds 10#4 (addWithCarry x (~~~y) true).2 = true) = (y.toInt ≤ x.toInt) := by
  simp only [cond_ge, ← subs_n_eq_v]
  simp only [beq_iff_eq]

theorem cmp_lt (x y : BitVec 64) :
    (conditionHolds 11#4 (addWithCarry x (~~~y) true).2 = true) = (x.toInt < y.toInt) := by
  have h := subs_n_eq_v x y
  simp only [cond_lt]
  simp only [Bool.not_eq_true', beq_eq_false_iff_ne, ne_eq, h]
  refine propext ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · omega
  · omega

/-! ## The same for W registers: `cmp w, #0`, then `csetm … ge` or `csetm … eq` -/

theorem toInt_cases32 (z : BitVec 32) :
    (2 * z.toNat < 2 ^ 32 ∧ z.toInt = (z.toNat : Int)) ∨ (2 ^ 32 ≤ 2 * z.toNat ∧ z.toInt = (z.toNat : Int) - 2 ^ 32) := by
  simp only [BitVec.toInt_eq_toNat_cond]
  refine (Decidable.em (2 * z.toNat < 2 ^ 32)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [h, ↓reduceIte]
    refine Or.inl ⟨trivial, trivial⟩
  · simp only [h, ↓reduceIte]
    refine Or.inr ⟨by omega, ?_⟩
    omega

-- A 32-bit word that is not negative as a signed number is the same number unsigned: what a law's `0 ≤ index`
-- gives a cell that zero-extends the index it loaded.
theorem toNat_toInt_of_nonneg32 (w : BitVec 32) (h : 0 ≤ w.toInt) : w.toInt.toNat = w.toNat := by
  have c := toInt_cases32 w
  have hw := w.isLt
  omega

theorem subs_n_eq_v32 (x y : BitVec 32) :
    ((addWithCarry x (~~~y) true).2.n = (addWithCarry x (~~~y) true).2.v) = (y.toInt ≤ x.toInt) := by
  have hx := x.isLt
  have hy := y.isLt
  have cx := toInt_cases32 x
  have cy := toInt_cases32 y
  have cn := toInt_cases32 (~~~y)
  have cr := toInt_cases32 (BitVec.ofNat 32 (x.toNat + (~~~y).toNat + true.toNat))
  simp only [BitVec.toNat_ofNat, toNat_not, Bool.toNat_true] at cn cr
  simp only [addWithCarry, BitVec.msb_eq_decide, BitVec.toNat_ofNat, toNat_not, Bool.toNat_true, decide_eq_decide,
    Int.ofNat_eq_natCast]
  refine (Decidable.em (y.toInt ≤ x.toInt)).elim (fun hle ↦ ?_) (fun hle ↦ ?_)
  · refine propext ⟨fun _ ↦ hle, fun _ ↦ ⟨fun h1 ↦ ?_, fun h2 ↦ ?_⟩⟩
    · omega
    · omega
  · refine propext ⟨?_, fun h ↦ absurd h hle⟩
    refine (fun k h ↦ absurd h k) ?_
    refine not_iff_of (fun h1 ↦ ?_) (fun h2 ↦ ?_)
    · omega
    · omega

theorem cond_ne (f : Flags) : conditionHolds 1#4 f = !f.z := rfl

theorem cmp_lt32 (x y : BitVec 32) :
    (conditionHolds 11#4 (addWithCarry x (~~~y) true).2 = true) = (x.toInt < y.toInt) := by
  have h := subs_n_eq_v32 x y
  simp only [cond_lt]
  simp only [Bool.not_eq_true', beq_eq_false_iff_ne, ne_eq, h]
  refine propext ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · omega
  · omega

-- `cmp w, #0` is SUBS with the immediate's complement, all ones. LT then reads the sign of w.
theorem cmpw0_lt (w : BitVec 32) :
    (conditionHolds 11#4 (addWithCarry w 0xFFFFFFFF#32 true).2 = true) = (w.toInt < 0) :=
  cmp_lt32 w 0#32

-- NE reads whether w is zero.
theorem cmpw0_ne (w : BitVec 32) :
    (conditionHolds 1#4 (addWithCarry w 0xFFFFFFFF#32 true).2 = true) = ¬ (w = 0#32) := by
  have hw := w.isLt
  have er : BitVec.ofNat 32 (w.toNat + (0xFFFFFFFF#32).toNat + true.toNat) = w := by
    refine BitVec.eq_of_toNat_eq ?_
    simp only [BitVec.toNat_ofNat, Bool.toNat_true]
    omega
  simp only [cond_ne, addWithCarry, er, Bool.not_eq_true', decide_eq_false_iff_not]
  refine rfl

/-! ## Unsigned and equality compares: `cmp`, then `b.eq`, `b.ne` or `b.cs` (`b.hs`)

Z after `CMP x, y` says x = y; C says y ≤ x as unsigned numbers. For X registers and for W registers. -/

theorem cond_eq (f : Flags) : conditionHolds 0#4 f = f.z := rfl
theorem cond_cs (f : Flags) : conditionHolds 2#4 f = f.c := rfl

theorem sub_z64 (x y : BitVec 64) : ((addWithCarry x (~~~y) true).2.z = true) = (x = y) := by
  have hx := x.isLt
  have hy := y.isLt
  have z : (0 : BitVec 64).toNat = 0 := rfl
  simp only [addWithCarry, decide_eq_true_eq]
  refine propext ⟨fun h ↦ BitVec.eq_of_toNat_eq ?_, fun h ↦ BitVec.eq_of_toNat_eq ?_⟩
  · have h' := congrArg BitVec.toNat h
    simp only [BitVec.toNat_ofNat, toNat_not, Bool.toNat_true] at h'
    omega
  · cases h
    simp only [BitVec.toNat_ofNat, toNat_not, Bool.toNat_true]
    omega

theorem sub_c64 (x y : BitVec 64) : ((addWithCarry x (~~~y) true).2.c = true) = (y.toNat ≤ x.toNat) := by
  have hx := x.isLt
  have hy := y.isLt
  simp only [addWithCarry, BitVec.toNat_ofNat, toNat_not, Bool.toNat_true, decide_eq_true_eq]
  refine propext ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · omega
  · omega

theorem sub_z32 (x y : BitVec 32) : ((addWithCarry x (~~~y) true).2.z = true) = (x = y) := by
  have hx := x.isLt
  have hy := y.isLt
  have z : (0 : BitVec 32).toNat = 0 := rfl
  simp only [addWithCarry, decide_eq_true_eq]
  refine propext ⟨fun h ↦ BitVec.eq_of_toNat_eq ?_, fun h ↦ BitVec.eq_of_toNat_eq ?_⟩
  · have h' := congrArg BitVec.toNat h
    simp only [BitVec.toNat_ofNat, toNat_not, Bool.toNat_true] at h'
    omega
  · cases h
    simp only [BitVec.toNat_ofNat, toNat_not, Bool.toNat_true]
    omega

theorem sub_c32 (x y : BitVec 32) : ((addWithCarry x (~~~y) true).2.c = true) = (y.toNat ≤ x.toNat) := by
  have hx := x.isLt
  have hy := y.isLt
  simp only [addWithCarry, BitVec.toNat_ofNat, toNat_not, Bool.toNat_true, decide_eq_true_eq]
  refine propext ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · omega
  · omega

-- `CMP x, y` then `B.EQ`, `B.NE`, `B.CS`: taken exactly when x = y, x ≠ y, y ≤ x (unsigned).
theorem cmp_eq (x y : BitVec 64) : (conditionHolds 0#4 (addWithCarry x (~~~y) true).2 = true) = (x = y) := by
  simp only [cond_eq, sub_z64]

theorem cmp_ne (x y : BitVec 64) : (conditionHolds 1#4 (addWithCarry x (~~~y) true).2 = true) = ¬ (x = y) := by
  simp only [cond_ne, Bool.not_eq_true', ← sub_z64, Bool.not_eq_true]

theorem cmp_cs (x y : BitVec 64) :
    (conditionHolds 2#4 (addWithCarry x (~~~y) true).2 = true) = (y.toNat ≤ x.toNat) := by
  simp only [cond_cs, sub_c64]

-- The result of a W-register SUBS is the difference.
theorem addWithCarry_sub32 (x y : BitVec 32) : (addWithCarry x (~~~y) true).1 = x - y := by
  refine BitVec.eq_of_toNat_eq ?_
  have hx := x.isLt
  have hy := y.isLt
  simp only [addWithCarry, BitVec.toNat_ofNat, BitVec.toNat_sub, toNat_not, Bool.toNat_true]
  omega

/-! ## A W-register compare with a constant: the flags as a record

`cmp w, #imm` leaves `(addWithCarry x (~~~imm) true).2`. A proof must not keep the flags in that form across a
conditional branch. The kernel, checking the rewriting of the branch, evaluates `conditionHolds` on them as far as it
can, and with a symbolic `x` and a constant `imm` that is `x.toNat + 4294967293 + 1` reduced modulo 2^32 one
successor at a time: `tick:slots` took 370 s on one such block and then failed with "deep recursion". `sub_flags32`
rewrites the flags, when the compare is executed, to a record whose Z and C are `decide` of the comparison; evaluating
those stops at once at the symbolic `x`. `cond_eq_mk`, `cond_ne_mk` and `cond_cs_mk` then read a branch condition
off the record, and `decide_eq_true_eq`, `decide_eq_false_iff_not` turn it into the comparison itself. -/

theorem bool_eq_decide {b : Bool} {p : Prop} [Decidable p] (h : (b = true) = p) : b = decide p := by
  cases b
  · refine (decide_eq_false (fun hp ↦ Bool.false_ne_true (h ▸ hp))).symm
  · refine (decide_eq_true (h ▸ rfl)).symm

theorem sub_flags32 (x y : BitVec 32) : (addWithCarry x (~~~y) true).2 =
    { n := (x - y).msb, z := decide (x = y), c := decide (y.toNat ≤ x.toNat),
      v := decide ((x - y).toInt ≠ x.toInt + (~~~y).toInt + Int.ofNat true.toNat) } := by
  have e : BitVec.ofNat 32 (x.toNat + (~~~y).toNat + true.toNat) = x - y := addWithCarry_sub32 x y
  have hz : (addWithCarry x (~~~y) true).2.z = decide (x = y) := bool_eq_decide (sub_z32 x y)
  have hc : (addWithCarry x (~~~y) true).2.c = decide (y.toNat ≤ x.toNat) := bool_eq_decide (sub_c32 x y)
  refine (congr (congr (congr (congrArg Flags.mk (congrArg BitVec.msb e)) hz) hc)
    (congrArg (fun r ↦ decide (r.toInt ≠ x.toInt + (~~~y).toInt + Int.ofNat true.toNat)) e) :
    Flags.mk _ _ _ _ = Flags.mk _ _ _ _)

-- EQ, NE and CS (HS) of a flags record: Z set, Z clear, C set.
theorem cond_eq_mk (n z c v : Bool) :
    (conditionHolds 0#4 { n := n, z := z, c := c, v := v } = true) = (z = true) := rfl

theorem cond_ne_mk (n z c v : Bool) :
    (conditionHolds 1#4 { n := n, z := z, c := c, v := v } = true) = (z = false) := by
  simp only [cond_ne, Bool.not_eq_true']

theorem cond_cs_mk (n z c v : Bool) :
    (conditionHolds 2#4 { n := n, z := z, c := c, v := v } = true) = (c = true) := rfl

/-! ## Small numbers in registers: W compares of a register whose value is known as a number, and bytes

A proof often holds a register as `x.toNat = v` with `v` small. `w32_eq` and `w32_le` turn the Z and C conditions of
`cmp w, #c` on it (after `sub_flags32`) into `v = c` and `c ≤ v`. `b8_eq` and `zext8_inj` do the same for a byte that
was loaded with LDRB and so sits zero-extended in its register. -/

theorem w32_eq {x : BitVec 64} {v : Nat} (c : Nat) (hx : x.toNat = v) (hv : v < 2 ^ 32) (hc : c < 2 ^ 32) :
    (BitVec.setWidth 32 x = BitVec.ofNat 32 c) = (v = c) := by
  refine propext ⟨fun e ↦ ?_, fun e ↦ BitVec.eq_of_toNat_eq ?_⟩
  · have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_setWidth, BitVec.toNat_ofNat, hx] at e'
    omega
  · simp only [BitVec.toNat_setWidth, BitVec.toNat_ofNat, hx]
    omega

theorem w32_le {x : BitVec 64} {v : Nat} (c : Nat) (hx : x.toNat = v) (hv : v < 2 ^ 32) :
    (c ≤ (BitVec.setWidth 32 x).toNat) = (c ≤ v) := by
  have e : (BitVec.setWidth 32 x).toNat = v := by
    simp only [BitVec.toNat_setWidth, hx]
    omega
  simp only [e]

theorem b8_eq (b : BitVec 8) (c : Nat) (hc : c < 256) :
    (BitVec.setWidth 32 b = BitVec.ofNat 32 c) = (b = BitVec.ofNat 8 c) := by
  have hb := b.isLt
  refine propext ⟨fun e ↦ BitVec.eq_of_toNat_eq ?_, fun e ↦ BitVec.eq_of_toNat_eq ?_⟩
  · have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_setWidth, BitVec.toNat_ofNat] at e'
    simp only [BitVec.toNat_ofNat]
    omega
  · have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_ofNat] at e'
    simp only [BitVec.toNat_setWidth, BitVec.toNat_ofNat]
    omega

theorem zext8_inj (a b : BitVec 8) :
    (BitVec.setWidth 64 (BitVec.setWidth 32 a) = BitVec.setWidth 64 (BitVec.setWidth 32 b)) = (a = b) := by
  have ha := a.isLt
  have hb := b.isLt
  refine propext ⟨fun e ↦ BitVec.eq_of_toNat_eq ?_, fun e ↦ ?_⟩
  · have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_setWidth] at e'
    omega
  · cases e
    refine rfl

-- A mask of k low ones keeps the low k bits: the same as shifting the rest out and back. (Core's lemma about
-- `&&& (2 ^ k - 1)` as a remainder depends on Classical.choice in Lean 4.34; the shifts' `toNat` is plain arithmetic.)
theorem bits_lo8 : ∀ i, i < 64 → (0xff#64).getLsbD i = decide (i < 8) := of_decide_eq_true rfl
theorem bits_lo48 : ∀ i, i < 64 → (0x0000ffffffffffff#64).getLsbD i = decide (i < 48) := of_decide_eq_true rfl

theorem and_low_bits (x m : BitVec 64) (k : Nat) (hk0 : 0 < k) (hk : k < 64)
    (hm : ∀ i, i < 64 → m.getLsbD i = decide (i < k)) : x &&& m = x <<< (64 - k) >>> (64 - k) := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  simp only [BitVec.getLsbD_and, BitVec.getLsbD_ushiftRight, BitVec.getLsbD_shiftLeft, hm i hi]
  refine (Decidable.em (i < k)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · have h1 : 64 - k + i < 64 := by omega
    have h2 : ¬ (64 - k + i < 64 - k) := by omega
    have e4 : 64 - k + i - (64 - k) = i := by omega
    simp only [h, h1, h2, e4, decide_true, decide_false, Bool.and_true, Bool.not_false, Bool.true_and]
  · have h1 : ¬ (64 - k + i < 64) := by omega
    simp only [h, h1, decide_false, Bool.and_false, Bool.false_and]

-- UBFM as a field extract (`ubfx`, `lsr`): rotate right by k, then keep the low m bits.
theorem ubfm_shr (x wmask tmask : BitVec 64) (k m : Nat) (hm0 : 0 < m) (hkm : k + m ≤ 64)
    (hw : ∀ i, i < m → wmask.getLsbD i = true) (ht : ∀ i, i < 64 → tmask.getLsbD i = decide (i < m)) :
    x.rotateRight k &&& wmask &&& tmask = (x >>> k) &&& tmask := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  have e : k % 64 = k := by omega
  simp only [BitVec.getLsbD_and, BitVec.getLsbD_rotateRight, BitVec.getLsbD_ushiftRight, ht i hi, e]
  refine (Decidable.em (i < m)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · have h' : i < 64 - k := by omega
    simp only [h, h', hw i h, ↓reduceIte, decide_true, Bool.and_true]
  · simp only [h, decide_false, Bool.and_false]

-- Three fields packed with ORR and shifts: k in bits 0–7, h in bits 8–15, n from bit 16.
theorem pack3 {a b c : BitVec 64} {k h n : Nat} (ha : a.toNat = k) (hb : b.toNat = h) (hc : c.toNat = n)
    (hk : k < 256) (hh : h < 256) (hn : n < 65536) :
    (BitVec.setWidth 32 (a ||| b <<< 8 ||| c <<< 16)).toNat = k + 256 * h + 65536 * n := by
  have e1 : h <<< 8 % 2 ^ 64 = h <<< 8 := Nat.mod_eq_of_lt (by
    simp only [Nat.shiftLeft_eq]
    omega)
  have e2 : n <<< 16 % 2 ^ 64 = n <<< 16 := Nat.mod_eq_of_lt (by
    simp only [Nat.shiftLeft_eq]
    omega)
  have a1 : k ||| h <<< 8 = h <<< 8 + k := (Nat.or_comm _ _).trans (Nat.shiftLeft_add_eq_or_of_lt hk h).symm
  have a2 : h <<< 8 + k ||| n <<< 16 = n <<< 16 + (h <<< 8 + k) :=
    (Nat.or_comm _ _).trans (Nat.shiftLeft_add_eq_or_of_lt (by
      simp only [Nat.shiftLeft_eq]
      omega) n).symm
  have t : (BitVec.setWidth 32 (a ||| b <<< 8 ||| c <<< 16)).toNat =
      (k ||| h <<< 8 % 2 ^ 64 ||| n <<< 16 % 2 ^ 64) % 2 ^ 32 := by
    simp only [BitVec.toNat_setWidth, BitVec.toNat_or, BitVec.toNat_shiftLeft, ha, hb, hc]
  simp only [t, e1, e2, a1, a2]
  simp only [Nat.shiftLeft_eq]
  omega

-- A value below 2^63 is the same number signed and unsigned.
theorem toInt_of_lt (z : BitVec 64) (h : z.toNat < 2 ^ 63) : z.toInt = (z.toNat : Int) :=
  BitVec.toInt_eq_toNat_of_lt (by omega)

-- The masks of the logical immediates the admitted cells use, bit by bit.
theorem bits_ones : ∀ i, i < 64 → (0xffffffffffffffff#64).getLsbD i = true := of_decide_eq_true rfl
theorem bits_from2 : ∀ i, i < 64 → (0xfffffffffffffffc#64).getLsbD i = decide (2 ≤ i) := of_decide_eq_true rfl
theorem bits_from3 : ∀ i, i < 64 → (0xfffffffffffffff8#64).getLsbD i = decide (3 ≤ i) := of_decide_eq_true rfl
theorem bits_from4 : ∀ i, i < 64 → (0xfffffffffffffff0#64).getLsbD i = decide (4 ≤ i) := of_decide_eq_true rfl

-- UBFM as `LSL #k`: rotate right by 64 - k, keep bits k and up.
theorem ubfm_lsl (x wmask tmask : BitVec 64) (k : Nat) (hk0 : 0 < k) (hk : k < 64)
    (hw : ∀ i, i < 64 → wmask.getLsbD i = decide (k ≤ i)) (ht : ∀ i, i < 64 → tmask.getLsbD i = true) :
    x.rotateRight (64 - k) &&& wmask &&& tmask = x <<< k := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  have e : (64 - k) % 64 = 64 - k := by omega
  have e' : 64 - (64 - k) = k := by omega
  simp only [BitVec.getLsbD_and, BitVec.getLsbD_rotateRight, BitVec.getLsbD_shiftLeft, hw i hi, ht i hi,
    Bool.and_true, e, e', hi, decide_true, Bool.true_and]
  refine (Decidable.em (i < k)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · have h' : ¬ k ≤ i := by omega
    simp only [h, h', ↓reduceIte, decide_false, Bool.and_false, decide_true, Bool.not_true, Bool.false_and]
  · have h' : k ≤ i := by omega
    simp only [h, h', ↓reduceIte, decide_false, decide_true, Bool.and_true, Bool.not_false, Bool.true_and]

theorem lsl2 (x : BitVec 64) : x.rotateRight 62 &&& 0xfffffffffffffffc#64 &&& 0xffffffffffffffff#64 = x <<< 2 :=
  ubfm_lsl x _ _ 2 (by omega) (by omega) bits_from2 bits_ones

theorem lsl3 (x : BitVec 64) : x.rotateRight 61 &&& 0xfffffffffffffff8#64 &&& 0xffffffffffffffff#64 = x <<< 3 :=
  ubfm_lsl x _ _ 3 (by omega) (by omega) bits_from3 bits_ones

-- `AND x, #-16`: round down to a multiple of 16.
theorem toNat_and_not15 (y : BitVec 64) : (y &&& 0xfffffffffffffff0#64).toNat = y.toNat / 16 * 16 := by
  have e : y &&& 0xfffffffffffffff0#64 = y >>> 4 <<< 4 := by
    refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
    simp only [BitVec.getLsbD_and, BitVec.getLsbD_shiftLeft, BitVec.getLsbD_ushiftRight, bits_from4 i hi, hi,
      decide_true, Bool.true_and]
    refine (Decidable.em (i < 4)).elim (fun h ↦ ?_) (fun h ↦ ?_)
    · have h' : ¬ 4 ≤ i := by omega
      simp only [h, h', decide_false, Bool.and_false, decide_true, Bool.not_true, Bool.false_and]
    · have h' : 4 ≤ i := by omega
      have e4 : 4 + (i - 4) = i := by omega
      simp only [h, h', decide_false, decide_true, Bool.and_true, Bool.not_false, Bool.true_and, e4]
  have hy := y.isLt
  simp only [e]
  simp only [BitVec.toNat_shiftLeft, BitVec.toNat_ushiftRight, Nat.shiftLeft_eq, Nat.shiftRight_eq_div_pow]
  omega

end IlkLean.A64
