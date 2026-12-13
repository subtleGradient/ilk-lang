namespace Decimal
open IlkLean.Wasm Lit Flat

theorem clearGrid (x d gap t : Nat) (pos : gap ≤ d) (ok : clearance x d gap = true) :
    Separated x (t*d) gap := by
  have eq := Nat.mod_add_div x d
  have decomp : x%d+x/d*d = x := by simp only [Nat.mul_comm (x/d) d,eq]
  have h := of_decide_eq_true ok
  cases Nat.lt_trichotomy t (x/d) with
  | inl lt =>
    have le := Nat.mul_le_mul_right d lt
    simp only [Nat.succ_mul] at le
    refine Or.inr (Or.inr (by omega))
  | inr other => cases other with
    | inl same => cases same; simp only [Separated]; omega
    | inr gt =>
      have le := Nat.mul_le_mul_right d gt
      simp only [Nat.succ_mul] at le
      refine Or.inr (Or.inl (by omega))

def Endpoint (u : Nat) (narrow : Bool) := if narrow then u = 2^54-1 ∨ u = 2^54 ∨ u = 2^54+2
  else u%2 = 0 ∧ u < 2^55

theorem allGrids (e : Int) (narrow : Bool) (lo : -1074 ≤ e) (hi : e ≤ 971) (u t : Nat)
    (endpoint : Endpoint u narrow) :
    let k := (scaleK (BitVec.ofInt 32 e) narrow).toInt
    let n := numerator e k
    let d := denominator e k
    Separated (u*n*2^127) (2*t*d*2^127) (2^64*d) :=
  let k := (scaleK (BitVec.ofInt 32 e) narrow).toInt
  let n := numerator e k
  let d := denominator e k
  by
    have cert : certificate e narrow = true := by
      have h := certificates ⟨(e+1074).toNat,by omega⟩ narrow
      refine Eq.mp (congrArg (fun x => certificate x narrow = true) (by omega : ((e+1074).toNat : Int)-1074 = e)) h
    have den : 0 < d := Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
    have eq : 2*t*d*2^127 = t*(2*d*2^127) := by simp only [Nat.mul_assoc,Nat.mul_left_comm t 2]
    refine (show Separated (u*n*2^127) (2*t*d*2^127) (2^64*d) from ?_)
    simp only [eq]
    cases narrow with
    | true =>
      refine clearGrid _ _ _ _ (by omega) ?_
      have pair := Bool.and_eq_true_iff.mp cert
      cases endpoint with
      | inl first => cases first; refine (Bool.and_eq_true_iff.mp pair.1).1
      | inr rest => cases rest with
        | inl mid => cases mid; refine (Bool.and_eq_true_iff.mp pair.1).2
        | inr last => cases last; refine pair.2
    | false =>
      have ⟨even,small⟩ := endpoint
      have lhs : u*n*2^127 = (u/2)*(2*n*2^127) := by
        simp only [← Nat.mul_assoc,show u/2*2 = u from by omega]
      simp only [lhs]
      refine separated 96 (2*n*2^127) (2*d*2^127) (2^54-1) (2^64*d) cert (by omega) _ _ (by omega)

theorem compareProduct (e : Int) (narrow : Bool) (lo : -1074 ≤ e) (hi : e ≤ 971) (x : Bits) (t : Nat)
    (pos : 0 < x.toNat) (endpoint : Endpoint x.toNat narrow) :
    let q := BitVec.ofInt 32 e
    let k := scaleK q narrow
    let h := scaleH q k
    compare (rounded (g1 mem k) (g0 mem k) (shifted x h)).toNat (2*t) =
      compare (x.toNat*numerator e k.toInt) (2*t*denominator e k.toInt) :=
  let q := BitVec.ofInt 32 e
  let k := scaleK q narrow
  let h := scaleH q k
  let n := numerator e k.toInt
  let d := denominator e k.toInt
  by
    have good := of_decide_eq_true (scaleRange e narrow lo hi)
    have r := good.2.2.2.2
    have small : x.toNat < 2^56 := by cases narrow <;> simp only [Endpoint,ite_true,Bool.false_eq_true,ite_false] at endpoint <;> omega
    have ⟨sh,even,cap⟩ := shiftLaw x h small r.1 r.2.1
    have limbs := r.2.2.2
    have err := limbs.2.2.2.2
    have bounds := errorBound x.toNat n d (factor mem k) h.toNat pos err.1 err.2
    have den : 0 < d := Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
    refine (show compare (rounded (g1 mem k) (g0 mem k) (shifted x h)).toNat (2*t) = compare (x.toNat*n) (2*t*d) from ?_)
    simp only [ropExact (g1 mem k) (g0 mem k) (shifted x h) limbs.1 limbs.2.1 even,product,sh]
    refine grid _ _ _ d (x.toNat*2^h.toNat) den (by omega) bounds.1 bounds.2 (allGrids e narrow lo hi _ t endpoint)


theorem cmpMul (a b c : Nat) (pos : 0 < c) : compare (a*c) (b*c) = compare a b := by
  cases Nat.lt_trichotomy a b with
  | inl lt => refine Eq.trans (Nat.compare_eq_lt.mpr (Nat.mul_lt_mul_of_pos_right lt pos)) (Nat.compare_eq_lt.mpr lt).symm
  | inr rest => cases rest with
    | inl eq => cases eq; refine Eq.trans (Nat.compare_eq_eq.mpr rfl) (Nat.compare_eq_eq.mpr rfl).symm
    | inr gt => refine Eq.trans (Nat.compare_eq_gt.mpr (Nat.mul_lt_mul_of_pos_right gt pos)) (Nat.compare_eq_gt.mpr gt).symm

theorem scaledLaw (s u : Nat) (e k : Int) :
    Flight.cmpScaled s k u (e-2) = compare (4*s*denominator e k) (u*numerator e k) := by
  have reorder : 4*s*denominator e k = s*Flight.pow10 k*Flight.pow2 (-e)*4 := by
    simp only [denominator,Nat.mul_comm 4 s,Nat.mul_assoc,Nat.mul_comm 4 (Flight.pow10 k * Flight.pow2 (-e))]
  simp only [Flight.cmpScaled,reorder,numerator,← Nat.mul_assoc]
  cases Decidable.em (e ≤ 0) with
  | inl low =>
    have x : Flight.pow2 (-(e-2)) = Flight.pow2 (-e)*4 := by
      simp only [Flight.pow2,show (-(e-2)).toNat = (-e).toNat+2 from by omega,Nat.pow_add]
    simp only [x,← Nat.mul_assoc]
    simp only [Flight.pow2,show (e-2).toNat = 0 from by omega,show e.toNat = 0 from by omega]
  | inr high =>
    cases Decidable.em (e = 1) with
    | inl one => cases one; refine (cmpMul (s*Flight.pow10 k*2) (u*Flight.pow10 (-k)*1) 2 (by decide)).symm.trans (by simp only [Flight.pow2,Nat.mul_one,Nat.mul_assoc]; refine rfl)
    | inr big =>
      have x : Flight.pow2 e = Flight.pow2 (e-2)*4 := by
        simp only [Flight.pow2,show e.toNat = (e-2).toNat+2 from by omega,Nat.pow_add]
      have y : Flight.pow2 (-(e-2)) = 1 := by simp only [Flight.pow2,show (-(e-2)).toNat = 0 from by omega]
      have z : Flight.pow2 (-e) = 1 := by simp only [Flight.pow2,show (-e).toNat = 0 from by omega]
      simp only [x,y,z,← Nat.mul_assoc,cmpMul _ _ 4 (by decide)]

def projection (e : Int) (narrow : Bool) (x : Bits) :=
  let q := BitVec.ofInt 32 e
  let k := scaleK q narrow
  rounded (g1 mem k) (g0 mem k) (shifted x (scaleH q k))

theorem endpointLaw (e : Int) (narrow : Bool) (lo : -1074 ≤ e) (hi : e ≤ 971) (x : Bits) (s : Nat)
    (pos : 0 < x.toNat) (endpoint : Endpoint x.toNat narrow) :
    Flight.cmpScaled s (scaleK (BitVec.ofInt 32 e) narrow).toInt x.toNat (e-2) =
      compare (4*s) (projection e narrow x).toNat := by
  have h : compare (projection e narrow x).toNat (2*(2*s)) = _ := compareProduct e narrow lo hi x (2*s) pos endpoint
  simp only [show 2*(2*s) = 4*s from by omega] at h
  simp only [scaledLaw,← Nat.compare_swap (x.toNat*numerator e _) _,← h,Nat.compare_swap (projection e narrow x).toNat]


def lower (m : Nat) (e : Int) := if m = 2^52 ∧ e > -1074 then 4*m-1 else 4*m-2

theorem endpoints (m : Nat) (e : Int) (pos : 0 < m) (small : m < 2^53) :
    let c := wide m
    let n := asymmetric m e
    (c <<< 2).toNat = 4*m ∧ (leftWord c n).toNat = lower m e ∧ ((c <<< 2)+2).toNat = 4*m+2 ∧
    Endpoint (4*m) n ∧ Endpoint (lower m e) n ∧ Endpoint (4*m+2) n ∧ 0 < lower m e := by
  have cb : (wide m <<< 2).toNat = 4*m := by
    simp only [BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,wide,BitVec.toNat_ofNat]; omega
  have two : (2 : Bits).toNat = 2 := rfl
  have one : (1 : Bits).toNat = 1 := rfl
  cases Decidable.em (m = 2^52 ∧ e > -1074) with
  | inl h =>
    simp only [asymmetric,decide_eq_true h,lower,ite_eq_left h,leftWord,ite_true,BitVec.toNat_sub,
      BitVec.toNat_add,cb,one,two,Endpoint]; simp only [h.1]; decide +kernel
  | inr h =>
    simp only [asymmetric,decide_eq_false h,lower,ite_eq_right h,leftWord,Bool.false_eq_true,ite_false,
      BitVec.toNat_sub,BitVec.toNat_add,cb,two,Endpoint]; and_intros <;> first | omega | refine True.intro

def inside (m s l r : Nat) :=
  (compare (4*s) l == .gt || (m%2 == 0 && compare (4*s) l == .eq)) &&
  (compare (4*s) r == .lt || (m%2 == 0 && compare (4*s) r == .eq))

theorem intervalLaw (m s : Nat) (e : Int) (pos : 0 < m) (small : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) :
    let n := asymmetric m e
    let c := wide m
    Flight.roundsTo m e s (scaleK (BitVec.ofInt 32 e) n).toInt =
      inside m s (projection e n (leftWord c n)).toNat (projection e n ((c <<< 2)+2)).toNat := by
  have ⟨_,l,r,_,el,er,lp⟩ := endpoints m e pos small
  have low := endpointLaw e (asymmetric m e) lo hi (leftWord (wide m) (asymmetric m e)) s (l.symm ▸ lp) (l.symm ▸ el)
  have high := endpointLaw e (asymmetric m e) lo hi ((wide m <<< 2)+2) s (by omega) (r.symm ▸ er)
  simp only [l,lower] at low
  simp only [r] at high
  simp only [Flight.roundsTo,inside,low,high]

-- PC 216 has assigned the lower candidate. The same comparison with
-- t = 2*s+1 decides which side of the half-way point contains x.
theorem centreLaw (m t : Nat) (e : Int) (pos : 0 < m) (small : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) :
    let n := asymmetric m e
    let k := (scaleK (BitVec.ofInt 32 e) n).toInt
    let v := projection e n (wide m <<< 2)
    compare v.toNat (2*t) = compare (4*m*numerator e k) (2*t*denominator e k) := by
  have ⟨cb,_,_,ok,_⟩ := endpoints m e pos small
  have h := compareProduct e (asymmetric m e) lo hi (wide m <<< 2) t (by omega) (cb.symm ▸ ok)
  simp only [cb] at h
  refine h

theorem floorGrid (v x d : Nat)
    (same : ∀ t, compare v (2*t) = compare (4*x) (2*t*d)) : v/4 = x/d := by
  have a := same (2*(v/4))
  have b := same (2*(v/4+1))
  simp only [← Nat.mul_assoc] at a b
  have high : 4*x < 2*2*(v/4+1)*d := Nat.compare_eq_lt.mp (Eq.trans b.symm (Nat.compare_eq_lt.mpr (by omega)))
  have low : 2*2*(v/4)*d ≤ 4*x := by
    cases Nat.lt_or_ge (4*x) (2*2*(v/4)*d) with
    | inl lt => have bad := Nat.compare_eq_lt.mp (Eq.trans a (Nat.compare_eq_lt.mpr lt)); omega
    | inr ge => refine ge
  simp only [Nat.mul_assoc] at high low
  refine Eq.symm (Nat.div_eq_of_lt_le (by omega) (by omega))

theorem floorLaw (m : Nat) (e : Int) (pos : 0 < m) (small : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) :
    let n := asymmetric m e
    let k := (scaleK (BitVec.ofInt 32 e) n).toInt
    let v := projection e n (wide m <<< 2)
    (v >>> 2).toNat = (m*Flight.pow2 e)*Flight.pow10 (-k)/(Flight.pow2 (-e)*Flight.pow10 k) := by
  have same := fun t => centreLaw m t e pos small lo hi
  simp only [numerator,denominator,Nat.mul_comm (Flight.pow10 _) (Flight.pow2 _),Nat.mul_assoc] at same
  simp only [BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow,Nat.mul_assoc]
  refine floorGrid _ _ _ ?_
  simp only [Nat.mul_assoc]; refine same

end Decimal
