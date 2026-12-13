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

def readyRoot (l : Layout) (a : Row) :=
  Domain l ∧ total l = 1 ∧ modelId l = 0 ∧ 65536+a.length ≤ (base l).toNat ∧
  (cap l).toNat+16 = l.1*65536

theorem afterRoot (l : Layout) (a : Row) (goal : Nat) (ok : readyRoot l a)
    (fit : goal ≤ 2^32) :
    let v := layoutAfter l goal
    readyRoot v a ∧ base v = base l ∧ goal ≤ v.1*65536 := by
  have ⟨dom,n,id,gap,limit⟩ := ok
  have ⟨lo,max,small,start,cache,positive⟩ := dom
  cases Decidable.em (goal ≤ (cap l).toNat) with
  | inl hit =>
    simp only [layoutAfter,ite_eq_left hit]
    refine ⟨ok,True.intro,by omega⟩
  | inr miss =>
    have ⟨lower,_,upper⟩ := rounded goal fit
    have h : 2 ≤ nextPages l goal ∧ nextPages l goal ≤ 65536 ∧ goal ≤ nextPages l goal*65536 := by
      cases Decidable.em (goal ≤ l.1*65536) with
      | inl yes => simp only [nextPages,ite_eq_left yes]; refine ⟨lo,max,yes⟩
      | inr no => simp only [nextPages,ite_eq_right no]; refine ⟨by omega,upper,lower⟩
    have c := cachedNat (nextPages l goal) (Nat.lt_of_lt_of_le (by decide : 0 < 2) h.1) h.2.1
    simp only [layoutAfter,ite_eq_right miss]
    refine ⟨⟨⟨h.1,h.2.1,small,start,Nat.le_trans (Nat.le_add_right _ _) (Nat.le_of_eq c),positive⟩,
      n,id,gap,c⟩,rfl,h.2.2⟩

theorem rootSlice (l : Layout) (a : Row) (mem : Mem) (ok : Root a) (ready : readyRoot l a)
    (upload : holds mem 65536 a) :
    tag mem 0 = 4 ∧ (field mem 0).toNat = Flight.fieldA a 0 ∧
    (field mem 0).toNat = (Flight.strOf a 0).length ∧
    (source l mem 65552).toNat+(field mem 0).toNat ≤ (base l).toNat ∧
    holds mem (source l mem 65552).toNat (Flight.strOf a 0) := by
  have ⟨_,_,size,bound,_⟩ := rootFacts a ok
  have count := ok.2.1
  have ⟨kind,first,len,_,before,read⟩ := slice l mem a 0 upload ready.1
    (by simp only [count,ready.2.1]; refine rfl)
    (by simp only [Flight.heapBase,count]; refine size) ready.2.2.2.1
    (by simp only [count]; decide) bound
  have z : (0 : Word).toNat = 0 := rfl
  simp only [z,ok.2.2] at kind
  refine ⟨kind,first,len,before,read⟩

theorem rootLaw (a : Row) (ok : Root a) :
    Flight.encode a = Flight.textRows a ++ (([48,58] ++ (Flight.scalar a 0 0).1) ++ [10]) := by
  have model : Flight.modelGo a (Flight.nodeCount a) 0 [] 0 = (Flight.scalar a 0 0).1 := by
    have no : (4 == Flight.tKey) = false := rfl
    have arr : (4 == Flight.tArray) = false := rfl
    have obj : (4 == Flight.tObject) = false := rfl
    simp only [ok.2.1,Flight.modelGo,ok.2.2,no,arr,obj,Bool.false_or,Bool.false_and,
      Flight.complete,List.nil_append,List.append_nil]
    refine rfl
  simp only [Flight.encode,model,List.append_assoc]
  refine rfl

-- Both the cut and fall-through paths carry global 6 through the final
-- newline. The host may read the preceding piece before it is overwritten.
theorem rootEnd (l : Layout) (mem : Mem) (saved pos : Word) (t : Tail) (bs : Row)
    (dom : Domain l) (n : total l = 1) (acc : Acc l mem pos bs)
    (room : pos.toNat+2 ≤ l.1*65536) :
    Pending encoder l (atPC (world l mem saved 0) pos 1 t 348) (bs ++ [10]) := by
  have low := acc.1
  have le : (base l).toNat ≤ pos.toNat := by omega
  have max := dom.2.1
  have ⟨s,link⟩ := cut rest unused l mem saved 0 pos 1 t le dom.2.2.2.2.2 (by omega)
  have path : Steps (Resume.code rest unused) 5 (atPC (world l mem saved 0) pos 1 t 348)
      (Flat.check l mem saved 0 pos 1 t) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [encoder,Resume.binding]
  refine precede path (collectCut rest unused l mem saved 0 pos 1 t s bs [10] acc link ?_)
  have endAt : ∀ (x p : Word) (u : Tail), (base l).toNat ≤ p.toNat → p.toNat+2 ≤ l.1*65536 →
      Collect (Resume.code rest unused) l (again l mem x 0 p 1 u) [10] := by
    refine fun x p u lo hi a pre => ?_
    have fin := finish rest unused l mem x p u dom ⟨lo,by omega⟩ (by omega)
    simp only [n] at fin
    refine collectFinish rest unused l mem p _ a pre fin
  cases Decidable.em (pos.toNat-(base l).toNat < (chunk l).toNat) with
  | inl h =>
    simp only [Flat.boundary,ite_eq_left h] at link
    refine link.1.symm ▸ endAt saved pos t le room
  | inr h =>
    simp only [Flat.boundary,ite_eq_right h] at link
    refine link.1.symm ▸ endAt 1 (base l) zeroes (Nat.le_refl _) (by omega)

def counted (l : Layout) (id : Word) : Layout :=
  (l.1,total l,base l,cap l,chunk l,arenaSize l,id)

theorem valueEnd (l : Layout) (mem out : Mem) (saved pos q id : Word) (t : Tail) (pre value : Row)
    (dom : Domain l) (n : total l = 1) (acc : Acc l mem pos pre)
    (span : Span out pos.toNat q.toNat value)
    (keep : ∀ x, x < pos.toNat → out x = mem x)
    (room : q.toNat+2 ≤ l.1*65536) :
    Pending encoder l (atPC (textWorld l out saved 1 id 0) q 1 t 348) ((pre ++ value) ++ [10]) := by
  have prefixSpan := transfer acc (new := out) (fun j _ h => keep j h)
  refine rootEnd (counted l id) out saved q t _ dom n (joinSpan prefixSpan span) room

theorem modelValue (l : Layout) (mem : Mem) (saved pos : Word) (t : Tail) (a pre : Row)
    (ok : Root a) (ready : readyRoot l a) (upload : holds mem 65536 a) (tab : tables mem)
    (acc : Acc l mem pos pre) (fit : pos.toNat+Flight.fieldA a 0*6+120 ≤ 2^32) :
    Pending encoder l (again l mem saved 0 pos 0 t) ((pre ++ (Flight.scalar a 0 0).1) ++ [10]) :=
  let len := field mem 0
  let goal := pos.toNat+len.toNat*6+120
  let v := layoutAfter l goal
  by
    have ⟨kind,first,size,before,read⟩ := rootSlice l a mem ok ready upload
    have ⟨dom,n,id,gap,_⟩ := ready
    have pages := dom.1
    have valid := (rootFacts a ok).2.2.2.2
    have hi := dom.2.1
    have cache := dom.2.2.2.2.1
    have node : (65552 : Word).toNat+12 ≤ l.1*65536 := by
      have x : (65552 : Word).toNat = 65552 := rfl
      omega
    have load := Flat.fetch rest unused l mem saved pos 0 t 0 4 (by simp only [n]; decide)
      (Nat.le_trans (by decide : (ptr 0).toNat+8 ≤ (65552 : Word).toNat+12) node) kind
    have enter : Steps encoder 20 (again l mem saved 0 pos 0 t)
        (atPC (world l mem saved 0) pos 1 (stringLocals 65552 4 len t) 137) := by
      simp only [encoder,Resume.binding]
      refine load
    have low := acc.1
    have basePos : 512 ≤ pos.toNat := by omega
    have src : (source l mem 65552).toNat+len.toNat ≤ pos.toNat :=
      Nat.le_trans before (by omega)
    have fits : pos.toNat+len.toNat*6+120 ≤ 2^32 := by simp only [len,first]; refine fit
    have after := afterRoot l a goal ready fits
    have good : readyRoot v a := after.1
    have same : base v = base l := after.2.1
    have space : pos.toNat+len.toNat*6+120 ≤ v.1*65536 := after.2.2
    have old : Acc v mem pos pre := by simp only [Flat.Acc,same]; refine acc
    have start : world l mem saved 0 = textWorld l mem saved 1 0 0 := by
      simp only [world,id]; refine rfl
    refine precede enter ?_
    cases text : Flight.isTextRow (Flight.strOf a 0) with
    | true =>
      have ⟨_,_,out,q,path,piece,_,bound⟩ := (reserveReference l mem saved 0 pos 1 65552 len t a 0
        ok.2.2 valid text size node src read (by decide) tab basePos hi cache fits).1
      simp only [start]
      have tail := valueEnd v mem out saved pos q (0+1) (65552,4,len,source v mem 65552,t.2.2.2.2)
        pre (Flight.scalar a 0 0).1 good.1 good.2.1 old piece.1
        (by refine fun x h => ?_; refine piece.2.1 x (Or.inl h)) (by omega)
      simp only [Pending,Streams,same] at tail
      refine precede path tail
    | false =>
      have ⟨_,_,out,q,path,span,room,frame,_⟩ := inlineWtf l mem saved pos 1 65552 len t a
        ok.2.2 valid read size text node src hi cache tab basePos fits
      have exit : Steps encoder 3
          { suspended (world v mem saved 0) pos 1 65552 len (source l mem 65552) t with
            mem := out,stack := [.i32 q] }
          (atPC (world v out saved 0) q 1 (65552,4,len,source l mem 65552,t.2.2.2.2) 348) := by
        simp only [encoder,Resume.binding]
        refine quiet _ _ _ _ ?_
        refine fun f log => ?_
        refine rfl
      have tail := valueEnd v mem out saved pos q (modelId v) (65552,4,len,source l mem 65552,t.2.2.2.2)
        pre (Flight.scalar a 0 0).1 good.1 good.2.1 old span
        (by refine fun x h => ?_; refine frame x (Or.inl h)) room
      simp only [Pending,Streams,same] at tail
      refine precede path (precede exit tail)

end Quote
