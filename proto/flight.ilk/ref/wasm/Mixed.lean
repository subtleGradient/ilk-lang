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

def Arena (l : Layout) (a : Row) (mx : Nat) :=
  Domain l ∧ Flight.nodeCount a = (total l).toNat ∧
  a.length = Flight.heapBase a + Flight.heapBytes a ∧ 65536+a.length ≤ (base l).toNat ∧
  (∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx)

-- The pair and power tables matter only for arenas containing number nodes.
def Pairs (mem : Mem) (a : Row) := ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 3 → Decimal.Table mem ∧ Decimal.Powers mem

theorem pairsKeep (mem out : Mem) (a : Row) (pairs : Pairs mem a)
    (same : ∀ x, x < 10896 → out x = mem x) : Pairs out a := by
  refine fun j more tag => ?_
  have ⟨tab,powers⟩ := pairs j more tag
  refine ⟨Decimal.tableKeep _ _ tab ?_,Decimal.powersKeep _ _ powers same⟩
  refine fun i lt => ?_; refine same i (by omega)

def DataAt (mem : Mem) (a : Row) := holds mem 65536 a ∧ tables mem ∧ holds mem 288 litTable ∧ Pairs mem a

theorem retain (l : Layout) (a : Row) (mx : Nat) (mem out : Mem)
    (ok : Arena l a mx) (data : DataAt mem a) (same : Stable l mem out) : DataAt out a := by
  have gap := ok.2.2.2.1
  refine ⟨fun j h => ?_,fun j h => ?_,keepTable l mem out ok.1 same data.2.2.1,pairsKeep mem out a data.2.2.2 ?_⟩
  · simp only [same (65536+j) (by omega) (Or.inr (by omega))]
    refine data.1 j h
  · have len : quoteTable.length = 256 := by decide +kernel
    simp only [same (256+j) (by omega) (Or.inl (by omega))]
    refine data.2.1 j h
  · refine fun x low => ?_; refine same x (by omega) (Or.inl (by omega))

theorem nodeFacts (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (i : Word)
    (ok : Arena l a mx) (data : DataAt mem a) (more : i.toNat < Flight.nodeCount a) :
    (ptr i).toNat+12 ≤ (base l).toNat ∧ (i+1).toNat = i.toNat+1 ∧
    tag mem i = byte (Flight.tagOf a i.toNat) ∧
    readBytes mem ((ptr i).toNat+4) 4 = Flight.fieldA a i.toNat := by
  refine nodeHeader l mem a i data.1 ok.1 ok.2.1 ok.2.2.1 ok.2.2.2.1 more

theorem indexId (l : Layout) (a : Row) (mx : Nat) (i : Word) (ok : Arena l a mx)
    (more : i.toNat < Flight.nodeCount a) :
    (byte (prior a i.toNat)).toNat = prior a i.toNat ∧
    (byte (prior a i.toNat)).toNat+1 < 2^32 := by
  have small := ok.1.2.2.1
  have count := ok.2.1
  have le := priorBound a i.toNat
  simp only [byte,BitVec.toNat_ofNat]
  and_intros <;> omega

def ScanStep (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail) (pre : Row) :=
  ∃ v f log out q u, Steps encoder f (scanCursor l mem saved (byte (prior a i.toNat)) pos i t 9)
    (scanCursor v out saved (byte (prior a (i.toNat+1))) q (i+1) u 80) log ∧
    Arena v a mx ∧ base v = base l ∧ modelId v = modelId l ∧ q.toNat ≤ v.1*65536 ∧
    DataAt out a ∧ Flat.Acc l out q (pre ++ fragment a i.toNat)

theorem skipId (a : Row) (j : Nat) (no : countedText a j = false) :
    prior a (j+1) = prior a j ∧ fragment a j = [] := by
  simp only [prior,fragment,no,Bool.false_eq_true,ite_false,and_self]

-- Discharge heap reads at the arena boundary. Keep the output ceiling
-- symbolic until the caller knows the length of this particular return.
theorem stringBody (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (ok : Arena l a mx) (data : DataAt mem a) (more : i.toNat < Flight.nodeCount a)
    (valid : StringNode a i.toNat)
    (acc : Flat.Acc l mem pos pre) (here : pos.toNat ≤ l.1*65536) (fit : pos.toNat+6*mx+120 ≤ 2^32) :
    ∃ v f log out q u, Trip encoder (fun arena n => arena = a ∧ OutSpan pos.toNat q.toNat a n) f
      (rowAt (textWorld l mem saved 0 (byte (prior a i.toNat)) 0) pos (i+1)
        (source l mem (ptr i)) (field mem i) (ptr i,t.2) 36 stringLabels)
      (scanCursor v out saved (byte (prior a (i.toNat+1))) q (i+1) u 80) log ∧
      Arena v a mx ∧ base v = base l ∧ modelId v = modelId l ∧ q.toNat ≤ v.1*65536 ∧
      DataAt out a ∧ Flat.Acc l out q (pre ++ fragment a i.toNat) :=
  let id := byte (prior a i.toNat)
  let s := textWorld l mem saved 0 id 0
  let len := field mem i
  let src := source l mem (ptr i)
  let u : Tail := (ptr i,t.2.1,len,src,t.2.2.2.2)
  by
    have ⟨dom,count,size,gap,big⟩ := ok
    have cache := dom.2.2.2.2.1
    have low := acc.1
    have ⟨str,bound,wtf⟩ := valid
    have ⟨_,lengthField,sz,addr,before,read⟩ := slice l mem a i data.1 dom count size gap more bound
    have width : len.toNat ≤ mx := Nat.le_trans (Nat.le_of_eq lengthField) (big _ more str)
    have input : src.toNat+len.toNat ≤ l.1*65536 := Nat.le_trans before (by omega)
    have heap : ∀ n, Input src len a n := by
      refine fun _ => ?_; simp only [Input,src,len,addr,lengthField]; and_intros <;> omega
    cases text : Flight.isTextRow (Flight.strOf a i.toNat) with
    | false =>
      have no : countedText a i.toNat = false := by simp only [countedText,text,Bool.and_false]
      have eq := skipId a _ no
      have ⟨_,skip⟩ := routeRow s pos (i+1) src len (ptr i,t.2) _ wtf sz (by omega) input dom.2.1 read
      simp only [text,Bool.false_eq_true,ite_false] at skip
      simp only [eq.1,eq.2,List.append_nil]
      refine ⟨l,_,_,mem,pos,u,⟨skip.1,by refine fun arena n h => ?_; cases h.1; refine skip.2 _ n (heap n)⟩,ok,rfl,rfl,here,data,acc⟩
    | true =>
      have h : id.toNat = prior a i.toNat := (indexId l a mx i ok more).1
      have nz : id.toNat+1 < 2^32 := (indexId l a mx i ok more).2
      have fits : rowGoal pos len ≤ 2^32 := by simp only [rowGoal]; omega
      have ⟨_,_,out,q,emit,piece,inc,space,_⟩ := emitRow l mem saved id pos (i+1) src len (ptr i,t.2)
        a i.toNat 0 more str wtf text lengthField sz read (by omega) input (Nat.le_trans before (by omega))
        (by omega) data.2.1 nz dom.2.1 cache fits
      have pair := idPair a _ str text
      have updatedId : id+1 = byte (prior a (i.toNat+1)) := by
        refine BitVec.eq_of_toNat_eq ?_
        simp only [inc,byte,BitVec.toNat_ofNat,pair.1]
        omega
      have resized := (resizeBounds l _ dom fits).1
      simp only [resizeEq l _ cache,updatedId] at emit space
      simp only [h] at piece
      have keep : Stable l mem out := by
        refine fun x lt _ => ?_
        refine piece.2.1 x (Or.inl (by omega))
      refine ⟨resizeTo l (rowGoal pos len),_,_,out,q,u,⟨emit.1,?_⟩,
        ⟨resized,count,size,gap,big⟩,rfl,rfl,Nat.le_trans (Nat.le_add_right _ _) space,
        retain l a mx mem out ok data keep,?_⟩
      · refine fun arena n h => ?_; cases h.1; refine emit.2 _ n ⟨heap n,h.2⟩
      simp only [pair.2.1]
      refine joinSpan (transfer acc ?_) piece.1
      refine fun x _ lt => ?_
      refine piece.2.1 x (Or.inl lt)

theorem scanStep (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (ok : Arena l a mx) (data : DataAt mem a) (more : i.toNat < Flight.nodeCount a)
    (valid : Flight.tagOf a i.toNat = 4 → StringNode a i.toNat)
    (acc : Flat.Acc l mem pos pre) (here : pos.toNat ≤ l.1*65536) (fit : pos.toNat+6*mx+120 ≤ 2^32) :
    ScanStep l a mx mem saved pos i t pre :=
  let id := byte (prior a i.toNat)
  let s := textWorld l mem saved 0 id 0
  let len := field mem i
  let src := source l mem (ptr i)
  let u : Tail := (ptr i,t.2.1,len,src,t.2.2.2.2)
  by
    have ⟨node,_,kind,_⟩ := nodeFacts l a mx mem i ok data more
    have ⟨dom,count,size,gap,big⟩ := ok
    have cache := dom.2.2.2.2.1
    have low := acc.1
    have room : (ptr i).toNat+12 ≤ l.1*65536 := by omega
    have enter := inspectNode l mem saved id pos i t (by omega) room
    cases Decidable.em (Flight.tagOf a i.toNat = 4) with
    | inr other =>
      have no : countedText a i.toNat = false := by
        have h : (Flight.tagOf a i.toNat == Flight.tString) = false := beq_eq_false_iff_ne.mpr other
        simp only [countedText,h,Bool.false_and]
      have word : tag mem i ≠ 4 := by
        have lim : Flight.tagOf a i.toNat < 256 := (a.getD (16+16*i.toNat) 0).toBitVec.isLt
        have eq : (tag mem i).toNat = Flight.tagOf a i.toNat := by
          simp only [kind,byte,BitVec.toNat_ofNat]; omega
        refine fun h => ?_
        refine other (Eq.trans eq.symm (congrArg BitVec.toNat h))
      have cmp : Steps (Resume.code rest unused) 2 (inspecting s pos i t 25 [.i32 (tag mem i)])
          (inspecting s pos i t 27 [.i32 (boolI32 (decide (tag mem i = 4)))]) := by
        refine quiet _ _ _ _ ?_
        refine fun f log => ?_
        refine rfl
      simp only [decide_eq_false word] at cmp
      have jump : Steps (Resume.code rest unused) 1 (inspecting s pos i t 27 [.i32 0])
          (inspecting s pos i t 80) := single rfl
      have eq := skipId a _ no
      simp only [ScanStep,encoder,Resume.binding,eq.1,eq.2,List.append_nil] at ⊢
      simp only [encoder,Resume.binding] at enter
      refine ⟨l,_,_,mem,pos,(ptr i,t.2),chain (chain enter cmp) jump,ok,rfl,rfl,here,data,acc⟩
    | inl str =>
      have tagEq : tag mem i = 4 := Eq.trans kind (congrArg byte str)
      simp only [tagEq] at enter
      have path := chain enter (scanString l mem saved id pos i t room)
      have ⟨v,f,log,out,q,u,body,post⟩ := stringBody l a mx mem saved pos i t pre ok data more (valid str) acc here fit
      refine ⟨v,_,log,out,q,u,chain path body.1,post⟩

def ValidSlices (a : Row) := ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → StringNode a j

-- An arbitrary continuation at the end of the scan. The saved index,
-- current output prefix and final text count all reach the reset.
def AfterScan (l : Layout) (a : Row) (extra : Nat) (bs : Row) :=
  ∀ (mem : Mem) (saved pos : Word) (t : Tail) (pre : Row), DataAt mem a → Flat.Acc l mem pos pre →
    pos.toNat+extra ≤ 2^32 →
    Pending encoder l (scanCursor l mem saved (byte (prior a (Flight.nodeCount a))) pos (total l) t 9)
      (pre ++ bs)

def ScanSuffix (l : Layout) (a : Row) (extra n : Nat) (bs : Row) :=
  ∀ (mem : Mem) (saved pos i : Word) (t : Tail) (pre : Row),
    i.toNat+n = Flight.nodeCount a → DataAt mem a → Flat.Acc l mem pos pre →
    pos.toNat ≤ l.1*65536 → pos.toNat+(rowsFrom a i.toNat n).length+extra ≤ 2^32 →
    Pending encoder l (scanCursor l mem saved (byte (prior a i.toNat)) pos i t 9)
      (pre ++ (rowsFrom a i.toNat n ++ bs))

theorem scanAllIds (l : Layout) (a : Row) (mx extra n : Nat) (bs : Row)
    (ok : Arena l a mx) (valid : ValidSlices a) (room : 6*mx+120 ≤ extra)
    (tail : ∀ v, Arena v a mx → modelId v = modelId l → AfterScan v a extra bs) : ScanSuffix l a extra n bs := by
  refine Nat.rec (motive := fun k => ∀ v, Arena v a mx → modelId v = modelId l → ScanSuffix v a extra k bs)
    ?_ ?_ n l ok rfl
  · refine fun l ok reset mem saved pos i t pre count data acc _ fit => ?_
    have endAt : i = total l := BitVec.eq_of_toNat_eq (Eq.trans count ok.2.1)
    have eq : i.toNat = Flight.nodeCount a := count
    have run := tail l ok reset mem saved pos t pre data acc fit
    simp only [← eq,← endAt] at run
    refine run
  · refine fun k ih l ok reset mem saved pos i t pre count data acc here fit => ?_
    have more : i.toNat < Flight.nodeCount a := by omega
    have inc := (nodeFacts l a mx mem i ok data more).2.1
    have ⟨v,_,_,out,q,u,path,good,same,idEq,space,kept,post⟩ := scanStep l a mx mem saved pos i t pre ok data more
      (valid _ more) acc here (by omega)
    have start := acc.1
    have last := post.1
    simp only [rowsFrom,List.length_append] at fit
    simp only [List.length_append] at last
    have nextCount : (i+1).toNat+k = Flight.nodeCount a := by omega
    have nextFit : q.toNat+(rowsFrom a (i+1).toNat k).length+extra ≤ 2^32 := by
      simp only [inc]; omega
    have blank : Flat.Acc v out (base v) [] := by
      refine ⟨rfl,fun j h => ?_⟩
      refine False.elim (Nat.not_lt_zero j h)
    have moved : Flat.Acc v out q (pre ++ fragment a i.toNat) := by
      simp only [Flat.Acc,same]; refine post
    have stay := ih v good (Eq.trans idEq reset) out saved q (i+1) u _ nextCount kept moved space nextFit
    have resume := ih v good (Eq.trans idEq reset) out (i+1) (base v) (i+1) zeroes [] nextCount kept blank
      (by simp only [same]; omega) (by simp only [same]; omega)
    have link := scanResume v out saved (byte (prior a (i+1).toNat)) q (i+1) u _
      (rowsFrom a (i+1).toNat k ++ bs) moved good.1.2.2.2.2.2 space stay resume
    simp only [inc,List.append_assoc,Pending,Streams,same] at link
    simp only [rowsFrom,List.append_assoc]
    refine precede path link

def atIndex (l : Layout) (a : Row) (j : Nat) := counted l (byte (prior a j))

theorem stringValue (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved sp pos i : Word)
    (t : Tail) (ok : Arena l a mx) (data : DataAt mem a) (more : i.toNat < Flight.nodeCount a)
    (str : StringNode a i.toNat) (low : (base l).toNat ≤ pos.toNat)
    (room : pos.toNat+6*(field mem i).toNat+119 ≤ l.1*65536) :
    ∃ f log out q u, Steps encoder f
      (atPC (world (atIndex l a i.toNat) mem saved sp) pos (i+1)
        (stringLocals (ptr i) 4 (field mem i) t) 253 (arms.drop 6))
      (atPC (world (atIndex l a (i.toNat+1)) out saved sp) q (i+1) u 348) log ∧
      Span out pos.toNat q.toNat (tokenAt a i.toNat) ∧
      q.toNat+65 ≤ l.1*65536 ∧ (∀ x, x < pos.toNat → out x = mem x) :=
  let v := atIndex l a i.toNat
  let id := byte (prior a i.toNat)
  let p := ptr i
  let len := field mem i
  let src := source l mem p
  let bs := Flight.strOf a i.toNat
  let u : Tail := (p,4,len,src,t.2.2.2.2)
  let s := world v mem saved sp
  by
    have ⟨dom,count,size,gap,big⟩ := ok
    have ⟨kind,bound,wtf⟩ := str
    have ⟨_,lengthField,sz,_,before,read⟩ := slice l mem a i data.1 dom count size gap more bound
    have reserved : pos.toNat+6*len.toNat+119 ≤ l.1*65536 := room
    have priorEnd : src.toNat+len.toNat ≤ pos.toNat := Nat.le_trans before low
    have node : p.toNat+12 ≤ l.1*65536 := Nat.le_trans (nodeFacts l a mx mem i ok data more).1 (by omega)
    have max := dom.2.1
    have eq : id.toNat = prior a i.toNat := (indexId l a mx i ok more).1
    have basePos : 512 ≤ pos.toNat := by omega
    cases text : Flight.isTextRow (Flight.strOf a i.toNat) with
    | true =>
      have ⟨_,_,out,q,path,piece,_,high⟩ := emitReference l mem saved id sp pos (i+1) p len t a i.toNat
        kind wtf text sz (by omega) node (by omega : src.toNat+len.toNat ≤ l.1*65536)
        read (indexId l a mx i ok more).2 data.2.1 basePos (by omega) max
      have inc : id+1 = byte (prior a (i.toNat+1)) := by
        refine BitVec.eq_of_toNat_eq ?_
        have one : (1 : Word).toNat = 1 := rfl
        simp only [BitVec.toNat_add,eq,one,(idPair a _ kind text).1,byte,BitVec.toNat_ofNat]
      simp only [eq] at piece
      simp only [inc] at path
      refine ⟨_,_,out,q,u,path,piece.1,by omega,fun x lt => ?_⟩
      refine piece.2.1 x (Or.inl lt)
    | false =>
      have ⟨_,start⟩ := dispatchAt v mem saved sp pos (i+1) p len t bs wtf read sz text node
        (by omega : src.toNat+1 ≤ l.1*65536) (by omega)
        (by omega : src.toNat+len.toNat ≤ l.1*65536) max
      let caller := suspended s pos (i+1) p len src t
      have active : activeQuote s pos (i+1) p len src t =
          entry caller pos src len (dollarWord (bs.head? == some 36)) 0 := by
        have test : extra len (headWord s.mem src) = dollarWord (bs.head? == some 36) :=
          dollarTest mem src len bs read sz
        simp only [activeQuote,test]
        refine rfl
      have ⟨fuel,log,out,q,path,span,high,keep,_⟩ := quoteWtf caller pos src len bs (bs.head? == some 36)
        (List.cons_ne_nil _ _) data.2.1 basePos read sz wtf priorEnd
        (by omega : pos.toNat+len.toNat*6+119 ≤ l.1*65536) max
      have quotePath := chain start (active.symm ▸ path : Steps encoder fuel (activeQuote s pos (i+1) p len src t)
        { caller with mem := out,stack := [.i32 q] } log)
      have exit : Steps encoder 3 { caller with mem := out,stack := [.i32 q] }
          (atPC (world v out saved sp) q (i+1) u 348) := by
        simp only [encoder,Resume.binding]
        refine quiet _ _ _ _ ?_
        refine fun f history => ?_
        refine rfl
      have no : countedText a i.toNat = false := by simp only [countedText,text,Bool.and_false]
      have law : tokenAt a i.toNat = Flight.quote (if bs.head? == some 36 then 36::bs else bs) := by
        simp only [tokenAt,Flight.scalar,kind,text]
        simp only [bs]
        cases (Flight.strOf a i.toNat).head? == some 36 <;> refine rfl
      have same : atIndex l a (i.toNat+1) = v := by
        simp only [v,atIndex,(skipId a _ no).1]
      simp only [same,law]
      refine ⟨_,_,out,q,u,chain quotePath exit,span,high,fun x lt => ?_⟩
      refine keep x (Or.inl lt)

theorem keepStack (m o : Mem) (n : Nat) (st : Stack m false n)
    (keep : ∀ x, x < 11270 → o x = m x) : Stack o false n := by
  simp only [Stack,readBytes,Nat.reduceAdd,keep 11264 (by decide),keep 11265 (by decide),
    keep 11266 (by decide),keep 11267 (by decide),keep 11268 (by decide),keep 11269 (by decide)]
  refine st

theorem punctuation (l : Layout) (mem : Mem) (pos : Word) (fst : Bool) (n : Nat) (pre : Row)
    (acc : Flat.Acc l mem pos pre) (stack : Stack mem fst n)
    (gap : 65536 ≤ (base l).toNat) (fit : pos.toNat+1 < 2^32) :
    let out := punct mem pos fst
    Flat.Acc l out (dest pos fst) (pre ++ sep fst) ∧ Stable l mem out ∧
    Stack out false n ∧ (dest pos fst).toNat ≤ pos.toNat+1 := by
  have start := acc.1
  cases fst with
  | true =>
    have keep : ∀ x, x < 11269 ∨ 11269 < x → punct mem pos true x = mem x := by
      refine fun x lt => ?_
      refine storeFrame mem 11269 1 0 x (by omega)
    have same : readBytes (punct mem pos true) 11264 4 = readBytes mem 11264 4 ∧
        readBytes (punct mem pos true) 11268 1 = readBytes mem 11268 1 := by
      simp only [readBytes,Nat.reduceAdd,keep 11264 (by decide),keep 11265 (by decide),
        keep 11266 (by decide),keep 11267 (by decide),keep 11268 (by decide),and_self]
    simp only [sep,ite_true,List.append_nil]
    refine ⟨transfer acc ?_,?_,⟨Eq.trans same.1 stack.1,Eq.trans same.2 stack.2.1,rfl⟩,Nat.le_succ _⟩
    · refine fun x lo _ => ?_; refine keep x (by omega)
    · refine fun x _ h => ?_; refine keep x (by omega)
  | false =>
    have keep : ∀ x, x < pos.toNat → punct mem pos false x = mem x := by
      refine fun x lt => ?_
      refine storeFrame mem pos.toNat 1 44 x (Or.inl lt)
    have eq : (dest pos false).toNat = pos.toNat+1 := Nat.mod_eq_of_lt fit
    have comma : (punct mem pos false pos.toNat).toNat = 44 :=
      writtenAt mem pos.toNat 1 44 0 (by decide)
    refine ⟨?_,?_,keepStack _ _ _ stack ?_,Nat.le_of_eq eq⟩
    · simp only [Flat.Acc,eq]
      refine joinSpan (transfer acc ?_) (singleton 44 comma)
      refine fun x _ h => ?_; refine keep x h
    · refine fun x h _ => ?_; refine keep x (by omega)
    · refine fun x h => ?_; refine keep x (by omega)

def spFor (n : Nat) : Word := if n = 0 then 0 else 1

theorem closingFacts (l : Layout) (mem : Mem) (q : Word) (n : Nat) (pre : Row)
    (acc : Flat.Acc l mem q pre) (st : Stack mem false (n+1))
    (gap : 65536 ≤ (base l).toNat) (small : n+1 < 2^27) (fit : q.toNat+1 < 2^32) :
    let r := remain n
    let mid := decMem mem r
    let out := closeMem mid q r
    Flat.Acc l out (endPos q r) (pre ++ bracketBytes n) ∧ Stable l mem out ∧
    readBytes mid 11268 1 = 5 ∧ depth r = spFor n ∧ (0 < n → Stack out false n) :=
  let r := remain n
  let mid := decMem mem r
  by
    have low := acc.1
    have rn : r.toNat = n := (remainNat n small).2
    have keep : ∀ x, x < 11264 ∨ 11268 ≤ x → mid x = mem x := by
      refine fun x outside => ?_
      refine storeFrame mem 11264 4 r.toNat x outside
    have kind : readBytes mid 11268 1 = 5 := by
      simp only [readBytes,keep 11268 (by decide)]
      refine st.2.1
    have flagEq : readBytes mid 11269 1 = 0 := by
      simp only [readBytes,keep 11269 (by decide)]
      refine st.2.2
    have old : Flat.Acc l mid q pre := by
      refine transfer acc ?_
      refine fun x h _ => ?_; refine keep x (by omega)
    cases Decidable.em (n = 0) with
    | inl z =>
      have zero : remain n = 0 := BitVec.eq_of_toNat_eq (Eq.trans rn z)
      have add : (q+1).toNat = q.toNat+1 := Nat.mod_eq_of_lt fit
      have same := storeFrame mid q.toNat 1 93
      have byteEq : (writeBytes mid q.toNat 1 93 q.toNat).toNat = 93 := writtenAt _ _ _ _ 0 (by decide)
      refine ⟨?_,?_,kind,?_,?_⟩
      · have span := joinSpan (transfer old (new := writeBytes mid q.toNat 1 93)
          (by refine fun x _ h => ?_; refine same x (Or.inl h))) (singleton 93 byteEq)
        simp only [Flat.Acc,closeMem,endPos,bracketBytes,ite_eq_left z,ite_eq_left zero,add]
        refine span
      · refine fun x lt h => ?_
        simp only [closeMem,ite_eq_left zero]
        refine Eq.trans (same x (Or.inl (by omega))) (keep x (by omega))
      · simp only [depth,spFor,ite_eq_left zero,ite_eq_left z]
      · refine fun h => ?_; refine False.elim (Nat.ne_of_gt h z)
    | inr nz =>
      have ne : remain n ≠ 0 := by
        refine fun h => ?_; refine nz (Eq.trans rn.symm (congrArg BitVec.toNat h))
      simp only [closeMem,endPos,depth,bracketBytes,spFor,ite_eq_right ne,ite_eq_right nz,List.append_nil]
      refine ⟨old,?_,kind,True.intro,?_⟩
      · refine fun x _ h => ?_; refine keep x (by omega)
      · refine fun _ => ?_
        refine ⟨Eq.trans (counterRead mem r) rn,kind,flagEq⟩

def ChildRun (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail)
    (fst : Bool) (n : Nat) (pre : Row) :=
  ∃ v f log out q u, Steps encoder f (again (atIndex l a i.toNat) mem saved 1 pos i t)
      (Flat.check (atIndex v a (i.toNat+1)) out saved (spFor n) q (i+1) u) log ∧
    Arena v a mx ∧ base v = base l ∧ q.toNat+1 ≤ v.1*65536 ∧
    DataAt out a ∧ (0 < n → Stack out false n) ∧
    Flat.Acc l out q (pre ++ (sep fst ++ tokenAt a i.toNat ++ bracketBytes n))

theorem stringStart (l : Layout) (mem : Mem) (saved pos i : Word) (t : Tail) (fst : Bool)
    (dom : Domain l) (more : i.toNat < (total l).toNat) (kind : tag mem i = 4)
    (low : (base l).toNat ≤ pos.toNat) (here : pos.toNat+1 ≤ l.1*65536)
    (fit : pos.toNat+(field mem i).toNat*6+120 ≤ 2^32)
    (array : readBytes mem 11268 1 = 5) (flagEq : readBytes mem 11269 1 = flag fst) :
    let v := resizeTo l (pos.toNat+(field mem i).toNat*6+120)
    ∃ f log, Steps encoder f (again l mem saved 1 pos i t)
      (atPC (world v (punct mem pos fst) saved 1) (dest pos fst) (i+1)
        (stringLocals (ptr i) 4 (field mem i) (top t)) 253 (arms.drop 6)) log :=
  let goal := pos.toNat+(field mem i).toNat*6+120
  let v := resizeTo l goal
  let M := Resume.code rest unused
  let localVals := stringLocals (ptr i) 4 (field mem i) t
  by
    have cache := dom.2.2.2.2.1
    have node := (Flat.index l i dom more).2.1
    have load := Flat.fetch rest unused l mem saved pos i t 1 4 more (by omega) kind
    have plan := (stringReserve rest unused (world l mem saved 1) pos (cap l) 1 (i+1) (ptr i) 4
      (field mem i) t (Or.inl rfl) dom.2.1 cache fit).1
    have eq : ensured (world l mem saved 1) 1 (cap l) goal = world v mem saved 1 := by
      have h := (streamAfter l mem saved 1 (modelId l) 1 goal).1
      simp only [resizeEq l _ cache] at h
      refine h
    have ⟨post,_,mono,_⟩ := resizeBounds l goal dom fit
    simp only [Resume.binding,show pos.toNat+(field mem i).toNat*6+120 = goal from rfl,eq] at plan
    have choose := chooseSep rest unused v mem saved pos (i+1) (ptr i) (field mem i) 4 t
      fst post.1 array flagEq
    have punctuate := separator rest unused v mem saved pos (i+1) localVals fst post.1
      (Nat.le_trans here (Nat.mul_le_mul_right 65536 mono))
    have jump : Steps M 11
        (atPC (world v (punct mem pos fst) saved 1) (dest pos fst) (i+1) (top localVals) 188)
        (atPC (world v (punct mem pos fst) saved 1) (dest pos fst) (i+1)
          (stringLocals (ptr i) 4 (field mem i) (top t)) 253 (arms.drop 6)) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [encoder,Resume.binding]
    refine ⟨_,_,chain (chain (chain load plan) choose) (chain punctuate jump)⟩

theorem stringChild (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word)
    (t : Tail) (fst : Bool) (n : Nat) (pre : Row) (ok : Arena l a mx) (data : DataAt mem a)
    (count : i.toNat+(n+1) = Flight.nodeCount a) (str : StringNode a i.toNat)
    (acc : Flat.Acc l mem pos pre) (st : Stack mem fst (n+1))
    (here : pos.toNat+1 ≤ l.1*65536)
    (hit : pos.toNat+(sep fst ++ tokenAt a i.toNat ++ bracketBytes n).length+6*mx+122 ≤ 2^32) :
    ChildRun l a mx mem saved pos i t fst n pre :=
  let v := atIndex l a i.toNat
  let goal := pos.toNat+(field mem i).toNat*6+120
  let resized := resizeTo l goal
  let w := atIndex resized a (i.toNat+1)
  let m := punct mem pos fst
  let p := dest pos fst
  by
    have ⟨dom,totalEq,size,gap,big⟩ := ok
    have small := dom.2.2.1
    have more : i.toNat < Flight.nodeCount a := by omega
    have ⟨kind,len,_,_,_,_⟩ := slice l mem a i data.1 dom totalEq size gap more str.2.1
    have tagEq : tag mem i = 4 := Eq.trans kind (congrArg byte str.1)
    have width := big _ more str.1
    have low := acc.1
    have fits : goal ≤ 2^32 := by simp only [goal]; omega
    have ⟨postDom,space,_⟩ := resizeBounds l goal dom fits
    have grown : Arena resized a mx := ⟨postDom,totalEq,size,gap,big⟩
    have room : pos.toNat+(field mem i).toNat*6+120 ≤ resized.1*65536 := space
    have ⟨_,_,enter⟩ := stringStart v mem saved pos i t fst dom
      (by omega : i.toNat < (total l).toNat) tagEq (by omega : (base l).toNat ≤ pos.toNat) here
      (by omega : pos.toNat+(field mem i).toNat*6+120 ≤ 2^32) st.2.1 st.2.2
    have ⟨old,same,stack,high⟩ := punctuation l mem pos fst _ pre acc st (by omega) (by omega)
    have data' := retain l a mx mem m ok data same
    have equal : field m i = field mem i := by
      have ⟨_,_,_,x⟩ := nodeFacts l a mx m i ok data' more
      have ⟨_,_,_,y⟩ := nodeFacts l a mx mem i ok data more
      simp only [field,x,y]
    have start : (base l).toNat+(pre ++ sep fst).length = p.toNat := old.1
    have ceil : p.toNat ≤ pos.toNat+1 := high
    have ⟨_,_,out,q,u,path,span,highQ,keep⟩ := stringValue resized a mx m saved 1 p i (top t) grown data' more str
      (by omega : (base l).toNat ≤ p.toNat) (by simp only [equal]; omega)
    simp only [equal] at path
    have post := joinSpan (transfer old (new := out)
      (by refine fun x _ h => ?_; refine keep x h)) span
    have last := span.1
    simp only [List.length_append] at hit
    have safe : q.toNat+1 < 2^32 := by omega
    have savedStack := keepStack m out _ stack (by refine fun x h => ?_; refine keep x (by omega))
    have data'' := retain l a mx m out ok data' (by
      refine fun x h _ => ?_; refine keep x (by omega))
    have ⟨buffer,stable,arr,depthEq,nextStack⟩ :=
      closingFacts l out q n _ post savedStack (by omega) (by omega) safe
    have counter := Eq.trans savedStack.1 (remainNat n (by omega)).1.symm
    have dec := decrement rest unused w out saved q (i+1) (byte (n+1)) u postDom.1 counter
    have closeStep := Flat.close rest unused w (decMem out (remain n)) saved q (i+1) (remain n) u
      postDom.1 (by omega : q.toNat+1 ≤ resized.1*65536) arr
    have endRoom : (Flat.endPos q (remain n)).toNat+1 ≤ resized.1*65536 := by
      have one : (1 : Word).toNat = 1 := rfl
      cases Decidable.em (remain n = 0) with
      | inl z => simp only [Flat.endPos,ite_eq_left z,BitVec.toNat_add,one]; omega
      | inr nz => simp only [Flat.endPos,ite_eq_right nz]; omega
    simp only [depthEq] at closeStep
    simp only [ChildRun,encoder,Resume.binding] at enter path ⊢
    simp only [List.append_assoc] at buffer ⊢
    refine ⟨resized,_,_,_,_,_,chain (chain enter path) (chain dec closeStep),grown,rfl,endRoom,
      retain l a mx out _ ok data'' stable,
      nextStack,buffer⟩

theorem fixedChild (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word)
    (t : Tail) (fst : Bool) (n : Nat) (pre : Row) (ok : Arena l a mx) (data : DataAt mem a)
    (count : i.toNat+(n+1) = Flight.nodeCount a) (k : Key)
    (kind : Flight.tagOf a i.toNat = (pick k).1.toNat)
    (acc : Flat.Acc l mem pos pre) (st : Stack mem fst (n+1))
    (here : pos.toNat+1 ≤ l.1*65536) (fit : pos.toNat+14*(n+1)+120 ≤ 2^32) :
    ChildRun l a mx mem saved pos i t fst n pre :=
  let v := atIndex l a i.toNat
  let out := resultMem mem pos fst k (remain n)
  by
    have dom := ok.1
    have size := ok.2.1
    have gap := ok.2.2.2.1
    have limit := dom.2.2.1
    have low := acc.1
    have small : n+1 < 2^27 := by omega
    have root : (base l).toNat ≤ pos.toNat := by omega
    have room : Room l pos (n+1) := ⟨root,by omega⟩
    have tagEq := (nodeFacts l a mx mem i ok data (by omega)).2.2.1
    simp only [kind,byte,BitVec.ofNat_toNat,BitVec.setWidth_eq] at tagEq
    have path := child rest unused v mem saved pos i t k fst n dom room
      (by omega : pos.toNat+1 ≤ l.1*65536) (by omega : i.toNat+(n+1) = (total l).toNat) tagEq st
    have ⟨post,space,_⟩ := updateBounds l pos dom (by omega)
    have grown : Arena (updated l pos) a mx := ⟨post,ok.2⟩
    have no : countedText a i.toNat = false := by
      simp only [countedText,kind,(literalTests k).1,Bool.false_and]
    have next : atIndex l a (i.toNat+1) = v := by simp only [v,atIndex,(skipId a _ no).1]
    have dep : depth (remain n) = spFor n := by
      have rn := (remainNat n small).2
      have z : remain n = 0 ↔ n = 0 :=
        ⟨fun h => Eq.trans rn.symm (congrArg BitVec.toNat h),fun h => BitVec.eq_of_toNat_eq (Eq.trans rn h)⟩
      simp only [depth,spFor,z]
    simp only [dep] at path
    have ⟨dst,last,_,_⟩ := positions l pos fst k (remain n) n room
    have endRoom : (resultPos pos fst k (remain n)).toNat+1 ≤ (updated l pos).1*65536 := by
      have stop := (positions l pos fst k (remain n) n room).2.2.1
      have one : (1 : Word).toNat = 1 := rfl
      cases Decidable.em (remain n = 0) with
      | inl z => simp only [resultPos,Flat.endPos,ite_eq_left z,BitVec.toNat_add,one]; omega
      | inr nz => simp only [resultPos,Flat.endPos,ite_eq_right nz]; omega
    have kept := stable l mem pos fst k (remain n) root dst (by omega)
    have output := outputBytes l mem pos fst k (remain n) n dom room data.2.2.1
    -- appendChild only inspects the remaining count, not the remaining tags.
    have append : Flat.Acc l out (resultPos pos fst k (remain n))
        (pre ++ (sep fst ++ bytesFor k ++ bracketBytes n)) := by
      have len : (List.replicate n k).length = n := List.length_replicate
      have proof := appendChild l mem out pos fst k (List.replicate n k) pre acc
        (by simp only [len]; refine output) (by omega)
      simp only [closingBytes,len] at proof
      refine proof
    have same : atIndex (updated l pos) a (i.toNat+1) = updated v pos := by
      have eq : atIndex (updated l pos) a (i.toNat+1) = updated (atIndex l a (i.toNat+1)) pos := rfl
      simp only [eq,next]
    simp only [ChildRun,encoder,Resume.binding,tokenAt,scalar a i.toNat _ k kind]
    simp only [← same] at path
    refine ⟨updated l pos,_,_,_,_,_,path,grown,rfl,endRoom,retain l a mx mem out ok data kept,stackNext mem pos fst k n
      (by omega) dst st small,append⟩

def allowance (mx n : Nat) := 6*mx+14*n+122

def ModelSuffix (l : Layout) (a : Row) (mx n : Nat) :=
  ∀ (mem : Mem) (saved pos i : Word) (t : Tail) (fst : Bool) (pre : Row),
    i.toNat+n = Flight.nodeCount a → Members a i.toNat n → DataAt mem a →
    Flat.Acc l mem pos pre → (0 < n → Stack mem fst n) →
    pos.toNat+1 ≤ l.1*65536 → pos.toNat+(valuesFrom a i.toNat n fst).length+allowance mx n ≤ 2^32 →
    Pending encoder l (again (atIndex l a i.toNat) mem saved (spFor n) pos i t)
      (pre ++ (valuesFrom a i.toNat n fst ++ [10]))

theorem modelResume (l : Layout) (a : Row) (mx n : Nat) (mem : Mem) (saved q i : Word)
    (u : Tail) (pre : Row) (ok : Arena l a mx) (ih : ModelSuffix l a mx n)
    (count : i.toNat+n = Flight.nodeCount a) (tags : Members a i.toNat n) (data : DataAt mem a)
    (acc : Flat.Acc l mem q pre) (st : 0 < n → Stack mem false n)
    (here : q.toNat+1 ≤ l.1*65536)
    (fit : q.toNat+(valuesFrom a i.toNat n false).length+allowance mx n ≤ 2^32) :
    Pending encoder l (Flat.check (atIndex l a i.toNat) mem saved (spFor n) q i u)
      (pre ++ (valuesFrom a i.toNat n false ++ [10])) :=
  let v := atIndex l a i.toNat
  let bs := valuesFrom a i.toNat n false ++ [10]
  by
    have start := acc.1
    have low : (base l).toNat ≤ q.toNat := by omega
    have valid := ok.1.2.2.2.2.1
    have ⟨s,link⟩ := cut rest unused v mem saved (spFor n) q i u low ok.1.2.2.2.2.2
      (by omega : q.toNat ≤ l.1*65536)
    have tail : Collect (Resume.code rest unused) v s bs := by
      refine fun b buffered => ?_
      cases Decidable.em (q.toNat-(base v).toNat < (chunk v).toNat) with
      | inl h =>
        simp only [Flat.boundary,ite_eq_left h] at link
        have eq := link.1
        cases eq
        have run := ih mem saved q i u false b count tags data buffered st here fit
        simp only [encoder,Resume.binding] at run
        refine run
      | inr h =>
        simp only [Flat.boundary,ite_eq_right h] at link
        have eq := link.1
        cases eq
        have run := ih mem i (base l) i zeroes false b count tags data buffered st (by omega) (by omega)
        simp only [encoder,Resume.binding] at run
        refine run
    simp only [encoder,Resume.binding]
    refine collectCut rest unused v mem saved (spFor n) q i u s pre bs acc link tail

theorem modelStop (l : Layout) (a : Row) (mx : Nat) (ok : Arena l a mx) :
    ModelSuffix l a mx 0 := by
    refine fun mem saved pos i t fst pre count _ data acc _ here fit => ?_
    have low := acc.1
    have valid := ok.1.2.2.2.2.1
    simp only [allowance] at fit
    have eq : i = total l := BitVec.eq_of_toNat_eq (Eq.trans count ok.2.1)
    cases eq
    have fin := finish rest unused (atIndex l a (total l).toNat) mem saved pos t ok.1
      ⟨(by omega : (base l).toNat ≤ pos.toNat),by omega⟩ (by omega : pos.toNat+1 ≤ l.1*65536)
    simp only [encoder,Resume.binding]
    refine collectFinish rest unused (atIndex l a (total l).toNat) mem pos _ pre acc fin

theorem childRoom (p c mx k : Nat) (part tail : Row)
    (fit : p+(part ++ tail).length+allowance mx (k+1) ≤ c) :
    p+part.length+6*mx+122 ≤ c ∧ p+14*(k+1)+120 ≤ c ∧
    ∀ b q : Nat, ∀ pre : Row, b+pre.length = p → b+(pre ++ part).length = q →
      q+tail.length+allowance mx k ≤ c := by
  simp only [List.length_append,allowance] at fit ⊢
  refine ⟨by omega,by omega,?_⟩
  refine fun b q pre x y => ?_
  omega

theorem modelStep (l : Layout) (a : Row) (mx k : Nat) (ok : Arena l a mx) (ih : ∀ v, Arena v a mx → ModelSuffix v a mx k)
    (mem : Mem) (saved pos i : Word) (t : Tail) (fst : Bool) (pre : Row)
    (count : i.toNat+(k+1) = Flight.nodeCount a) (tags : Members a i.toNat (k+1)) (data : DataAt mem a)
    (acc : Flat.Acc l mem pos pre) (st : Stack mem fst (k+1))
    (here : pos.toNat+1 ≤ l.1*65536)
    (fit : pos.toNat+(valuesFrom a i.toNat (k+1) fst).length+allowance mx (k+1) ≤ 2^32) :
    Pending encoder l (again (atIndex l a i.toNat) mem saved 1 pos i t)
      (pre ++ (valuesFrom a i.toNat (k+1) fst ++ [10])) := by
    have more : i.toNat < Flight.nodeCount a :=
      Nat.lt_of_lt_of_eq (Nat.lt_add_of_pos_right (Nat.succ_pos k)) count
    have inc := (nodeFacts l a mx mem i ok data more).2.1
    have ⟨kind,restTags⟩ := tags
    have ⟨strRoom,litRoom,nextRoom⟩ := childRoom pos.toNat (2^32) mx k
      (sep fst ++ tokenAt a i.toNat ++ bracketBytes k) (valuesFrom a (i.toNat+1) k false) fit
    have stepProof : ChildRun l a mx mem saved pos i t fst k pre := by
      cases kind with
      | inl str =>
        refine stringChild l a mx mem saved pos i t fst k pre ok data count str acc st here strRoom
      | inr fixed =>
        have ⟨key,tagEq⟩ := fixed
        refine fixedChild l a mx mem saved pos i t fst k pre ok data count key tagEq acc st here litRoom
    have ⟨v,_,_,out,q,u,path,good,same,space,kept,nextStack,post⟩ := stepProof
    have nextCount : (i+1).toNat+k = Flight.nodeCount a := by
      simp only [inc,Nat.add_assoc,Nat.one_add]
      refine count
    have remainTags : Members a (i+1).toNat k := by simp only [inc]; refine restTags
    have moved : Flat.Acc v out q (pre ++ (sep fst ++ tokenAt a i.toNat ++ bracketBytes k)) := by
      simp only [Flat.Acc,same]; refine post
    have tail := modelResume v a mx k out saved q (i+1) u _ good (ih v good) nextCount remainTags
      kept moved nextStack space
      (by simp only [inc]; refine nextRoom _ _ _ acc.1 post.1)
    simp only [inc,List.append_assoc,Pending,Streams,same] at tail
    simp only [valuesFrom,List.append_assoc]
    refine precede path tail

theorem modelAllIds (l : Layout) (a : Row) (mx n : Nat) (ok : Arena l a mx) :
    ModelSuffix l a mx n := by
  refine Nat.rec (motive := fun k => ∀ v, Arena v a mx → ModelSuffix v a mx k)
    (fun v good => modelStop v a mx good) ?_ n l ok
  · refine fun k ih l ok mem saved pos i t fst pre count tags data acc stack here fit => ?_
    refine modelStep l a mx k ok ih mem saved pos i t fst pre count tags data acc (stack (Nat.succ_pos _)) here fit

theorem memberSlices (a : Row) (i n : Nat) (tags : Members a i n) :
    ∀ j, i ≤ j → j < i+n → Flight.tagOf a j = 4 → StringNode a j := by
  refine Nat.rec (motive := fun k => ∀ start, Members a start k →
    ∀ j, start ≤ j → j < start+k → Flight.tagOf a j = 4 → StringNode a j)
    (fun _ _ _ lo hi _ => False.elim (Nat.not_lt_of_ge lo hi)) ?_ n i tags
  refine fun k ih start members j lo hi str => ?_
  cases Nat.eq_or_lt_of_le lo with
  | inl eq =>
    cases eq
    cases members.1 with
    | inl h => refine h
    | inr h =>
      have ⟨key,kind⟩ := h
      have no := (literalTests key).1
      simp only [← kind,str] at no
      refine False.elim (Bool.noConfusion no)
  | inr lt => refine ih (start+1) members.2 j lt (by omega) str

def modelPart (a : Row) (n : Nat) := [48,58,91] ++ valuesFrom a 1 n true ++ [10]
def modelSpace (a : Row) (n mx : Nat) :=
  3+(valuesFrom a 1 n true).length+allowance mx n

theorem rootReserve (l : Layout) (mem : Mem) (saved pos r : Word) (t : Tail)
    (dom : Domain l) (more : 0 < (total l).toNat) (fit : pos.toNat+120 ≤ 2^32)
    (root : tag mem 0 = 5) (size : field mem 0 = r) :
    ∃ f, Steps (Resume.code rest unused) f (again l mem saved 0 pos 0 t)
      (openingAt (updated l pos) mem saved pos r t) :=
  let v := updated l pos
  let fr : Frame := ⟨5,154,.i32 pos :: .i32 1 :: locals (arrayAt r t),outer,0,1⟩
  by
    have enter := rootCheck rest unused l mem saved pos r t dom more root size
    have plan := (ensurePlan rest unused (world l mem saved 0) fr pos (cap l) 0 104
      dom.2.1 dom.2.2.2.2.1 fit).1
    have goal : pos.toNat+(104 : Wide).toNat+16 = pos.toNat+120 := rfl
    have eq : ensured (world l mem saved 0) 0 (cap l) (pos.toNat+120) = world v mem saved 0 := by
      have h := (streamAfter l mem saved 1 (modelId l) 0 (pos.toNat+120)).1
      simp only [resizeEq l _ dom.2.2.2.2.1] at h
      refine h
    simp only [goal,eq] at plan
    have jump : Steps (Resume.code rest unused) 2 { world v mem saved 0 with frames := [fr] }
        (openingAt v mem saved pos r t) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    refine ⟨_,chain (chain enter plan) jump⟩

theorem beginArray (l : Layout) (a : Row) (mx n : Nat) (ok : Mixed a (n+1))
    (arena : Arena l a mx) (reset : modelId l = 0) (m : Mem) (saved p : Word) (t : Tail)
    (pre : Row) (kept : DataAt m a) (buffered : Flat.Acc l m p pre)
    (fit : p.toNat+1+(valuesFrom a 1 (n+1) true).length+allowance mx (n+1) ≤ 2^32) :
    Pending encoder l (again l m saved 0 p 0 t) (pre ++ ([91] ++ valuesFrom a 1 (n+1) true ++ [10])) :=
  let w := updated l p
  let r := byte (n+1)
  let out := pushed m p r
  by
    have ⟨_,_,count,_,root,size,tags⟩ := ok
    have ⟨dom,totalEq,_,gap,_⟩ := arena
    have small := dom.2.2.1
    have low := buffered.1
    have fits : p.toNat+121 ≤ 2^32 := by simp only [allowance] at fit; omega
    have rn : r.toNat = n+1 := (remainNat n (by omega)).1
    have nz : r ≠ 0 := by
      refine fun h => ?_
      refine Nat.succ_ne_zero n (Eq.trans rn.symm (congrArg BitVec.toNat h))
    have inc : (p+1).toNat = p.toNat+1 := Nat.mod_eq_of_lt (by omega : p.toNat+1 < 2^32)
    have z : (0 : Word).toNat = 0 := rfl
    have one : (1 : Word).toNat = 1 := rfl
    have ⟨_,_,kind,lengthField⟩ := nodeFacts l a mx m 0 arena kept (by omega)
    simp only [z,root,size] at kind lengthField
    have fieldEq : field m 0 = r := congrArg byte lengthField
    have ⟨_,rootPath⟩ := rootReserve l m saved p r t dom (by omega : 0 < (total l).toNat) (by omega) kind fieldEq
    have ⟨wd,capacity,_⟩ := updateBounds l p dom (by omega)
    have grown : Arena w a mx := ⟨wd,arena.2⟩
    have live : p.toNat+120 ≤ w.1*65536 := capacity
    have openPath := openArrayAt rest unused w m saved p r t wd.1 (by omega) nz
    have stack : Stack out true (n+1) := by
      have h := pushStack m p r
      simp only [rn] at h
      refine h
    have dataOut := retain l a mx m out arena kept (pushStable l m p r (by omega))
    have mark : (pushed m p r p.toNat).toNat = 91 := by
      have a1 : ¬ (11264 ≤ p.toNat ∧ p.toNat < 11264+4) := by omega
      have a2 : ¬ (11268 ≤ p.toNat ∧ p.toNat < 11268+2) := by omega
      have a3 : p.toNat ≤ p.toNat ∧ p.toNat < p.toNat+1 := by and_intros <;> omega
      simp only [pushed,decMem,writeBytes,ite_eq_right a1,ite_eq_right a2,ite_eq_left a3,Nat.sub_self]
      refine rfl
    have prefixAcc := openBytes w m p r _ wd buffered (by omega) mark
    have space : (p+1).toNat+(valuesFrom a 1 (n+1) true).length+allowance mx (n+1) ≤ 2^32 := by
      omega
    have body := modelAllIds w a mx (n+1) grown out saved (p+1) 1 (top (arrayAt r t)) true _
      (by omega) tags dataOut prefixAcc (by refine fun _ => ?_; refine stack) (by omega) space
    have start : atIndex w a (1 : Word).toNat = w := by
      have firstId : prior a 1 = 0 := by simp only [prior,countedText,root]; refine rfl
      simp only [atIndex,one,firstId,counted]
      have eq : byte 0 = modelId w := reset.symm
      simp only [eq]
      refine rfl
    simp only [one] at start
    simp only [one,start,encoder,Resume.binding,List.append_assoc] at body
    simp only [encoder,Resume.binding,List.append_assoc]
    refine precede (chain rootPath openPath) body

theorem beginModel (l : Layout) (a : Row) (mx n : Nat) (ok : Mixed a (n+1))
    (arena : Arena l a mx) (reset : modelId l = 0) :
    AfterScan l a (modelSpace a (n+1) mx) (modelPart a (n+1)) := by
  refine fun mem saved pos t pre data acc fit =>
    let m := writeBytes mem pos.toNat 2 14896
    let p := pos+2
    let v := resizeTo l (pos.toNat+18)
    by
      have dom := arena.1
      have low := acc.1
      have fits : pos.toNat+123 ≤ 2^32 := by simp only [modelSpace,allowance] at fit; omega
      have add : p.toNat = pos.toNat+2 := Nat.mod_eq_of_lt (by omega : pos.toNat+2 < 2^32)
      have piece := pairPiece mem pos.toNat 14896 48 58 rfl rfl
      have old := transfer acc (new := m) (by refine fun x _ lt => ?_; refine piece.2.1 x (Or.inl lt))
      have buffered : Flat.Acc l m p (pre ++ [48,58]) := by
        simp only [Flat.Acc,add]
        refine joinSpan old piece.1
      have kept := retain l a mx mem m arena data (by
        refine fun x lt _ => ?_; refine piece.2.1 x (Or.inl (by omega)))
      have ⟨_,prefixPath⟩ := switchModel l mem saved (byte (prior a (Flight.nodeCount a))) pos t dom reset (by omega)
      have vd : Domain v := (resizeBounds l (pos.toNat+18) dom (by omega)).1
      have grown : Arena v a mx := ⟨vd,arena.2⟩
      have body := beginArray v a mx n ok grown reset m saved p t _ kept buffered
        (by simp only [modelSpace] at fit; omega)
      simp only [List.append_assoc] at body
      simp only [modelPart,List.append_assoc]
      refine precede prefixPath body

theorem mixedNext (l : Layout) (a : Row) (mx n : Nat) (mem : Mem) (ok : Mixed a (n+1))
    (arena : Arena l a mx) (reset : modelId l = 0) (data : DataAt mem a)
    (budget : (base l).toNat+(rowsFrom a 0 (n+1+1)).length+modelSpace a (n+1) mx ≤ 2^32)
    (here : (base l).toNat ≤ l.1*65536) :
    Streams encoder l (call encoder (Resume.returned (passZero l mem) 0)) (Flight.encode a) := by
  have ⟨_,_,count,_,root,_,tags⟩ := ok
  have valid : ValidSlices a := by
    refine fun j more str => ?_
    cases j with
    | zero => refine False.elim ((by decide : (5 : Nat) ≠ 4) (Eq.trans root.symm str))
    | succ k =>
      have eq : Flight.nodeCount a = 1+(n+1) := Eq.trans count (Nat.add_comm _ _)
      refine memberSlices a 1 (n+1) tags _ (Nat.succ_pos _) (Nat.lt_of_lt_of_eq more eq) str
  have tail : ∀ v, Arena v a mx → modelId v = modelId l → AfterScan v a (modelSpace a (n+1) mx) (modelPart a (n+1)) := by
    refine fun v good eq => ?_
    refine beginModel v a mx n ok good (Eq.trans eq reset)
  have room : 6*mx+120 ≤ modelSpace a (n+1) mx := by simp only [modelSpace,allowance]; omega
  have blank : Flat.Acc l mem (base l) [] := by
    refine ⟨rfl,fun j h => ?_⟩
    refine False.elim (Nat.not_lt_zero j h)
  have path := scanAllIds l a mx _ (n+1+1) _ arena valid room tail mem 0 (base l) 0 zeroes []
    (by simp only [count]; refine Nat.zero_add _) data blank here budget
  have enter : ∀ f, call encoder (Resume.returned (passZero l mem) 0) (f+9) =
      runGo encoder f (scanCursor l mem 0 0 (base l) 0 zeroes 9) [] := by
    simp only [encoder,Resume.binding]
    refine fun f => ?_
    refine rfl
  simp only [mixedLaw a n ok]
  refine earlier 9 enter (path [])

theorem literalTable (mem : Mem) (tab : tables mem) : holds mem 288 litTable := by
  have agree : ∀ j : Fin 59, Flight.byteAt quoteTable (32+j.val) = Flight.byteAt litTable j.val :=
    by decide +kernel
  refine fun j h => ?_
  have len : litTable.length = 59 := rfl
  have full : quoteTable.length = 256 := by decide +kernel
  have addr : 288+j = 256+(32+j) := by omega
  simp only [addr,tab (32+j) (by omega)]
  refine agree ⟨j,h⟩

theorem heapReady (a : Row) (arg : Word) (mx n : Nat)
    (count : Flight.nodeCount a = n+1) (size : a.length = Flight.heapBase a + Flight.heapBytes a)
    (small : n+1 < 2^27) (fit : alignedBase a+65552 ≤ 2^32)
    (width : ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx) :
    let l := heapLayout a arg (n+1)
    Arena l a mx ∧ (base l).toNat = alignedBase a ∧
    (cap l).toNat+16 = pageCount (alignedBase a+65552)*65536 := by
  have heap : Flight.heapBase a = 16+16*(n+1) := by simp only [Flight.heapBase,count]
  have addr : (base (heapLayout a arg (n+1))).toNat = alignedBase a := by
    have x : (65536 : Word).toNat = 65536 := rfl
    have y : (79 : Word).toNat = 79 := rfl
    simp only [alignedBase] at fit
    simp only [heapLayout,base,outputBase,byte,align16,BitVec.toNat_add,BitVec.toNat_ofNat,x,y,alignedBase]
    omega
  have pages : (heapLayout a arg (n+1)).1 = pageCount (alignedBase a+65552) := by
    simp only [← addr]; refine rfl
  have ⟨lo,_,hi⟩ := rounded _ fit
  have gap : 65536+a.length ≤ alignedBase a := by simp only [alignedBase]; omega
  have limit : (cap (heapLayout a arg (n+1))).toNat+16 = (heapLayout a arg (n+1)).1*65536 :=
    cachedNat (heapLayout a arg (n+1)).1 (by omega) (Nat.le_trans (Nat.le_of_eq pages) hi)
  have nodes : (total (heapLayout a arg (n+1))).toNat = n+1 :=
    Nat.mod_eq_of_lt (by omega : n+1 < 2^32)
  have start : 65536+a.length ≤ (base (heapLayout a arg (n+1))).toNat :=
    Nat.le_trans gap (Nat.le_of_eq addr.symm)
  have nodeEnd : 65552+16*(total (heapLayout a arg (n+1))).toNat ≤
      (base (heapLayout a arg (n+1))).toNat := by simp only [nodes]; omega
  have dom : Domain (heapLayout a arg (n+1)) :=
    ⟨by omega,Nat.le_trans (Nat.le_of_eq pages) hi,by simp only [nodes]; refine small,
     nodeEnd,Nat.le_trans (Nat.le_add_right _ _) (Nat.le_of_eq limit),Resume.positive arg⟩
  refine ⟨⟨dom,Eq.trans count nodes.symm,size,start,width⟩,addr,?_⟩
  simp only [limit,pages]

-- A sufficient Wasm32 domain for every chunk, including no yield
-- before the model. Use actual concatenated bytes, not heap size: many
-- different nodes can select the very same string.
theorem mixedStream (mem : Mem) (arg : Word) (a : Row) (mx n : Nat) (ok : Mixed a (n+1))
    (small : n+1+1 < 2^27) (fit : alignedBase a+65552 ≤ 2^32)
    (width : ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx)
    (budget : alignedBase a+(Flight.encode a).length+allowance mx (n+1) ≤ 2^32) (tab : tables mem) :
    let size := byte a.length
    let ready := prepared mem size
    let l := heapLayout a arg (n+1+1)
    let started := passZero l (writeArena mem a)
    invoke encoder 0 [.i32 size] (Resume.fresh mem) 58 = Resume.done ready 65536 [] ∧
    invoke encoder 1 [.i32 arg] { Resume.returned ready 65536 with mem := writeArena ready.mem a } 58 =
      Resume.done started 0 [] ∧
    Streams encoder l (call encoder (Resume.returned started 0)) (Flight.encode a) := by
  have ⟨arena,addr,limit⟩ := heapReady a arg mx (n+1) ok.2.2.1 ok.2.2.2.1 small fit width
  have gap : 65536+a.length ≤ alignedBase a := by simp only [alignedBase]; omega
  have high : (outputBase (byte a.length)).toNat = alignedBase a := addr
  have ⟨_,magic,count,size,root,_,members⟩ := ok
  simp only [Flight.heapBase,count] at size
  have upload := arenaUpload mem a
  have table := tableUpload mem a tab
  have no : ∀ k j, Members a j k → ∀ i, j ≤ i → i < j+k → Flight.tagOf a i ≠ 3 := by
    refine Nat.rec ?_ ?_
    · refine fun j _ i lo hi => ?_; refine False.elim (Nat.not_lt_of_ge lo hi)
    · refine fun k ih j ms i lo hi => ?_
      cases Nat.eq_or_lt_of_le lo with
      | inl eq =>
        cases eq
        cases ms.1 with
        | inl str => simp only [str.1]; decide
        | inr lit =>
          have ⟨key,h⟩ := lit
          simp only [h]; cases key with
          | mk x y => cases x <;> cases y <;> decide +kernel
      | inr lt => refine ih (j+1) ms.2 i lt (by omega)
  have pairs : Pairs (writeArena mem a) a := by
    refine fun j more tag => ?_
    cases j with
    | zero => simp only [root] at tag; cases tag
    | succ k => refine False.elim (no _ _ members _ (by omega) (by omega) tag)
  have data : DataAt (writeArena mem a) a := ⟨upload,table,literalTable _ table,pairs⟩
  refine ⟨prepareArray rest unused mem _ (by omega) (by omega),
    startHeap _ arg a _ magic count size (by omega) (by omega) small upload,
    mixedNext _ a mx n _ ok arena rfl data ?_ ?_⟩
  · simp only [mixedLaw a n ok,List.length_append,List.length_cons,List.length_nil] at budget
    simp only [addr,modelSpace]
    omega
  · have lower := (rounded _ fit).1
    simp only [addr]
    have pages : (heapLayout a arg (n+1+1)).1 = pageCount (alignedBase a+65552) := by
      simp only [← addr]; refine rfl
    simp only [pages]
    omega

end Quote
