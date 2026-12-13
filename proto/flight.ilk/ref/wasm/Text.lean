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

def classifier := Resume.code ⟨[],[unused,{ text with body := textBody },fn],65536⟩ unused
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

end Quote
