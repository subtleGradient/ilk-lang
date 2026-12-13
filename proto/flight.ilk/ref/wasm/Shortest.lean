namespace Decimal
open IlkLean.Wasm Lit Flat

def Accurate (m : Nat) (e k : Int) (l r : Bits) :=
  ∀ y, Flight.roundsTo m e y k = true ↔ InBand m y l.toNat r.toNat

theorem testLow (m : Nat) (e k : Int) (s l r o x : Bits) (geo : Geometry m s.toNat l.toNat r.toNat)
    (acc : Accurate m e k l r) (bit : o.toNat = m%2) (le : x.toNat ≤ s.toNat) :
    upTest l o x = Flight.roundsTo m e x.toNat k := by
  have ⟨_,small,low,high,_⟩ := geo
  refine Bool.eq_iff_iff.mpr ?_
  simp only [upTest,irel,decide_eq_true_eq,acc x.toNat,InBand,BitVec.toNat_add,bit,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,
    Nat.mod_eq_of_lt (by omega : l.toNat+m%2 < 2^64),Nat.mod_eq_of_lt (by omega : x.toNat*2^2 < 2^64)]
  refine ⟨?_,?_⟩ <;> refine fun h => ?_ <;> and_intros <;> omega

theorem testHigh (m : Nat) (e k : Int) (s l r o x : Bits) (geo : Geometry m s.toNat l.toNat r.toNat)
    (acc : Accurate m e k l r) (bit : o.toNat = m%2) (lt : s.toNat < x.toNat) (cap : x.toNat ≤ s.toNat+10) :
    downTest r o x = Flight.roundsTo m e x.toNat k := by
  have ⟨_,small,low,high,_⟩ := geo
  refine Bool.eq_iff_iff.mpr ?_
  simp only [downTest,irel,decide_eq_true_eq,acc x.toNat,InBand,BitVec.toNat_add,bit,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,
    Nat.mod_eq_of_lt (by omega : x.toNat*2^2 < 2^64),Nat.mod_eq_of_lt (by omega : x.toNat*2^2+m%2 < 2^64)]
  refine ⟨?_,?_⟩ <;> refine fun h => ?_ <;> and_intros <;> omega

theorem chooseUnit (x y : Bits) (u w near : Bool) (ok : u = true ∨ w = true)
    (inc : y.toNat = x.toNat+1) :
    decision x.toNat u w near = some (choose x y u w (if near then y else x)).toNat := by
  cases u <;> cases w <;> cases near <;> first | refine rfl | refine congrArg some inc.symm | cases ok <;> cases ‹false = true›

theorem unitLaw (m : Nat) (e k : Int) (num den : Nat) (s v l r o : Bits)
    (geo : Geometry m s.toNat l.toNat r.toNat) (acc : Accurate m e k l r) (bit : o.toNat = m%2)
    (floor : flAt num den k = s.toNat) (near : stay v s = 0 ↔ nearer s.toNat k num den = true) :
    atPower m e num den k = some (units v l r o s).toNat := by
  have nz := geo.1
  have small := geo.2.1
  have inc : (s+1).toNat = s.toNat+1 := Nat.mod_eq_of_lt (by omega : s.toNat+1 < 2^64)
  have a := testLow _ _ _ _ _ _ _ s geo acc bit (Nat.le_refl _)
  have b := testHigh _ _ _ _ _ _ _ (s+1) geo acc bit (by omega) (by omega)
  have ok : Flight.roundsTo m e s.toNat k = true ∨ Flight.roundsTo m e (s+1).toNat k = true := by
    simp only [inc,acc s.toNat,acc (s.toNat+1)]; refine geo.2.2.2.2.1
  have h := chooseUnit s (s+1) _ _ (nearer s.toNat k num den) ok inc
  simp only [inc] at b h
  simp only [atPower,floor,decide_eq_true nz,Bool.true_and,units,a,b,near,h]


theorem coarseLogic (x y z : Bits) (u w n : Bool) (i : Nat) (a : x.toNat = 10*i) (b : y.toNat = 10*(i+1))
    (exclusive : u = true → w = true → False) :
    (choose x y u w z).toNat = match decision i u w n with
      | some j => 10*j
      | none => z.toNat := by
  cases u <;> cases w <;> first | refine rfl | refine a | refine b | refine False.elim (exclusive rfl rfl)

theorem tenChoice (m : Nat) (e k : Int) (num den : Nat) (s v l r o : Bits)
    (geo : Geometry m s.toNat l.toNat r.toNat) (acc : Accurate m e k l r) (bit : o.toNat = m%2)
    (floor : flAt num den k = s.toNat) (big : 10 ≤ s.toNat) (t : Bits) (z : t.toNat = s.toNat/10*10) :
    (choose t (t+10) (upTest l o t) (downTest r o (t+10)) (units v l r o s)).toNat = match atPower m e num den (k+1) with
      | some j => 10*j
      | none => (units v l r o s).toNat := by
  have small := geo.2.1
  have inc : (t+10).toNat = (t).toNat+10 := Nat.mod_eq_of_lt (by omega : (t).toNat+10 < 2^64)
  have a := testLow _ _ _ _ _ _ _ (t) geo acc bit (by omega)
  have b := testHigh _ _ _ _ _ _ _ (t+10) geo acc bit (by omega) (by omega)
  have startEq : (t).toNat = 10*(s.toNat/10) := by omega
  have finalEq : (t+10).toNat = 10*(s.toNat/10+1) := by omega
  have only : Flight.roundsTo m e (t).toNat k = true → Flight.roundsTo m e (t+10).toNat k = true → False := by
    refine fun h j => ?_
    have bad := geo.2.2.2.2.2 _ _ ((acc _).mp h) ((acc _).mp j); omega
  have eq := coarseLogic _ _ (units v l r o s) _ _ (nearer (s.toNat/10) (k+1) num den) _ startEq finalEq only
  simp only [startEq,finalEq] at eq a b
  simp only [a,b,atPower,floorTen,floor,roundTen,decide_eq_true (by omega : s.toNat/10 > 0),Bool.true_and]
  refine eq

theorem coarseLaw (m : Nat) (e k : Int) (num den : Nat) (s v l r o : Bits)
    (geo : Geometry m s.toNat l.toNat r.toNat) (acc : Accurate m e k l r) (bit : o.toNat = m%2)
    (floor : flAt num den k = s.toNat) (big : 10 ≤ s.toNat) :
    (pick v l r o s).toNat = match atPower m e num den (k+1) with
      | some j => 10*j
      | none => (units v l r o s).toNat := by
  simp only [pick,ite_eq_left big]
  refine tenChoice _ _ _ _ _ _ _ _ _ _ geo acc bit floor big _ (tensNat s)

theorem coarseComplete (m : Nat) (e k : Int) (num den : Nat) (s l r : Bits)
    (geo : Geometry m s.toNat l.toNat r.toNat) (acc : Accurate m e k l r)
    (floor : flAt num den k = s.toNat) (big : 10 ≤ s.toNat) (y : Nat) (valid : Flight.roundsTo m e y (k+1) = true) :
    atPower m e num den (k+1) = some y ∧ y < 10^17 := by
  have band := (acc _).mp (Eq.trans (roundTen m y e k).symm valid)
  have small := geo.2.1
  have width := geo.2.2.2.2.2
  have near : s.toNat/10 ≤ y ∧ y ≤ s.toNat/10+1 := by
    cases geo.2.2.2.2.1 with
    | inl x => have a := width _ _ band x; have b := width _ _ x band; and_intros <;> omega
    | inr x => have a := width _ _ band x; have b := width _ _ x band; and_intros <;> omega
  refine ⟨?_,by omega⟩
  have only : ∀ j, j ≠ y → Flight.roundsTo m e j (k+1) = false := by
    refine fun j ne => ?_
    cases h : Flight.roundsTo m e j (k+1) with
    | false => refine rfl
    | true =>
      have other := (acc _).mp (Eq.trans (roundTen m j e k).symm h)
      have a := width _ _ band other; have b := width _ _ other band; refine False.elim (by omega)
  simp only [atPower,floorTen,floor,decide_eq_true (by omega : s.toNat/10 > 0),Bool.true_and]
  cases Nat.eq_or_lt_of_le near.1 with
  | inl eq =>
    simp only [eq,valid,only (y+1) (by omega)]; refine rfl
  | inr lt =>
    simp only [only (s.toNat/10) (by omega),show s.toNat/10+1 = y from by omega,valid]; refine congrArg some (by omega : s.toNat/10+1 = y)


theorem selectionLaw (m : Nat) (e k : Int) (num den : Nat) (s v l r o : Bits)
    (geo : Geometry m s.toNat l.toNat r.toNat) (acc : Accurate m e k l r) (bit : o.toNat = m%2)
    (floor : flAt num den k = s.toNat) (near : stay v s = 0 ↔ nearer s.toNat k num den = true)
    (low : -324 ≤ k) (bound : num < 10^400) (pos : 0 < den) :
    Flight.shortestAux m e num den (Flight.intDigits num den) 17 1 = normalize (pick v l r o s).toNat k := by
  have ⟨le,lt,test⟩ := firstIndex num den k _ bound pos low floor geo.1 (by have cap := geo.2.1; omega)
  have unit := unitLaw _ _ _ _ _ _ _ _ _ _ geo acc bit floor near
  cases Decidable.em (10 ≤ s.toNat) with
  | inr no =>
    have stop : ¬ Flight.intDigits num den-1 > k := by refine fun h => ?_; refine no (test.mp h)
    have eq : pick v l r o s = units v l r o s := ite_eq_right no
    simp only [eq]
    refine firstSuccess _ _ _ _ _ k _ _ _ unit ?_ le lt
    refine fun h => ?_; refine False.elim (stop h)
  | inl big =>
    have start := test.mpr big
    have coarse := coarseLaw m e k num den s v l r o geo acc bit floor big
    cases h : atPower m e num den (k+1) with
    | none =>
      simp only [h] at coarse
      simp only [coarse]
      refine firstSuccess _ _ _ _ _ k _ _ _ unit ?_ le lt
      refine fun _ y _ valid => ?_
      have bad := (coarseComplete _ _ _ _ _ _ _ _ geo acc floor big y valid).1
      simp only [h] at bad; cases bad
    | some j =>
      have ⟨nz,good⟩ := atSound _ _ _ _ _ _ h
      have cap := (coarseComplete _ _ _ _ _ _ _ _ geo acc floor big j good).2
      have upper : AllHigher m e k (normalize j (k+1)) := by
        refine fun y _ valid => ?_
        have ⟨eq,limit⟩ := coarseComplete _ _ _ _ _ _ _ _ geo acc floor big y valid
        have same := Option.some.inj (Eq.trans eq.symm h)
        simp only [same]; refine ⟨cap,True.intro⟩
      simp only [h] at coarse
      simp only [coarse,normTen j k nz cap]
      refine firstSuccess _ _ _ _ _ (k+1) _ _ _ h ?_ (by omega) (by omega)
      refine fun _ => ?_; refine liftHigher m e k _ upper 1

def coefficient (m : Nat) (e : Int) := pick (middleV m e) (lowerV m e) (upperV m e) (wide m &&& 1) (floorV m e)

theorem shortestLaw (m : Nat) (e : Int) (pos : 0 < m) (sm : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) :
    Flight.shortest m e = normalize (coefficient m e).toNat (exponent m e) := by
  have bound : m*Flight.pow2 e < 10^400 := by
    have cap : e.toNat ≤ 971 := by omega
    have le := Nat.pow_le_pow_right (by decide : 0 < 2) cap
    have h := Nat.mul_le_mul (Nat.le_of_lt sm) le
    refine Nat.lt_of_le_of_lt h (by decide +kernel)
  have acc : Accurate m e (exponent m e) (lowerV m e) (upperV m e) := by
    refine fun y => ?_
    have eq : Flight.roundsTo m e y (exponent m e) = inside m y (lowerV m e).toNat (upperV m e).toNat := intervalLaw m y e pos sm lo hi
    simp only [eq,insideIff]
  have bit : (wide m &&& 1).toNat = m%2 := by simp only [bitParity,wide,BitVec.toNat_ofNat]; omega
  have low := (of_decide_eq_true (scaleRange e (asymmetric m e) lo hi)).1
  refine selectionLaw _ _ _ _ _ _ _ _ _ _ (geometry m e pos sm lo hi) acc bit (floorLaw m e pos sm lo hi).symm
    (closer m e pos sm lo hi) low bound (Nat.pow_pos (by decide))


def FitsDigits (x : Bits) := 0 < x.toNat ∧ x.toNat < 10^17

theorem choiceFits (a b z : Bits) (u w : Bool) (ha : FitsDigits a) (hb : FitsDigits b) (hz : FitsDigits z) :
    FitsDigits (choose a b u w z) := by
  cases u <;> cases w <;> first | refine hz | refine ha | refine hb

theorem coarseFits (t z l r o : Bits) (nz : 0 < t.toNat) (cap : t.toNat+10 < 10^17) (ok : FitsDigits z) :
    FitsDigits (choose t (t+10) (upTest l o t) (downTest r o (t+10)) z) := by
  have add : (t+10).toNat = t.toNat+10 := Nat.mod_eq_of_lt (by omega : t.toNat+10 < 2^64)
  refine choiceFits _ _ _ _ _ ⟨nz,by omega⟩ ⟨by omega,by omega⟩ ok

theorem pickFits (s v l r o : Bits) (nz : 0 < s.toNat) (cap : s.toNat+10 < 10^17) :
    FitsDigits (pick v l r o s) := by
  have a : FitsDigits s := ⟨nz,by omega⟩
  have inc : (s+1).toNat = s.toNat+1 := Nat.mod_eq_of_lt (by omega : s.toNat+1 < 2^64)
  have b : FitsDigits (s+1) := ⟨by omega,by omega⟩
  have u : FitsDigits (units v l r o s) := by
    refine choiceFits _ _ _ _ _ a b ?_
    split
    · refine b
    · refine a
  cases Decidable.em (s.toNat ≥ 10) with
  | inr no => simp only [pick,ite_eq_right no]; refine u
  | inl yes =>
    have eq := tensNat s
    simp only [pick,ite_eq_left yes]
    refine coarseFits _ _ _ _ _ (by omega) (by omega) u

def pickedFrame (p : Word) (b : Bits) (m : Nat) (e : Int) :=
  let n := asymmetric m e
  let c := wide m
  let q := BitVec.ofInt 32 e
  let k := scaleK q n
  batch p b c q k (scaleH q k) (leftWord c n) (g1 mem k) (g0 mem k) 217
    (middleV m e) (lowerV m e) (upperV m e) (floorV m e)

def Reached (s : State) (p : Word) (b : Bits) (m : Nat) (e : Int) (start : State) :=
  Selected s (pickedFrame p b m e) (middleV m e) (lowerV m e) (upperV m e) (wide m &&& 1) (coefficient m e) start ∧
  FitsDigits (coefficient m e) ∧ Flight.shortest m e = normalize (coefficient m e).toNat (exponent m e)

theorem throughSelection (s : State) (p : Word) (b : Bits) (m : Nat) (e : Int) (pos : 0 < m)
    (sm : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) (page : 1 ≤ s.pages) (table : Powers s.mem) :
    Reached s p b m e (point s p b 115 [] (wide m) (BitVec.ofInt 32 e)) :=
  let n := asymmetric m e
  let q := BitVec.ofInt 32 e
  let k := scaleK q n
  by
    have geo := geometry m e pos sm lo hi
    refine ⟨?_,pickFits _ _ _ _ _ geo.1 geo.2.1,shortestLaw m e pos sm lo hi⟩
    refine beforePick (throughProducts s p b m e sm lo hi page table)
      (selectRun s p b (wide m) q k (scaleH q k) (leftWord (wide m) n) (g1 mem k) (g0 mem k)
        (middleV m e) (lowerV m e) (upperV m e) (floorV m e))

theorem fallbackSelection (s : State) (p : Word) (b : Bits) (finiteBits : Flight.expOf b.toNat < 2047)
    (nz : 0 < Flight.mantOf b.toNat) (miss : gate (mag b) = 0) (page : 1 ≤ s.pages) (table : Powers s.mem) :
    Reached s p b (Flight.mantOf b.toNat) (Flight.exp2Of b.toNat) (point s p b 67 []) :=
  let m := Flight.mantOf b.toNat
  let e := Flight.exp2Of b.toNat
  let n := if Flight.expOf b.toNat = 0 then 14 else 20
  by
    have frac : Flight.fracOf b.toNat < 2^52 := Nat.mod_lt _ (by decide)
    have sm : m < 2^53 := by simp only [m,Flight.mantOf]; split <;> omega
    have range : -1074 ≤ e ∧ e ≤ 971 := by simp only [e,Flight.exp2Of]; split <;> and_intros <;> omega
    have entryStep : Steps code (n+12) (point s p b 67 []) (point s p b 115 [] (wide m) (BitVec.ofInt 32 e)) := by
      refine fun f log => ?_
      simp only [← Nat.add_assoc,List.append_nil]
      refine Eq.trans (fallback s p b _ log miss) (unpack s p b f log)
    have ⟨path,size,law⟩ := throughSelection s p b m e nz sm range.1 range.2 page table
    refine ⟨beforePick entryStep path,size,law⟩

end Decimal
