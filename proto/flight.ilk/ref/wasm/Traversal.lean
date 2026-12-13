namespace Quote
open IlkLean.Wasm Lit Next Flat

-- Local node rules for the two inductions. Their
-- endpoints and buffers are exactly the ones in scanStep and nestedStep.
def ScanLeg (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail) (pre : Row) :=
  ∃ v f log out q u, Leg nestedCode a (pre ++ fragment a i.toNat).length f (scanCursor l mem saved (byte (prior a i.toNat)) pos i t 9)
    (scanCursor v out saved (byte (prior a (i.toNat+1))) q (i+1) u 80) log ∧
    Arena v a mx ∧ base v = base l ∧ modelId v = modelId l ∧ q.toNat ≤ v.1*65536 ∧
    DataAt out a ∧ Flat.Acc l out q (pre ++ fragment a i.toNat)

def ScanRule (a : Row) (mx : Nat) := ∀ (l : Layout) (mem : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row), (base l).toNat = alignedBase a → ∀ (_ok : Arena l a mx) (_data : DataAt mem a) (_more : i.toNat < Flight.nodeCount a)
    (_valid : Flight.tagOf a i.toNat = 4 → StringNode a i.toNat)
    (_acc : Flat.Acc l mem pos pre) (_here : pos.toNat ≤ l.1*65536) (_fit : pos.toNat+6*mx+120 ≤ 2^32),
    ScanLeg l a mx mem saved pos i t pre

def ModelRule (a : Row) (mx : Nat) := ∀ (l : Layout) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames), (base l).toNat = alignedBase a → ∀ (_ok : Arena l a mx) (_buf : Buffer l a m pos pre st)
    (_more : i.toNat < Flight.nodeCount a) (_node : WalkNode a i.toNat) (_keys : KeyWidths a mx)
    (_depthOk : opens a i.toNat = true → st.length < 64)
    (_here : pos.toNat+1 ≤ l.1*65536) (_fit : pos.toNat+6*mx+120 ≤ 2^32),
    ∃ v f log o q u, Leg nestedCode a (pre ++ segment a i.toNat st).length f (again (atIndex l a i.toNat) m saved (level st) pos i t)
      (nextHead (atIndex v a (i.toNat+1)) o saved (level (advance a i.toNat st)) q (i+1) u (bypassCut a i.toNat)) log ∧
      Arena v a mx ∧ base v = base l ∧ Buffer v a o q (pre ++ segment a i.toNat st) (advance a i.toNat st) ∧
      q.toNat+1 ≤ v.1*65536

theorem nodeRange (l : Layout) (a : Row) (i : Word) (mx : Nat) (ok : Arena l a mx)
    (more : i.toNat < Flight.nodeCount a) : NodeRange a (ptr i).toNat := by
  have count := ok.2.1
  have addr := (Flat.index l i ok.1 (by omega)).1
  simp only [NodeRange,Flight.heapBase,addr]; and_intros <;> omega

theorem nodeLeg {a : Row} {n k p low : Nat} {s t u : State} {log : List Store}
    (x : NodePath nestedCode p n s t) (span : NodeRange a p) (y : Leg nestedCode a low k t u log) :
    Leg nestedCode a low (k+n) s u log := by
  refine ⟨chain x.1 y.1,fun len bound => ?_⟩
  refine (joinRoute (a := a) (len := len) ⟨x.1,x.2 a len span⟩ ⟨y.1,y.2 len bound⟩).2

-- Only string work after PC 36 remains in the first pass.
def StringLeg (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail) (pre : Row) :=
  ∃ v f log out q u, Leg nestedCode a (pre ++ fragment a i.toNat).length f
    (rowAt (textWorld l mem saved 0 (byte (prior a i.toNat)) 0) pos (i+1)
      (source l mem (ptr i)) (field mem i) (ptr i,t.2) 36 stringLabels)
    (scanCursor v out saved (byte (prior a (i.toNat+1))) q (i+1) u 80) log ∧
    Arena v a mx ∧ base v = base l ∧ modelId v = modelId l ∧ q.toNat ≤ v.1*65536 ∧
    DataAt out a ∧ Flat.Acc l out q (pre ++ fragment a i.toNat)

def StringRule (a : Row) (mx : Nat) := ∀ (l : Layout) (mem : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row), (base l).toNat = alignedBase a → ∀ (_ok : Arena l a mx) (_data : DataAt mem a) (_more : i.toNat < Flight.nodeCount a)
    (_str : StringNode a i.toNat)
    (_acc : Flat.Acc l mem pos pre) (_here : pos.toNat ≤ l.1*65536) (_fit : pos.toNat+6*mx+120 ≤ 2^32),
    1024 ≤ Flight.fieldA a i.toNat → StringLeg l a mx mem saved pos i t pre

-- Below 1024 bytes the classifier returns before its first heap read.
theorem shortScan (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail) (pre : Row)
    (ok : Arena l a mx) (data : DataAt mem a) (more : i.toNat < Flight.nodeCount a) (str : StringNode a i.toNat)
    (acc : Flat.Acc l mem pos pre) (here : pos.toNat ≤ l.1*65536) (short : Flight.fieldA a i.toNat < 1024) :
    StringLeg l a mx mem saved pos i t pre :=
  let id := byte (prior a i.toNat)
  let s := textWorld l mem saved 0 id 0
  let src := source l mem (ptr i)
  let len := field mem i
  let u : Tail := (ptr i,t.2.1,len,src,t.2.2.2.2)
  let caller := rowAt s pos (i+1) src len (ptr i,t.2) 39 stringLabels
  by
    have ⟨dom,count,size,gap,_⟩ := ok
    have ⟨_,lengthField,sz,_⟩ := slice l mem a i data.1 dom count size gap more str.2.1
    have small : len.toNat < 1024 := Nat.lt_of_le_of_lt (Nat.le_of_eq lengthField) short
    have upper := unitsBound _ str.2.2
    have text : Flight.isTextRow (Flight.strOf a i.toNat) = false := by
      have no : decide (1024 ≤ Flight.units (Flight.strOf a i.toNat)) = false :=
        decide_eq_false (by omega : ¬ 1024 ≤ Flight.units (Flight.strOf a i.toNat))
      refine congr (congrArg Bool.and no) (Eq.refl (Flight.wellFormed (Flight.strOf a i.toNat)))
    have no : countedText a i.toNat = false := by simp only [countedText,text,Bool.and_false]
    have eq := skipId a _ no
    have test : Clean classifier 6 (rowAt s pos (i+1) src len (ptr i,t.2) 36 stringLabels)
        (ts caller src len 0 0 0 0 0 0 3 [] [.i32 (boolI32 (decide (len.toNat < 1024)))]) := by
      refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_; refine fun _ _ => ?_; refine rfl
    simp only [decide_eq_true small] at test
    have skip : Clean classifier 5 (ts caller src len 0 0 0 0 0 0 3 [] [.i32 1])
        (scanCursor l mem saved id pos (i+1) u 80) := by
      refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_; refine fun _ _ => ?_; refine rfl
    have path := cleanChain test skip
    simp only [← textBinding,encoder,Resume.binding] at path
    simp only [StringLeg,eq.1,eq.2,List.append_nil]
    refine ⟨l,_,_,mem,pos,u,⟨path.1,by refine fun n _ => ?_; refine path.2 a n⟩,ok,rfl,rfl,here,data,acc⟩

theorem shortStrings (a : Row) (mx : Nat) (short : mx < 1024) : StringRule a mx := by
  refine fun l mem saved pos i t pre addr ok data more str acc here fit long => ?_
  have bound := ok.2.2.2.2 _ more str.1
  refine False.elim (Nat.not_le_of_gt short (Nat.le_trans long bound))

theorem longStrings (a : Row) (mx : Nat) : StringRule a mx := by
  refine fun l mem saved pos i t pre addr ok data more str acc here fit _ => ?_
  have ⟨v,f,log,out,q,u,body,post⟩ := stringBody l a mx mem saved pos i t pre ok data more str acc here fit
  have low := acc.1
  have endAt := post.2.2.2.2.2.1
  simp only [encoder,Resume.binding] at body
  refine ⟨v,f,log,out,q,u,⟨body.1,?_⟩,post⟩
  refine fun n enough => ?_
  refine body.2 a n ⟨rfl,by omega,by omega⟩

theorem firstPass (a : Row) (mx : Nat) : ScanRule a mx :=
  fun l mem saved pos i t pre baseEq ok data more valid acc here fit =>
  let id := byte (prior a i.toNat)
  let s := textWorld l mem saved 0 id 0
  by
    have span := nodeRange l a i mx ok more
    have ⟨node,_,kind,_⟩ := nodeFacts l a mx mem i ok data more
    have count := ok.2.1
    have low := acc.1
    have room : (ptr i).toNat+12 ≤ l.1*65536 := by omega
    have enter := inspectNodePath l mem saved id pos i t (by omega) room
    simp only [encoder,Resume.binding] at enter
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
      have cmp : Clean nestedCode 2 (inspecting s pos i t 25 [.i32 (tag mem i)])
          (inspecting s pos i t 27 [.i32 (boolI32 (decide (tag mem i = 4)))]) := by
        refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
        refine fun f log => ?_
        refine rfl
      simp only [decide_eq_false word] at cmp
      have jump : Clean nestedCode 1 (inspecting s pos i t 27 [.i32 0]) (inspecting s pos i t 80) :=
        cleanOne rfl (by refine fun _ _ => ?_; refine rfl)
      have eq := skipId a _ no
      have skip := cleanChain cmp jump
      simp only [ScanLeg,eq.1,eq.2,List.append_nil]
      refine ⟨l,_,_,mem,pos,(ptr i,t.2),nodeLeg enter span ⟨skip.1,by refine fun len _ => ?_; refine skip.2 a len⟩,ok,rfl,rfl,here,data,acc⟩
    | inl str =>
      have tagEq : tag mem i = 4 := Eq.trans kind (congrArg byte str)
      have fields := scanStringPath l mem saved id pos i t room
      simp only [encoder,Resume.binding] at fields
      simp only [tagEq] at enter
      have body : StringLeg l a mx mem saved pos i t pre := by
        cases Nat.lt_or_ge (Flight.fieldA a i.toNat) 1024 with
        | inl short => refine shortScan l a mx mem saved pos i t pre ok data more (valid str) acc here short
        | inr long => refine longStrings a mx l mem saved pos i t pre baseEq ok data more (valid str) acc here fit long
      have ⟨v,f,log,out,q,u,path,post⟩ := body
      refine ⟨v,_,log,out,q,u,nodeLeg (nodeJoin enter fields) span path,post⟩

-- PC 188 has the marked stack and any separator already buffered. The
-- remaining rule must account for all stores up to the next node or cut.
def DispatchRule (a : Row) (mx : Nat) := ∀ (l : Layout) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames), (base l).toNat = alignedBase a → Arena l a mx →
    Buffer l a m pos (pre ++ comma (isKey a i.toNat) st) (marked (isKey a i.toNat) st) →
    i.toNat < Flight.nodeCount a → WalkNode a i.toNat → KeyWidths a mx →
    (opens a i.toNat = true → st.length < 64) →
    pos.toNat+need (byte (Flight.tagOf a i.toNat)) (field m i)+119 ≤ l.1*65536 →
    ∃ f log o q u, Leg nestedCode a (pre ++ segment a i.toNat st).length f
      (atPC (world (atIndex l a i.toNat) m saved (level (marked (isKey a i.toNat) st))) pos (i+1)
        (stringLocals (ptr i) (byte (Flight.tagOf a i.toNat)) (field m i) t) 188)
      (nextHead (atIndex l a (i.toNat+1)) o saved (level (advance a i.toNat st)) q (i+1) u (bypassCut a i.toNat)) log ∧
      Buffer l a o q (pre ++ segment a i.toNat st) (advance a i.toNat st) ∧ q.toNat+1 ≤ l.1*65536

theorem commaBound (a : Row) (j : Nat) (st : Frames) : (comma (isKey a j) st).length ≤ (segment a j st).length := by
  cases h : isKey a j <;> simp only [segment,h,ite_true,Bool.false_eq_true,ite_false,List.length_append] <;> omega

theorem secondPass (a : Row) (mx : Nat) (dispatch : DispatchRule a mx) : ModelRule a mx := by
  refine fun l m saved pos i t pre st baseEq ok buf more node keys depthOk here fit => ?_
  have ⟨v,k,ws,b,p,d,enter,good,same,after,room⟩ := enterNode l a mx m saved pos i t pre st ok buf more node keys here fit
  have ⟨f,log,o,q,u,path,post⟩ := dispatch v b saved p i d pre st (Eq.trans (congrArg BitVec.toNat same) baseEq)
    good after more node keys depthOk room
  refine ⟨v,_,_,o,q,u,⟨chain enter.1 path.1,?_⟩,good,same,post⟩
  refine fun n enough => ?_
  have low := buf.2.1.1
  have endAt := after.2.1.1
  have le := commaBound a i.toNat st
  have suffixPath := path.2 n enough
  simp only [List.length_append,same] at endAt enough
  have prefixPath := enter.2 a n ⟨nodeRange l a i mx ok more,by omega,by omega⟩
  refine (joinRoute (a := a) (len := n) ⟨enter.1,prefixPath⟩ ⟨path.1,suffixPath⟩).2

def ModelFlow (l : Layout) (a : Row) (mx n : Nat) :=
  ∀ (m : Mem) (saved pos i : Word) (t : Tail) (pre : Row) (st : Frames),
    i.toNat+n = Flight.nodeCount a → Shaped a i.toNat n st → Buffer l a m pos pre st →
    pos.toNat+1 ≤ l.1*65536 → pos.toNat+(remaining a i.toNat n st).length+6*mx+120 ≤ 2^32 →
    Flow nestedCode a (base l) pre.length (again (atIndex l a i.toNat) m saved (level st) pos i t)

theorem modelFlow (l : Layout) (a : Row) (mx n : Nat) (nodes : Nodes a) (keys : KeyWidths a mx) (ok : Arena l a mx)
    (addr : (base l).toNat = alignedBase a) (rule : ModelRule a mx) : ModelFlow l a mx n := by
  refine Nat.rec (motive := fun k => ∀ v, Arena v a mx → (base v).toNat = alignedBase a → ModelFlow v a mx k) ?_ ?_ n l ok addr
  · refine fun v good baseEq m saved pos i t pre st count valid buf here fit => ?_
    have endAt : i.toNat ≥ Flight.nodeCount a := Nat.le_of_eq count.symm
    have ⟨xs,ek,eq,done⟩ := valid
    simp only [Flight.shapeGo,ite_eq_left endAt] at done
    have empty := (Bool.and_eq_true_iff.mp done).1
    have nil : xs = [] := by
      cases xs with
      | nil => refine rfl
      | cons x ys => cases empty
    cases nil
    cases st with
    | cons x xs => cases eq
    | nil =>
      have low := buf.2.1.1
      have eq : i = total v := BitVec.eq_of_toNat_eq (Eq.trans count good.2.1)
      cases eq
      have fin := finish rest unused (atIndex v a (total v).toNat) m saved pos t good.1
        ⟨(by omega : (base v).toNat ≤ pos.toNat),by omega⟩ (by omega : pos.toNat+1 ≤ v.1*65536)
      refine finishFlow (atIndex v a (total v).toNat) a m saved pos t pre baseEq buf.2.1 fin
  · refine fun k ih w good baseEq m saved pos i t pre st count valid buf here fit => ?_
    have more : i.toNat < Flight.nodeCount a := by omega
    have node := nodes _ more
    have inc := (nodeFacts w a mx m i good buf.1 more).2.1
    have ⟨depthOk,validNext⟩ := shapeStep a _ k st more valid
    have law := segmentLaw a _ k st more node
    have ⟨v,_,_,o,q,u,path,arena,same,after,space⟩ := rule w m saved pos i t pre st baseEq good buf more node keys
      depthOk here (by omega)
    have before := buf.2.1.1
    have post := after.2.1.1
    simp only [law,List.length_append] at fit
    simp only [same,List.length_append] at post
    have next := ih v arena (Eq.trans (congrArg BitVec.toNat same) baseEq)
    have countNext : (i+1).toNat+k = Flight.nodeCount a := by omega
    simp only [← inc] at validNext
    have fits : q.toNat+(remaining a (i+1).toNat k (advance a i.toNat st)).length+6*mx+120 ≤ 2^32 := by
      simp only [inc]; omega
    have stay := next o saved q (i+1) u _ _ countNext validNext after space fits
    refine flowBefore path (by simp only [List.length_append]; omega) ?_
    simp only [inc] at stay
    cases cut : bypassCut a i.toNat with
    | true => simp only [same] at stay; refine stay
    | false =>
      have blank : Acc v o (base v) [] := by
        refine ⟨rfl,fun j h => ?_⟩; refine False.elim (Nat.not_lt_zero j h)
      have resume := next o (i+1) (base v) (i+1) zeroes [] _ countNext validNext
        ⟨after.1,blank,after.2.2⟩ (by simp only [same]; omega) (by simp only [same]; omega)
      simp only [inc] at resume
      have link := modelLink (atIndex v a (i.toNat+1)) a o saved _ q (i+1) u _ after.2.1 stay resume
      simp only [← same]; refine link

theorem switchFlow (l : Layout) (a : Row) (mx : Nat) (nodes : Nodes a) (keys : KeyWidths a mx) (ok : Flight.WellFormed a)
    (arena : Arena l a mx) (reset : modelId l = 0) (addr : (base l).toNat = alignedBase a) (rule : ModelRule a mx)
    (mem : Mem) (saved pos : Word) (t : Tail) (pre : Row) (data : DataAt mem a) (acc : Acc l mem pos pre)
    (fit : pos.toNat+nestedSpace a mx ≤ 2^32) :
    Flow nestedCode a (base l) pre.length (scanCursor l mem saved (byte (prior a (Flight.nodeCount a))) pos (total l) t 9) :=
    let m := writeBytes mem pos.toNat 2 14896
    let p := pos+2
    let v := resizeTo l (pos.toNat+18)
    by
      simp only [nestedSpace] at fit
      have dom := arena.1
      have low := acc.1
      have add : p.toNat = pos.toNat+2 := Nat.mod_eq_of_lt (by omega : pos.toNat+2 < 2^32)
      have piece := pairPiece mem pos.toNat 14896 48 58 rfl rfl
      have buf : Buffer l a mem pos pre [] := ⟨data,acc,by decide,True.intro⟩
      have post := outputBuffer l a mem m pos p pre [48,58] [] arena.2.2.2.1 buf
        (by refine fun x lt => ?_; refine piece.2.1 x (Or.inl lt)) (by simp only [add]; refine piece.1)
      have ⟨_,prefixPath,allowed⟩ := switchRoute l mem saved (byte (prior a (Flight.nodeCount a))) pos t dom reset (by omega)
      have ⟨vd,space,_⟩ := resizeBounds l (pos.toNat+18) dom (by omega)
      have grown : Arena v a mx := ⟨vd,arena.2⟩
      have valid : Shaped a 0 (Flight.nodeCount a) [] := ⟨[],false,rfl,(Bool.and_eq_true_iff.mp ok).2⟩
      have z : (0 : Word).toNat = 0 := rfl
      have start : atIndex v a 0 = v := by
        have eq : byte (prior a 0) = modelId v := reset.symm
        simp only [atIndex,eq,counted]; refine rfl
      have body := modelFlow v a mx (Flight.nodeCount a) nodes keys grown addr rule m saved p 0 t _ [] (Nat.zero_add _) valid post
        (by omega : p.toNat+1 ≤ (resizeTo l (pos.toNat+18)).1*65536) (by simp only [z]; omega)
      simp only [z,start,List.length_append,List.length_cons,List.length_nil] at body
      simp only [encoder,Resume.binding] at prefixPath allowed
      refine flowBefore ⟨prefixPath,?_⟩ (by omega) body
      refine fun len enough => ?_; refine allowed a len (by omega) (by omega)

def ScanFlow (l : Layout) (a : Row) (extra n : Nat) :=
  ∀ (mem : Mem) (saved pos i : Word) (t : Tail) (pre : Row),
    i.toNat+n = Flight.nodeCount a → DataAt mem a → Flat.Acc l mem pos pre →
    pos.toNat ≤ l.1*65536 → pos.toNat+(rowsFrom a i.toNat n).length+extra ≤ 2^32 →
    Flow nestedCode a (base l) pre.length (scanCursor l mem saved (byte (prior a i.toNat)) pos i t 9)

theorem scanFlow (l : Layout) (a : Row) (mx n : Nat) (nodes : Nodes a) (keys : KeyWidths a mx) (ok : Flight.WellFormed a)
    (arena : Arena l a mx) (reset : modelId l = 0) (addr : (base l).toNat = alignedBase a) (valid : ValidSlices a)
    (scanRule : ScanRule a mx) (modelRule : ModelRule a mx) : ScanFlow l a (nestedSpace a mx) n := by
  have room : 6*mx+120 ≤ nestedSpace a mx := by simp only [nestedSpace]; omega
  refine Nat.rec (motive := fun k => ∀ v, Arena v a mx → modelId v = 0 → (base v).toNat = alignedBase a →
    ScanFlow v a (nestedSpace a mx) k) ?_ ?_ n l arena reset addr
  · refine fun l goodL reset eqBase mem saved pos i t pre count data acc _ fit => ?_
    have endAt : i = total l := BitVec.eq_of_toNat_eq (Eq.trans count goodL.2.1)
    have eq : i.toNat = Flight.nodeCount a := count
    have run := switchFlow l a mx nodes keys ok goodL reset eqBase modelRule mem saved pos t pre data acc fit
    simp only [← eq,← endAt] at run
    refine run
  · refine fun k ih l goodL reset eqBase mem saved pos i t pre count data acc here fit => ?_
    have more : i.toNat < Flight.nodeCount a := by omega
    have inc := (nodeFacts l a mx mem i goodL data more).2.1
    have ⟨v,_,_,out,q,u,path,good,same,idEq,space,kept,post⟩ := scanRule l mem saved pos i t pre eqBase goodL data more
      (valid _ more) acc here (by omega)
    have start := acc.1
    have last := post.1
    simp only [rowsFrom,List.length_append] at fit
    simp only [List.length_append] at last
    have nextCount : (i+1).toNat+k = Flight.nodeCount a := by omega
    have nextFit : q.toNat+(rowsFrom a (i+1).toNat k).length+nestedSpace a mx ≤ 2^32 := by
      simp only [inc]; omega
    have blank : Flat.Acc v out (base v) [] := by
      refine ⟨rfl,fun j h => ?_⟩
      refine False.elim (Nat.not_lt_zero j h)
    have moved : Flat.Acc v out q (pre ++ fragment a i.toNat) := by
      simp only [Flat.Acc,same]; refine post
    have stay := ih v good (Eq.trans idEq reset) (Eq.trans (congrArg BitVec.toNat same) eqBase) out saved q (i+1) u _ nextCount kept moved space nextFit
    have resume := ih v good (Eq.trans idEq reset) (Eq.trans (congrArg BitVec.toNat same) eqBase) out (i+1) (base v) (i+1) zeroes [] nextCount kept blank
      (by simp only [same]; omega) (by simp only [same]; omega)
    have link := scanLink v a out saved (byte (prior a (i+1).toNat)) q (i+1) u _ moved stay resume
    simp only [inc,same] at link
    refine flowBefore path (by simp only [List.length_append]; omega) link

theorem nextFlow (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (nodes : Nodes a) (keys : KeyWidths a mx) (ok : Flight.WellFormed a)
    (arena : Arena l a mx) (reset : modelId l = 0) (data : DataAt mem a)
    (budget : (base l).toNat+(Flight.encode a).length+6*mx+120 ≤ 2^32) (here : (base l).toNat ≤ l.1*65536) :
    (base l).toNat = alignedBase a → ScanRule a mx → ModelRule a mx →
    Flow nestedCode a (base l) 0 (entryState nestedCode 5 [] (Resume.returned (passZero l mem) 0)) := by
  refine fun addr sr mr => ?_
  have valid : ValidSlices a := by
    refine fun j more str => ?_
    cases nodes j more with
    | inl key => refine False.elim ((by decide : (8 : Nat) ≠ 4) (Eq.trans key.1.symm str))
    | inr val =>
      cases val with
      | inl num => refine False.elim ((by decide : (3 : Nat) ≠ 4) (Eq.trans num.symm str))
      | inr val =>
        cases val with
        | inl box =>
          have h := (boxTests _ box.1).2.2
          simp only [str] at h; cases h
        | inr member => refine memberSlices a j 1 ⟨member,True.intro⟩ j (Nat.le_refl _) (Nat.lt_succ_self _) str

  have blank : Flat.Acc l mem (base l) [] := by
    refine ⟨rfl,fun j h => ?_⟩; refine False.elim (Nat.not_lt_zero j h)
  have fit : (base l).toNat+(rowsFrom a 0 (Flight.nodeCount a)).length+nestedSpace a mx ≤ 2^32 := by
    simp only [nestedLaw,nestedRow,List.length_append,List.length_cons,List.length_nil] at budget
    simp only [nestedSpace]; omega
  have path := scanFlow l a mx (Flight.nodeCount a) nodes keys ok arena reset addr valid sr mr mem 0 (base l) 0 zeroes []
    (Nat.zero_add _) data blank here fit
  refine flowClean (cleanQuiet _ 9 _ _ (by refine fun _ _ => ?_; refine rfl) ?_) path
  refine fun _ _ => ?_; refine rfl

theorem bySegments (arg : Word) (a : Row) (mx n : Nat) (ok : Flight.WellFormed a)
    (nodes : Nodes a) (keys : KeyWidths a mx) (count : Flight.nodeCount a = n+1) (small : n+1 < 2^27)
    (fit : alignedBase a+65552 ≤ 2^32)
    (width : ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx)
    (budget : alignedBase a+(Flight.encode a).length+6*mx+120 ≤ 2^32)
    (mr : DispatchRule a mx) : Regional checked arg a :=
  let mem := Decimal.mem
  let tab := initialTables
  let dig := initialPairs a
  by
    have header := ok
    simp only [Flight.WellFormed,Flight.wellFormedArena,Bool.and_eq_true_iff] at header
    have ⟨⟨⟨⟨⟨⟨⟨_,magic⟩,_⟩,_⟩,_⟩,_⟩,len⟩,_⟩ := header
    have size := eq_of_beq len
    have ⟨arena,addr,_⟩ := heapReady a arg mx n count size small fit width
    have gap : 65536+a.length ≤ alignedBase a := by simp only [alignedBase]; omega
    have high : (outputBase (byte a.length)).toNat = alignedBase a := addr
    simp only [Flight.heapBase,count] at size
    have upload := arenaUpload mem a
    have table := tableUpload mem a tab
    have pairs := pairsKeep mem (writeArena mem a) a dig (by
      refine fun x lt => ?_; simp only [writeArena,ite_eq_right (by omega : ¬ (65536 ≤ x ∧ x < 65536+a.length))])
    have data : DataAt (writeArena mem a) a := ⟨upload,table,literalTable _ table,pairs⟩
    have whole := wholeEncoder arg a mx n ok nodes keys count small fit width budget
    have ⟨_,_,_,_,k,trace⟩ := whole
    simp only [count] at trace
    simp only [Regional,count]
    refine ⟨whole,prepareSafe a mem _ (by omega) (by omega),
      startSafe a arg _ _ (eq_of_beq magic) count size (by omega) (by omega) small upload,
      k,weave _ _ _ _ _ trace ?_⟩
    simp only [moduleBinding,encoder,Resume.binding]
    refine nextFlow _ a mx _ nodes keys ok arena rfl data (by simp only [addr]; refine budget) ?_ addr (firstPass a mx) (secondPass a mx mr) (k+2)
    have lower := (rounded _ fit).1
    have pages : (heapLayout a arg (n+1)).1 = pageCount (alignedBase a+65552) := by
      simp only [← addr]; refine rfl
    simp only [addr,pages]; omega

end Quote
