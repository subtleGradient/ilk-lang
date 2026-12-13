namespace Quote
open IlkLean.Wasm Lit Next Flat

-- The law stack is top first. Older frames occupy lower addresses. The
-- inactive bytes in a popped frame do not participate in the invariant.
abbrev Frames := List (Nat × Nat × Bool)
def level (st : Frames) := byte st.length
def edge (st : Frames) := 11264+8*st.length

def Cell (mem : Mem) (b k r : Nat) (fst : Bool) :=
  readBytes mem b 4 = r ∧ readBytes mem (b+4) 1 = k ∧ readBytes mem (b+5) 1 = flag fst

def Live (mem : Mem) : Frames → Prop
  | [] => True
  | (k,r,f)::st => Container k ∧ 0 < r ∧ r < 2^32 ∧ Cell mem (edge st) k r f ∧ Live mem st

def Buffer (l : Layout) (a : Row) (mem : Mem) (pos : Word) (pre : Row) (st : Frames) :=
  DataAt mem a ∧ Flat.Acc l mem pos pre ∧ st.length ≤ 64 ∧ Live mem st

theorem slotFacts (st : Frames) (small : st.length < 64) :
    (slot (level st+1)).toNat = edge st ∧ level st+1 ≠ 0 ∧ edge st+8 ≤ 11776 := by
  have one : (1 : Word).toNat = 1 := rfl
  have baseAddr : (↑(11256 : Nat) : Word).toNat = 11256 := rfl
  have len : (level st+1).toNat = st.length+1 := by
    simp only [level,byte,BitVec.toNat_add,BitVec.toNat_ofNat,one]; omega
  refine ⟨?_,?_,by simp only [edge]; omega⟩
  · simp only [slot,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,baseAddr,len,edge]; omega
  · refine fun h => ?_
    refine Nat.succ_ne_zero _ (Eq.trans len.symm (congrArg BitVec.toNat h))

theorem levelCons (x : Nat × Nat × Bool) (st : Frames) : level (x::st) = level st+1 := by
  refine BitVec.eq_of_toNat_eq ?_
  have one : (1 : Word).toNat = 1 := rfl
  simp only [level,byte,List.length_cons,BitVec.toNat_add,BitVec.toNat_ofNat,one]; omega

theorem cellKeep (m o : Mem) (b k r : Nat) (f : Bool) (cell : Cell m b k r f)
    (keep : ∀ x, b ≤ x → x < b+6 → o x = m x) : Cell o b k r f := by
  simp only [Cell,readBytes,Nat.add_assoc,Nat.reduceAdd,keep b (by omega) (by omega),
    keep (b+1) (by omega) (by omega),keep (b+2) (by omega) (by omega),
    keep (b+3) (by omega) (by omega),keep (b+4) (by omega) (by omega),keep (b+5) (by omega) (by omega)]
  refine cell

theorem liveKeep (m o : Mem) (st : Frames) (live : Live m st)
    (keep : ∀ x, x < edge st → o x = m x) : Live o st := by
  refine List.rec (motive := fun xs => Live m xs → (∀ x, x < edge xs → o x = m x) → Live o xs)
    (fun _ _ => True.intro) ?_ st live keep
  refine fun x xs ih h eq => ?_
  cases x with
  | mk k pair =>
    cases pair with
    | mk r f =>
      have ⟨kind,lo,hi,cell,tail⟩ := h
      have endEq : edge ((k,r,f)::xs) = edge xs+8 := by simp only [edge,List.length_cons]; omega
      refine ⟨kind,lo,hi,cellKeep m o _ _ _ _ cell ?_,ih tail ?_⟩
      · refine fun j _ lt => ?_; refine eq j (by omega)
      · refine fun j lt => ?_; refine eq j (by omega)

-- Neither the live stack nor decimal scratch overlaps a table or the arena.
theorem keepBuffer (l : Layout) (a : Row) (m o : Mem) (pos : Word) (pre : Row)
    (gap : 65536+a.length ≤ (base l).toNat) (data : DataAt m a) (acc : Flat.Acc l m pos pre)
    (keep : ∀ x, x < pos.toNat → x < 11264 ∨ 11808 ≤ x → o x = m x) :
    DataAt o a ∧ Flat.Acc l o pos pre := by
  have len := acc.1
  have tab : tables o := by
    have size : quoteTable.length = 256 := by decide +kernel
    refine fun j h => ?_
    simp only [keep (256+j) (by omega) (by omega)]; refine data.2.1 j h
  have pairs := pairsKeep m o a data.2.2.2 (by refine fun x lt => ?_; refine keep x (by omega) (by omega))
  refine ⟨⟨?_,tab,literalTable _ tab,pairs⟩,transfer acc ?_⟩
  · refine fun j h => ?_
    simp only [keep (65536+j) (by omega) (by omega)]; refine data.1 j h
  · refine fun x lo hi => ?_; refine keep x hi (by omega)

theorem scratchBuffer (l : Layout) (a : Row) (m o : Mem) (pos q : Word) (pre part : Row) (st : Frames)
    (gap : 65536+a.length ≤ (base l).toNat) (buf : Buffer l a m pos pre st)
    (keep : ∀ x, x < pos.toNat → x < 11776 ∨ 11808 ≤ x → o x = m x) (span : Span o pos.toNat q.toNat part) :
    Buffer l a o q (pre ++ part) st := by
  have ⟨data,acc,small,live⟩ := buf
  have ⟨kept,old⟩ := keepBuffer l a m o pos pre gap data acc (by refine fun x h safe => ?_; refine keep x h (by omega))
  have low := acc.1
  refine ⟨kept,joinSpan old span,small,liveKeep m o st live ?_⟩
  refine fun x lt => ?_; simp only [edge] at lt; refine keep x (by omega) (by omega)

theorem outputBuffer (l : Layout) (a : Row) (m o : Mem) (pos q : Word) (pre part : Row) (st : Frames)
    (gap : 65536+a.length ≤ (base l).toNat) (buf : Buffer l a m pos pre st)
    (keep : ∀ x, x < pos.toNat → o x = m x) (span : Span o pos.toNat q.toNat part) :
    Buffer l a o q (pre ++ part) st := by
  refine scratchBuffer l a m o pos q pre part st gap buf (by refine fun x lt _ => ?_; refine keep x lt) span

theorem countWritten (mem : Mem) (b : Nat) (r : Word) :
    readBytes (writeBytes mem b 4 r.toNat) b 4 = r.toNat := by
  have load : ∀ j, j < 4 → (writeBytes mem b 4 r.toNat (b+j)).toNat = r.toNat / 2^(8*j) % 256 := by
    refine fun j h => ?_; refine writtenAt _ _ _ _ j h
  have z := load 0 (by decide)
  simp only [Nat.add_zero] at z
  simp only [readBytes,Nat.add_assoc,Nat.reduceAdd,z,load 1 (by decide),load 2 (by decide),load 3 (by decide),
    Nat.reduceMul,Nat.reducePow,Nat.pow_zero,Nat.div_one]
  omega

theorem changeCount (l : Layout) (a : Row) (m : Mem) (pos : Word) (pre : Row) (st : Frames)
    (k r : Nat) (f : Bool) (v : Word) (gap : 65536+a.length ≤ (base l).toNat)
    (buf : Buffer l a m pos pre ((k,r,f)::st)) :
    let o := setCount m (level st+1) v
    Buffer l a o pos pre st ∧ Cell o (edge st) k v.toNat f :=
  let o := setCount m (level st+1) v
  by
    have ⟨data,acc,small,_,_,_,cell,live⟩ := buf
    simp only [List.length_cons] at small
    have ⟨addr,_,hi⟩ := slotFacts st small
    have lo : 11264 ≤ edge st := Nat.le_add_right _ _
    have keep : ∀ x, x < edge st ∨ edge st+4 ≤ x → o x = m x := by
      simp only [o,setCount,addr]; refine storeFrame _ _ _ _
    have ⟨data',acc'⟩ := keepBuffer l a m o pos pre gap data acc
      (by refine fun x _ h => ?_; refine keep x (by omega))
    refine ⟨⟨data',acc',by omega,liveKeep m o st live ?_⟩,?_,?_,?_⟩
    · refine fun x lt => ?_; refine keep x (Or.inl lt)
    · simp only [setCount,addr]; refine countWritten _ _ _
    · simp only [readBytes,show setCount m (level st+1) v = o from rfl,keep (edge st+4) (by omega)]; refine cell.2.1
    · simp only [readBytes,show setCount m (level st+1) v = o from rfl,keep (edge st+5) (by omega)]; refine cell.2.2

-- At PC 350 a completed value still owes every trailing parent its
-- decrement. No cursor or chunk test occurs inside this loop.
def Unwind (l : Layout) (a : Row) (st : Frames) :=
  ∀ (m : Mem) (saved pos i : Word) (t : Tail) (pre : Row), Buffer l a m pos pre st →
    pos.toNat+st.length+1 ≤ l.1*65536 →
    ∃ f log o q u, Steps (Resume.code rest unused) f
      (atPC (world l m saved (level st)) pos i t 350 closing)
      (Flat.check l o saved (level (Flight.complete st).2) q i u) log ∧
      Buffer l a o q (pre ++ (Flight.complete st).1) (Flight.complete st).2 ∧ q.toNat+1 ≤ l.1*65536

theorem unwindAll (l : Layout) (a : Row) (st : Frames) (dom : Domain l)
    (gap : 65536+a.length ≤ (base l).toNat) : Unwind l a st := by
  refine List.rec (motive := Unwind l a) ?_ ?_ st
  · refine fun m saved pos i t pre buf space => ?_
    have donePath : Steps (Resume.code rest unused) 3 (atPC (world l m saved 0) pos i t 350 closing)
        (Flat.check l m saved 0 pos i t) := by
      refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    simp only [Flight.complete,List.append_nil]
    refine ⟨_,_,m,pos,t,donePath,buf,space⟩
  · refine fun x xs ih m saved pos i t pre buf space => ?_
    cases x with
    | mk k pair =>
      cases pair with
      | mk r fst =>
        have ⟨_,_,small,kind,positive,limit,cell,_⟩ := buf
        simp only [List.length_cons] at small space
        have ⟨addr,nz,high⟩ := slotFacts xs small
        have pages := dom.1
        have max := dom.2.1
        have fits : (slot (level xs+1)).toNat+6 ≤ l.1*65536 := by omega
        have rn : (byte r).toNat = r := Nat.mod_eq_of_lt limit
        have read : readBytes m (slot (level xs+1)).toNat 4 = (byte r).toNat := by
          simp only [addr,rn]; refine cell.1
        have dec := decrementAt rest unused l m saved (level xs+1) pos i (byte r) t fits nz read
        have one : (1 : Word).toNat = 1 := rfl
        have leftEq : (byte r-1).toNat = r-1 := by simp only [BitVec.toNat_sub,one,rn]; omega
        cases Decidable.em (r ≤ 1) with
        | inl last =>
          have zero : byte r-1 = 0 := BitVec.eq_of_toNat_eq (by omega : (byte r-1).toNat = 0)
          simp only [zero] at dec
          have ⟨parents,newCell⟩ := changeCount l a m pos pre xs k r fst 0 gap buf
          have tagEq : readBytes (setCount m (level xs+1) 0) ((slot (level xs+1)).toNat+4) 1 = k := by
            simp only [addr]; refine newCell.2.1
          have pop := popAt rest unused l _ saved (level xs+1) pos i t fits (by omega) k kind tagEq
          have sub : level xs+1-1 = level xs := by
            refine BitVec.eq_of_toNat_eq ?_
            simp only [BitVec.toNat_add,BitVec.toNat_sub,one]; omega
          simp only [sub] at pop
          have add : (pos+1).toNat = pos.toNat+1 := Nat.mod_eq_of_lt (by omega : pos.toNat+1 < 2^32)
          have span : Span (writeBytes (setCount m (level xs+1) 0) pos.toNat 1 (Flight.closer k).toNat) pos.toNat (pos+1).toNat [Flight.closer k] := by
            simp only [add]; refine singleton (Flight.closer k) ?_
            cases kind with
            | inl h => cases h; refine writtenAt _ _ _ _ 0 (by decide)
            | inr h => cases h; refine writtenAt _ _ _ _ 0 (by decide)
          have after := outputBuffer l a _ _ _ _ _ _ _ gap parents
            (by refine fun j h => ?_; refine storeFrame _ _ _ _ j (Or.inl h)) span
          have ⟨_,_,o,q,u,path,out,room⟩ := ih _ saved _ i (withRem (level xs+1) t 0) _ after (by omega)
          simp only [List.append_assoc,List.cons_append,List.nil_append] at out
          simp only [Flight.complete,ite_eq_left last,levelCons]
          refine ⟨_,_,o,q,u,chain (chain dec pop) path,out,room⟩
        | inr more =>
          have ne : byte r-1 ≠ 0 := by
            refine fun h => ?_
            have z : (byte r-1).toNat = 0 := congrArg BitVec.toNat h
            omega
          have ⟨parents,newCell⟩ := changeCount l a m pos pre xs k r fst (byte r-1) gap buf
          simp only [leftEq] at newCell
          have stop : ∀ s : State, ∀ u : Tail, Steps (Resume.code rest unused) 2 (atPC s pos i (withRem (level xs+1) u (byte r-1)) 367 closing)
              (atPC s pos i (withRem (level xs+1) u (byte r-1)) 389) := by
            refine fun s u => ?_
            have branch : step (Resume.code rest unused) (atPC s pos i (withRem (level xs+1) u (byte r-1)) 368 closing [.i32 (byte r-1)]) =
                if byte r-1 = 0 then Outcome.next (atPC s pos i (withRem (level xs+1) u (byte r-1)) 369 closing) []
                else Outcome.next (atPC s pos i (withRem (level xs+1) u (byte r-1)) 389) [] := rfl
            refine chain (n := 1) (a := []) ?_ (single (Eq.trans branch (ite_eq_right ne)))
            refine single rfl
          simp only [Flight.complete,ite_eq_right more,List.append_nil,levelCons]
          refine ⟨_,_,_,pos,_,chain dec (stop _ t),⟨parents.1,parents.2.1,small,kind,by omega,by omega,newCell,
            parents.2.2.2⟩,by omega⟩

-- A push initializes the count and packs the kind and first-item flag.
theorem pushBuffer (l : Layout) (a : Row) (m : Mem) (pos : Word) (pre : Row) (st : Frames)
    (r : Word) (k : Nat) (box : Container k) (gap : 65536+a.length ≤ (base l).toNat) (buf : Buffer l a m pos pre st)
    (small : st.length < 64) (nz : r ≠ 0) (fit : pos.toNat+1 < 2^32) :
    Buffer l a (pushedAt m pos (level st+1) r k) (pos+1) (pre ++ [opener k]) ((k,r.toNat,true)::st) :=
  let b := edge st
  let mid := writeBytes m pos.toNat 1 (opener k).toNat
  let num := writeBytes mid b 4 r.toNat
  let o := writeBytes num (b+4) 2 (k+256)
  by
    have ⟨addr,_,high⟩ := slotFacts st small
    have lo : 11264 ≤ b := Nat.le_add_right _ _
    have hi : b+8 ≤ 11776 := high
    have low := buf.2.1.1
    have add : (pos+1).toNat = pos.toNat+1 := Nat.mod_eq_of_lt fit
    have span : Span mid pos.toNat (pos+1).toNat [opener k] := by
      simp only [add]; refine singleton (opener k) ?_
      have h := writtenAt m pos.toNat 1 (opener k).toNat 0 (by decide)
      simp only [Nat.add_zero,Nat.mul_zero,Nat.pow_zero,Nat.div_one] at h
      refine Eq.trans h (Nat.mod_eq_of_lt (opener k).toBitVec.isLt)
    have post := outputBuffer l a m mid _ _ _ _ _ gap buf
      (by refine fun x h => ?_; refine storeFrame _ _ _ _ x (Or.inl h)) span
    have keep : ∀ x, x < b ∨ b+6 ≤ x → o x = mid x := by
      refine fun x h => ?_
      refine Eq.trans (storeFrame num (b+4) 2 (k+256) x (by omega)) (storeFrame mid b 4 r.toNat x (by omega))
    have ⟨data,acc⟩ := keepBuffer l a mid o _ _ gap post.1 post.2.1
      (by refine fun x _ h => ?_; refine keep x (by omega))
    have live := liveKeep mid o st post.2.2.2 (by refine fun x h => ?_; refine keep x (Or.inl h))
    have cnt : readBytes o b 4 = r.toNat := by
      have same : ∀ x, x < b+4 → o x = num x := by
        refine fun x h => ?_; refine storeFrame _ _ _ _ x (Or.inl h)
      simp only [readBytes,Nat.add_assoc,Nat.reduceAdd,same b (by omega),same (b+1) (by omega),
        same (b+2) (by omega),same (b+3) (by omega)]
      refine countWritten mid b r
    have kind : readBytes o (b+4) 1 = k := by
      have h : (o (b+4)).toNat = k := by
        have h := writtenAt num (b+4) 2 (k+256) 0 (by decide)
        have eq : (k+256)/2^(8*0)%256 = k := by
          cases box with
          | inl a => cases a; decide
          | inr a => cases a; decide
        refine Eq.trans h eq
      simp only [readBytes,h,Nat.mul_zero,Nat.add_zero]
    have fst : readBytes o (b+5) 1 = 1 := by
      have h : (o (b+5)).toNat = 1 := by
        have h := writtenAt num (b+4) 2 (k+256) 1 (by decide)
        have eq : (k+256)/2^(8*1)%256 = 1 := by
          cases box with
          | inl a => cases a; decide
          | inr a => cases a; decide
        refine Eq.trans h eq
      simp only [readBytes,h]
    have eq : pushedAt m pos (level st+1) r k = o := by simp only [pushedAt,setCount,addr]; refine rfl
    simp only [eq]
    refine ⟨data,acc,small,box,?_,r.isLt,⟨cnt,kind,fst⟩,live⟩
    refine Nat.pos_of_ne_zero ?_
    refine fun h => ?_; refine nz (BitVec.eq_of_toNat_eq h)

def marked (key : Bool) : Frames → Frames
  | [] => []
  | (k,r,f)::st => if key || k == Flight.tArray then (k,r,false)::st else (k,r,f)::st

def comma (key : Bool) : Frames → Row
  | [] => []
  | (k,_,f)::_ => if key || k == Flight.tArray then sep f else []

theorem markBuffer (l : Layout) (a : Row) (m : Mem) (pos : Word) (pre : Row) (st : Frames)
    (k r : Nat) (fst : Bool) (gap : 65536+a.length ≤ (base l).toNat)
    (buf : Buffer l a m pos pre ((k,r,fst)::st)) (fit : pos.toNat+1 < 2^32) :
    Buffer l a (markItem m pos (level st+1) fst) (dest pos fst) (pre ++ sep fst) ((k,r,false)::st) ∧
    (dest pos fst).toNat ≤ pos.toNat+1 := by
  have ⟨data,acc,small,box,lo,hi,cell,parents⟩ := buf
  simp only [List.length_cons] at small
  have ⟨addr,_,high⟩ := slotFacts st small
  have low : 11264 ≤ edge st := Nat.le_add_right _ _
  cases fst with
  | false =>
    have add : (dest pos false).toNat = pos.toNat+1 := Nat.mod_eq_of_lt fit
    have span : Span (markItem m pos (level st+1) false) pos.toNat (dest pos false).toNat [44] := by
      simp only [add]; refine singleton 44 (writtenAt m pos.toNat 1 44 0 (by decide))
    refine ⟨outputBuffer _ _ _ _ _ _ _ _ _ gap buf ?_ span,Nat.le_of_eq add⟩
    refine fun x h => ?_; refine storeFrame m pos.toNat 1 44 x (Or.inl h)
  | true =>
    have keep := storeFrame m (edge st+5) 1 0
    have ⟨new,old⟩ := keepBuffer l a m (writeBytes m (edge st+5) 1 0) pos pre gap data acc
      (by refine fun x _ h => ?_; refine keep x (by omega))
    have live := liveKeep m (writeBytes m (edge st+5) 1 0) st parents
      (by refine fun x h => ?_; refine keep x (by omega))
    have cnt : readBytes (writeBytes m (edge st+5) 1 0) (edge st) 4 = r := by
      simp only [readBytes,Nat.add_assoc,Nat.reduceAdd,keep (edge st) (by omega),keep (edge st+1) (by omega),
        keep (edge st+2) (by omega),keep (edge st+3) (by omega)]
      refine cell.1
    have kind : readBytes (writeBytes m (edge st+5) 1 0) (edge st+4) 1 = k := by
      simp only [readBytes,keep (edge st+4) (by omega)]; refine cell.2.1
    have bit := writtenAt m (edge st+5) 1 0 0 (by decide)
    simp only [Nat.add_zero] at bit
    simp only [markItem,ite_true,addr,sep,List.append_nil]
    refine ⟨⟨new,old,small,box,lo,hi,⟨cnt,kind,?_⟩,live⟩,Nat.le_succ _⟩
    simp only [readBytes,bit]; refine rfl

abbrev nestedCode := Resume.code rest unused

theorem separateNode (l : Layout) (a : Row) (m : Mem) (saved pos i p tagWord len : Word)
    (t : Tail) (pre : Row) (st : Frames) (dom : Domain l) (gap : 65536+a.length ≤ (base l).toNat)
    (buf : Buffer l a m pos pre st) (room : pos.toNat+2 ≤ l.1*65536) (key : Bool) (keyEq : decide (tagWord = 8) = key) :
    ∃ f log o q u, Trip nestedCode (OutSpan pos.toNat q.toNat) f
      (atPC (world l m saved (level st)) pos i (stringLocals p tagWord len t) 154)
      (atPC (world l o saved (level (marked key st))) q i (stringLocals p tagWord len u) 188) log ∧
      Buffer l a o q (pre ++ comma key st) (marked key st) ∧ q.toNat ≤ pos.toNat+1 := by
  cases st with
  | nil =>
    simp only [comma,marked,List.append_nil]
    refine ⟨2,[],m,pos,t,?_,buf,Nat.le_succ _⟩
    refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_); refine fun f log => ?_; refine rfl
  | cons x xs =>
    cases x with
    | mk k pair =>
      cases pair with
      | mk r fst =>
        have ⟨_,_,small,kind,_,_,cell,_⟩ := buf
        simp only [List.length_cons] at small
        have ⟨addr,nz,high⟩ := slotFacts xs small
        have pages := dom.1
        have max := dom.2.1
        have fit : (slot (level xs+1)).toNat+6 ≤ l.1*65536 := by omega
        have slots : SlotOK (level xs+1) := by
          simp only [SlotOK,frameBytes,addr,edge,Bool.and_eq_true_iff,inside,decide_eq_true_eq]
          and_intros <;> omega
        cases test : (key || k == Flight.tArray) with
        | false =>
          have obj : k = 6 := by
            cases kind with
            | inl arr => cases arr; cases key <;> cases test
            | inr obj => refine obj
          have no : tagWord ≠ 8 := by
            refine fun h => ?_
            have eq := Eq.trans keyEq.symm (decide_eq_true h)
            simp only [eq,Bool.true_or] at test; cases test
          have enter := skipAt rest unused l m saved (level xs+1) pos i p len tagWord t slots nz no fit
            (by simp only [addr]; refine Eq.trans cell.2.1 obj)
          simp only [marked,comma,test,Bool.false_eq_true,ite_false,List.append_nil,levelCons]
          refine ⟨_,_,_,_,onTop (level xs+1) t,plain enter,buf,Nat.le_succ _⟩
        | true =>
          have choice : k = 5 ∨ (k = 6 ∧ tagWord = 8) := by
            cases kind with
            | inl arr => refine Or.inl arr
            | inr obj =>
              refine Or.inr ⟨obj,of_decide_eq_true (Eq.trans keyEq ?_)⟩
              simp only [obj,show ((6 : Nat) == Flight.tArray) = false from rfl,Bool.or_false] at test
              refine test
          have enter := chooseAt rest unused l m saved (level xs+1) pos i p len tagWord t slots nz k choice fst fit
            (by simp only [addr]; refine cell.2.1) (by simp only [addr]; refine cell.2.2)
          have path := separateAt rest unused l m saved (level xs+1) pos i (stringLocals p tagWord len t) fst slots fit (by omega)
          have post := markBuffer l a m pos pre xs k r fst gap buf (by omega)
          simp only [marked,comma,test,ite_true,levelCons]
          have endAt : (dest pos fst).toNat = pos.toNat+(if fst then 0 else 1) := by
            cases fst with
            | true => refine rfl
            | false => refine Nat.mod_eq_of_lt (by omega : pos.toNat+1 < 2^32)
          simp only [← endAt] at path
          refine ⟨_,_,_,_,onTop (level xs+1) t,link (plain enter) path,post⟩

-- A key calls quote directly with zero extra dollars, even if the same
-- heap slice would be escaped or outlined in a value position.
def keyCaller (s : State) (pos i p len : Word) (t : Tail) :=
  atPC s pos i (stringLocals p 8 len t) 243 (arms.drop 5)

theorem keyFlag (s : State) (pos i p len src : Word) (t : Tail) :
    step nestedCode (atPC s pos i (stringLocals p 8 len t) 241 (arms.drop 5) [.i32 len,.i32 src,.i32 pos]) =
      Outcome.next (atPC s pos i (stringLocals p 8 len t) 242 (arms.drop 5)
        [.i32 0,.i32 len,.i32 src,.i32 pos]) [] := by
  refine rfl

theorem enterKey (l : Layout) (mem : Mem) (saved sp pos i p len : Word) (t : Tail)
    (node : p.toNat+12 ≤ l.1*65536) :
    let s := world l mem saved sp
    Steps nestedCode 19 (atPC s pos i (stringLocals p 8 len t) 188)
      (entry (keyCaller s pos i p len t) pos (source l mem p) len 0 0) :=
  let s := world l mem saved sp
  let src := source l mem p
  let r := stringLocals p 8 len t
  let labels := arms.drop 5
  let args := [Val.i32 (65552 + 16 * total l),.i32 pos]
  by
    have a : Steps nestedCode 14 (atPC s pos i r 188) (atPC s pos i r 238 labels (.i32 p :: args)) := by
      refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have b : step nestedCode (atPC s pos i r 238 labels (.i32 p :: args)) =
        if inBounds s (p.toNat+8) 4 then Outcome.next (atPC s pos i r 239 labels
          (.i32 (byte (readBytes mem (p.toNat+8) 4)) :: args)) [] else .trap "out of bounds load" := rfl
    have c : Steps nestedCode 2 (atPC s pos i r 239 labels (.i32 (byte (readBytes mem (p.toNat+8) 4)) :: args))
        (atPC s pos i r 241 labels [.i32 len,.i32 src,.i32 pos]) := by
      refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have call : Steps nestedCode 1 (atPC s pos i r 242 labels [.i32 0,.i32 len,.i32 src,.i32 pos])
        (entry (keyCaller s pos i p len t) pos src len 0 0) := single rfl
    have nb : inBounds s (p.toNat+8) 4 = true := decide_eq_true node
    refine chain (chain (chain a (single (Eq.trans b (ite_eq_left nb)))) c)
      (chain (single (keyFlag s pos i p len src t)) call)

theorem keyColon (l : Layout) (mem : Mem) (saved sp pos i p len q : Word) (t : Tail)
    (room : q.toNat+1 ≤ l.1*65536) :
    Steps nestedCode 10 { keyCaller (world l mem saved sp) pos i p len t with stack := [.i32 q] }
      (again l (writeBytes mem q.toNat 1 58) saved sp (q+1) i (stringLocals p 8 len t)) [⟨q.toNat,1⟩] :=
  let s := world l mem saved sp
  let r := stringLocals p 8 len t
  let labels := arms.drop 5
  by
    have a : Steps nestedCode 3 { keyCaller s pos i p len t with stack := [.i32 q] }
        (atPC s q i r 246 labels [.i32 58,.i32 q]) := by
      refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have b : step nestedCode (atPC s q i r 246 labels [.i32 58,.i32 q]) =
        if inBounds s q.toNat 1 then Outcome.next (atPC (world l (writeBytes mem q.toNat 1 58) saved sp)
          q i r 247 labels) [⟨q.toNat,1⟩] else .trap "out of bounds store" := rfl
    have nb : inBounds s q.toNat 1 = true := decide_eq_true room
    refine chain (chain a (single (Eq.trans b (ite_eq_left nb)))) ?_
    refine quiet _ 6 _ _ ?_; refine fun f log => ?_; refine rfl

def KeyNode (a : Row) (j : Nat) := Flight.tagOf a j = 8 ∧
  Flight.fieldB a j + Flight.fieldA a j ≤ Flight.heapBytes a ∧ Flight.wtf8Ok (Flight.strOf a j) = true

theorem emitKey (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (saved pos i : Word) (t : Tail)
    (st : Frames) (pre : Row) (ok : Arena l a mx) (buf : Buffer l a mem pos pre st)
    (more : i.toNat < Flight.nodeCount a) (key : KeyNode a i.toNat)
    (room : pos.toNat+(field mem i).toNat*6+119 ≤ l.1*65536) :
    ∃ f log o q u, Steps nestedCode f (atPC (world l mem saved (level st)) pos (i+1)
      (stringLocals (ptr i) 8 (field mem i) t) 188) (again l o saved (level st) q (i+1) u) log ∧
      Buffer l a o q (pre ++ (Flight.quote (Flight.strOf a i.toNat) ++ [58])) st ∧ q.toNat+1 ≤ l.1*65536 :=
  let p := ptr i
  let len := field mem i
  let src := source l mem p
  let bs := Flight.strOf a i.toNat
  let sp := level st
  let caller := keyCaller (world l mem saved sp) pos (i+1) p len t
  by
    have ⟨dom,count,size,gap,_⟩ := ok
    have ⟨_,_,sz,_,before,read⟩ := slice l mem a i buf.1.1 dom count size gap more key.2.1
    have low := buf.2.1.1
    have max := dom.2.1
    have node := (nodeFacts l a mx mem i ok buf.1 more).1
    have enter := enterKey l mem saved sp pos (i+1) p len t (by omega : (ptr i).toNat+12 ≤ l.1*65536)
    have ⟨_,_,out,q,path,span,high,keep,_⟩ := quoteWtf caller pos src len bs false (List.cons_ne_nil _ _)
      buf.1.2.1 (by omega) read sz key.2.2 (Nat.le_trans before (by omega)) room max
    have space : q.toNat+65 ≤ l.1*65536 := high
    have tail := keyColon l out saved sp pos (i+1) p len q t (by omega)
    have post := outputBuffer l a mem out pos q pre (Flight.quote bs) st gap buf
      (by refine fun x h => ?_; refine keep x (Or.inl h)) span
    have add : (q+1).toNat = q.toNat+1 := Nat.mod_eq_of_lt (by omega : q.toNat+1 < 2^32)
    have colon : Span (writeBytes out q.toNat 1 58) q.toNat (q+1).toNat [58] := by
      simp only [add]; refine singleton 58 (writtenAt _ _ _ _ 0 (by decide))
    have done := outputBuffer l a _ _ _ _ _ _ _ gap post
      (by refine fun x h => ?_; refine storeFrame _ _ _ _ x (Or.inl h)) colon
    simp only [List.append_assoc] at done
    simp only [encoder,Resume.binding] at path
    refine ⟨_,_,_,_,_,chain (chain enter path) tail,done,by omega⟩

def need (tagWord len : Word) := if tagWord = 4 ∨ tagWord = 8 then len.toNat*6 else 0

theorem reserveNode (l : Layout) (m : Mem) (saved sp pos i p k len : Word) (t : Tail)
    (dom : Domain l) (kind : (k = 4 ∨ k = 8) ∨ (k = 3 ∨ k = 5 ∨ k = 6) ∨ ∃ key : Key, k = (pick key).1)
    (fit : pos.toNat+need k len+120 ≤ 2^32) :
    ∃ f, Clean nestedCode f (atPC (world l m saved sp) pos i (stringLocals p k len t) 137)
      (atPC (world (resizeTo l (pos.toNat+need k len+120)) m saved sp) pos i (stringLocals p k len t) 154) := by
  have cache := dom.2.2.2.2.1
  have eq : ∀ g, ensured (world l m saved sp) sp (cap l) g = world (resizeTo l g) m saved sp := by
    refine fun g => ?_
    have h := (streamAfter l m saved 1 (modelId l) sp g).1
    simp only [resizeEq l _ cache] at h
    refine h
  cases kind with
  | inl str =>
    simp only [need,ite_eq_left str] at fit ⊢
    have plan := (stringRoute rest unused (world l m saved sp) pos (cap l) sp i p k len t
      str dom.2.1 cache fit).1
    simp only [Resume.binding,eq] at plan
    refine ⟨_,plan⟩
  | inr fixed =>
    have ne : ¬ (k = 4 ∨ k = 8) := by
      cases fixed with
      | inl arr => cases arr with
        | inl h => cases h; decide
        | inr more => cases more with
          | inl h => cases h; decide
          | inr h => cases h; decide
      | inr lit =>
        have ⟨key,h⟩ := lit
        cases h
        cases key with
        | mk x y => cases x <;> cases y <;> decide +kernel
    simp only [need,ite_eq_right ne,Nat.add_zero] at fit ⊢
    have sel : Clean nestedCode 13 (atPC (world l m saved sp) pos i (stringLocals p k len t) 137)
        (atPC (world l m saved sp) pos i (stringLocals p k len t) 150 outer
          [.i32 (boolI32 (irel .eq k 4) ||| boolI32 (irel .eq k 8)),.i64 0,.i64 (len.setWidth 64 * 6),.i32 pos]) := by
      refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_; refine fun _ _ => ?_; refine rfl
    have no : (boolI32 (irel .eq k 4) ||| boolI32 (irel .eq k 8)) = 0 := by
      cases fixed with
      | inl arr => cases arr with
        | inl h => cases h; decide +kernel
        | inr more => cases more with
          | inl h => cases h; decide +kernel
          | inr h => cases h; decide +kernel
      | inr lit =>
        have ⟨key,h⟩ := lit
        cases h
        cases key with
        | mk x y => cases x <;> cases y <;> decide +kernel
    simp only [no] at sel
    have start : Clean nestedCode 28 (atPC (world l m saved sp) pos i (stringLocals p k len t) 137)
        (checking (world l m saved sp) ⟨5,154,.i32 pos :: .i32 i :: locals (stringLocals p k len t),outer,0,1⟩
          pos 11 0 [.i32 (testCap pos (cap l))] []) := by
      refine cleanChain sel (cleanQuiet _ 15 _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun _ _ => ?_; refine rfl
    have plan := (ensureRoute rest unused (world l m saved sp)
      ⟨5,154,.i32 pos :: .i32 i :: locals (stringLocals p k len t),outer,0,1⟩ pos (cap l) sp 104 dom.2.1 cache fit).1
    have goal : pos.toNat+(104 : Wide).toNat+16 = pos.toNat+120 := rfl
    simp only [goal,eq] at plan
    refine ⟨_,cleanChain start plan⟩

def BoxNode (a : Row) (j : Nat) := Container (Flight.tagOf a j) ∧ Flight.fieldA a j < 2^32
def ValueNode (a : Row) (j : Nat) := Flight.tagOf a j = 3 ∨ BoxNode a j ∨ Member a j
def WalkNode (a : Row) (j : Nat) := KeyNode a j ∨ ValueNode a j
def isKey (a : Row) (j : Nat) := Flight.tagOf a j == Flight.tKey
def KeyWidths (a : Row) (mx : Nat) := ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 8 → Flight.fieldA a j ≤ mx

def opens (a : Row) (j : Nat) :=
  (Flight.tagOf a j == Flight.tArray || Flight.tagOf a j == Flight.tObject) && decide (0 < Flight.fieldA a j)

theorem boxTests (k : Nat) (box : Container k) :
    (k == Flight.tArray || k == Flight.tObject) = true ∧ (k == Flight.tKey) = false ∧
    (k == Flight.tString) = false := by
  cases box with
  | inl h => cases h; refine ⟨rfl,rfl,rfl⟩
  | inr h => cases h; refine ⟨rfl,rfl,rfl⟩

theorem valueNotKey (a : Row) (j : Nat) (val : ValueNode a j) : isKey a j = false := by
  cases val with
  | inl num => simp only [isKey,num]; refine rfl
  | inr val =>
    cases val with
    | inl box => refine (boxTests _ box.1).2.1
    | inr member => refine (memberStep a j member).2.1

def Entry (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames) :=
  ∃ v f log o q u, Trip nestedCode (fun arena n => NodeRange arena (ptr i).toNat ∧ OutSpan pos.toNat q.toNat arena n) f (again (atIndex l a i.toNat) m saved (level st) pos i t)
    (atPC (world (atIndex v a i.toNat) o saved (level (marked (isKey a i.toNat) st))) q (i+1)
      (stringLocals (ptr i) (byte (Flight.tagOf a i.toNat)) (field o i) u) 188) log ∧
    Arena v a mx ∧ base v = base l ∧ Buffer v a o q (pre ++ comma (isKey a i.toNat) st) (marked (isKey a i.toNat) st) ∧
    q.toNat+need (byte (Flight.tagOf a i.toNat)) (field o i)+119 ≤ v.1*65536

theorem reserveFacts (l : Layout) (a : Row) (mx : Nat) (m : Mem) (i : Word)
    (ok : Arena l a mx) (data : DataAt m a) (more : i.toNat < Flight.nodeCount a)
    (node : WalkNode a i.toNat) (keys : KeyWidths a mx) :
    let k := byte (Flight.tagOf a i.toNat)
    ((k = 4 ∨ k = 8) ∨ (k = 3 ∨ k = 5 ∨ k = 6) ∨ ∃ key : Key, k = (pick key).1) ∧
        decide (k = 8) = isKey a i.toNat ∧ need k (field m i) ≤ 6*mx :=
  let k := byte (Flight.tagOf a i.toNat)
  by
    have width := ok.2.2.2.2
    have len := (nodeFacts l a mx m i ok data more).2.2.2
    have facts : ((k = 4 ∨ k = 8) ∨ (k = 3 ∨ k = 5 ∨ k = 6) ∨ ∃ key : Key, k = (pick key).1) ∧
        decide (k = 8) = isKey a i.toNat ∧ need k (field m i) ≤ 6*mx := by
      cases node with
      | inl key =>
        have e : k = 8 := congrArg byte key.1
        have bound := keys _ more key.1
        have str : k = 4 ∨ k = 8 := Or.inr e
        refine ⟨Or.inl str,?_,?_⟩
        · simp only [isKey,key.1,e]; refine rfl
        · simp only [need,ite_eq_left str,field,len,BitVec.toNat_ofNat]; omega
      | inr val =>
        simp only [valueNotKey a _ val]
        cases val with
        | inl num =>
          have e : k = 3 := congrArg byte num
          simp only [e]; refine ⟨Or.inr (Or.inl (Or.inl True.intro)),rfl,Nat.zero_le _⟩
        | inr val =>
          cases val with
          | inl box =>
            have test : (k = 5 ∨ k = 6) ∧ ¬ (k = 4 ∨ k = 8) := by
              cases box.1 with
              | inl h => simp only [k,h]; decide +kernel
              | inr h => simp only [k,h]; decide +kernel
            have no : k ≠ 8 := by refine fun h => ?_; refine test.2 (Or.inr h)
            refine ⟨Or.inr (Or.inl (Or.inr test.1)),decide_eq_false no,?_⟩
            simp only [need,ite_eq_right test.2]; refine Nat.zero_le _
          | inr member =>
            cases member with
            | inl str =>
              have e : k = 4 := congrArg byte str.1
              have bound := width _ more str.1
              have test : k = 4 ∨ k = 8 := Or.inl e
              refine ⟨Or.inl test,by simp only [e]; decide,?_⟩
              simp only [need,ite_eq_left test,field,len,BitVec.toNat_ofNat]; omega
            | inr lit =>
              have ⟨key,eq⟩ := lit
              have e : k = (pick key).1 := by simp only [k,eq,byte,BitVec.ofNat_toNat,BitVec.setWidth_eq]
              have no : ¬ (k = 4 ∨ k = 8) := by
                simp only [e]; cases key with
                | mk x y => cases x <;> cases y <;> decide +kernel
              refine ⟨Or.inr (Or.inr ⟨key,e⟩),decide_eq_false (by refine fun h => ?_; refine no (Or.inr h)),?_⟩
              simp only [need,ite_eq_right no]; refine Nat.zero_le _
    refine facts

theorem enterNode (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames) (ok : Arena l a mx) (buf : Buffer l a m pos pre st)
    (more : i.toNat < Flight.nodeCount a) (node : WalkNode a i.toNat) (keys : KeyWidths a mx)
    (here : pos.toNat+1 ≤ l.1*65536) (fit : pos.toNat+6*mx+120 ≤ 2^32) :
    Entry l a mx m saved pos i t pre st :=
  let k := byte (Flight.tagOf a i.toNat)
  let g := pos.toNat+need k (field m i)+120
  let v := resizeTo l g
  let w := atIndex l a i.toNat
  by
    have ⟨dom,count,size,gap,width⟩ := ok
    have ⟨ptrEnd,_,kind,len⟩ := nodeFacts l a mx m i ok buf.1 more
    have low := buf.2.1.1
    have tags := reserveFacts l a mx m i ok buf.1 more node keys
    have fits : g ≤ 2^32 := by simp only [g,k]; have h := tags.2.2; omega
    have ⟨post,space,_⟩ := resizeBounds l g dom fits
    have good : Arena v a mx := ⟨post,ok.2⟩
    have load := Flat.fetchPath rest unused w m saved pos i t (level st) k
      (by omega : i.toNat < (total l).toNat) (by omega : (ptr i).toNat+8 ≤ l.1*65536) kind
    have ⟨planCost,plan⟩ := reserveNode w m saved (level st) pos (i+1) (ptr i) k (field m i) t dom tags.1 fits
    have room : pos.toNat+need k (field m i)+120 ≤ v.1*65536 := space
    have ⟨steps,log,o,q,u,path,after,high⟩ := separateNode (atIndex v a i.toNat) a m saved pos (i+1) (ptr i) k
      (field m i) t pre st post gap buf (by omega : pos.toNat+2 ≤ v.1*65536) (isKey a i.toNat) tags.2.1
    have same : field o i = field m i := by
      simp only [field,(nodeFacts v a mx o i good after.1 more).2.2.2,len]
    have joined : Trip nestedCode (fun arena n => NodeRange arena (ptr i).toNat ∧ OutSpan pos.toNat q.toNat arena n)
        (steps+(planCost+20)) (again w m saved (level st) pos i t)
        (atPC (world (atIndex v a i.toNat) o saved (level (marked (isKey a i.toNat) st))) q (i+1)
          (stringLocals (ptr i) k (field m i) u) 188) log := by
      refine link (link ⟨load.1,?_⟩ (plain plan)) (reframe path ?_)
      · refine fun arena n h => ?_; refine load.2 arena n h.1
      · refine fun arena n h => ?_; refine h.2
    refine ⟨v,steps+(planCost+20),log,o,q,u,?_,good,rfl,after,?_⟩
    · simp only [same]; refine joined
    · simp only [same]; refine (by omega : q.toNat+need k (field m i)+119 ≤ v.1*65536)

def Value (l : Layout) (a : Row) (m : Mem) (saved pos i : Word) (t : Tail) (st : Frames) :=
  ∃ f log o q u, Steps nestedCode f (atPC (world (atIndex l a i.toNat) m saved (level st)) pos (i+1)
      (stringLocals (ptr i) (byte (Flight.tagOf a i.toNat)) (field m i) t) 188)
    (atPC (world (atIndex l a (i.toNat+1)) o saved (level st)) q (i+1) u 348) log ∧
    Span o pos.toNat q.toNat (tokenAt a i.toNat) ∧ q.toNat+65 ≤ l.1*65536 ∧
    ∀ x, x < pos.toNat → x < 11776 ∨ 11808 ≤ x → o x = m x

def numCaller (s : State) (pos i p len : Word) (t : Tail) :=
  atPC s pos i (stringLocals p 3 len t) 232 (arms.drop 4)

theorem numberCall (l : Layout) (mem : Mem) (saved sp pos i p len : Word) (t : Tail)
    (node : p.toNat+16 ≤ l.1*65536) :
    let s := world l mem saved sp
    Steps nestedCode 15 (atPC s pos i (stringLocals p 3 len t) 188)
      (Decimal.entry (numCaller s pos i p len t) pos (Decimal.wide (readBytes mem (p.toNat+8) 8))) :=
  let s := world l mem saved sp
  let r := stringLocals p 3 len t
  let labels := arms.drop 4
  let bits := Decimal.wide (readBytes mem (p.toNat+8) 8)
  by
    have jump : Steps nestedCode 13 (atPC s pos i r 188) (atPC s pos i r 230 labels [.i32 p,.i32 pos]) := by
      refine quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
    have load : step nestedCode (atPC s pos i r 230 labels [.i32 p,.i32 pos]) =
        if inBounds s (p.toNat+8) 8 then Outcome.next (atPC s pos i r 231 labels [.i64 bits,.i32 pos]) []
        else .trap "out of bounds load" := rfl
    have ok : inBounds s (p.toNat+8) 8 = true := decide_eq_true node
    refine chain (chain jump (single (Eq.trans load (ite_eq_left ok)))) (single rfl)

theorem numericValue (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (st : Frames) (ok : Arena l a mx) (data : DataAt m a) (more : i.toNat < Flight.nodeCount a)
    (node : Flight.tagOf a i.toNat = 3) (low : (base l).toNat ≤ pos.toNat) (room : pos.toNat+119 ≤ l.1*65536) :
    Value l a m saved pos i t st :=
  let v := atIndex l a i.toNat
  let r := stringLocals (ptr i) 3 (field m i) t
  let s := numCaller (world v m saved (level st)) pos (i+1) (ptr i) (field m i) t
  let b := Decimal.wide (Flight.fieldB a i.toNat)
  by
    have ⟨dom,count,size,gap,_⟩ := ok
    have max := dom.2.1
    have heap : Flight.heapBase a = 16+16*(total l).toNat := by simp only [Flight.heapBase,count]
    have ⟨addr,_,_⟩ := Flat.index l i dom (by omega)
    have read : readBytes m ((ptr i).toNat+8) 8 = Flight.fieldB a i.toNat := by
      have eq : (ptr i).toNat+8 = 65536+(16+16*i.toNat+8) := by omega
      simp only [eq]; refine readLe m a data.1 _ 8 (by omega)
    have bits : b.toNat = Flight.fieldB a i.toNat := by
      have bound : ∀ j, Flight.le a j 8 < 2^64 := by
        refine fun j => ?_
        have byte : ∀ k, Flight.byteAt a k < 256 := by refine fun k => ?_; refine UInt8.toNat_lt _
        have h0 := byte j; have h1 := byte (j+1); have h2 := byte (j+2); have h3 := byte (j+3)
        have h4 := byte (j+4); have h5 := byte (j+5); have h6 := byte (j+6); have h7 := byte (j+7)
        simp only [Flight.le,Nat.add_assoc,Nat.reduceAdd]; omega
      refine Nat.mod_eq_of_lt (bound _)
    have enter := numberCall v m saved (level st) pos (i+1) (ptr i) (field m i) t
      (by omega : (ptr i).toNat+16 ≤ l.1*65536)
    simp only [read] at enter
    have valid : NumberRoom s pos := by
      refine ⟨?_,by omega,(by omega : pos.toNat+25 ≤ l.1*65536),by omega⟩
      refine fun bad => ?_; cases bad
    have ⟨⟨f,o,q,log,path,span,keep,_⟩,sizeOut⟩ := formatNumber s pos b valid data.2.2.1 (data.2.2.2 _ more node)
    have len := span.1
    have ret : Steps nestedCode 2 { s with mem := o,stack := [.i32 q] }
        (atPC (world v o saved (level st)) q (i+1) r 348) := by
      refine quiet _ _ _ _ ?_; refine fun fuel priorLog => ?_; refine rfl
    have same : prior a (i.toNat+1) = prior a i.toNat := by simp only [prior,countedText,node]; refine rfl
    have law : tokenAt a i.toNat = Flight.numberText b.toNat := by
      simp only [tokenAt,Flight.scalar,node,bits]; refine rfl
    simp only [Value,atIndex,same,law,node]
    refine ⟨_,_,o,q,r,chain (chain enter path) ret,span,by omega,?_⟩
    refine fun x lt safe => ?_; refine keep x safe (Or.inl lt)

theorem closedValue (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (st : Frames) (ok : Arena l a mx) (data : DataAt m a) (more : i.toNat < Flight.nodeCount a)
    (node : ValueNode a i.toNat) (closed : opens a i.toNat = false)
    (low : (base l).toNat ≤ pos.toNat)
    (room : pos.toNat+need (byte (Flight.tagOf a i.toNat)) (field m i)+119 ≤ l.1*65536) :
    Value l a m saved pos i t st :=
  let v := atIndex l a i.toNat
  let sp := level st
  by
    have max := ok.1.2.1
    have gap := ok.2.2.2.1
    have lo : 65536 ≤ pos.toNat := by omega
    have space : pos.toNat+119 ≤ l.1*65536 := by omega
    cases node with
    | inl num => refine numericValue l a mx m saved pos i t st ok data more num low space
    | inr node =>
      cases node with
      | inl arr =>
        have zero : Flight.fieldA a i.toNat = 0 := by
          simp only [opens,(boxTests _ arr.1).1,Bool.true_and,decide_eq_false_iff_not] at closed
          omega
        have len : field m i = 0 := by simp only [field,(nodeFacts l a mx m i ok data more).2.2.2,zero]; refine rfl
        have same : prior a (i.toNat+1) = prior a i.toNat := by
          simp only [prior,countedText,(boxTests _ arr.1).2.2,Bool.false_and]; refine rfl
        have add : (pos+2).toNat = pos.toNat+2 := Nat.mod_eq_of_lt (by omega : pos.toNat+2 < 2^32)
        have path := pairAt rest unused v m saved sp pos (i+1) (ptr i) t _ arr.1
          (by omega : pos.toNat+2 ≤ l.1*65536)
        simp only [Value,atIndex,same,len]
        refine ⟨_,_,_,_,_,path,?_,by omega,?_⟩
        · simp only [add,tokenAt,Flight.scalar]
          cases arr.1 with
          | inl h => simp only [h]; refine (pairPiece m pos.toNat 23899 91 93 rfl rfl).1
          | inr h => simp only [h]; refine (pairPiece m pos.toNat 32123 123 125 rfl rfl).1
        · refine fun x h _ => ?_; refine storeFrame _ _ _ _ x (Or.inl h)
      | inr val =>
        cases val with
        | inl str =>
          have tagEq : byte (Flight.tagOf a i.toNat) = 4 := congrArg byte str.1
          simp only [tagEq,need,true_or,ite_true] at room
          have jump : Steps nestedCode 11
              (atPC (world v m saved sp) pos (i+1) (stringLocals (ptr i) 4 (field m i) t) 188)
              (atPC (world v m saved sp) pos (i+1) (stringLocals (ptr i) 4 (field m i) t) 253 (arms.drop 6)) := by
            refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
          have ⟨_,_,o,q,u,path,span,high,keep⟩ := stringValue l a mx m saved sp pos i t ok data more str low (by omega)
          simp only [encoder,Resume.binding] at path
          simp only [Value,tagEq]
          refine ⟨_,_,o,q,u,chain jump path,span,high,by refine fun x h _ => ?_; refine keep x h⟩
        | inr lit =>
          cases lit with
          | intro k kind =>
            have tagEq : byte (Flight.tagOf a i.toNat) = (pick k).1 := by
              simp only [kind,byte,BitVec.ofNat_toNat,BitVec.setWidth_eq]
            have no : countedText a i.toNat = false := by simp only [countedText,kind,(literalTests k).1,Bool.false_and]
            have same := (skipId a _ no).1
            have run := Next.literal rest Resume.prep Resume.beginFn Resume.address unused (world v m saved sp) pos
              (.i32 (i+1)) (.i32 (ptr i)) (.i32 (field m i)) (.i32 t.2.2.2.1) (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2)
              k 0 [] lo (by omega : pos.toNat+104 ≤ l.1*65536) max
            have high := (ranges k).2
            have add := run.2.1
            simp only [Value,atIndex,same,tagEq,tokenAt,scalar a _ _ k kind]
            refine ⟨25,writes pos (pick k).2.2.1,moved m pos (pick k).2.1 (pick k).2.2.1,pos+(pick k).2.2.1,
              stringLocals (ptr i) (pick k).1 (field m i) t,?_,⟨Eq.trans (congrArg (Nat.add pos.toNat) (Next.slice k).1.symm)
                add.symm,(Next.output m pos k data.2.2.1 lo).1⟩,by omega,by refine fun x h _ => ?_; refine run.2.2 x h⟩
            refine fun f log => ?_
            refine (Next.literal rest Resume.prep Resume.beginFn Resume.address unused (world v m saved sp) pos
              (.i32 (i+1)) (.i32 (ptr i)) (.i32 (field m i)) (.i32 t.2.2.2.1) (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2)
              k f log lo (by omega : pos.toNat+104 ≤ l.1*65536) max).1

-- Keys and newly opened containers return straight to the node loop.
-- Only a completed value can unwind parents and reach the chunk test.
def bypassCut (a : Row) (j : Nat) := isKey a j || opens a j

def advance (a : Row) (j : Nat) (st : Frames) : Frames :=
  if isKey a j then marked true st
  else if opens a j then (Flight.tagOf a j,Flight.fieldA a j,true)::marked false st
  else (Flight.complete (marked false st)).2

def segment (a : Row) (j : Nat) (st : Frames) : Row :=
  if isKey a j then comma true st ++ (Flight.quote (Flight.strOf a j) ++ [58])
  else comma false st ++ (if opens a j then [opener (Flight.tagOf a j)]
    else tokenAt a j ++ (Flight.complete (marked false st)).1)

def nextHead (l : Layout) (m : Mem) (saved sp q i : Word) (u : Tail) (push : Bool) :=
  if push then again l m saved sp q i u else Flat.check l m saved sp q i u

theorem openFacts (a : Row) (j : Nat) (node : ValueNode a j)
    (push : opens a j = true) : Container (Flight.tagOf a j) ∧ 0 < Flight.fieldA a j ∧ Flight.fieldA a j < 2^32 := by
  cases node with
  | inl num => simp only [opens,num] at push; cases push
  | inr node =>
    cases node with
    | inl box => refine ⟨box.1,of_decide_eq_true (Bool.and_eq_true_iff.mp push).2,box.2⟩
    | inr val =>
      have tests := (memberStep a j val).2.2
      simp only [opens,tests.1,tests.2,Bool.false_or,Bool.false_and] at push
      cases push

theorem markedLength (key : Bool) (st : Frames) : (marked key st).length = st.length := by
  cases st with
  | nil => refine rfl
  | cons x xs =>
    cases x with
    | mk k pair =>
      cases pair with
      | mk r f => cases h : (key || k == Flight.tArray) <;> simp only [marked,h,Bool.false_eq_true,ite_false,ite_true,List.length_cons]

theorem nestedStep (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames) (ok : Arena l a mx) (buf : Buffer l a m pos pre st)
    (more : i.toNat < Flight.nodeCount a) (node : WalkNode a i.toNat) (keys : KeyWidths a mx)
    (depthOk : opens a i.toNat = true → st.length < 64)
    (here : pos.toNat+1 ≤ l.1*65536) (fit : pos.toNat+6*mx+120 ≤ 2^32) :
    ∃ v f log o q u, Steps nestedCode f (again (atIndex l a i.toNat) m saved (level st) pos i t)
      (nextHead (atIndex v a (i.toNat+1)) o saved (level (advance a i.toNat st)) q (i+1) u (bypassCut a i.toNat)) log ∧
      Arena v a mx ∧ base v = base l ∧ Buffer v a o q (pre ++ segment a i.toNat st) (advance a i.toNat st) ∧
      q.toNat+1 ≤ v.1*65536 := by
  have ⟨v,_,_,b,p,d,entryPath,good,same,after,room⟩ := enterNode l a mx m saved pos i t pre st ok buf more node keys here fit
  have enter := entryPath.1
  have ⟨dom,_,_,gap,_⟩ := good
  have low := after.2.1.1
  have max := dom.2.1
  have pages := dom.1
  cases node with
  | inl key =>
    have test : isKey a i.toNat = true := by simp only [isKey,key.1]; refine rfl
    have idEq : prior a (i.toNat+1) = prior a i.toNat := by simp only [prior,countedText,key.1]; refine rfl
    have tagEq : byte (Flight.tagOf a i.toNat) = 8 := congrArg byte key.1
    simp only [test,tagEq] at enter
    simp only [test] at after
    simp only [tagEq,need,or_true,ite_true] at room
    have ⟨_,_,o,q,u,path,post,space⟩ := emitKey (atIndex v a i.toNat) a mx b saved p i d _ _ good after more key room
    simp only [List.append_assoc] at post
    simp only [advance,segment,bypassCut,test,ite_true,Bool.true_or,nextHead,atIndex,idEq]
    refine ⟨v,_,_,o,q,u,chain enter path,good,same,post,space⟩
  | inr node =>
    have test := valueNotKey a _ node
    simp only [test] at enter after
    simp only [advance,segment,bypassCut,test,Bool.false_eq_true,ite_false,Bool.false_or]
    cases push : opens a i.toNat with
    | true =>
      have ⟨kind,positive,limit⟩ := openFacts a _ node push
      have small : (marked false st).length < 64 := by simp only [markedLength]; refine depthOk push
      have ⟨addr,_,hi⟩ := slotFacts (marked false st) small
      have rn : (field b i).toNat = Flight.fieldA a i.toNat := by
        simp only [field,(nodeFacts v a mx b i good after.1 more).2.2.2,BitVec.toNat_ofNat,Nat.mod_eq_of_lt limit]
      have nz : field b i ≠ 0 := by
        refine fun h => ?_
        have z : (field b i).toNat = 0 := congrArg BitVec.toNat h
        omega
      have path := pushAt rest unused (atIndex v a i.toNat) b saved (level (marked false st)) p (i+1) (ptr i) (field b i) d _ kind
        (by omega : (slot (level (marked false st)+1)).toNat+6 ≤ v.1*65536) (by omega : p.toNat+1 ≤ v.1*65536) nz
      have post := pushBuffer v a b p _ _ _ _ kind gap after small nz (by omega)
      have idEq : prior a (i.toNat+1) = prior a i.toNat := by
        simp only [prior,countedText,(boxTests _ kind).2.2,Bool.false_and]; refine rfl
      have add : (p+1).toNat = p.toNat+1 := Nat.mod_eq_of_lt (by omega : p.toNat+1 < 2^32)
      simp only [rn,List.append_assoc] at post
      simp only [nextHead,ite_true,levelCons,atIndex,idEq]
      refine ⟨v,_,_,_,_,_,chain enter path,good,same,post,by omega⟩
    | false =>
      have ⟨_,_,o,q,u,path,span,high,keep⟩ := closedValue v a mx b saved p i d (marked false st) good after.1 more node push
        (by omega) room
      have post := scratchBuffer v a b o p q _ _ _ gap after keep span
      have small := post.2.2.1
      have start : Steps nestedCode 2 (atPC (world (atIndex v a (i.toNat+1)) o saved (level (marked false st))) q (i+1) u 348)
          (atPC (world (atIndex v a (i.toNat+1)) o saved (level (marked false st))) q (i+1) u 350 closing) := by
        refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
      have ⟨_,_,out,z,w,closePath,result,space⟩ := unwindAll (atIndex v a (i.toNat+1)) a (marked false st) dom gap
        o saved q (i+1) u _ post (by omega : q.toNat+(marked false st).length+1 ≤ v.1*65536)
      simp only [List.append_assoc] at result
      simp only [nextHead,Bool.false_eq_true,ite_false]
      refine ⟨v,_,_,out,z,w,chain (chain enter path) (chain start closePath),good,same,result,space⟩

-- Keep shapeGo's actual stack, including the keys it checks at close.
-- The runtime needs only the remaining counts to follow the same pops.
abbrev Shapes := List (Nat × Nat × List Row)
def counts {α : Type} (st : List (Nat × Nat × α)) := st.map (fun x => x.2.1)

theorem markedCounts (key : Bool) (st : Frames) : counts (marked key st) = counts st := by
  cases st with
  | nil => refine rfl
  | cons x xs =>
    cases x with
    | mk k pair =>
      cases pair with
      | mk r f =>
        cases h : (key || k == Flight.tArray) <;> simp only [marked,h,Bool.false_eq_true,ite_false,ite_true] <;> refine rfl

theorem shapeClose (fuel : Nat) (st : Frames) (xs ys : Shapes) (ek : Bool)
    (matchSt : counts xs = counts st) (ok : Flight.closeShape fuel xs = some (ys,ek)) :
    counts ys = counts (Flight.complete st).2 := by
  refine Nat.rec (motive := fun n => ∀ frames : Frames, ∀ shapes : Shapes, counts shapes = counts frames →
    Flight.closeShape n shapes = some (ys,ek) → counts ys = counts (Flight.complete frames).2) ?_ ?_
    fuel st xs matchSt ok
  · refine fun _ _ _ bad => ?_; cases bad
  · refine fun n ih frames shapes eq good => ?_
    cases shapes with
    | nil =>
      cases frames with
      | nil => cases good; refine rfl
      | cons x tail => cases eq
    | cons x tail =>
      cases frames with
      | nil => cases eq
      | cons y restSt =>
        cases x with
        | mk k pair =>
          cases pair with
          | mk r keys =>
            cases y with
            | mk tagN p =>
              cases p with
              | mk leftN flagN =>
                have ⟨same,parents⟩ := List.cons.inj eq
                cases same
                cases Decidable.em (r ≤ 1) with
                | inl last =>
                  simp only [Flight.closeShape,ite_eq_left last] at good
                  simp only [Flight.complete,ite_eq_left last]
                  cases h : (k == Flight.tObject && !(Flight.distinct keys && Flight.jsOrdered keys)) with
                  | true => simp only [h,ite_true] at good; cases good
                  | false =>
                    simp only [h,Bool.false_eq_true,ite_false] at good
                    refine ih restSt tail parents good
                | inr more =>
                  simp only [Flight.closeShape,ite_eq_right more] at good
                  simp only [Flight.complete,ite_eq_right more]
                  cases good
                  refine congrArg (List.cons (r-1)) parents

def Shaped (a : Row) (j n : Nat) (st : Frames) :=
  ∃ xs : Shapes, ∃ ek, counts xs = counts st ∧ Flight.shapeGo a (n+1) j xs ek = true

theorem shapeStep (a : Row) (j n : Nat) (st : Frames) (more : j < Flight.nodeCount a)
    (ok : Shaped a j (n+1) st) :
    (opens a j = true → st.length < 64) ∧ Shaped a (j+1) n (advance a j st) := by
  have ⟨xs,ek,eq,valid⟩ := ok
  have no : ¬ j ≥ Flight.nodeCount a := Nat.not_le_of_lt more
  have len := congrArg List.length eq
  simp only [counts,List.length_map] at len
  simp only [Flight.shapeGo,ite_eq_right no] at valid
  cases early : (decide (j > 0) && xs.isEmpty) <;> cases bad : (!Flight.nodeOk a j) <;>
    simp only [early,bad,Bool.false_eq_true,ite_false,ite_true] at valid
  cases ek with
  | true =>
    simp only [ite_true] at valid
    cases key : (Flight.tagOf a j == Flight.tKey) with
    | false => simp only [bne,key,Bool.not_false,ite_true] at valid; cases valid
    | true =>
      have tagEq : Flight.tagOf a j = 8 := eq_of_beq key
      have notOpen : opens a j = false := by simp only [opens,tagEq]; refine rfl
      simp only [advance,isKey,key,notOpen,ite_true]
      cases xs with
      | nil => simp only [bne,key,Bool.not_true,Bool.false_eq_true,ite_false] at valid
      | cons x tail =>
        cases x with
        | mk k p =>
          cases p with
          | mk r ks =>
            simp only [bne,key,Bool.not_true,Bool.false_eq_true,ite_false] at valid
            refine ⟨?_,⟨(k,r,ks ++ [Flight.strOf a j])::tail,false,?_,valid⟩⟩
            · refine fun impossible => ?_; cases impossible
            · simp only [markedCounts]; refine eq
  | false =>
    cases key : (Flight.tagOf a j == Flight.tKey) with
    | true => simp only [key,Bool.false_eq_true,ite_false,ite_true] at valid
    | false =>
      simp only [key,Bool.false_eq_true,ite_false] at valid
      simp only [advance,isKey,key,Bool.false_eq_true,ite_false]
      cases push : opens a j with
      | true =>
        simp only [opens] at push
        simp only [push,ite_true,len,Flight.maxDepth] at valid
        cases Decidable.em (st.length ≥ 64) with
        | inl full => simp only [ite_eq_left full] at valid; cases valid
        | inr free =>
          simp only [ite_eq_right free] at valid
          simp only [ite_true]
          refine ⟨?_,⟨(Flight.tagOf a j,Flight.fieldA a j,[])::xs,_,?_,valid⟩⟩
          · refine fun _ => ?_; refine Nat.lt_of_not_ge free
          · refine congrArg (List.cons (Flight.fieldA a j)) (Eq.trans eq (markedCounts false st).symm)
      | false =>
        simp only [opens] at push
        simp only [push,Bool.false_eq_true,ite_false] at valid
        simp only [Bool.false_eq_true,ite_false]
        cases h : Flight.closeShape (Flight.maxDepth+1) xs with
        | none => simp only [h] at valid; cases valid
        | some pair =>
          cases pair with
          | mk ys nextKey =>
            simp only [h] at valid
            refine ⟨?_,⟨ys,nextKey,shapeClose _ _ _ _ _ (Eq.trans eq (markedCounts false st).symm) h,valid⟩⟩
            refine fun impossible => ?_; cases impossible

theorem scalarId (a : Row) (j : Nat) (val : ValueNode a j) :
    (Flight.scalar a j (prior a j)).2 = prior a (j+1) := by
  cases val with
  | inl num => simp only [Flight.scalar,prior,countedText,num]; refine rfl
  | inr val =>
    cases val with
    | inl box =>
      cases box.1 with
      | inl arr => simp only [Flight.scalar,prior,countedText,arr]; refine rfl
      | inr obj => simp only [Flight.scalar,prior,countedText,obj]; refine rfl
    | inr member => refine (memberStep a j member).1

def remaining (a : Row) (j n : Nat) (st : Frames) := Flight.modelGo a n j st (prior a j)

theorem modelSeparator (a : Row) (j : Nat) : ∀ xs : Frames, (match xs with
      | (k,r,f)::tail =>
        (if (Flight.tagOf a j == Flight.tKey || k == Flight.tArray) then
          ((if f then [] else [44] : Row),(k,r,false)::tail) else ([],xs))
      | [] => ([],[])) = (comma (isKey a j) xs,marked (isKey a j) xs) := by
    refine fun xs => ?_
    cases xs with
    | nil => refine rfl
    | cons x tail =>
      cases x with
      | mk k p =>
        cases p with
        | mk r f =>
          cases test : (Flight.tagOf a j == Flight.tKey || k == Flight.tArray) <;>
            simp only [comma,marked,isKey,test,ite_true,Bool.false_eq_true,ite_false] <;> refine rfl

theorem segmentLaw (a : Row) (j n : Nat) (st : Frames) (more : j < Flight.nodeCount a) (node : WalkNode a j) :
    remaining a j (n+1) st = segment a j st ++ remaining a (j+1) n (advance a j st) := by
  have no : ¬ j ≥ Flight.nodeCount a := Nat.not_le_of_lt more
  simp only [remaining,Flight.modelGo,ite_eq_right no]
  refine Eq.trans (congrArg (fun z : Row × Frames =>
    if isKey a j then z.1 ++ Flight.quote (Flight.strOf a j) ++ [58] ++ Flight.modelGo a n (j+1) z.2 (prior a j)
    else if opens a j then z.1 ++ [opener (Flight.tagOf a j)] ++
      Flight.modelGo a n (j+1) ((Flight.tagOf a j,Flight.fieldA a j,true)::z.2) (prior a j)
    else z.1 ++ (Flight.scalar a j (prior a j)).1 ++ (Flight.complete z.2).1 ++
      Flight.modelGo a n (j+1) (Flight.complete z.2).2 (Flight.scalar a j (prior a j)).2)
      (modelSeparator a j st)) ?_
  cases node with
  | inl key =>
    have yes : isKey a j = true := by simp only [isKey,key.1]; refine rfl
    have idEq : prior a (j+1) = prior a j := by simp only [prior,countedText,key.1]; refine rfl
    simp only [segment,advance,yes,idEq,ite_true,List.append_assoc]
  | inr val =>
    have test := valueNotKey a j val
    simp only [segment,advance,test,Bool.false_eq_true,ite_false,tokenAt,scalarId a j val]
    cases push : opens a j with
    | false => simp only [Bool.false_eq_true,ite_false,List.append_assoc]
    | true =>
      have box := (openFacts a _ val push).1
      have idEq : prior a (j+1) = prior a j := by
        simp only [prior,countedText,(boxTests _ box).2.2,Bool.false_and]; refine rfl
      simp only [ite_true,idEq,List.append_assoc]

def Nodes (a : Row) := ∀ j, j < Flight.nodeCount a → WalkNode a j

def Walk (l : Layout) (a : Row) (mx n : Nat) :=
  ∀ (m : Mem) (saved pos i : Word) (t : Tail) (pre : Row) (st : Frames),
    i.toNat+n = Flight.nodeCount a → Shaped a i.toNat n st → Buffer l a m pos pre st →
    pos.toNat+1 ≤ l.1*65536 → pos.toNat+(remaining a i.toNat n st).length+6*mx+120 ≤ 2^32 →
    Pending encoder l (again (atIndex l a i.toNat) m saved (level st) pos i t)
      (pre ++ (remaining a i.toNat n st ++ [10]))

theorem resumeWalk (l : Layout) (a : Row) (mx n : Nat) (m : Mem) (saved q i : Word)
    (u : Tail) (pre : Row) (st : Frames) (push : Bool) (ok : Arena l a mx) (ih : Walk l a mx n)
    (count : i.toNat+n = Flight.nodeCount a) (shapeOk : Shaped a i.toNat n st) (buf : Buffer l a m q pre st)
    (here : q.toNat+1 ≤ l.1*65536) (fit : q.toNat+(remaining a i.toNat n st).length+6*mx+120 ≤ 2^32) :
    Pending encoder l (nextHead (atIndex l a i.toNat) m saved (level st) q i u push)
      (pre ++ (remaining a i.toNat n st ++ [10])) :=
  let v := atIndex l a i.toNat
  let bs := remaining a i.toNat n st ++ [10]
  by
    cases push with
    | true => refine ih m saved q i u pre st count shapeOk buf here fit
    | false =>
      have ⟨data,acc,small,live⟩ := buf
      have start := acc.1
      have low : (base l).toNat ≤ q.toNat := by omega
      have ⟨s,link⟩ := cut rest unused v m saved (level st) q i u low ok.1.2.2.2.2.2
        (by omega : q.toNat ≤ l.1*65536)
      have tail : Collect nestedCode v s bs := by
        refine fun b buffered => ?_
        cases Decidable.em (q.toNat-(base v).toNat < (chunk v).toNat) with
        | inl h =>
          simp only [Flat.boundary,ite_eq_left h] at link
          have eq := link.1
          cases eq
          have run := ih m saved q i u b st count shapeOk ⟨data,buffered,small,live⟩ here fit
          simp only [encoder,Resume.binding] at run
          refine run
        | inr h =>
          simp only [Flat.boundary,ite_eq_right h] at link
          have eq := link.1
          cases eq
          have run := ih m i (base l) i zeroes b st count shapeOk ⟨data,buffered,small,live⟩ (by omega) (by omega)
          simp only [encoder,Resume.binding] at run
          refine run
      simp only [encoder,Resume.binding]
      refine collectCut rest unused v m saved (level st) q i u s pre bs acc link tail

theorem walkAll (l : Layout) (a : Row) (mx n : Nat) (nodes : Nodes a) (keys : KeyWidths a mx) (ok : Arena l a mx) : Walk l a mx n := by
  refine Nat.rec (motive := fun k => ∀ v, Arena v a mx → Walk v a mx k) ?_ ?_ n l ok
  · refine fun v good m saved pos i t pre st count valid buf here fit => ?_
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
      simp only [encoder,Resume.binding]
      refine collectFinish rest unused (atIndex v a (total v).toNat) m pos _ pre buf.2.1 fin
  · refine fun k ih w good m saved pos i t pre st count valid buf here fit => ?_
    have more : i.toNat < Flight.nodeCount a := by omega
    have node := nodes _ more
    have inc := (nodeFacts w a mx m i good buf.1 more).2.1
    have ⟨depthOk,validNext⟩ := shapeStep a _ k st more valid
    have law := segmentLaw a _ k st more node
    have ⟨v,_,_,o,q,u,path,arena,same,after,space⟩ := nestedStep w a mx m saved pos i t pre st good buf more node keys
      depthOk here (by omega)
    have before := buf.2.1.1
    have post := after.2.1.1
    simp only [law,List.length_append] at fit
    simp only [same,List.length_append] at post
    have tail := resumeWalk v a mx k o saved q (i+1) u _ _ (bypassCut a i.toNat) arena (ih v arena)
      (by omega) (by simp only [inc]; refine validNext) after space (by simp only [inc]; omega)
    simp only [inc,List.append_assoc,Pending,Streams,same,encoder,Resume.binding] at tail
    simp only [law,List.append_assoc,encoder,Resume.binding]
    refine precede path tail

-- The exported domain uses the package's shapeGo (via WellFormed),
-- not an assumed trace, a host stack or a supplied sequence of pops.
def nestedRow (a : Row) := [48,58] ++ (remaining a 0 (Flight.nodeCount a) [] ++ [10])
def nestedSpace (a : Row) (mx : Nat) := (remaining a 0 (Flight.nodeCount a) []).length+6*mx+122

theorem nestedLaw (a : Row) : Flight.encode a = rowsFrom a 0 (Flight.nodeCount a) ++ nestedRow a := by
  have rows : Flight.textRows a = rowsFrom a 0 (Flight.nodeCount a) := rowsLaw a 0 _ (Nat.zero_add _)
  simp only [Flight.encode,rows,nestedRow,List.append_assoc]; refine rfl

theorem nestedModel (l : Layout) (a : Row) (mx : Nat) (nodes : Nodes a) (keys : KeyWidths a mx) (ok : Flight.WellFormed a)
    (arena : Arena l a mx) (reset : modelId l = 0) : AfterScan l a (nestedSpace a mx) (nestedRow a) := by
  refine fun mem saved pos t pre data acc fit =>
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
      have ⟨_,prefixPath⟩ := switchModel l mem saved (byte (prior a (Flight.nodeCount a))) pos t dom reset (by omega)
      have ⟨vd,space,_⟩ := resizeBounds l (pos.toNat+18) dom (by omega)
      have grown : Arena v a mx := ⟨vd,arena.2⟩
      have valid : Shaped a 0 (Flight.nodeCount a) [] := ⟨[],false,rfl,(Bool.and_eq_true_iff.mp ok).2⟩
      have z : (0 : Word).toNat = 0 := rfl
      have start : atIndex v a 0 = v := by
        have eq : byte (prior a 0) = modelId v := reset.symm
        simp only [atIndex,eq,counted]; refine rfl
      have body := walkAll v a mx (Flight.nodeCount a) nodes keys grown m saved p 0 t _ [] (Nat.zero_add _) valid post
        (by omega : p.toNat+1 ≤ (resizeTo l (pos.toNat+18)).1*65536) (by simp only [z]; omega)
      simp only [z,start,List.append_assoc] at body
      simp only [nestedRow]
      refine precede prefixPath body

theorem nestedNext (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (nodes : Nodes a) (keys : KeyWidths a mx) (ok : Flight.WellFormed a)
    (arena : Arena l a mx) (reset : modelId l = 0) (data : DataAt mem a)
    (budget : (base l).toNat+(Flight.encode a).length+6*mx+120 ≤ 2^32) (here : (base l).toNat ≤ l.1*65536) :
    Streams encoder l (call encoder (Resume.returned (passZero l mem) 0)) (Flight.encode a) := by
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

  have tail : ∀ v, Arena v a mx → modelId v = modelId l → AfterScan v a (nestedSpace a mx) (nestedRow a) := by
    refine fun v good eq => ?_
    refine nestedModel v a mx nodes keys ok good (Eq.trans eq reset)
  have room : 6*mx+120 ≤ nestedSpace a mx := by simp only [nestedSpace]; omega
  have blank : Flat.Acc l mem (base l) [] := by
    refine ⟨rfl,fun j h => ?_⟩; refine False.elim (Nat.not_lt_zero j h)
  have fit : (base l).toNat+(rowsFrom a 0 (Flight.nodeCount a)).length+nestedSpace a mx ≤ 2^32 := by
    simp only [nestedLaw,nestedRow,List.length_append,List.length_cons,List.length_nil] at budget
    simp only [nestedSpace]; omega
  have path := scanAllIds l a mx _ (Flight.nodeCount a) _ arena valid room tail mem 0 (base l) 0 zeroes []
    (Nat.zero_add _) data blank here fit
  have enter : ∀ f, call encoder (Resume.returned (passZero l mem) 0) (f+9) =
      runGo encoder f (scanCursor l mem 0 0 (base l) 0 zeroes 9) [] := by
    simp only [encoder,Resume.binding]; refine fun f => ?_; refine rfl
  simp only [nestedLaw]
  refine earlier 9 enter (path [])

theorem nestedStream (mem : Mem) (arg : Word) (a : Row) (mx n : Nat) (ok : Flight.WellFormed a)
    (nodes : Nodes a) (keys : KeyWidths a mx) (count : Flight.nodeCount a = n+1) (small : n+1 < 2^27)
    (fit : alignedBase a+65552 ≤ 2^32)
    (width : ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx)
    (budget : alignedBase a+(Flight.encode a).length+6*mx+120 ≤ 2^32) (tab : tables mem) (dig : Pairs mem a) :
    let size := byte a.length
    let ready := prepared mem size
    let l := heapLayout a arg (n+1)
    let started := passZero l (writeArena mem a)
    invoke encoder 0 [.i32 size] (Resume.fresh mem) 58 = Resume.done ready 65536 [] ∧
    invoke encoder 1 [.i32 arg] { Resume.returned ready 65536 with mem := writeArena ready.mem a } 58 =
      Resume.done started 0 [] ∧
    Streams encoder l (call encoder (Resume.returned started 0)) (Flight.encode a) := by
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
  refine ⟨prepareArray rest unused mem _ (by omega) (by omega),
    startHeap _ arg a _ (eq_of_beq magic) count size (by omega) (by omega) small upload,
    nestedNext _ a mx _ nodes keys ok arena rfl data (by simp only [addr]; refine budget) ?_⟩
  have lower := (rounded _ fit).1
  have pages : (heapLayout a arg (n+1)).1 = pageCount (alignedBase a+65552) := by
    simp only [← addr]; refine rfl
  simp only [addr,pages]; omega

end Quote
