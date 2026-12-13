namespace Quote
open IlkLean.Wasm Lit Next Flat

-- Field B occupies eight bytes. The encoder reads only the low four.
theorem lowOffset (a : Row) (j : Nat) (small : Flight.u64 a j < 2^32) :
    Flight.le a j 4 = Flight.u64 a j := by
  simp only [Flight.u64,Flight.le] at small ⊢
  omega

theorem slice (l : Layout) (mem : Mem) (a : Row) (i : Word)
    (upload : holds mem 65536 a) (domain : Domain l)
    (count : Flight.nodeCount a = (total l).toNat)
    (size : a.length = Flight.heapBase a + Flight.heapBytes a)
    (gap : 65536+a.length ≤ (base l).toNat)
    (more : i.toNat < Flight.nodeCount a)
    (bound : Flight.fieldB a i.toNat + Flight.fieldA a i.toNat ≤ Flight.heapBytes a) :
    tag mem i = byte (Flight.tagOf a i.toNat) ∧
    (field mem i).toNat = Flight.fieldA a i.toNat ∧
    (field mem i).toNat = (Flight.strOf a i.toNat).length ∧
    (source l mem (ptr i)).toNat = 65536+(Flight.heapBase a+Flight.fieldB a i.toNat) ∧
    (source l mem (ptr i)).toNat+(field mem i).toNat ≤ (base l).toNat ∧
    holds mem (source l mem (ptr i)).toNat (Flight.strOf a i.toNat) := by
  have heap : Flight.heapBase a = 16+16*(total l).toNat := by simp only [Flight.heapBase,count]
  have addr := (Flat.index l i domain (by omega)).1
  have atNode : (ptr i).toNat = 65536+(16+16*i.toNat) := by omega
  have tagEq : tag mem i = byte (Flight.tagOf a i.toNat) := by
    simp only [tag,atNode,readBytes,upload (16+16*i.toNat) (by omega),Nat.mul_zero,Nat.add_zero,Flight.tagOf]
    refine rfl
  have loadA : readBytes mem ((ptr i).toNat+4) 4 = Flight.fieldA a i.toNat := by
    have eq : (ptr i).toNat+4 = 65536+(16+16*i.toNat+4) := by omega
    simp only [eq]
    refine readLe mem a upload (16+16*i.toNat+4) 4 (by omega)
  have loadB : readBytes mem ((ptr i).toNat+8) 4 = Flight.fieldB a i.toNat := by
    have eq : (ptr i).toNat+8 = 65536+(16+16*i.toNat+8) := by omega
    simp only [eq]
    refine Eq.trans (readLe mem a upload _ 4 (by omega)) (lowOffset _ _ (by omega : Flight.fieldB a i.toNat < 2^32))
  have len : (field mem i).toNat = Flight.fieldA a i.toNat := by
    simp only [field,loadA,BitVec.toNat_ofNat]
    omega
  have src : (source l mem (ptr i)).toNat = 65536+(Flight.heapBase a+Flight.fieldB a i.toNat) := by
    have x : (65552 : Word).toNat = 65552 := rfl
    have y : (16 : Word).toNat = 16 := rfl
    simp only [source,loadB,BitVec.toNat_add,BitVec.toNat_mul,BitVec.toNat_ofNat,x,y]
    omega
  have sizeEq : (Flight.strOf a i.toNat).length = Flight.fieldA a i.toNat := by
    simp only [Flight.strOf,List.length_take,List.length_drop]
    refine Nat.min_eq_left (by omega)
  refine ⟨tagEq,len,Eq.trans len sizeEq.symm,src,by omega,fun j hj => ?_⟩
  have lt : j < Flight.fieldA a i.toNat := by omega
  have read := upload (Flight.heapBase a+Flight.fieldB a i.toNat+j) (by omega)
  simp only [src,Flight.strOf,Flight.byteAt,List.getD,List.getElem?_take,ite_eq_left lt,
    List.getElem?_drop,Nat.add_assoc] at read ⊢
  refine read

def Root (a : Row) := Flight.WellFormed a ∧ Flight.nodeCount a = 1 ∧ Flight.tagOf a 0 = 4

theorem rootFacts (a : Row) (ok : Root a) :
    Flight.u32 a 0 = Flight.magic ∧ Flight.heapBytes a < 2^31 ∧
    a.length = 32+Flight.heapBytes a ∧
    Flight.fieldB a 0 + Flight.fieldA a 0 ≤ Flight.heapBytes a ∧
    Flight.wtf8Ok (Flight.strOf a 0) = true := by
  have ⟨wf,count,kind⟩ := ok
  simp only [Flight.WellFormed,Flight.wellFormedArena,Bool.and_eq_true_iff,
    beq_iff_eq,decide_eq_true_eq,Flight.heapBase,count] at wf
  have ⟨⟨⟨⟨⟨⟨⟨_,magic⟩,_⟩,_⟩,_⟩,small⟩,size⟩,shape⟩ := wf
  have good : Flight.nodeOk a 0 = true := by
    cases h : Flight.nodeOk a 0 with
    | true => refine rfl
    | false =>
      simp [Flight.shapeGo,count,h] at shape
  have spec : (Flight.padOf a 0 == 0 && (decide (Flight.fieldB a 0 + Flight.fieldA a 0 ≤ Flight.heapBytes a)
      && decide (Flight.fieldB a 0 < 2^32) && Flight.wtf8Ok (Flight.strOf a 0))) = true := by
    simp only [Flight.nodeOk,kind] at good
    refine good
  simp only [Bool.and_eq_true_iff,decide_eq_true_eq] at spec
  refine ⟨magic,small,size,spec.2.1.1,spec.2.2⟩

end Quote
