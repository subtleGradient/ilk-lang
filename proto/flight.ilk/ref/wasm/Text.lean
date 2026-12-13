namespace Quote
open IlkLean.Wasm

def atThreshold (expected : Nat) : Bool :=
  let f : Func := ⟨[.i32,.i32],[.i32],[.i32,.i32,.i32,.i32,.v128,.i32],(decodeBody textrowBytes).getD []⟩
  match invoke ⟨[],[f],65536⟩ 0 [.i32 0,.i32 1024] ⟨[],[],[],fun _ => 65,1⟩ 6 with
  | (.done [.i32 r] _, []) => expected == 0 && r == 0
  | (.fuel s, []) => expected == 1 && s.frames.head?.map (fun f => f.pc) == some 9
  | _ => false

theorem threshold : atThreshold 1 = true := by decide +kernel

open Lit Next Flat

def classifier := Resume.code ⟨flightTypes,[hexFn,{ text with body := textBody },fn] ++ Decimal.numeric,65536⟩ unused
theorem textBinding : encoder = classifier := by
  have h : text.body = textBody := ((sameBody text.body textBody).get (by decide +kernel)).down
  simp only [encoder,Resume.binding,classifier,rest,← h]

def weight (n : Nat) := if n < 128 then 1 else if n < 192 then 0 else if n < 240 then 1 else 2
def tally : Row → Nat
  | [] => 0
  | x::xs => weight x.toNat + tally xs
def good (x : UInt8) (xs : Row) := if x.toNat = 237 then decide (Flight.byteAt xs 0 < 160) else true
def clean : Row → Bool
  | [] => true
  | x::xs => good x xs && clean xs

def Counts (a : Row) (n : Nat) (ok : Bool) := ∀ t : Row,
  tally (a ++ t) = n + tally t ∧ clean (a ++ t) = (ok && clean t)

theorem countOne (x : UInt8) (a : Row) (n k : Nat) (ok : Bool)
    (ne : x.toNat ≠ 237) (w : weight x.toNat = k) (tail : Counts a n ok) :
    Counts (x::a) (k+n) ok := by
  refine fun t => ?_
  have ⟨u,v⟩ := tail t
  simp only [List.cons_append,tally,clean,good,ite_eq_right ne,w,u,v,Bool.true_and,Nat.add_assoc]
  refine ⟨True.intro,True.intro⟩

theorem countCont (c : Nat) (a : Row) (tail : Counts a 0 true) :
    Counts ((128+c%64).toUInt8::a) 0 true := by
  refine countOne _ _ 0 0 _ ?_ ?_ tail
  · simp only [octet _ (by omega : 128+c%64 < 256)]; omega
  · simp only [weight,octet _ (by omega : 128+c%64 < 256),
      ite_eq_right (by omega : ¬ 128+c%64 < 128),ite_eq_left (by omega : 128+c%64 < 192)]

theorem countCp (c : Nat) (bound : c ≤ 1114111) :
    Counts (Flight.utf8 c) (if c ≥ 65536 then 2 else 1) (!Flight.isSurrogate c) := by
  have nil : Counts [] 0 true := by
    refine fun t => ?_
    simp
  have normal : ∀ x : Nat, x < 55296 ∨ 57344 ≤ x → (!Flight.isSurrogate x) = true := by
    refine fun x h => ?_
    simp only [Flight.isSurrogate,Bool.not_eq_true',Bool.and_eq_false_imp,decide_eq_true_eq,decide_eq_false_iff_not]
    omega
  simp only [Flight.utf8]
  split
  · simp only [ite_eq_right (by omega : ¬ c ≥ 65536),normal c (Or.inl (by omega))]
    refine countOne _ _ 0 1 _ ?_ ?_ nil
    · simp only [octet c (by omega)]; omega
    · simp only [weight,octet c (by omega),ite_eq_left (by omega : c < 128)]
  · split
    · simp only [ite_eq_right (by omega : ¬ c ≥ 65536),normal c (Or.inl (by omega))]
      refine countOne _ _ 0 1 _ ?_ ?_ (countCont _ _ nil)
      · simp only [octet _ (by omega : 192+c/64 < 256)]; omega
      · simp only [weight,octet _ (by omega : 192+c/64 < 256)]
        simp only [ite_eq_right (by omega : ¬ 192+c/64 < 128),ite_eq_right (by omega : ¬ 192+c/64 < 192),ite_eq_left (by omega : 192+c/64 < 240)]
    · split
      · have hx : (224+c/4096).toUInt8.toNat = 224+c/4096 := octet _ (by omega)
        have hy : (128+c/64%64).toUInt8.toNat = 128+c/64%64 := octet _ (by omega)
        have w : weight (224+c/4096).toUInt8.toNat = 1 := by
          simp only [weight,ite_eq_right (by omega : ¬ (224+c/4096).toUInt8.toNat < 128),
            ite_eq_right (by omega : ¬ (224+c/4096).toUInt8.toNat < 192),ite_eq_left (by omega : (224+c/4096).toUInt8.toNat < 240)]
        refine fun t => ?_
        have ⟨u,v⟩ := countCont (c/64) _ (countCont c _ nil) t
        have test : good (224+c/4096).toUInt8 ((128+c/64%64).toUInt8::(128+c%64).toUInt8::t) = (!Flight.isSurrogate c) := by
          have val : Flight.byteAt ((128+c/64%64).toUInt8::(128+c%64).toUInt8::t) 0 = (128+c/64%64).toUInt8.toNat := rfl
          simp only [good,val]
          split
          · cases Nat.lt_or_ge c 55296 with
            | inl h =>
              refine Eq.trans (decide_eq_true (by omega)) (normal c (Or.inl h)).symm
            | inr h =>
              have hi : c ≤ 57343 := by omega
              simp only [Flight.isSurrogate,decide_eq_true h,decide_eq_true hi]
              refine decide_eq_false (by omega)
          · cases Nat.lt_or_ge c 55296 with
            | inl h => refine (normal c (Or.inl h)).symm
            | inr h => refine (normal c (Or.inr (by omega))).symm
        have r : tally ((128+c/64%64).toUInt8::(128+c%64).toUInt8::t) = 0+tally t ∧ clean ((128+c/64%64).toUInt8::(128+c%64).toUInt8::t) = (true && clean t) := ⟨u,v⟩
        simp only [ite_eq_right (by omega : ¬ c ≥ 65536)]
        refine ⟨?_,?_⟩
        · have e := congr (congrArg Nat.add w) r.1
          simp only [Nat.zero_add] at e
          refine e
        · have e := congr (congrArg Bool.and test) r.2
          simp only [Bool.true_and] at e
          refine e
      · simp only [ite_eq_left (by omega : c ≥ 65536),normal c (Or.inr (by omega))]
        refine countOne _ _ 0 2 _ ?_ ?_ (countCont _ _ (countCont _ _ (countCont _ _ nil)))
        · simp only [octet _ (by omega : 240+c/262144 < 256)]; omega
        · simp only [weight,octet _ (by omega : 240+c/262144 < 256),
            ite_eq_right (by omega : ¬ 240+c/262144 < 128),ite_eq_right (by omega : ¬ 240+c/262144 < 192),
            ite_eq_right (by omega : ¬ 240+c/262144 < 240)]

theorem textLaw (a : Row) (valid : Flight.wtf8Ok a = true) :
    tally a = Flight.units a ∧ clean a = Flight.wellFormed a ∧ a.length ≤ 3*tally a := by
  have all : ∀ ps : List Nat, ps.all (fun c => decide (c ≤ 1114111)) = true →
      let b := Flight.concatMap Flight.utf8 ps
      (∀ n, ps.foldl (fun k c => k + (if c ≥ 65536 then 2 else 1)) n = n+tally b) ∧
      clean b = ps.all (fun c => !Flight.isSurrogate c) ∧ b.length ≤ 3*tally b := by
    refine List.rec (motive := fun ps : List Nat => ps.all (fun c => decide (c ≤ 1114111)) = true →
      let b := Flight.concatMap Flight.utf8 ps
      (∀ n, ps.foldl (fun k c => k + (if c ≥ 65536 then 2 else 1)) n = n+tally b) ∧
      clean b = ps.all (fun c => !Flight.isSurrogate c) ∧ b.length ≤ 3*tally b)
      (fun _ => ⟨fun _ => rfl,rfl,Nat.le_refl _⟩) ?_
    refine fun x xs ih h => ?_
    simp only [List.all_cons,Bool.and_eq_true,decide_eq_true_eq] at h
    have ⟨u,v,w⟩ := ih h.2
    have ⟨m,n⟩ := countCp x h.1 (Flight.concatMap Flight.utf8 xs)
    have size : (Flight.utf8 x).length ≤ 3*(if x ≥ 65536 then 2 else 1) := by
      simp only [Flight.utf8]
      split
      · simp; split <;> omega
      · split
        · simp; split <;> omega
        · split <;> simp <;> split <;> omega
    simp only [Flight.concatMap,List.foldl_cons,u,m,n,v,List.all_cons,List.length_append,Nat.add_assoc]
    refine ⟨fun _ => True.intro,True.intro,by omega⟩
  simp only [Flight.wtf8Ok,Bool.and_eq_true,beq_iff_eq] at valid
  have ⟨u,v,w⟩ := all (Flight.cps a) valid.1.1
  have eq := u 0
  simp only [valid.1.2,Nat.zero_add] at eq v w
  refine ⟨eq.symm,v,w⟩

def cmask (op : VRel) (v u : Vec) := vbitmask (vrel op v u)
def c0 : Vec := 0xc0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0
def f0 : Vec := 0xf0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0
def increment (v : Vec) : Word :=
  16 - iun .popcnt (cmask .ltS v c0) + iun .popcnt (cmask .geU v f0)

theorem compareMask (op : VRel) (v u : Vec) :
    (cmask op v u).toNat < 65536 ∧ ∀ j, j < 16 →
      (cmask op v u).toNat.testBit j = vrelLane op (lane v j) (lane u j) := by
  have p := packing 1 (fun j => decide (lane (vrel op v u) j ≥ 128)) 16 (by decide) rfl
  have eq : (cmask op v u).toNat = packed 1 (fun j => decide (lane (vrel op v u) j ≥ 128)) 16 := by
    have b := Nat.lt_trans p.1 (by decide : 2^(1*16) < 2^32)
    have one : 2^1-1 = 1 := rfl
    simp only [cmask,vbitmask,BitVec.toNat_ofNat,packed,one,Nat.one_mul,decide_eq_true_eq] at b ⊢
    refine Nat.mod_eq_of_lt b
  simp only [eq]
  refine ⟨p.1,fun j h => ?_⟩
  have e := p.2 j h
  simp only [Nat.one_mul,Nat.sub_self,Nat.add_zero] at e
  refine Eq.trans e (Eq.trans (highBit _ _) (compareBit _ _ _ _ h))

theorem popTally (k : Nat) (a : Row) (m n : Nat) (size : k ≤ a.length)
    (low : m < 2^k) (high : n < 2^k)
    (bits : ∀ j, j < k → m.testBit j = vrelLane .ltS (Flight.byteAt a j) 192 ∧
                         n.testBit j = vrelLane .geU (Flight.byteAt a j) 240) :
    popNat (16+k) m ≤ k ∧ popNat (16+k) n ≤ k ∧
    tally a + popNat (16+k) m = k + popNat (16+k) n + tally (a.drop k) := by
  refine Nat.rec (motive := fun i => ∀ b : Row, ∀ l r : Nat, i ≤ b.length →
    l < 2^i → r < 2^i → (∀ j, j < i → l.testBit j = vrelLane .ltS (Flight.byteAt b j) 192 ∧
      r.testBit j = vrelLane .geU (Flight.byteAt b j) 240) →
    popNat (16+i) l ≤ i ∧ popNat (16+i) r ≤ i ∧
    tally b + popNat (16+i) l = i + popNat (16+i) r + tally (b.drop i)) ?_ ?_ k a m n size low high bits
  · refine fun b l r _ hl hr _ => ?_
    simp only [Nat.pow_zero] at hl hr
    have zl : l = 0 := by omega
    have zr : r = 0 := by omega
    cases zl; cases zr
    refine ⟨Nat.le_refl _,Nat.le_refl _,(Nat.zero_add _).symm⟩
  · refine fun i ih b l r h hl hr test => ?_
    cases b with
    | nil => cases h
    | cons x xs =>
      simp only [Nat.pow_succ] at hl hr
      have ⟨p,q,e⟩ := ih xs (l/2) (r/2) (Nat.le_of_succ_le_succ h) (by omega) (by omega) (by
        refine fun j hj => ?_
        have z := test (j+1) (Nat.succ_lt_succ hj)
        simp only [Nat.testBit_succ] at z
        refine z)
      have law : ∀ c : Fin 256, weight c.val + (if vrelLane .ltS c.val 192 then 1 else 0) =
          1 + (if vrelLane .geU c.val 240 then 1 else 0) := by decide +kernel
      have first : l.testBit 0 = vrelLane .ltS x.toNat 192 ∧
                   r.testBit 0 = vrelLane .geU x.toNat 240 := test 0 (Nat.succ_pos _)
      have val : ∀ t : Nat, (if t.testBit 0 then 1 else 0) = t%2 := by
        refine fun t => ?_
        simp only [Nat.testBit_zero,decide_eq_true_eq]
        split <;> omega
      have w : weight x.toNat + (if vrelLane .ltS x.toNat 192 then 1 else 0) =
          1 + (if vrelLane .geU x.toNat 240 then 1 else 0) := law ⟨_,x.toBitVec.isLt⟩
      simp only [← first.1,← first.2,val] at w
      have next : ∀ t, popNat (16+(i+1)) t = t%2 + popNat (16+i) (t/2) := by
        refine fun _ => ?_
        refine rfl
      simp only [next,tally,List.drop_succ_cons]
      and_intros <;> omega

theorem vectorTally (v : Vec) (a : Row) (size : 16 ≤ a.length)
    (bytes : ∀ j, j < 16 → lane v j = Flight.byteAt a j) :
    (increment v).toNat ≤ 32 ∧ tally a = (increment v).toNat + tally (a.drop 16) := by
  have const : ∀ j : Fin 16, lane c0 j.val = 192 ∧ lane f0 j.val = 240 := by decide +kernel
  have ⟨lo,l⟩ := compareMask .ltS v c0
  have ⟨hi,r⟩ := compareMask .geU v f0
  have ⟨p,q,e⟩ := popTally 16 a _ _ size lo hi (by
    refine fun j h => ?_
    have z : lane c0 j = 192 ∧ lane f0 j = 240 := const ⟨j,h⟩
    simp only [l j h,r j h,bytes j h,z.1,z.2]
    refine ⟨True.intro,True.intro⟩)
  have sixteen : (16 : Word).toNat = 16 := rfl
  have total : 16+16 = 32 := rfl
  simp only [increment,iun,ipopcnt,BitVec.toNat_add,BitVec.toNat_sub,BitVec.toNat_ofNat,sixteen,total] at *
  and_intros <;> omega

end Quote
