-- Connect the flat walk to the draft law and the host's sequence of reads.
namespace Flat
open IlkLean.Wasm Lit Next
abbrev Row := IlkLean.Linux.Bytes

def Tags (a : Row) : Nat → List Key → Prop
  | _, [] => True
  | i, k :: ks => Flight.tagOf a i = (pick k).1.toNat ∧ Tags a (i+1) ks

def Canonical (a : Row) (ks : List Key) :=
  Flight.WellFormed a ∧ a.length = 16 + 16 * (ks.length+1) ∧
  Flight.u32 a 0 = Flight.magic ∧ Flight.nodeCount a = ks.length+1 ∧
  Flight.heapBytes a = 0 ∧ Flight.tagOf a 0 = 5 ∧ Flight.fieldA a 0 = ks.length ∧ Tags a 1 ks

def sep (fst : Bool) : Row := if fst then [] else [44]
def closingBytes (ks : List Key) : Row := if ks.length = 0 then [93] else []
def suffix : List Key → Bool → Row
  | [], _ => []
  | k :: ks, fst => sep fst ++ bytesFor k ++ closingBytes ks ++ suffix ks false

def json (ks : List Key) : Row :=
  if ks.length = 0 then [91,93] else [91] ++ suffix ks true

theorem literalTests (k : Key) :
    ((pick k).1.toNat == Flight.tString) = false ∧
    ((pick k).1.toNat == Flight.tKey) = false ∧
    ((pick k).1.toNat == Flight.tArray) = false ∧
    ((pick k).1.toNat == Flight.tObject) = false := by
  cases k with
  | mk x y => cases x <;> cases y <;> decide +kernel

theorem lawTail (a : Row) (ks : List Key) (i : Nat) (fst : Bool)
    (count : i + ks.length = Flight.nodeCount a) (tags : Tags a i ks) :
    Flight.textRowsGo a ks.length i 0 = [] ∧
    Flight.modelGo a ks.length i [(5,ks.length,fst)] 0 = suffix ks fst := by
  refine List.rec (motive := fun xs => ∀ j fst, j + xs.length = Flight.nodeCount a →
    Tags a j xs → Flight.textRowsGo a xs.length j 0 = [] ∧
    Flight.modelGo a xs.length j [(5,xs.length,fst)] 0 = suffix xs fst)
    (fun _ _ _ _ => ⟨rfl,rfl⟩) ?_ ks i fst count tags
  refine fun k xs ih j fst sz src => ?_
  have ⟨value,rest⟩ := src
  simp only [List.length_cons] at sz
  have more : ¬ j ≥ Flight.nodeCount a := by omega
  have ⟨text,body⟩ := ih (j+1) false (by omega) rest
  have ⟨str,key,arr,obj⟩ := literalTests k
  have same : (5 == Flight.tArray) = true := rfl
  refine ⟨?_,?_⟩
  · simp only [List.length_cons,Flight.textRowsGo,ite_eq_right more,value,str,Bool.false_and,
      Bool.false_eq_true,ite_false,text]
  · simp only [suffix,List.length_cons,Flight.modelGo,ite_eq_right more,scalar a j 0 k value,
      value,key,arr,obj,same,Bool.false_or,Bool.false_and,Bool.false_eq_true,ite_false,ite_true,
      Flight.complete,sep,closingBytes]
    cases xs with
    | nil => refine rfl
    | cons h t =>
      have big : ¬ (h :: t).length + 1 ≤ 1 := by simp only [List.length_cons]; omega
      have nz : (h :: t).length ≠ 0 := Nat.succ_ne_zero _
      simp only [ite_eq_right big,ite_eq_right nz,Nat.add_sub_cancel,body]

theorem law (a : Row) (ks : List Key) (ok : Canonical a ks) :
    Flight.encode a = [48,58] ++ json ks ++ [10] := by
  have ⟨_,_,_,count,_,root,size,tags⟩ := ok
  have ⟨text,body⟩ := lawTail a ks 1 true (by omega) tags
  have more : ¬ 0 ≥ Flight.nodeCount a := by omega
  have key : (5 == Flight.tKey) = false := rfl
  have str : (5 == Flight.tString) = false := rfl
  have arr : (5 == Flight.tArray) = true := rfl
  have emptyVal : Flight.scalar a 0 0 = ([91,93],0) := by
    simp only [Flight.scalar,root]
    refine rfl
  simp only [Flight.encode,Flight.textRows,count,Flight.textRowsGo,Flight.modelGo,
    ite_eq_right more,root,str,key,arr,size,Bool.false_and,Bool.true_or,Bool.true_and,
    Bool.false_eq_true,ite_false,ite_true,text,emptyVal,json]
  cases ks with
  | nil => refine rfl
  | cons h t =>
    have pos : 0 < (h :: t).length := Nat.succ_pos _
    have nz : (h :: t).length ≠ 0 := Nat.succ_ne_zero _
    simp only [decide_eq_true pos,ite_true,ite_eq_right nz,body]
    refine rfl

end Flat
