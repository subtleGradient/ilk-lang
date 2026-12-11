-- Values, for proofs about what a cell computes: the four 32-bit lanes of a vector register, the all-ones/zero
-- masks the compare instructions produce, and the width changes between W and X registers.
-- Lemmas only; core Lean only; nothing here is trusted (the kernel checks each against State.lean and Sem.lean).
--
-- The rule: a vector is kept as `ofLanes l0 l1 l2 l3`, and every lane-wise or bitwise operation is pushed inside
-- (`vec_rules`), so a proof reads one lane at a time.
import IlkLean.A64.Sym

namespace IlkLean.A64

/-! ## Lanes -/

theorem lane_bit (z : BitVec 128) (q r : Nat) (hr : r < 32) : (lane z q).getLsbD r = z.getLsbD (32 * q + r) := by
  simp only [lane, BitVec.getLsbD_extractLsb', hr, decide_true, Bool.true_and]

theorem ofLanes_bit (a b c d : BitVec 32) (i : Nat) :
    (ofLanes a b c d).getLsbD i =
      if i < 32 then a.getLsbD i else if i - 32 < 32 then b.getLsbD (i - 32)
      else if i - 32 - 32 < 32 then c.getLsbD (i - 32 - 32) else d.getLsbD (i - 32 - 32 - 32) := by
  simp only [ofLanes, BitVec.getLsbD_append]

theorem lane0 (a b c d : BitVec 32) : lane (ofLanes a b c d) 0 = a := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  have e : 32 * 0 + i = i := by omega
  simp only [lane_bit _ _ _ hi, ofLanes_bit, e, hi, ↓reduceIte]

theorem lane1 (a b c d : BitVec 32) : lane (ofLanes a b c d) 1 = b := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  have e1 : ¬ (32 * 1 + i < 32) := by omega
  have e2 : 32 * 1 + i - 32 = i := by omega
  simp only [lane_bit _ _ _ hi, ofLanes_bit, e1, e2, hi, ↓reduceIte]

theorem lane2 (a b c d : BitVec 32) : lane (ofLanes a b c d) 2 = c := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  have e1 : ¬ (32 * 2 + i < 32) := by omega
  have e2 : ¬ (32 * 2 + i - 32 < 32) := by omega
  have e3 : 32 * 2 + i - 32 - 32 = i := by omega
  simp only [lane_bit _ _ _ hi, ofLanes_bit, e1, e2, e3, hi, ↓reduceIte]

theorem lane3 (a b c d : BitVec 32) : lane (ofLanes a b c d) 3 = d := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  have e1 : ¬ (32 * 3 + i < 32) := by omega
  have e2 : ¬ (32 * 3 + i - 32 < 32) := by omega
  have e3 : ¬ (32 * 3 + i - 32 - 32 < 32) := by omega
  have e4 : 32 * 3 + i - 32 - 32 - 32 = i := by omega
  simp only [lane_bit _ _ _ hi, ofLanes_bit, e1, e2, e3, e4, ↓reduceIte]

-- Two vectors with the same four lanes are the same vector.
theorem ext4 {x y : BitVec 128} (h0 : lane x 0 = lane y 0) (h1 : lane x 1 = lane y 1) (h2 : lane x 2 = lane y 2)
    (h3 : lane x 3 = lane y 3) : x = y := by
  refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
  have step : ∀ q, lane x q = lane y q → 32 * q ≤ i → i < 32 * q + 32 → x.getLsbD i = y.getLsbD i := by
    refine fun q hq lo hi' ↦ ?_
    have hr : i - 32 * q < 32 := by omega
    have e : 32 * q + (i - 32 * q) = i := by omega
    have h := congrArg (fun v ↦ v.getLsbD (i - 32 * q)) hq
    simp only [lane_bit _ _ _ hr, e] at h
    refine h
  refine (Decidable.em (i < 32)).elim (fun c0 ↦ ?_) (fun c0 ↦ ?_)
  · refine step 0 h0 (by omega) (by omega)
  · refine (Decidable.em (i < 64)).elim (fun c1 ↦ ?_) (fun c1 ↦ ?_)
    · refine step 1 h1 (by omega) (by omega)
    · refine (Decidable.em (i < 96)).elim (fun c2 ↦ ?_) (fun c2 ↦ ?_)
      · refine step 2 h2 (by omega) (by omega)
      · refine step 3 h3 (by omega) (by omega)

theorem lane_or (x y : BitVec 128) (q : Nat) : lane (x ||| y) q = lane x q ||| lane y q := by
  simp only [lane, BitVec.extractLsb'_or]

theorem lane_and (x y : BitVec 128) (q : Nat) : lane (x &&& y) q = lane x q &&& lane y q := by
  simp only [lane, BitVec.extractLsb'_and]

theorem lane_xor (x y : BitVec 128) (q : Nat) : lane (x ^^^ y) q = lane x q ^^^ lane y q := by
  simp only [lane, BitVec.extractLsb'_xor]

theorem map4_ofLanes (f : BitVec 32 → BitVec 32) (a b c d : BitVec 32) :
    map4 f (ofLanes a b c d) = ofLanes (f a) (f b) (f c) (f d) := by
  simp only [map4, lane0, lane1, lane2, lane3]

theorem zip4_ofLanes (f : BitVec 32 → BitVec 32 → BitVec 32) (a b c d a' b' c' d' : BitVec 32) :
    zip4 f (ofLanes a b c d) (ofLanes a' b' c' d') = ofLanes (f a a') (f b b') (f c c') (f d d') := by
  simp only [zip4, lane0, lane1, lane2, lane3]

theorem ofLanes_or (a b c d a' b' c' d' : BitVec 32) :
    ofLanes a b c d ||| ofLanes a' b' c' d' = ofLanes (a ||| a') (b ||| b') (c ||| c') (d ||| d') := by
  refine ext4 ?_ ?_ ?_ ?_ <;> simp only [lane_or, lane0, lane1, lane2, lane3]

theorem ofLanes_and (a b c d a' b' c' d' : BitVec 32) :
    ofLanes a b c d &&& ofLanes a' b' c' d' = ofLanes (a &&& a') (b &&& b') (c &&& c') (d &&& d') := by
  refine ext4 ?_ ?_ ?_ ?_ <;> simp only [lane_and, lane0, lane1, lane2, lane3]

theorem ofLanes_xor (a b c d a' b' c' d' : BitVec 32) :
    ofLanes a b c d ^^^ ofLanes a' b' c' d' = ofLanes (a ^^^ a') (b ^^^ b') (c ^^^ c') (d ^^^ d') := by
  refine ext4 ?_ ?_ ?_ ?_ <;> simp only [lane_xor, lane0, lane1, lane2, lane3]

theorem allOnes_lanes : BitVec.allOnes 128 = ofLanes (BitVec.allOnes 32) (BitVec.allOnes 32) (BitVec.allOnes 32)
    (BitVec.allOnes 32) := rfl

-- Core's lemmas about `~~~` use Classical.choice (Bits.lean); the complement is the exclusive-or with all ones.
theorem ofLanes_not (a b c d : BitVec 32) : ~~~(ofLanes a b c d) = ofLanes (~~~a) (~~~b) (~~~c) (~~~d) := by
  simp only [BitVec.not_def, allOnes_lanes, ofLanes_xor]

-- The rules that keep a vector in `ofLanes` form, bundled for `simp only`. Each conjunct binds its own variables:
-- a rule whose statement leaves a theorem argument unused cannot be instantiated by `simp`.
theorem vec_rules :
    (∀ a b c d : BitVec 32, lane (ofLanes a b c d) 0 = a) ∧ (∀ a b c d : BitVec 32, lane (ofLanes a b c d) 1 = b) ∧
    (∀ a b c d : BitVec 32, lane (ofLanes a b c d) 2 = c) ∧ (∀ a b c d : BitVec 32, lane (ofLanes a b c d) 3 = d) ∧
    (∀ f a b c d, map4 f (ofLanes a b c d) = ofLanes (f a) (f b) (f c) (f d)) ∧
    (∀ f a b c d a' b' c' d',
      zip4 f (ofLanes a b c d) (ofLanes a' b' c' d') = ofLanes (f a a') (f b b') (f c c') (f d d')) ∧
    (∀ a b c d a' b' c' d' : BitVec 32,
      ofLanes a b c d ||| ofLanes a' b' c' d' = ofLanes (a ||| a') (b ||| b') (c ||| c') (d ||| d')) ∧
    (∀ a b c d a' b' c' d' : BitVec 32,
      ofLanes a b c d &&& ofLanes a' b' c' d' = ofLanes (a &&& a') (b &&& b') (c &&& c') (d &&& d')) ∧
    (∀ a b c d : BitVec 32, ~~~(ofLanes a b c d) = ofLanes (~~~a) (~~~b) (~~~c) (~~~d)) :=
  ⟨lane0, lane1, lane2, lane3, map4_ofLanes, zip4_ofLanes, ofLanes_or, ofLanes_and, ofLanes_not⟩

/-! ## Masks: what the compares produce, and how they combine -/

theorem allOnes32_bit : ∀ i, i < 32 → (BitVec.allOnes 32).getLsbD i = true := of_decide_eq_true rfl


theorem mask32_or (a b : Bool) : mask32 a ||| mask32 b = mask32 (a || b) :=
  match a, b with
  | true, true => rfl
  | true, false => rfl
  | false, true => rfl
  | false, false => rfl

theorem mask32_and (a b : Bool) : mask32 a &&& mask32 b = mask32 (a && b) :=
  match a, b with
  | true, true => rfl
  | true, false => rfl
  | false, true => rfl
  | false, false => rfl

-- `csetm`'s two values as a mask.
theorem ite_mask (c : Prop) [Decidable c] : (if c then 0#32 else 0xFFFFFFFF#32) = mask32 (!decide c) := by
  refine (Decidable.em c).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [h, ↓reduceIte, decide_true, Bool.not_true]
    refine rfl
  · simp only [h, ↓reduceIte, decide_false, Bool.not_false]
    refine rfl

-- `bic v, k, mask`: k where the mask is clear, zero where it is set.
theorem bic_mask (k : BitVec 32) (b : Bool) : k &&& ~~~(mask32 b) = if b = true then 0#32 else k :=
  match b with
  | true => by
    have e : ~~~(mask32 true) = 0#32 := rfl
    simp only [e, ↓reduceIte]
    refine BitVec.eq_of_toNat_eq ?_
    simp only [BitVec.toNat_and, BitVec.toNat_ofNat, Nat.zero_mod, Nat.and_zero]
  | false => by
    have e : ~~~(mask32 false) = BitVec.allOnes 32 := rfl
    simp only [e, Bool.false_eq_true, ↓reduceIte]
    refine BitVec.eq_of_getLsbD_eq (fun i hi ↦ ?_)
    have hb : (BitVec.allOnes 32).getLsbD i = true := allOnes32_bit i hi
    simp only [BitVec.getLsbD_and, hb, Bool.and_true]

/-! ## Widths: a W register is the low half of an X register -/

theorem getW_eq (s : State) (r : BitVec 5) : s.getW r = (s.getX r).setWidth 32 := rfl
theorem getWSP_eq (s : State) (r : BitVec 5) : s.getWSP r = (s.getXSP r).setWidth 32 := rfl

-- A 32-bit value written to a W register and read back.
theorem setWidth_32_64_32 (w : BitVec 32) : (w.setWidth 64).setWidth 32 = w := by
  refine BitVec.eq_of_toNat_eq ?_
  have h := w.isLt
  simp only [BitVec.toNat_setWidth]
  omega

theorem setWidth32_of_toNat {x : BitVec 64} {n : Nat} (h : x.toNat = n) : x.setWidth 32 = BitVec.ofNat 32 n := by
  refine BitVec.eq_of_toNat_eq ?_
  simp only [BitVec.toNat_setWidth, BitVec.toNat_ofNat, h]

theorem eq_ofNat_of_toNat {x : BitVec 64} {n : Nat} (h : x.toNat = n) : x = BitVec.ofNat 64 n := by
  refine BitVec.eq_of_toNat_eq ?_
  have hx := x.isLt
  simp only [BitVec.toNat_ofNat, h]
  omega

end IlkLean.A64
