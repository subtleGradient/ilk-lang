namespace Decimal
open IlkLean.Wasm Lit Flat

def exponent (m : Nat) (e : Int) := (scaleK (BitVec.ofInt 32 e) (asymmetric m e)).toInt
def middleV (m : Nat) (e : Int) := projection e (asymmetric m e) (wide m <<< 2)
def lowerV (m : Nat) (e : Int) := projection e (asymmetric m e) (leftWord (wide m) (asymmetric m e))
def upperV (m : Nat) (e : Int) := projection e (asymmetric m e) ((wide m <<< 2)+2)
def floorV (m : Nat) (e : Int) := middleV m e >>> 2

def InBand (m y l r : Nat) := l+m%2 ≤ 4*y ∧ 4*y+m%2 ≤ r

theorem insideIff (m y l r : Nat) : inside m y l r = true ↔ InBand m y l r := by
  simp only [inside,InBand,Bool.and_eq_true_iff,Bool.or_eq_true_iff,beq_iff_eq,Nat.compare_eq_lt,
    Nat.compare_eq_gt,Nat.compare_eq_eq]
  refine ⟨?_,?_⟩
  · refine fun h => ?_; and_intros <;> omega
  · refine fun h => ?_
    refine ⟨?_,?_⟩
    · cases Nat.lt_or_ge l (4*y) with
      | inl lt => refine Or.inl lt
      | inr ge => refine Or.inr ⟨by omega,by omega⟩
    · cases Nat.lt_or_ge (4*y) r with
      | inl lt => refine Or.inl lt
      | inr ge => refine Or.inr ⟨by omega,by omega⟩

theorem cmpBand (a b x y : Nat) (h : compare a b = compare x y) :
    (a < b ↔ x < y) ∧ (a = b ↔ x = y) ∧ (b < a ↔ y < x) := by
  refine ⟨?_,?_,?_⟩
  · simp only [← Nat.compare_eq_lt,h]
  · simp only [← Nat.compare_eq_eq,h]
  · simp only [← Nat.compare_eq_gt,h]

def Geometry (m s l r : Nat) := 0 < s ∧ s+10 < 10^17 ∧ l < 4*(s+1) ∧ 4*s < r ∧
  (InBand m s l r ∨ InBand m (s+1) l r) ∧
  ∀ i j, InBand m i l r → InBand m j l r → j < i+10

theorem geometryAux (m s l r n d a b : Nat) (pos : 0 < d) (small : s+10 < 10^17) (nz : 0 < s)
    (fl : s*d ≤ m*n) (next : m*n < (s+1)*d) (low : a < 4*(m*n)) (high : 4*(m*n) < b)
    (width : a+4*d ≤ b ∧ b < a+40*d) (edge : a+4*d = b → m%2 = 0 ∨ n = d)
    (left : ∀ t, compare (4*t) l = compare (4*(t*d)) a)
    (right : ∀ t, compare (4*t) r = compare (4*(t*d)) b) : Geometry m s l r := by
  have le := fun t => cmpBand _ _ _ _ (left t)
  have ri := fun t => cmpBand _ _ _ _ (right t)
  have ll := (le (s+1)).2.2.mpr (by omega)
  have rr := (ri s).1.mpr (by omega)
  refine ⟨nz,small,ll,rr,?_,?_⟩
  · cases Decidable.em (l+m%2 ≤ 4*s) with
    | inl yes => refine Or.inl ⟨yes,by omega⟩
    | inr no =>
      refine Or.inr ⟨by omega,?_⟩
      have h : 4*(s*d) ≤ a := Nat.le_of_not_gt (by refine fun gt => ?_; have t := (le s).2.2.mpr gt; omega)
      have add : (s+1)*d = s*d+d := Nat.succ_mul _ _
      cases Nat.lt_or_ge (4*((s+1)*d)) b with
      | inl lt => have t := (ri (s+1)).1.mpr lt; omega
      | inr ge =>
        have sameA : 4*(s*d) = a := by omega
        have eq := (le s).2.1.mpr sameA
        cases edge (by omega) with
        | inl even => omega
        | inr same =>
          cases same
          have ms := cancelRight next
          have sm := cancelRight (by omega : s*n < m*n)
          omega
  · refine fun i j il jr => ?_
    have hi : 4*(j*d) ≤ b := Nat.le_of_not_gt (by refine fun gt => ?_; have t := (ri j).2.2.mpr gt; have h := jr.2; omega)
    have lo : a ≤ 4*(i*d) := Nat.le_of_not_gt (by refine fun lt => ?_; have t := (le i).1.mpr lt; have h := il.1; omega)
    refine cancelRight (by simp only [Nat.add_mul]; omega : j*d < (i+10)*d)


theorem ratioBounds (m n d : Nat) (e : Int) (pos : 0 < m) (sm : m < 2^53) (den : 0 < d)
    (bounds : 4*d ≤ (if asymmetric m e then 3*n else 4*n) ∧ (if asymmetric m e then 3*n else 4*n) < 40*d) :
    d ≤ m*n ∧ m*n < (10^17-10)*d ∧ lower m e*n < 4*(m*n) ∧ 4*(m*n) < (4*m+2)*n ∧
    (lower m e*n+4*d ≤ (4*m+2)*n ∧ (4*m+2)*n < lower m e*n+40*d) ∧
    (lower m e*n+4*d = (4*m+2)*n → m%2 = 0 ∨ n = d) := by
  have mp := Nat.mul_le_mul_right n pos
  have ms := Nat.mul_le_mul_right n (Nat.le_of_lt sm)
  simp only [Nat.add_mul,Nat.mul_assoc]
  cases Decidable.em (m = 2^52 ∧ e > -1074) with
  | inl eq =>
    have h := eq.1
    simp only [asymmetric,decide_eq_true eq,ite_true] at bounds
    have val : m*n = 2^52*n := by simp only [h]
    simp only [lower,ite_eq_left eq,Nat.sub_mul,Nat.mul_assoc,Nat.one_mul]
    refine ⟨by omega,by omega,by omega,by omega,⟨by omega,by omega⟩,?_⟩; refine fun _ => ?_; refine Or.inl (by omega)
  | inr ne =>
    simp only [asymmetric,decide_eq_false ne,Bool.false_eq_true,ite_false] at bounds
    simp only [lower,ite_eq_right ne,Nat.sub_mul,Nat.mul_assoc]
    refine ⟨by omega,by omega,by omega,by omega,⟨by omega,by omega⟩,?_⟩; refine fun h => ?_; refine Or.inr (by omega)

theorem geometry (m : Nat) (e : Int) (pos : 0 < m) (sm : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) :
    Geometry m (floorV m e).toNat (lowerV m e).toNat (upperV m e).toNat :=
  let k := exponent m e
  let n := numerator e k
  let d := denominator e k
  let s := (floorV m e).toNat
  by
    have good := of_decide_eq_true (scaleRange e (asymmetric m e) lo hi)
    have den : 0 < d := Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
    have ⟨lb,ub,low,high,width,edge⟩ := ratioBounds m n d e pos sm den ⟨good.2.2.1,good.2.2.2.1⟩
    have fl : s = m*n/d := by
      have eq := floorLaw m e pos sm lo hi
      simp only [n,d,numerator,denominator,Nat.mul_comm (Flight.pow10 _) (Flight.pow2 _),← Nat.mul_assoc]
      refine eq
    have nz : 0 < s := by simp only [fl]; refine Nat.div_pos lb den
    have cap : s+10 < 10^17 := by
      have lt := (Nat.div_lt_iff_lt_mul den).mpr ub; omega
    have h := (Nat.le_div_iff_mul_le den).mp (Nat.le_of_eq fl)
    have j := (Nat.div_lt_iff_lt_mul den).mp (by omega : m*n/d < s+1)
    have ⟨_,l,r,_,el,er,lp⟩ := endpoints m e pos sm
    refine geometryAux m s _ _ n d _ _ den cap nz h j low high width edge ?_ ?_
    · refine fun t => ?_
      have a := endpointLaw e (asymmetric m e) lo hi (leftWord (wide m) (asymmetric m e)) t (l.symm ▸ lp) (l.symm ▸ el)
      simp only [l,scaledLaw,Nat.mul_assoc] at a; refine a.symm
    · refine fun t => ?_
      have a := endpointLaw e (asymmetric m e) lo hi ((wide m <<< 2)+2) t (by omega) (r.symm ▸ er)
      simp only [r,scaledLaw,Nat.mul_assoc] at a; refine a.symm

end Decimal
