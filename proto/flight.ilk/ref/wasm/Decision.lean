namespace Decimal
open IlkLean.Wasm Lit Flat

def flAt (num den : Nat) (p : Int) := num*Flight.pow10 (-p)/(den*Flight.pow10 p)
def normalize (s : Nat) (p : Int) := adjusted (Flight.stripZeros 20 s p)
def nearer (s : Nat) (p : Int) (num den : Nat) :=
  let a := Flight.dist s p num den
  let b := Flight.dist (s+1) p num den
  b < a || (b == a && (s+1)%2 == 0)

def decision (s : Nat) (u w near : Bool) : Option Nat :=
  if u && w then (if near then some (s+1) else some s)
  else if u then some s else if w then some (s+1) else none

def atPower (m : Nat) (e : Int) (num den : Nat) (p : Int) :=
  let x := flAt num den p
  decision x (x > 0 && Flight.roundsTo m e x p) (Flight.roundsTo m e (x+1) p) (nearer x p num den)

theorem lawStep (m : Nat) (e : Int) (num den : Nat) (n : Int) (f j : Nat) :
    Flight.shortestAux m e num den n (f+1) j =
      match atPower m e num den (n-j) with
      | some s => normalize s (n-j)
      | none => Flight.shortestAux m e num den n f (j+1) := by
  simp only [Flight.shortestAux]; refine rfl

theorem midpoint (x a b v : Nat) (fl : x*b ≤ a) (next : a < (x+1)*b)
    (cmp : compare v (4*x+2) = compare (4*a) ((4*x+2)*b)) :
    (4*x+2 < v ∨ (4*x+2 = v ∧ (x+1)%2 = 0)) ↔
    (x+1)*b-a < a-x*b ∨ ((x+1)*b-a = a-x*b ∧ (x+1)%2 = 0) := by
  have w := cmpBand _ _ _ _ cmp
  simp only [Nat.add_mul,Nat.mul_assoc,Nat.one_mul] at w next ⊢
  simp only [w.2.2,eq_comm (a := 4*x+2) (b := v),w.2.1]
  refine ⟨?_,?_⟩ <;> refine fun h => ?_ <;> cases h with
    | inl lt => refine Or.inl (by omega)
    | inr eq => refine Or.inr ⟨by omega,eq.2⟩

theorem closer (m : Nat) (e : Int) (pos : 0 < m) (sm : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) :
    let x := floorV m e
    stay (middleV m e) x = 0 ↔ nearer x.toNat (exponent m e) (m*Flight.pow2 e) (Flight.pow2 (-e)) = true :=
  let x := floorV m e
  let k := exponent m e
  let a := m*Flight.pow2 e*Flight.pow10 (-k)
  let b := Flight.pow2 (-e)*Flight.pow10 k
  by
    have den : 0 < b := Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
    have fl : x.toNat = a/b := floorLaw m e pos sm lo hi
    have lb : x.toNat*b ≤ a := (Nat.le_div_iff_mul_le den).mp (Nat.le_of_eq fl)
    have ub := (Nat.div_lt_iff_lt_mul den).mp (by omega : a/b < x.toNat+1)
    have c : compare (middleV m e).toNat (4*x.toNat+2) = compare (4*a) ((4*x.toNat+2)*b) := by
      have eq := centreLaw m (2*x.toNat+1) e pos sm lo hi
      simp only [show 2*(2*x.toNat+1) = 4*x.toNat+2 from by omega,numerator,denominator,
        Nat.mul_comm (Flight.pow10 _) (Flight.pow2 _),← Nat.mul_assoc] at eq
      simp only [a,b,← Nat.mul_assoc]; refine eq
    have k4 : x.toNat = (middleV m e).toNat/4 := by
      simp only [x,floorV,BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow]
    refine Iff.trans (stayLaw _ x k4) (Iff.trans (midpoint _ _ _ _ lb ub c) ?_)
    refine (show _ ↔ nearer x.toNat k (m*Flight.pow2 e) (Flight.pow2 (-e)) = true from ?_)
    have dist : ∀ y, Flight.dist y k (m*Flight.pow2 e) (Flight.pow2 (-e)) = if y*b ≥ a then y*b-a else a-y*b := by
      refine fun y => ?_; simp only [Flight.dist,b,a,Nat.mul_assoc,Nat.mul_comm (Flight.pow10 k) (Flight.pow2 (-e))]
    have low : Flight.dist x.toNat k (m*Flight.pow2 e) (Flight.pow2 (-e)) = a-x.toNat*b := by
      simp only [dist]; split <;> omega
    simp only [nearer,low,dist (x.toNat+1),ite_eq_left (Nat.le_of_lt ub),Bool.or_eq_true_iff,
      Bool.and_eq_true_iff,beq_iff_eq,decide_eq_true_eq]
-- Changing the power by one only changes the common comparison scale.
theorem roundTen (m y : Nat) (e p : Int) :
    Flight.roundsTo m e y (p+1) = Flight.roundsTo m e (10*y) p := by
  have cmp : ∀ u, Flight.cmpScaled y (p+1) u (e-2) = Flight.cmpScaled (10*y) p u (e-2) := by
    refine fun u => ?_
    cases Decidable.em (0 ≤ p) with
    | inl ge =>
      have add : Flight.pow10 (p+1) = 10*Flight.pow10 p := by
        simp only [Flight.pow10,show (p+1).toNat = p.toNat+1 from by omega,Nat.pow_succ,Nat.mul_comm 10]
      have neg : Flight.pow10 (-(p+1)) = Flight.pow10 (-p) := by
        simp only [Flight.pow10,show (-(p+1)).toNat = (-p).toNat from by omega]
      simp only [Flight.cmpScaled,neg,add,Nat.mul_assoc,Nat.mul_left_comm y 10]
    | inr lt =>
      have add : Flight.pow10 (-p) = Flight.pow10 (-(p+1))*10 := by
        simp only [Flight.pow10,show (-p).toNat = (-(p+1)).toNat+1 from by omega,Nat.pow_succ]
      have same : Flight.pow10 (p+1) = Flight.pow10 p := by
        simp only [Flight.pow10,show (p+1).toNat = p.toNat from by omega]
      simp only [Flight.cmpScaled,add,same]
      refine Eq.trans (cmpMul _ _ 10 (by decide)).symm ?_
      simp only [Nat.mul_comm 10 y,Nat.mul_assoc,Nat.mul_comm 10]
  simp only [Flight.roundsTo,cmp]

theorem floorTen (num den : Nat) (p : Int) : flAt num den (p+1) = flAt num den p/10 := by
  cases Decidable.em (0 ≤ p) with
  | inl ge =>
    simp only [flAt,Flight.pow10,show (p+1).toNat = p.toNat+1 from by omega,
      show (-(p+1)).toNat = (-p).toNat from by omega,Nat.pow_succ,Nat.div_div_eq_div_mul,Nat.mul_assoc]
  | inr lt =>
    have step : num*Flight.pow10 (-p) = num*Flight.pow10 (-(p+1))*10 := by
      simp only [Flight.pow10,show (-p).toNat = (-(p+1)).toNat+1 from by omega,Nat.pow_succ,Nat.mul_assoc]
    have same : Flight.pow10 (p+1) = Flight.pow10 p := by
      simp only [Flight.pow10,show (p+1).toNat = p.toNat from by omega]
    simp only [flAt,step,same,Nat.div_div_eq_div_mul,Nat.mul_div_mul_right _ _ (by decide : 0 < 10)]

theorem stripStable (i s fuel : Nat) (p : Int) (small : s < 10^i) (enough : i ≤ fuel) :
    Flight.stripZeros (fuel+1) s p = Flight.stripZeros fuel s p := by
  refine Nat.rec (motive := fun t => ∀ x f q, x < 10^t → t ≤ f →
    Flight.stripZeros (f+1) x q = Flight.stripZeros f x q) ?_ ?_ i s fuel p small enough
  · refine fun x f q h _ => ?_
    have z : x = 0 := by simp only [Nat.pow_zero] at h; omega
    cases z; cases f <;> simp [Flight.stripZeros]
  · refine fun t ih x f q h en => ?_
    cases f with
    | zero => cases en
    | succ f =>
      simp only [Nat.pow_succ] at h
      have eq := ih (x/10) f (q+1) (by omega) (by omega)
      have step : ∀ n, Flight.stripZeros (n+1) x q = if x%10 = 0 ∧ x > 0 then Flight.stripZeros n (x/10) (q+1) else (x,q) := by
        refine fun n => ?_; refine rfl
      simp only [step,eq]

theorem normTen (y : Nat) (p : Int) (pos : 0 < y) (small : y < 10^17) : normalize (10*y) p = normalize y (p+1) := by
  have step : Flight.stripZeros 20 (10*y) p = Flight.stripZeros 19 y (p+1) := by
    simp only [Flight.stripZeros,ite_eq_left (by and_intros <;> omega : 10*y%10 = 0 ∧ 10*y > 0),show 10*y/10 = y from by omega]
  refine congrArg adjusted (Eq.trans step (stripStable 17 y 19 (p+1) small (by decide)).symm)


theorem atSound (m : Nat) (e : Int) (num den : Nat) (p : Int) (y : Nat)
    (ok : atPower m e num den p = some y) : 0 < y ∧ Flight.roundsTo m e y p = true := by
  have sound : ∀ (x : Nat) (u w n : Bool), decision x u w n = some y →
      ((y = x ∧ u = true) ∨ (y = x+1 ∧ w = true)) := by
    refine fun x u w n h => ?_
    cases u <;> cases w <;> cases n <;> cases h <;> first | refine Or.inl ⟨rfl,rfl⟩ | refine Or.inr ⟨rfl,rfl⟩
  cases sound _ _ _ _ ok with
  | inl a =>
    have pair := Bool.and_eq_true_iff.mp a.2
    simp only [a.1]; refine ⟨of_decide_eq_true pair.1,pair.2⟩
  | inr a => simp only [a.1]; refine ⟨Nat.succ_pos _,a.2⟩

def AllHigher (m : Nat) (e k : Int) (out : Nat × Int) :=
  ∀ y, 0 < y → Flight.roundsTo m e y (k+1) = true → y < 10^17 ∧ normalize y (k+1) = out

theorem liftHigher (m : Nat) (e k : Int) (out : Nat × Int) (base : AllHigher m e k out) (j : Nat) :
    AllHigher m e (k+j) out := by
  refine Nat.rec (motive := fun i => AllHigher m e (k+i) out) ?_ ?_ j
  · simp only [Int.ofNat_zero,Int.add_zero]; refine base
  · refine fun i ih y nz good => ?_
    simp only [Int.natCast_succ,← Int.add_assoc] at good ⊢
    have ⟨lt,eq⟩ := ih (10*y) (by omega) (Eq.trans (roundTen m y e _).symm good)
    refine ⟨by omega,Eq.trans (normTen y _ nz (by omega)).symm eq⟩

theorem firstSuccess (m : Nat) (e : Int) (num den : Nat) (n k : Int) (j f t : Nat)
    (base : atPower m e num den k = some t) (upper : n-j > k → AllHigher m e k (normalize t k))
    (start : k ≤ n-j) (enough : n-j < k+f) : Flight.shortestAux m e num den n f j = normalize t k := by
  refine Nat.rec (motive := fun a => ∀ i : Nat, (n-i > k → AllHigher m e k (normalize t k)) → k ≤ n-i → n-i < k+a →
    Flight.shortestAux m e num den n a i = normalize t k) ?_ ?_ f j upper start enough
  · refine fun i _ h z => ?_; have eq : k+(Nat.zero : Int) = k := Int.add_zero k; simp only [eq] at z; refine False.elim (Int.not_lt_of_ge h z)
  · refine fun a ih i up h z => ?_
    simp only [lawStep]
    cases Int.lt_or_eq_of_le h with
    | inr same => simp only [← same,base]
    | inl more =>
      have high := up more
      cases test : atPower m e num den (n-i) with
      | none => refine ih (i+1) ?_ (by omega) (by omega); refine fun _ => ?_; refine high
      | some y =>
        have ⟨pos,valid⟩ := atSound _ _ _ _ _ y test
        have lift := liftHigher m e k _ high (n-i-k-1).toNat
        have eq : k+((n-i-k-1).toNat : Int)+1 = n-i := by omega
        simp only [AllHigher,eq] at lift
        refine (lift y pos valid).2


theorem floors (num den : Nat) (p : Int) (j : Nat) : flAt num den (p+j) = flAt num den p/10^j := by
  refine Nat.rec (motive := fun i => flAt num den (p+i) = flAt num den p/10^i) ?_ ?_ j
  · simp only [Int.ofNat_zero,Int.add_zero,Nat.pow_zero,Nat.div_one]
  · refine fun i ih => ?_
    simp only [Int.natCast_succ,← Int.add_assoc,floorTen,ih,Nat.div_div_eq_div_mul,Nat.pow_succ]

theorem floorMono (num den : Nat) (p q : Int) (le : p ≤ q) : flAt num den q ≤ flAt num den p := by
  have eq := floors num den p (q-p).toNat
  simp only [show p+((q-p).toNat : Int) = q from by omega] at eq
  simp only [eq]; refine Nat.div_le_self _ _

def FirstDigit (num den : Nat) (n : Int) := 0 < flAt num den (n-1) ∧ flAt num den n = 0

theorem firstSmall (num den : Nat) (k : Int) (pos : 0 < den) (nz : 0 < flAt num den k)
    (fuel : Nat) (n : Int) (neg : n ≤ 0) (enough : n-k ≤ fuel) (zero : flAt num den n = 0) :
    FirstDigit num den (Flight.intDigitsAux fuel num den n) := by
  refine Nat.rec (motive := fun f => ∀ q : Int, q ≤ 0 → q-k ≤ f → flAt num den q = 0 →
    FirstDigit num den (Flight.intDigitsAux f num den q)) ?_ ?_ fuel n neg enough zero
  · refine fun q _ h z => ?_
    have le : q-k ≤ 0 := h
    have bad := floorMono num den q k (by omega); refine False.elim (by omega)
  · refine fun f ih q h count z => ?_
    have eq : flAt num den (q-1) = num*10^(1-q).toNat/den := by
      simp only [flAt,Flight.pow10,show (q-1).toNat = 0 from by omega,show -(q-1) = 1-q from by omega,Nat.pow_zero,Nat.mul_one]
    cases Decidable.em (num*10^(1-q).toNat ≥ den) with
    | inl yes =>
      simp only [Flight.intDigitsAux,ite_eq_left yes,FirstDigit,eq]; refine ⟨Nat.div_pos yes pos,z⟩
    | inr no =>
      simp only [Flight.intDigitsAux,ite_eq_right no]
      refine ih (q-1) (by omega) (by omega) (Eq.trans eq (Nat.div_eq_of_lt (by omega)))

theorem naturalWidth (i x f : Nat) (pos : 0 < x) (small : x < 10^i) (enough : i ≤ f) :
    let n := (Flight.decAux f x).length
    0 < n ∧ 10^(n-1) ≤ x ∧ x < 10^n := by
  refine Nat.rec (motive := fun j => ∀ y a, 0 < y → y < 10^j → j ≤ a →
    let n := (Flight.decAux a y).length
    0 < n ∧ 10^(n-1) ≤ y ∧ y < 10^n) ?_ ?_ i x f pos small enough
  · refine fun _ _ h z _ => ?_; simp only [Nat.pow_zero] at z; refine False.elim (by omega)
  · refine fun j ih y a h z big => ?_
    cases a with
    | zero => cases big
    | succ a =>
      cases Nat.lt_or_ge y 10 with
      | inl lt => simp only [Flight.decAux,ite_eq_left lt,List.length_singleton]; refine ⟨by decide,h,lt⟩
      | inr ge =>
        simp only [Nat.pow_succ] at z
        have ⟨nz,low,hi⟩ := ih (y/10) a (by omega) (by omega) (by omega)
        have eq : ∀ t, 0 < t → 10^t = 10^(t-1)*10 := by
          refine fun t ht => ?_; cases t with
          | zero => cases ht
          | succ t => refine Nat.pow_succ _ _
        have step := eq _ nz
        simp only [Flight.decAux,ite_eq_right (Nat.not_lt_of_ge ge),List.length_append,List.length_singleton,Nat.add_sub_cancel,Nat.pow_succ]
        and_intros <;> omega


theorem firstIndex (num den : Nat) (k : Int) (s : Nat) (bound : num < 10^400) (pos : 0 < den)
    (low : -324 ≤ k) (eq : flAt num den k = s) (nz : 0 < s) (cap : s < 10^17) :
    let top := Flight.intDigits num den-1
    k ≤ top ∧ top < k+17 ∧ (k < top ↔ 10 ≤ s) := by
  have zero : flAt num den 0 = num/den := by simp only [flAt,Flight.pow10,Int.neg_zero,Int.toNat_zero,Nat.pow_zero,Nat.mul_one]
  have first : FirstDigit num den (Flight.intDigits num den) := by
    cases Decidable.em (num ≥ den) with
    | inr lt =>
      simp only [Flight.intDigits,ite_eq_right lt]
      refine firstSmall num den k pos (by omega) 400 0 (by decide) (by omega) (Eq.trans zero (Nat.div_eq_of_lt (by omega)))
    | inl ge =>
      simp only [Flight.intDigits,ite_eq_left ge]
      have facts : ∀ n : Nat, flAt num den n = (num/den)/10^n := by
        refine fun n => ?_; have h := floors num den 0 n; simp only [Int.zero_add,zero] at h; refine h
      have small := Nat.lt_of_le_of_lt (Nat.div_le_self num den) bound
      have ⟨hp,hl,hh⟩ := naturalWidth 400 (num/den) 400 (Nat.div_pos ge pos) small (by decide)
      have idx : ∀ n : Nat, 0 < n → 10^(n-1) ≤ num/den → num/den < 10^n → FirstDigit num den n := by
        refine fun n np lt gt => ?_
        simp only [FirstDigit,show (n : Int)-1 = ((n-1 : Nat) : Int) from by omega,facts]
        refine ⟨Nat.div_pos lt (Nat.pow_pos (by decide)),Nat.div_eq_of_lt gt⟩
      refine idx _ hp hl hh
  have ⟨before,after⟩ := first
  have le : k < Flight.intDigits num den := by
    cases Decidable.em (k < Flight.intDigits num den) with
    | inl h => refine h
    | inr h => have bad := floorMono num den _ k (Int.le_of_not_gt h); omega
  have top : flAt num den (k+17) = 0 := Eq.trans (floors num den k 17) (Nat.div_eq_of_lt (by omega))
  have lt : Flight.intDigits num den-1 < k+17 := by
    cases Decidable.em (Flight.intDigits num den-1 < k+17) with
    | inl h => refine h
    | inr h => have bad := floorMono num den _ _ (Int.le_of_not_gt h); omega
  have div := floorTen num den k
  refine ⟨by omega,lt,?_,?_⟩
  · refine fun h => ?_; have ok := floorMono num den (k+1) (Flight.intDigits num den-1) (by omega); omega
  · refine fun h => ?_; cases Decidable.em (k < Flight.intDigits num den-1) with
    | inl yes => refine yes
    | inr no => have bad := floorMono num den (Flight.intDigits num den) (k+1) (by omega); omega

end Decimal
