namespace Quote
open IlkLean.Wasm Lit Next Flat

-- Field B occupies eight bytes. The encoder reads only the low four.
theorem lowOffset (a : Row) (j : Nat) (small : Flight.u64 a j < 2^32) :
    Flight.le a j 4 = Flight.u64 a j := by
  simp only [Flight.u64,Flight.le] at small ⊢
  omega

theorem nodeHeader (l : Layout) (mem : Mem) (a : Row) (i : Word)
    (upload : holds mem 65536 a) (domain : Domain l)
    (count : Flight.nodeCount a = (total l).toNat)
    (size : a.length = Flight.heapBase a + Flight.heapBytes a)
    (gap : 65536+a.length ≤ (base l).toNat)
    (more : i.toNat < Flight.nodeCount a) :
    (ptr i).toNat+12 ≤ (base l).toNat ∧ (i+1).toNat = i.toNat+1 ∧
    tag mem i = byte (Flight.tagOf a i.toNat) ∧
    readBytes mem ((ptr i).toNat+4) 4 = Flight.fieldA a i.toNat := by
  have heap : Flight.heapBase a = 16+16*(total l).toNat := by simp only [Flight.heapBase,count]
  have ⟨addr,_,inc⟩ := Flat.index l i domain (by omega)
  have atNode : (ptr i).toNat = 65536+(16+16*i.toNat) := by omega
  have tagEq : tag mem i = byte (Flight.tagOf a i.toNat) := by
    simp only [tag,atNode,readBytes,upload (16+16*i.toNat) (by omega),Nat.mul_zero,Nat.add_zero,Flight.tagOf]
    refine rfl
  have loadA : readBytes mem ((ptr i).toNat+4) 4 = Flight.fieldA a i.toNat := by
    have eq : (ptr i).toNat+4 = 65536+(16+16*i.toNat+4) := by omega
    simp only [eq]
    refine readLe mem a upload (16+16*i.toNat+4) 4 (by omega)
  refine ⟨by omega,inc,tagEq,loadA⟩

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
  have ⟨_,_,tagEq,loadA⟩ := nodeHeader l mem a i upload domain count size gap more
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

theorem resizeEq (l : Layout) (goal : Nat) (valid : (cap l).toNat ≤ l.1*65536) :
    layoutAfter l goal = resizeTo l goal := by
  cases Decidable.em (goal ≤ (cap l).toNat) with
  | inl h =>
    simp only [layoutAfter,resizeTo,nextPages,ite_eq_left h,ite_eq_left (Nat.le_trans h valid)]
    refine rfl
  | inr h => simp only [layoutAfter,resizeTo,ite_eq_right h]

theorem afterRoot (l : Layout) (a : Row) (goal : Nat) (ok : readyRoot l a)
    (fit : goal ≤ 2^32) :
    let v := layoutAfter l goal
    readyRoot v a ∧ base v = base l ∧ goal ≤ v.1*65536 := by
  have ⟨dom,n,id,gap,limit⟩ := ok
  have ⟨post,space,_,cache⟩ := resizeBounds l goal dom fit
  simp only [resizeEq l goal dom.2.2.2.2.1]
  refine ⟨⟨post,n,id,gap,cache limit⟩,rfl,space⟩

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
        (by refine fun x h => ?_; refine frame x (Or.inl h))
        (Nat.le_trans (Nat.add_le_add_left (by decide : 2 ≤ 65) _) room)
      simp only [Pending,Streams,same] at tail
      refine precede path (precede exit tail)

def scanCursor (l : Layout) (mem : Mem) (saved id pos i : Word) (t : Tail) (pc : Nat)
    (st : List Val := []) :=
  atPC (textWorld l mem saved 0 id 0) pos i t pc Resume.scanLabels st

def scanRoot (l : Layout) (mem : Mem) (saved id pos : Word) (t : Tail) (pc : Nat)
    (st : List Val := []) := scanCursor l mem saved id pos 1 t pc st

def modelBytes (a : Row) := ([48,58] ++ (Flight.scalar a 0 0).1) ++ [10]

theorem preserveUpload (a : Row) (mem out : Mem) (p n : Nat) (upload : holds mem 65536 a)
    (gap : 65536+a.length ≤ p) (keep : FrameOK mem out p n) : holds out 65536 a := by
  refine fun j h => ?_
  simp only [keep (65536+j) (Or.inl (by omega))]
  refine upload j h

-- PC 94 reserves the model prefix. Only the single-root caller below
-- relies on enough cached room after its one possible text row.
theorem switchRoute (l : Layout) (mem : Mem) (saved id pos : Word) (t : Tail)
    (dom : Domain l) (reset : modelId l = 0) (fit : pos.toNat+18 ≤ 2^32) :
    ∃ fuel, Steps encoder fuel (scanCursor l mem saved id pos (total l) t 9)
      (again (resizeTo l (pos.toNat+18)) (writeBytes mem pos.toNat 2 14896) saved 0 (pos+2) 0 t) [⟨pos.toNat,2⟩] ∧
      ∀ a len, alignedBase a ≤ pos.toNat → pos.toNat+2 ≤ alignedBase a+len →
        PermPrefix encoder a len fuel (scanCursor l mem saved id pos (total l) t 9) :=
  let v := resizeTo l (pos.toNat+18)
  let post := textWorld v mem saved 0 id 0
  let s := textWorld l mem saved 0 id 0
  let fr : Frame := ⟨5,97,.i32 pos :: .i32 (total l) :: locals t,[⟨111,0,0⟩],0,1⟩
  let M := Resume.code rest unused
  let out := writeBytes mem pos.toNat 2 14896
  by
    have max := dom.2.1
    have valid := dom.2.2.2.2.1
    have a1 : Clean M 3 (scanCursor l mem saved id pos (total l) t 9)
        (scanCursor l mem saved id pos (total l) t 12 [.i32 (boolI32 (decide ((total l).toNat ≥ (total l).toNat)))]) := by
      refine cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_true (Nat.le_refl (total l).toNat)] at a1
    have a2 : Clean M 15 (scanCursor l mem saved id pos (total l) t 12 [.i32 1])
        (ensuring (env s (cap l) 0) fr pos 2 11 0
          [.i32 (boolI32 (irel .leU (wanted pos 2) ((cap l).setWidth 64)))]) := by
      refine cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
      refine fun f log => ?_
      refine rfl
    have plan := (ensureRoute rest unused s fr pos (cap l) 0 2 max valid fit).1
    have goal : pos.toNat+(2 : Wide).toNat+16 = pos.toNat+18 := rfl
    have eq := (streamAfter l mem saved 0 id 0 (pos.toNat+18)).1
    simp only [resizeEq l _ valid] at eq
    simp only [goal,s,eq] at plan
    have space : pos.toNat+18 ≤ v.1*65536 := (resizeBounds l _ dom fit).2.1
    have a3 : Clean M 2 { post with frames := [fr] }
        (atPC post pos (total l) t 99 [⟨111,0,0⟩] [.i32 14896,.i32 pos]) := by
      refine cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
      refine fun f log => ?_
      refine rfl
    have store : step M (atPC post pos (total l) t 99 [⟨111,0,0⟩] [.i32 14896,.i32 pos]) =
        if inBounds post pos.toNat 2 then Outcome.next
          (atPC { post with mem := out } pos (total l) t 100 [⟨111,0,0⟩]) [⟨pos.toNat,2⟩]
        else .trap "out of bounds store" := rfl
    have safe : inBounds post pos.toNat 2 = true := decide_eq_true (by omega : pos.toNat+2 ≤ v.1*65536)
    have switch : Clean M 17 (atPC { post with mem := out } pos (total l) t 100 [⟨111,0,0⟩])
        (again v out saved 0 (pos+2) 0 t) := by
      simp only [again,world,show modelId v = 0 from reset]
      refine cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_
      refine fun f log => ?_
      refine rfl
    have front := cleanChain (cleanChain (cleanChain a1 a2) plan) a3
    have write := single (Eq.trans store (ite_eq_left safe))
    simp only [encoder,Resume.binding]
    refine ⟨_,chain front.1 (chain write switch.1),fun a len lo hi => ?_⟩
    have allowed : (frameBytes pos.toNat 2 || inside (alignedBase a) (alignedBase a+len) pos.toNat 2) = true := by
      simp only [inside,decide_eq_true (And.intro lo hi),Bool.or_true]
    refine (joinRoute (a := a) (len := len) ⟨front.1,front.2 a len⟩
      (joinRoute ⟨write,clearPrefix (n := 1) allowed⟩ ⟨switch.1,switch.2 a len⟩)).2

theorem switchModel (l : Layout) (mem : Mem) (saved id pos : Word) (t : Tail)
    (dom : Domain l) (reset : modelId l = 0) (fit : pos.toNat+18 ≤ 2^32) :
    ∃ fuel, Steps encoder fuel (scanCursor l mem saved id pos (total l) t 9)
      (again (resizeTo l (pos.toNat+18)) (writeBytes mem pos.toNat 2 14896) saved 0 (pos+2) 0 t) [⟨pos.toNat,2⟩] := by
  have ⟨fuel,path,_⟩ := switchRoute l mem saved id pos t dom reset fit
  refine ⟨fuel,path⟩

theorem toModel (l : Layout) (mem : Mem) (saved id pos : Word) (t : Tail) (a pre : Row)
    (ok : Root a) (ready : readyRoot l a) (upload : holds mem 65536 a) (tab : tables mem)
    (acc : Acc l mem pos pre) (hit : pos.toNat+18 ≤ (cap l).toNat)
    (fit : pos.toNat+Flight.fieldA a 0*6+122 ≤ 2^32) :
    Pending encoder l (scanRoot l mem saved id pos t 9) (pre ++ modelBytes a) :=
  let out := writeBytes mem pos.toNat 2 14896
  by
    have ⟨dom,n,reset,gap,_⟩ := ready
    have ⟨_,path⟩ := switchModel l mem saved id pos t dom reset (by omega)
    have same : resizeTo l (pos.toNat+18) = l := by
      simp only [← resizeEq l _ dom.2.2.2.2.1,layoutAfter,ite_eq_left hit]
    simp only [same] at path
    simp only [n,encoder,Resume.binding] at path
    have prefixPiece := pairPiece mem pos.toNat 14896 48 58 rfl rfl
    have low := acc.1
    have old := transfer acc (new := out)
      (by refine fun x _ lt => ?_; refine prefixPiece.2.1 x (Or.inl lt))
    have two : (2 : Word).toNat = 2 := rfl
    have add : (pos+2).toNat = pos.toNat+2 := by simp only [BitVec.toNat_add,two]; omega
    have buffered : Acc l out (pos+2) (pre ++ [48,58]) := by
      simp only [Flat.Acc,add]
      refine joinSpan old prefixPiece.1
    have tail := modelValue l out saved (pos+2) t a _ ok ready
      (preserveUpload a mem out _ _ upload (by omega : 65536+a.length ≤ pos.toNat) prefixPiece.2.1)
      (keepDigits prefixPiece (by omega) tab) buffered (by omega)
    simp only [modelBytes,List.append_assoc,encoder,Resume.binding] at tail ⊢
    refine precede path tail

-- A scan yield saves the next node index, not the row ID. Global 6
-- survives both the out read and the next invocation at any scan index.
theorem scanResume (l : Layout) (mem : Mem) (old id pos i : Word) (t : Tail) (pre bs : Row)
    (acc : Acc l mem pos pre) (posChunk : 0 < (chunk l).toNat) (room : pos.toNat ≤ l.1*65536)
    (tail : Pending encoder l (scanCursor l mem old id pos i t 9) (pre ++ bs))
    (resumed : Pending encoder l (scanCursor l mem i id (base l) i zeroes 9) bs) :
    Pending encoder l (scanCursor l mem old id pos i t 80) (pre ++ bs) :=
  let M := Resume.code rest unused
  let saved := textWorld l mem i 0 id 0
  by
    have low := acc.1
    have diff : (pos-base l).toNat = pos.toNat-(base l).toNat := by
      simp only [BitVec.toNat_sub]
      omega
    have test : Steps M 5 (scanCursor l mem old id pos i t 80)
        (scanCursor l mem old id pos i t 85 [.i32 (boolI32 (decide ((pos-base l).toNat < (chunk l).toNat)))]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [encoder,Resume.binding]
    refine precede test ?_
    cases Decidable.em ((pos-base l).toNat < (chunk l).toNat) with
    | inl h =>
      simp only [decide_eq_true h]
      have loop : Steps M 2 (scanCursor l mem old id pos i t 85 [.i32 1])
          (scanCursor l mem old id pos i t 9) := by
        refine quiet _ _ _ _ ?_
        refine fun f log => ?_
        refine rfl
      simp only [encoder,Resume.binding] at tail
      refine precede loop tail
    | inr h =>
      simp only [decide_eq_false h]
      simp only [encoder,Resume.binding] at resumed
      have restart : ∀ f, call M (Resume.returned saved (base l)) (f+9) =
          runGo M f (scanCursor l mem i id (base l) i zeroes 9) [] := by
        refine fun _ => ?_
        refine rfl
      have ⟨k,trace⟩ := earlier 9 restart (resumed [])
      have ret : ∀ log, runGo M 7 (scanCursor l mem old id pos i t 85 [.i32 0]) log =
          Resume.done saved (pos-base l) (pad log 6) := by
        refine fun _ => ?_
        refine rfl
      simp only [unpad] at ret
      have pages : saved.pages = l.1 := rfl
      refine fun log => ?_
      refine ⟨k+1,7,saved,pos-base l,log,pre,bs,ret log,by omega,by omega,rfl,by omega,acc.2,rfl,trace⟩

theorem scanCut (l : Layout) (mem : Mem) (id pos : Word) (t : Tail) (a pre : Row)
    (ok : Root a) (ready : readyRoot l a) (upload : holds mem 65536 a) (tab : tables mem)
    (acc : Acc l mem pos pre) (hit : pos.toNat+18 ≤ (cap l).toNat)
    (fit : pos.toNat+Flight.fieldA a 0*6+122 ≤ 2^32) :
    Pending encoder l (scanRoot l mem 0 id pos t 80) (pre ++ modelBytes a) :=
  by
    have low := acc.1
    have cache := ready.1.2.2.2.2.1
    have blank : Acc l mem (base l) [] := by
      refine ⟨rfl,fun j hj => ?_⟩
      refine False.elim (Nat.not_lt_zero j hj)
    refine scanResume l mem 0 id pos 1 t pre _ acc ready.1.2.2.2.2.2 (by omega)
      (toModel l mem 0 id pos t a pre ok ready upload tab acc hit fit)
      (toModel l mem 1 id (base l) zeroes a [] ok ready upload tab blank (by omega) (by omega))

def rootTail : Tail := (65552,0,0,0,0,0)

def inspecting (s : State) (pos i : Word) (t : Tail) (pc : Nat) (st : List Val := []) :=
  atPC s pos (i+1) (ptr i,t.2) pc Resume.scanLabels st

theorem inspectNodePath (l : Layout) (mem : Mem) (saved id pos i : Word) (t : Tail)
    (more : i.toNat < (total l).toNat) (room : (ptr i).toNat+12 ≤ l.1*65536) :
    Quote.NodePath encoder (ptr i).toNat 16 (scanCursor l mem saved id pos i t 9)
      (inspecting (textWorld l mem saved 0 id 0) pos i t 25 [.i32 (tag mem i)]) :=
  let M := Resume.code rest unused
  let s := textWorld l mem saved 0 id 0
  let u := fun pc st => inspecting s pos i t pc st
  by
    have a : Quote.NodePath M (ptr i).toNat 3 (scanCursor l mem saved id pos i t 9)
        (scanCursor l mem saved id pos i t 12 [.i32 (boolI32 (decide (i.toNat ≥ (total l).toNat)))]) := by
      refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_false (Nat.not_le_of_gt more)] at a
    have b : Quote.NodePath M (ptr i).toNat 12 (scanCursor l mem saved id pos i t 12 [.i32 0]) (u 24 [.i32 (ptr i)]) := by
      refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    have c : step M (u 24 [.i32 (ptr i)]) =
        if inBounds s (ptr i).toNat 1 then Outcome.next (u 25 [.i32 (tag mem i)]) []
        else .trap "out of bounds load" := rfl
    have r1 : inBounds s (ptr i).toNat 1 = true := decide_eq_true (by omega : (ptr i).toNat+1 ≤ l.1*65536)
    simp only [encoder,Resume.binding]
    refine Quote.nodeJoin (Quote.nodeJoin a b) (Quote.nodeLoad 0 1 (by decide) (Eq.trans c (ite_eq_left r1)) (by refine fun _ _ => ?_; refine rfl))

theorem inspectNode (l : Layout) (mem : Mem) (saved id pos i : Word) (t : Tail)
    (more : i.toNat < (total l).toNat) (room : (ptr i).toNat+12 ≤ l.1*65536) :
    Steps encoder 16 (scanCursor l mem saved id pos i t 9)
      (inspecting (textWorld l mem saved 0 id 0) pos i t 25 [.i32 (tag mem i)]) :=
  (inspectNodePath l mem saved id pos i t more room).1

theorem scanStringPath (l : Layout) (mem : Mem) (saved id pos i : Word) (t : Tail)
    (room : (ptr i).toNat+12 ≤ l.1*65536) :
    Quote.NodePath encoder (ptr i).toNat 11 (inspecting (textWorld l mem saved 0 id 0) pos i t 25 [.i32 4])
      (rowAt (textWorld l mem saved 0 id 0) pos (i+1) (source l mem (ptr i)) (field mem i) (ptr i,t.2) 36 stringLabels) :=
  let M := Resume.code rest unused
  let s := textWorld l mem saved 0 id 0
  let u := fun pc st => inspecting s pos i t pc st
  let v := fun pc st => atPC s pos (i+1) (ptr i,t.2) pc stringLabels st
  let w := fun pc st => atPC s pos (i+1) (ptr i,t.2.1,field mem i,t.2.2.2) pc stringLabels st
  by
    have d : Quote.NodePath M (ptr i).toNat 4 (u 25 [.i32 4]) (v 29 [.i32 (ptr i)]) := by
      refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    have e : step M (v 29 [.i32 (ptr i)]) =
        if inBounds s ((ptr i).toNat+4) 4 then Outcome.next (v 30 [.i32 (field mem i)]) []
        else .trap "out of bounds load" := rfl
    have f : Quote.NodePath M (ptr i).toNat 3 (v 30 [.i32 (field mem i)]) (w 33 [.i32 (ptr i),.i32 (65552+16*total l)]) := by
      refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun x log => ?_
      refine rfl
    have g : step M (w 33 [.i32 (ptr i),.i32 (65552+16*total l)]) =
        if inBounds s ((ptr i).toNat+8) 4 then Outcome.next
          (w 34 [.i32 (byte (readBytes mem ((ptr i).toNat+8) 4)),.i32 (65552+16*total l)]) []
        else .trap "out of bounds load" := rfl
    have h : Quote.NodePath M (ptr i).toNat 2 (w 34 [.i32 (byte (readBytes mem ((ptr i).toNat+8) 4)),.i32 (65552+16*total l)])
        (rowAt s pos (i+1) (source l mem (ptr i)) (field mem i) (ptr i,t.2) 36 stringLabels) := by
      refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun x log => ?_
      refine rfl
    have r2 : inBounds s ((ptr i).toNat+4) 4 = true := decide_eq_true (by omega : (ptr i).toNat+4+4 ≤ l.1*65536)
    have r3 : inBounds s ((ptr i).toNat+8) 4 = true := decide_eq_true room
    simp only [encoder,Resume.binding]
    refine Quote.nodeJoin
      (Quote.nodeJoin d (Quote.nodeLoad 4 4 (by decide) (Eq.trans e (ite_eq_left r2)) (by refine fun _ _ => ?_; refine rfl)))
      (Quote.nodeJoin f (Quote.nodeJoin
        (Quote.nodeLoad 8 4 (by decide) (Eq.trans g (ite_eq_left r3)) (by refine fun _ _ => ?_; refine rfl)) h))

theorem scanString (l : Layout) (mem : Mem) (saved id pos i : Word) (t : Tail)
    (room : (ptr i).toNat+12 ≤ l.1*65536) :
    Steps encoder 11 (inspecting (textWorld l mem saved 0 id 0) pos i t 25 [.i32 4])
      (rowAt (textWorld l mem saved 0 id 0) pos (i+1) (source l mem (ptr i)) (field mem i) (ptr i,t.2) 36 stringLabels) :=
  (scanStringPath l mem saved id pos i t room).1

theorem scanLoad (l : Layout) (mem : Mem) (n : total l = 1) (pages : 2 ≤ l.1)
    (kind : tag mem 0 = 4) :
    Steps encoder 27 (scanAt l mem 0 0 9)
      (rowAt (passZero l mem) (base l) 1 (source l mem 65552) (field mem 0) rootTail 36 stringLabels) :=
  by
    have addr : (ptr 0).toNat = 65552 := rfl
    have room : (ptr 0).toNat+12 ≤ l.1*65536 := by omega
    have path := inspectNode l mem 0 0 (base l) 0 zeroes (by simp only [n]; decide) room
    simp only [kind] at path
    have run := chain path (scanString l mem 0 0 (base l) 0 zeroes room)
    simp only [scanCursor,scanAt,textWorld,passZero,zeroes,rootTail] at run ⊢
    refine run

def rootBudget (l : Layout) (a : Row) :=
  (base l).toNat + (Flight.textRows a).length + Flight.fieldA a 0*6+122 ≤ 2^32

theorem rootNext (l : Layout) (mem : Mem) (a : Row) (ok : Root a) (ready : readyRoot l a)
    (upload : holds mem 65536 a) (tab : tables mem)
    (here : (base l).toNat+18 ≤ (cap l).toNat) (budget : rootBudget l a) :
    Streams encoder l (call encoder (Resume.returned (passZero l mem) 0)) (Flight.encode a) :=
  let len := field mem 0
  let src := source l mem 65552
  let pos := base l
  let t : Tail := (65552,0,len,src,0,0)
  by
    have ⟨kind,lengthField,size,before,read⟩ := rootSlice l a mem ok ready upload
    have ⟨dom,n,_,gap,_⟩ := ready
    have max := dom.2.1
    have cache := dom.2.2.2.2.1
    have ⟨_,small,_,bound,valid⟩ := rootFacts a ok
    have fieldEq : len.toNat = Flight.fieldA a 0 := lengthField
    have input : src.toNat+len.toNat ≤ l.1*65536 := Nat.le_trans before (by omega)
    have fit : pos.toNat+(Flight.textRows a).length+Flight.fieldA a 0*6+122 ≤ 2^32 := budget
    have low : 512 ≤ pos.toNat := Nat.le_trans (by omega : 512 ≤ (base l).toNat) (Nat.le_refl _)
    have enter : ∀ f, call encoder (Resume.returned (passZero l mem) 0) (f+9) =
        runGo encoder f (scanAt l mem 0 0 9) [] := by
      simp only [encoder,Resume.binding]
      refine fun f => ?_
      refine rfl
    have load := scanLoad l mem n dom.1 kind
    have trace : Pending encoder l (rowAt (passZero l mem) pos 1 src len rootTail 36 stringLabels)
        (Flight.textRows a ++ modelBytes a) := by
      cases text : Flight.isTextRow (Flight.strOf a 0) with
      | false =>
        have ⟨_,skip⟩ := routeRow (passZero l mem) pos 1 src len rootTail (Flight.strOf a 0)
          valid size (by omega) input max read
        have empty : Flight.textRows a = [] := by
          simp only [Flight.textRows,ok.2.1,Flight.textRowsGo,text,Bool.and_false]
          refine rfl
        have blank : Acc l mem pos [] := by
          refine ⟨rfl,fun j hj => ?_⟩
          refine False.elim (Nat.not_lt_zero j hj)
        simp only [text,ite_false,Bool.false_eq_true] at skip
        simp only [empty]
        refine precede skip.1 (scanCut l mem 0 pos t a [] ok ready upload tab blank here (by omega))
      | true =>
        have goal : rowGoal pos len ≤ 2^32 := by simp only [rowGoal]; omega
        have ⟨_,_,out,q,path,piece,_,_,_,_,law⟩ := emitRow l mem 0 0 pos 1 src len rootTail a 0 0
          (by simp only [ok.2.1]; decide) ok.2.2 valid text lengthField size read (by omega) input before
          low tab (by decide) max cache goal
        have rows : Flight.textRows a = rowHeader a 0 0 ++ (44 :: Flight.strOf a 0) := by
          simp only [Flight.textRows,ok.2.1]
          have done : Flight.textRowsGo a 0 (0+1) ((0 : Word).toNat+1) = [] := rfl
          simp only [done,List.append_nil] at law
          refine law
        have nz : 0 < len.toNat := by
          have units : 1024 ≤ Flight.units (Flight.strOf a 0) := of_decide_eq_true (Bool.and_eq_true_iff.mp text).1
          refine Nat.lt_of_lt_of_le (by decide : 0 < 1024)
            (Nat.le_trans units (Nat.le_trans (unitsBound _ valid) (Nat.le_of_eq size.symm)))
        have width := widthLaw len nz
        have sz : len.toNat = (Flight.strOf a 0).length := by refine size
        have digits : (Flight.hex (Flight.fieldA a 0)).length ≤ 8 := by
          simp only [← fieldEq,← width.1]
          refine width.2.2
        have short : (Flight.textRows a).length ≤ len.toNat+12 := by
          have one : (Flight.hex (0+1)).length = 1 := rfl
          have two : (IlkLean.Linux.ascii ":T").length = 2 := rfl
          simp only [rows,rowHeader,List.length_append,List.length_cons,one,two]
          omega
        let v := layoutAfter l (rowGoal pos len)
        have after := afterRoot l a _ ready goal
        have good : readyRoot v a := after.1
        have same : base v = base l := after.2.1
        have room : pos.toNat+len.toNat+48 ≤ v.1*65536 := after.2.2
        have capEq := good.2.2.2.2
        have pre : Acc v out q (Flight.textRows a) := by
          simp only [Flat.Acc,same,rows]
          refine piece.1
        have endPos : pos.toNat+(Flight.textRows a).length = q.toNat := by
          simp only [rows]
          refine piece.1.1
        have tail := scanCut v out 1 q t a (Flight.textRows a) ok good
          (preserveUpload a mem out _ _ upload gap piece.2.1) (keepDigits piece low tab) pre (by omega) (by omega)
        simp only [Pending,Streams,same] at tail
        refine precede path.1 tail
    simp only [rootLaw a ok]
    refine earlier 9 enter (precede load trace [])

def heapLayout (a : Row) (arg : Word) (n : Nat) : Layout :=
  let size := byte a.length
  (initialPages size,byte n,outputBase size,cached (initialPages size),Resume.normalized arg,size,0)

def rootLayout (a : Row) (arg : Word) := heapLayout a arg 1

theorem rootReady (a : Row) (arg : Word) (ok : Root a) :
    let l := rootLayout a arg
    readyRoot l a ∧ (base l).toNat+65536 ≤ (cap l).toNat ∧
    (base l).toNat = (65536+a.length+79)/16*16 := by
  have ⟨_,small,size,_,_⟩ := rootFacts a ok
  have start : (base (rootLayout a arg)).toNat = (65536+a.length+79)/16*16 := by
    have x : (65536 : Word).toNat = 65536 := rfl
    have y : (79 : Word).toNat = 79 := rfl
    simp only [rootLayout,heapLayout,base,outputBase,byte,align16,BitVec.toNat_add,BitVec.toNat_ofNat,x,y]
    omega
  have pages : (rootLayout a arg).1 = pageCount ((base (rootLayout a arg)).toNat+65552) := rfl
  have ⟨lo,_,hi⟩ := rounded ((base (rootLayout a arg)).toNat+65552) (by omega)
  have limit : (cap (rootLayout a arg)).toNat+16 = (rootLayout a arg).1*65536 :=
    cachedNat (rootLayout a arg).1 (by omega) (by omega)
  have one : (total (rootLayout a arg)).toNat = 1 := rfl
  refine ⟨⟨⟨by omega,by omega,by omega,by omega,by omega,Resume.positive arg⟩,rfl,rfl,by omega,limit⟩,
    by omega,start⟩

theorem startHeapRoute (mem : Mem) (arg : Word) (a : Row) (n : Nat)
    (magic : Flight.u32 a 0 = Flight.magic) (count : Flight.nodeCount a = n)
    (size : a.length = 16+16*n+Flight.heapBytes a) (fit : a.length < 2^32)
    (positive : 0 < n) (small : n < 2^27) (upload : holds mem 65536 a) :
    Clean (Resume.code rest unused) 33 (starting mem (byte a.length) arg 0 0)
      (starting mem (byte a.length) arg 48 (byte n)) := by
  have x : byte (readBytes mem 65536 4) = 827608134 :=
    congrArg byte (Eq.trans (readLe mem a upload 0 4 (by omega)) magic)
  have y : byte (readBytes mem 65540 4) = byte n :=
    congrArg byte (Eq.trans (readLe mem a upload 4 4 (by omega)) count)
  have z : byte (readBytes mem 65544 4) = byte (Flight.heapBytes a) :=
    congrArg byte (readLe mem a upload 8 4 (by omega))
  have len : (byte a.length).toNat = 16+16*(byte n).toNat+(byte (Flight.heapBytes a)).toNat := by
    simp only [byte,BitVec.toNat_ofNat]
    omega
  have nodes : (byte n).toNat = n := Nat.mod_eq_of_lt (by omega : n < 2^32)
  refine startChecks rest unused mem _ arg _ _ len (by omega) (by omega) x y z

theorem startHeap (mem : Mem) (arg : Word) (a : Row) (n : Nat)
    (magic : Flight.u32 a 0 = Flight.magic) (count : Flight.nodeCount a = n)
    (size : a.length = 16+16*n+Flight.heapBytes a) (fit : a.length < 2^32)
    (positive : 0 < n) (small : n < 2^27) (upload : holds mem 65536 a) :
    invoke encoder 1 [.i32 arg] (Resume.returned (prepared mem (byte a.length)) 65536) 58 =
      Resume.done (passZero (heapLayout a arg n) mem) 0 [] := by
  have path := startHeapRoute mem arg a n magic count size fit positive small upload
  have addr : 65552+16*byte n = ptr (byte n) := by
    refine BitVec.eq_of_toNat_eq ?_
    have x16 : (16 : Word).toNat = 16 := rfl
    simp only [ptr,BitVec.toNat_add,BitVec.toNat_mul,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,x16]
    omega
  simp only [encoder,Resume.binding]
  refine Eq.trans (path.1 25 []) (Eq.trans (startReturn rest unused mem _ _ arg) ?_)
  simp only [passZero,heapLayout,total,addr]
  refine rfl

theorem startRoot (mem : Mem) (arg : Word) (a : Row) (ok : Root a)
    (upload : holds mem 65536 a) :
    invoke encoder 1 [.i32 arg] (Resume.returned (prepared mem (byte a.length)) 65536) 58 =
      Resume.done (passZero (rootLayout a arg) mem) 0 [] := by
  have ⟨magic,small,size,_,_⟩ := rootFacts a ok
  refine startHeap mem arg a 1 magic ok.2.1 size (by omega) (by decide) (by decide) upload

theorem tableUpload (mem : Mem) (a : Row) (tab : tables mem) : tables (writeArena mem a) := by
  refine fun j hj => ?_
  have len : quoteTable.length = 256 := by decide +kernel
  have outside : ¬ (65536 ≤ 256+j ∧ 256+j < 65536+a.length) := by omega
  simp only [writeArena,ite_eq_right outside]
  refine tab j hj

-- The extra textRows term allows the whole first pass to stay buffered.
-- No assumption about where the user's chunk threshold cuts the stream.
theorem stringStream (mem : Mem) (arg : Word) (a : Row) (ok : Root a) (tab : tables mem)
    (budget : (65536+a.length+79)/16*16 + (Flight.textRows a).length + Flight.fieldA a 0*6+122 ≤ 2^32) :
    let size := byte a.length
    let ready := prepared mem size
    let l := rootLayout a arg
    let started := passZero l (writeArena mem a)
    invoke encoder 0 [.i32 size] (Resume.fresh mem) 58 = Resume.done ready 65536 [] ∧
    invoke encoder 1 [.i32 arg] { Resume.returned ready 65536 with mem := writeArena ready.mem a } 58 =
      Resume.done started 0 [] ∧
    Streams encoder l (call encoder (Resume.returned started 0)) (Flight.encode a) := by
  have ⟨ready,space,addr⟩ := rootReady a arg ok
  have high : (outputBase (byte a.length)).toNat = (65536+a.length+79)/16*16 := addr
  have ⟨_,small,size,_,_⟩ := rootFacts a ok
  have upload := arenaUpload mem a
  have table := tableUpload mem a tab
  refine ⟨prepareArray rest unused mem (byte a.length) (by omega) (by omega),
    startRoot _ arg a ok upload,rootNext _ _ a ok ready upload table (by omega) ?_⟩
  simp only [rootBudget,addr]
  refine budget

end Quote
