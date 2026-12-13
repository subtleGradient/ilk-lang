namespace Quote
open IlkLean.Wasm Lit Next Flat

-- Both walks recover the ID from the arena prefix, independently of
-- buffer position, the most recent yield, and shared heap offsets.
abbrev countedText (a : Row) (i : Nat) :=
  Flight.tagOf a i == Flight.tString && Flight.isTextRow (Flight.strOf a i)

def prior (a : Row) : Nat → Nat
  | 0 => 0
  | i+1 => if countedText a i then prior a i + 1 else prior a i

theorem priorBound (a : Row) (i : Nat) : prior a i ≤ i := by
  refine Nat.rec (motive := fun j => prior a j ≤ j) (Nat.le_refl 0) ?_ i
  refine fun j h => ?_
  simp only [prior]
  cases countedText a j <;> simp <;> omega

def StringNode (a : Row) (i : Nat) :=
  Flight.tagOf a i = 4 ∧ Flight.fieldB a i + Flight.fieldA a i ≤ Flight.heapBytes a ∧
    Flight.wtf8Ok (Flight.strOf a i) = true

def Member (a : Row) (i : Nat) :=
  StringNode a i ∨ ∃ k : Key, Flight.tagOf a i = (pick k).1.toNat

def Members (a : Row) : Nat → Nat → Prop
  | _, 0 => True
  | i, n+1 => Member a i ∧ Members a (i+1) n

def Mixed (a : Row) (n : Nat) :=
  Flight.WellFormed a ∧ Flight.u32 a 0 = Flight.magic ∧ Flight.nodeCount a = n+1 ∧
  a.length = Flight.heapBase a + Flight.heapBytes a ∧ Flight.tagOf a 0 = 5 ∧
  Flight.fieldA a 0 = n ∧ Members a 1 n

def fragment (a : Row) (i : Nat) : Row :=
  if countedText a i then rowHeader a i (prior a i) ++ (44 :: Flight.strOf a i) else []

def rowsFrom (a : Row) : Nat → Nat → Row
  | _, 0 => []
  | i, n+1 => fragment a i ++ rowsFrom a (i+1) n

def tokenAt (a : Row) (i : Nat) := (Flight.scalar a i (prior a i)).1
def bracketBytes (n : Nat) : Row := if n = 0 then [93] else []
def valuesFrom (a : Row) : Nat → Nat → Bool → Row
  | _, 0, _ => []
  | i, n+1, fst => (sep fst ++ tokenAt a i ++ bracketBytes n) ++ valuesFrom a (i+1) n false

theorem idPair (a : Row) (i : Nat) (kind : Flight.tagOf a i = 4)
    (yes : Flight.isTextRow (Flight.strOf a i) = true) :
    prior a (i+1) = prior a i+1 ∧
    fragment a i = rowHeader a i (prior a i) ++ (44 :: Flight.strOf a i) ∧
    Flight.scalar a i (prior a i) =
      (IlkLean.Linux.ascii "\"$" ++ Flight.hex (prior a (i+1)) ++ IlkLean.Linux.ascii "\"",prior a (i+1)) := by
  have test : countedText a i = true := by simp only [countedText,kind,yes]; refine rfl
  simp only [prior,fragment,ite_eq_left test]
  refine ⟨True.intro,True.intro,referenceLaw a i _ kind yes⟩

theorem memberStep (a : Row) (i : Nat) (h : Member a i) :
    (Flight.scalar a i (prior a i)).2 = prior a (i+1) ∧
    (Flight.tagOf a i == Flight.tKey) = false ∧ (Flight.tagOf a i == Flight.tArray) = false ∧
    (Flight.tagOf a i == Flight.tObject) = false := by
  cases h with
  | inl str =>
    refine ⟨?_,by simp only [str.1]; refine rfl,by simp only [str.1]; refine rfl,by simp only [str.1]; refine rfl⟩
    cases test : Flight.isTextRow (Flight.strOf a i) with
    | true => simp only [(idPair a i str.1 test).2.2]
    | false =>
      simp only [Flight.scalar,prior,countedText,str.1,test,Bool.and_false]
      cases (Flight.strOf a i).head? == some 36 <;> refine rfl
  | inr lit =>
    have ⟨k,kind⟩ := lit
    have tests := literalTests k
    simp only [scalar a i _ k kind,prior,countedText,kind,tests.1,Bool.false_and]
    refine ⟨rfl,tests.2⟩

theorem rowsLaw (a : Row) (i n : Nat) (endAt : i+n = Flight.nodeCount a) :
    Flight.textRowsGo a n i (prior a i) = rowsFrom a i n := by
  refine Nat.rec (motive := fun k => ∀ j, j+k = Flight.nodeCount a →
    Flight.textRowsGo a k j (prior a j) = rowsFrom a j k) (fun _ _ => rfl) ?_ n i endAt
  refine fun k ih j len => ?_
  have tail := ih (j+1) (by omega)
  have more : ¬ j ≥ Flight.nodeCount a := by omega
  simp only [Flight.textRowsGo,ite_eq_right more,rowsFrom,fragment,countedText] at ⊢
  simp only [prior,countedText] at tail
  cases Decidable.em ((Flight.tagOf a j == Flight.tString && Flight.isTextRow (Flight.strOf a j)) = true) with
  | inr test =>
    simp only [ite_eq_right test,List.nil_append] at tail ⊢
    refine tail
  | inl test =>
    simp only [ite_eq_left test] at tail
    simp only [ite_eq_left test,rowHeader,List.append_assoc,tail]
    refine rfl

theorem valuesLaw (a : Row) (i n : Nat) (fst : Bool) (endAt : i+n = Flight.nodeCount a)
    (tags : Members a i n) :
    Flight.modelGo a n i [(5,n,fst)] (prior a i) = valuesFrom a i n fst := by
  refine Nat.rec (motive := fun k => ∀ j b, j+k = Flight.nodeCount a → Members a j k →
    Flight.modelGo a k j [(5,k,b)] (prior a j) = valuesFrom a j k b)
    (fun _ _ _ _ => rfl) ?_ n i fst endAt tags
  refine fun k ih j b len src => ?_
  have ⟨id,key,arr,obj⟩ := memberStep a j src.1
  have tail := ih (j+1) false (by omega) src.2
  have more : ¬ j ≥ Flight.nodeCount a := by omega
  have same : (5 == Flight.tArray) = true := rfl
  simp only [Flight.modelGo,ite_eq_right more,key,arr,obj,same,Bool.false_or,Bool.false_and,
    Bool.false_eq_true,ite_false,ite_true,Flight.complete,valuesFrom,tokenAt,sep,bracketBytes,id]
  cases k with
  | zero => refine rfl
  | succ k =>
    have big : ¬ k.succ+1 ≤ 1 := by omega
    simp only [ite_eq_right big,ite_eq_right (Nat.succ_ne_zero k),Nat.succ_sub_one,tail]

theorem mixedLaw (a : Row) (n : Nat) (ok : Mixed a (n+1)) :
    Flight.encode a = rowsFrom a 0 (n+1+1) ++ ([48,58,91] ++ valuesFrom a 1 (n+1) true ++ [10]) := by
  have ⟨_,_,count,_,root,size,tags⟩ := ok
  have rows : Flight.textRows a = rowsFrom a 0 (n+1+1) := by
    simp only [Flight.textRows,count]
    refine rowsLaw a 0 _ (by omega)
  have start : prior a 1 = 0 := by simp only [prior,countedText,root]; refine rfl
  have body := valuesLaw a 1 (n+1) true (by omega) tags
  simp only [start] at body
  have key : (5 == Flight.tKey) = false := rfl
  have arr : (5 == Flight.tArray) = true := rfl
  have model : Flight.modelGo a (Flight.nodeCount a) 0 [] 0 = [91] ++ valuesFrom a 1 (n+1) true := by
    have step : ∀ k : Nat, Flight.modelGo a (k+1) 0 [] 0 =
        [91] ++ Flight.modelGo a k 1 [(5,n+1,true)] 0 := by
      refine fun k => ?_
      have more : ¬ 0 ≥ Flight.nodeCount a := by omega
      simp only [Flight.modelGo,ite_eq_right more,root,key,arr,size,Bool.true_or,decide_eq_true (Nat.succ_pos n),
        Bool.true_and,ite_true,Bool.false_eq_true,ite_false]
      refine rfl
    simp only [count,step,body]
  simp only [Flight.encode,rows,model,List.append_assoc]
  refine rfl

end Quote
