namespace Quote
open IlkLean.Wasm Lit Next Flat

-- The law stack is top first. Older frames occupy lower addresses. The
-- inactive bytes in a popped frame do not participate in the invariant.
abbrev Frames := List (Nat × Nat × Bool)
def level (st : Frames) := byte st.length
def edge (st : Frames) := 11264+8*st.length

def Cell (mem : Mem) (b r : Nat) (fst : Bool) :=
  readBytes mem b 4 = r ∧ readBytes mem (b+4) 1 = 5 ∧ readBytes mem (b+5) 1 = flag fst

def Live (mem : Mem) : Frames → Prop
  | [] => True
  | (k,r,f)::st => k = 5 ∧ 0 < r ∧ r < 2^32 ∧ Cell mem (edge st) r f ∧ Live mem st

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

theorem cellKeep (m o : Mem) (b r : Nat) (f : Bool) (cell : Cell m b r f)
    (keep : ∀ x, b ≤ x → x < b+6 → o x = m x) : Cell o b r f := by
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
      refine ⟨kind,lo,hi,cellKeep m o _ _ _ cell ?_,ih tail ?_⟩
      · refine fun j _ lt => ?_; refine eq j (by omega)
      · refine fun j lt => ?_; refine eq j (by omega)

-- The low stack band is the only scratch below the output. This also
-- permits preserving the already buffered bytes when a frame is changed.
theorem keepBuffer (l : Layout) (a : Row) (m o : Mem) (pos : Word) (pre : Row)
    (gap : 65536+a.length ≤ (base l).toNat) (data : DataAt m a) (acc : Flat.Acc l m pos pre)
    (keep : ∀ x, x < pos.toNat → x < 11264 ∨ 11776 ≤ x → o x = m x) :
    DataAt o a ∧ Flat.Acc l o pos pre := by
  have len := acc.1
  have tab : tables o := by
    have size : quoteTable.length = 256 := by decide +kernel
    refine fun j h => ?_
    simp only [keep (256+j) (by omega) (by omega)]; refine data.2.1 j h
  refine ⟨⟨?_,tab,literalTable _ tab⟩,transfer acc ?_⟩
  · refine fun j h => ?_
    simp only [keep (65536+j) (by omega) (by omega)]; refine data.1 j h
  · refine fun x lo hi => ?_; refine keep x hi (by omega)

theorem outputBuffer (l : Layout) (a : Row) (m o : Mem) (pos q : Word) (pre part : Row) (st : Frames)
    (gap : 65536+a.length ≤ (base l).toNat) (buf : Buffer l a m pos pre st)
    (keep : ∀ x, x < pos.toNat → o x = m x) (span : Span o pos.toNat q.toNat part) :
    Buffer l a o q (pre ++ part) st := by
  have ⟨data,acc,small,live⟩ := buf
  have ⟨kept,old⟩ := keepBuffer l a m o pos pre gap data acc (by refine fun x h _ => ?_; refine keep x h)
  have low := acc.1
  refine ⟨kept,joinSpan old span,small,liveKeep m o st live ?_⟩
  refine fun x lt => ?_; simp only [edge] at lt; refine keep x (by omega)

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
    (r : Nat) (f : Bool) (v : Word) (gap : 65536+a.length ≤ (base l).toNat)
    (buf : Buffer l a m pos pre ((5,r,f)::st)) :
    let o := setCount m (level st+1) v
    Buffer l a o pos pre st ∧ Cell o (edge st) v.toNat f :=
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
        cases kind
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
          have ⟨parents,newCell⟩ := changeCount l a m pos pre xs r fst 0 gap buf
          have tagEq : readBytes (setCount m (level xs+1) 0) ((slot (level xs+1)).toNat+4) 1 = 5 := by
            simp only [addr]; refine newCell.2.1
          have pop := popAt rest unused l _ saved (level xs+1) pos i t fits (by omega) tagEq
          have sub : level xs+1-1 = level xs := by
            refine BitVec.eq_of_toNat_eq ?_
            simp only [BitVec.toNat_add,BitVec.toNat_sub,one]; omega
          simp only [sub] at pop
          have add : (pos+1).toNat = pos.toNat+1 := Nat.mod_eq_of_lt (by omega : pos.toNat+1 < 2^32)
          have span : Span (writeBytes (setCount m (level xs+1) 0) pos.toNat 1 93) pos.toNat (pos+1).toNat [93] := by
            simp only [add]; refine singleton 93 (writtenAt _ _ _ _ 0 (by decide))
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
          have ⟨parents,newCell⟩ := changeCount l a m pos pre xs r fst (byte r-1) gap buf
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
          refine ⟨_,_,_,pos,_,chain dec (stop _ t),⟨parents.1,parents.2.1,small,rfl,by omega,by omega,newCell,
            parents.2.2.2⟩,by omega⟩

-- One slot is initialized only after the '[' write. Its packed 0x105
-- records array kind 5 and the first-item flag in adjacent bytes.
theorem pushBuffer (l : Layout) (a : Row) (m : Mem) (pos : Word) (pre : Row) (st : Frames)
    (r : Word) (gap : 65536+a.length ≤ (base l).toNat) (buf : Buffer l a m pos pre st)
    (small : st.length < 64) (nz : r ≠ 0) (fit : pos.toNat+1 < 2^32) :
    Buffer l a (pushedAt m pos (level st+1) r) (pos+1) (pre ++ [91]) ((5,r.toNat,true)::st) :=
  let b := edge st
  let mid := writeBytes m pos.toNat 1 91
  let num := writeBytes mid b 4 r.toNat
  let o := writeBytes num (b+4) 2 261
  by
    have ⟨addr,_,high⟩ := slotFacts st small
    have lo : 11264 ≤ b := Nat.le_add_right _ _
    have hi : b+8 ≤ 11776 := high
    have low := buf.2.1.1
    have add : (pos+1).toNat = pos.toNat+1 := Nat.mod_eq_of_lt fit
    have span : Span mid pos.toNat (pos+1).toNat [91] := by
      simp only [add]; refine singleton 91 (writtenAt _ _ _ _ 0 (by decide))
    have post := outputBuffer l a m mid _ _ _ _ _ gap buf
      (by refine fun x h => ?_; refine storeFrame _ _ _ _ x (Or.inl h)) span
    have keep : ∀ x, x < b ∨ b+6 ≤ x → o x = mid x := by
      refine fun x h => ?_
      refine Eq.trans (storeFrame num (b+4) 2 261 x (by omega)) (storeFrame mid b 4 r.toNat x (by omega))
    have ⟨data,acc⟩ := keepBuffer l a mid o _ _ gap post.1 post.2.1
      (by refine fun x _ h => ?_; refine keep x (by omega))
    have live := liveKeep mid o st post.2.2.2 (by refine fun x h => ?_; refine keep x (Or.inl h))
    have cnt : readBytes o b 4 = r.toNat := by
      have same : ∀ x, x < b+4 → o x = num x := by
        refine fun x h => ?_; refine storeFrame _ _ _ _ x (Or.inl h)
      simp only [readBytes,Nat.add_assoc,Nat.reduceAdd,same b (by omega),same (b+1) (by omega),
        same (b+2) (by omega),same (b+3) (by omega)]
      refine countWritten mid b r
    have kind : readBytes o (b+4) 1 = 5 := by
      have h : (o (b+4)).toNat = 5 := writtenAt num (b+4) 2 261 0 (by decide)
      simp only [readBytes,h]
    have fst : readBytes o (b+5) 1 = 1 := by
      have h : (o (b+5)).toNat = 1 := writtenAt num (b+4) 2 261 1 (by decide)
      simp only [readBytes,h]
    have eq : pushedAt m pos (level st+1) r = o := by simp only [pushedAt,setCount,addr]; refine rfl
    simp only [eq]
    refine ⟨data,acc,small,rfl,?_,r.isLt,⟨cnt,kind,fst⟩,live⟩
    refine Nat.pos_of_ne_zero ?_
    refine fun h => ?_; refine nz (BitVec.eq_of_toNat_eq h)

def marked : Frames → Frames
  | [] => []
  | (k,r,_)::st => (k,r,false)::st

def comma : Frames → Row
  | [] => []
  | (_,_,f)::_ => sep f

theorem markBuffer (l : Layout) (a : Row) (m : Mem) (pos : Word) (pre : Row) (st : Frames)
    (r : Nat) (fst : Bool) (gap : 65536+a.length ≤ (base l).toNat)
    (buf : Buffer l a m pos pre ((5,r,fst)::st)) (fit : pos.toNat+1 < 2^32) :
    Buffer l a (markItem m pos (level st+1) fst) (dest pos fst) (pre ++ sep fst) ((5,r,false)::st) ∧
    (dest pos fst).toNat ≤ pos.toNat+1 := by
  have ⟨data,acc,small,_,lo,hi,cell,parents⟩ := buf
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
    have kind : readBytes (writeBytes m (edge st+5) 1 0) (edge st+4) 1 = 5 := by
      simp only [readBytes,keep (edge st+4) (by omega)]; refine cell.2.1
    have bit := writtenAt m (edge st+5) 1 0 0 (by decide)
    simp only [Nat.add_zero] at bit
    simp only [markItem,ite_true,addr,sep,List.append_nil]
    refine ⟨⟨new,old,small,rfl,lo,hi,⟨cnt,kind,?_⟩,live⟩,Nat.le_succ _⟩
    simp only [readBytes,bit]; refine rfl

abbrev nestedCode := Resume.code rest unused

theorem separateNode (l : Layout) (a : Row) (m : Mem) (saved pos i p tagWord len : Word)
    (t : Tail) (pre : Row) (st : Frames) (dom : Domain l) (gap : 65536+a.length ≤ (base l).toNat)
    (buf : Buffer l a m pos pre st) (room : pos.toNat+2 ≤ l.1*65536) (no : tagWord ≠ 8) :
    ∃ f log o q u, Steps nestedCode f
      (atPC (world l m saved (level st)) pos i (stringLocals p tagWord len t) 154)
      (atPC (world l o saved (level (marked st))) q i (stringLocals p tagWord len u) 188) log ∧
      Buffer l a o q (pre ++ comma st) (marked st) ∧ q.toNat ≤ pos.toNat+1 := by
  cases st with
  | nil =>
    simp only [comma,marked,List.append_nil]
    refine ⟨2,[],m,pos,t,?_,buf,Nat.le_succ _⟩
    refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
  | cons x xs =>
    cases x with
    | mk k pair =>
      cases pair with
      | mk r fst =>
        have ⟨_,_,small,kind,_,_,cell,_⟩ := buf
        cases kind
        simp only [List.length_cons] at small
        have ⟨addr,nz,high⟩ := slotFacts xs small
        have pages := dom.1
        have max := dom.2.1
        have fit : (slot (level xs+1)).toNat+6 ≤ l.1*65536 := by omega
        have enter := chooseAt rest unused l m saved (level xs+1) pos i p len tagWord t nz no fst fit
          (by simp only [addr]; refine cell.2.1) (by simp only [addr]; refine cell.2.2)
        have path := separateAt rest unused l m saved (level xs+1) pos i (stringLocals p tagWord len t) fst fit (by omega)
        have post := markBuffer l a m pos pre xs r fst gap buf (by omega)
        simp only [marked,comma,levelCons]
        refine ⟨_,_,_,_,onTop (level xs+1) t,chain enter path,post⟩


def need (tagWord len : Word) := if tagWord = 4 then len.toNat*6 else 0

theorem reserveNode (l : Layout) (m : Mem) (saved sp pos i p k len : Word) (t : Tail)
    (dom : Domain l) (kind : k = 4 ∨ k = 5 ∨ ∃ key : Key, k = (pick key).1)
    (fit : pos.toNat+need k len+120 ≤ 2^32) :
    ∃ f, Steps nestedCode f (atPC (world l m saved sp) pos i (stringLocals p k len t) 137)
      (atPC (world (resizeTo l (pos.toNat+need k len+120)) m saved sp) pos i (stringLocals p k len t) 154) := by
  have cache := dom.2.2.2.2.1
  have eq : ∀ g, ensured (world l m saved sp) sp (cap l) g = world (resizeTo l g) m saved sp := by
    refine fun g => ?_
    have h := (streamAfter l m saved 1 (modelId l) sp g).1
    simp only [resizeEq l _ cache] at h
    refine h
  cases kind with
  | inl str =>
    cases str
    simp only [need,ite_true] at fit ⊢
    have plan := (stringReserve rest unused (world l m saved sp) pos (cap l) sp i p 4 len t
      (Or.inl rfl) dom.2.1 cache fit).1
    simp only [Resume.binding,eq] at plan
    refine ⟨_,plan⟩
  | inr fixed =>
    have ne : k ≠ 4 := by
      cases fixed with
      | inl arr => cases arr; decide
      | inr lit =>
        have ⟨key,h⟩ := lit
        cases h
        cases key with
        | mk x y => cases x <;> cases y <;> decide +kernel
    simp only [need,ite_eq_right ne,Nat.add_zero] at fit ⊢
    have start : Steps nestedCode 28 (atPC (world l m saved sp) pos i (stringLocals p k len t) 137)
        (checking (world l m saved sp) ⟨5,154,.i32 pos :: .i32 i :: locals (stringLocals p k len t),outer,0,1⟩
          pos 11 0 [.i32 (testCap pos (cap l))] []) := by
      cases fixed with
      | inl arr =>
        cases arr
        have sel : Steps nestedCode 13 (atPC (world l m saved sp) pos i (stringLocals p 5 len t) 137)
            (atPC (world l m saved sp) pos i (stringLocals p 5 len t) 150 outer
              [.i32 (0 ||| 0),.i64 0,.i64 (len.setWidth 64 * 6),.i32 pos]) := by
          refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
        simp only [show (0 ||| 0 : Word) = 0 from by decide +kernel] at sel
        refine chain sel ?_
        refine quiet _ 15 _ _ ?_; refine fun f log => ?_; refine rfl
      | inr lit =>
        have ⟨key,h⟩ := lit
        cases h
        refine quiet _ _ _ _ ?_; refine fun f log => ?_
        refine Next.reserve rest Resume.prep Resume.beginFn Resume.address unused (world l m saved sp)
          pos (cap l) (.i32 i) (.i32 p) (.i32 t.2.2.2.1) (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2) len key f log sp
    have plan := (ensurePlan rest unused (world l m saved sp)
      ⟨5,154,.i32 pos :: .i32 i :: locals (stringLocals p k len t),outer,0,1⟩ pos (cap l) sp 104 dom.2.1 cache fit).1
    have goal : pos.toNat+(104 : Wide).toNat+16 = pos.toNat+120 := rfl
    simp only [goal,eq] at plan
    refine ⟨_,chain start plan⟩

def ArrayNode (a : Row) (j : Nat) := Flight.tagOf a j = 5 ∧ Flight.fieldA a j < 2^32

def Entry (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames) :=
  ∃ v f log o q u, Steps nestedCode f (again (atIndex l a i.toNat) m saved (level st) pos i t)
    (atPC (world (atIndex v a i.toNat) o saved (level (marked st))) q (i+1)
      (stringLocals (ptr i) (byte (Flight.tagOf a i.toNat)) (field o i) u) 188) log ∧
    Arena v a mx ∧ base v = base l ∧ Buffer v a o q (pre ++ comma st) (marked st) ∧
    q.toNat+need (byte (Flight.tagOf a i.toNat)) (field o i)+119 ≤ v.1*65536

theorem enterNode (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames) (ok : Arena l a mx) (buf : Buffer l a m pos pre st)
    (more : i.toNat < Flight.nodeCount a) (node : ArrayNode a i.toNat ∨ Member a i.toNat)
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
    have tags : (k = 4 ∨ k = 5 ∨ ∃ key : Key, k = (pick key).1) ∧ k ≠ 8 ∧ need k (field m i) ≤ 6*mx := by
      cases node with
      | inl arr =>
        have e : k = 5 := congrArg byte arr.1
        simp only [e,need,ite_eq_right (by decide : (5 : Word) ≠ 4)]
        refine ⟨Or.inr (Or.inl True.intro),by decide,Nat.zero_le _⟩
      | inr val =>
        cases val with
        | inl str =>
          have e : k = 4 := congrArg byte str.1
          have bound := width _ more str.1
          simp only [e,need,ite_true,field,len,BitVec.toNat_ofNat]
          refine ⟨Or.inl True.intro,by decide,by omega⟩
        | inr lit =>
          have ⟨key,eq⟩ := lit
          have e : k = (pick key).1 := by simp only [k,eq,byte,BitVec.ofNat_toNat,BitVec.setWidth_eq]
          have no : k ≠ 8 ∧ k ≠ 4 := by
            simp only [e]; cases key with
            | mk x y => cases x <;> cases y <;> decide +kernel
          simp only [need,ite_eq_right no.2]
          refine ⟨Or.inr (Or.inr ⟨key,e⟩),no.1,Nat.zero_le _⟩
    have fits : g ≤ 2^32 := by simp only [g]; have h := tags.2.2; omega
    have ⟨post,space,_⟩ := resizeBounds l g dom fits
    have good : Arena v a mx := ⟨post,ok.2⟩
    have load := Flat.fetch rest unused w m saved pos i t (level st) k
      (by omega : i.toNat < (total l).toNat) (by omega : (ptr i).toNat+8 ≤ l.1*65536) kind
    have ⟨planCost,plan⟩ := reserveNode w m saved (level st) pos (i+1) (ptr i) k (field m i) t dom tags.1 fits
    have room : pos.toNat+need k (field m i)+120 ≤ v.1*65536 := space
    have ⟨steps,log,o,q,u,path,after,high⟩ := separateNode (atIndex v a i.toNat) a m saved pos (i+1) (ptr i) k
      (field m i) t pre st post gap buf (by omega : pos.toNat+2 ≤ v.1*65536) tags.2.1
    have same : field o i = field m i := by
      simp only [field,(nodeFacts v a mx o i good after.1 more).2.2.2,len]
    have joined := chain (chain load plan) path
    refine ⟨v,steps+(planCost+20),log,o,q,u,?_,good,rfl,after,?_⟩
    · simp only [same]; refine joined
    · simp only [same]; refine (by omega : q.toNat+need k (field m i)+119 ≤ v.1*65536)


def opens (a : Row) (j : Nat) := Flight.tagOf a j == Flight.tArray && decide (0 < Flight.fieldA a j)

def Value (l : Layout) (a : Row) (m : Mem) (saved pos i : Word) (t : Tail) (st : Frames) :=
  ∃ f log o q u, Steps nestedCode f (atPC (world (atIndex l a i.toNat) m saved (level st)) pos (i+1)
      (stringLocals (ptr i) (byte (Flight.tagOf a i.toNat)) (field m i) t) 188)
    (atPC (world (atIndex l a (i.toNat+1)) o saved (level st)) q (i+1) u 348) log ∧
    Span o pos.toNat q.toNat (tokenAt a i.toNat) ∧ q.toNat+65 ≤ l.1*65536 ∧
    ∀ x, x < pos.toNat → o x = m x

theorem closedValue (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (st : Frames) (ok : Arena l a mx) (data : DataAt m a) (more : i.toNat < Flight.nodeCount a)
    (node : ArrayNode a i.toNat ∨ Member a i.toNat) (closed : opens a i.toNat = false)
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
    | inl arr =>
      have zero : Flight.fieldA a i.toNat = 0 := by
        simp only [opens,arr.1,show ((5 : Nat) == Flight.tArray) = true from rfl,Bool.true_and,decide_eq_false_iff_not] at closed
        omega
      have len : field m i = 0 := by simp only [field,(nodeFacts l a mx m i ok data more).2.2.2,zero]; refine rfl
      have same : prior a (i.toNat+1) = prior a i.toNat := by simp only [prior,countedText,arr.1]; refine rfl
      have token : tokenAt a i.toNat = [91,93] := by simp only [tokenAt,Flight.scalar,arr.1]; refine rfl
      have add : (pos+2).toNat = pos.toNat+2 := Nat.mod_eq_of_lt (by omega : pos.toNat+2 < 2^32)
      have piece := pairPiece m pos.toNat 23899 91 93 rfl rfl
      simp only [Value,atIndex,same,arr.1,len,token]
      refine ⟨_,_,_,_,_,pairAt rest unused v m saved sp pos (i+1) (ptr i) t
        (by omega : pos.toNat+2 ≤ l.1*65536),?_,by omega,?_⟩
      · simp only [add]; refine piece.1
      · refine fun x h => ?_; refine piece.2.1 x (Or.inl h)
    | inr val =>
      cases val with
      | inl str =>
        have tagEq : byte (Flight.tagOf a i.toNat) = 4 := congrArg byte str.1
        simp only [tagEq,need,ite_true] at room
        have jump : Steps nestedCode 11
            (atPC (world v m saved sp) pos (i+1) (stringLocals (ptr i) 4 (field m i) t) 188)
            (atPC (world v m saved sp) pos (i+1) (stringLocals (ptr i) 4 (field m i) t) 253 (arms.drop 6)) := by
          refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
        have ⟨_,_,o,q,u,path,span,high,keep⟩ := stringValue l a mx m saved sp pos i t ok data more str low (by omega)
        simp only [encoder,Resume.binding] at path
        simp only [Value,tagEq]
        refine ⟨_,_,o,q,u,chain jump path,span,high,keep⟩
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
              add.symm,(Next.output m pos k data.2.2 lo).1⟩,by omega,run.2.2⟩
          refine fun f log => ?_
          refine (Next.literal rest Resume.prep Resume.beginFn Resume.address unused (world v m saved sp) pos
            (.i32 (i+1)) (.i32 (ptr i)) (.i32 (field m i)) (.i32 t.2.2.2.1) (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2)
            k f log lo (by omega : pos.toNat+104 ≤ l.1*65536) max).1


def advance (a : Row) (j : Nat) (st : Frames) : Frames :=
  if opens a j then (5,Flight.fieldA a j,true)::marked st else (Flight.complete (marked st)).2

def segment (a : Row) (j : Nat) (st : Frames) : Row :=
  comma st ++ (if opens a j then [91] else tokenAt a j ++ (Flight.complete (marked st)).1)

def nextHead (l : Layout) (m : Mem) (saved sp q i : Word) (u : Tail) (push : Bool) :=
  if push then again l m saved sp q i u else Flat.check l m saved sp q i u

theorem openFacts (a : Row) (j : Nat) (node : ArrayNode a j ∨ Member a j)
    (push : opens a j = true) : Flight.tagOf a j = 5 ∧ 0 < Flight.fieldA a j ∧ Flight.fieldA a j < 2^32 := by
  have h := Bool.and_eq_true_iff.mp push
  have k : Flight.tagOf a j = 5 := eq_of_beq h.1
  refine ⟨k,of_decide_eq_true h.2,?_⟩
  cases node with
  | inl arr => refine arr.2
  | inr val => refine False.elim (Bool.false_ne_true (Eq.trans (memberStep a j val).2.2.1.symm h.1))

theorem markedLength (st : Frames) : (marked st).length = st.length := by
  cases st with
  | nil => refine rfl
  | cons x xs => refine rfl

theorem nestedStep (l : Layout) (a : Row) (mx : Nat) (m : Mem) (saved pos i : Word) (t : Tail)
    (pre : Row) (st : Frames) (ok : Arena l a mx) (buf : Buffer l a m pos pre st)
    (more : i.toNat < Flight.nodeCount a) (node : ArrayNode a i.toNat ∨ Member a i.toNat)
    (depthOk : opens a i.toNat = true → st.length < 64)
    (here : pos.toNat+1 ≤ l.1*65536) (fit : pos.toNat+6*mx+120 ≤ 2^32) :
    ∃ v f log o q u, Steps nestedCode f (again (atIndex l a i.toNat) m saved (level st) pos i t)
      (nextHead (atIndex v a (i.toNat+1)) o saved (level (advance a i.toNat st)) q (i+1) u (opens a i.toNat)) log ∧
      Arena v a mx ∧ base v = base l ∧ Buffer v a o q (pre ++ segment a i.toNat st) (advance a i.toNat st) ∧
      q.toNat+1 ≤ v.1*65536 := by
  have ⟨v,_,_,b,p,d,enter,good,same,after,room⟩ := enterNode l a mx m saved pos i t pre st ok buf more node here fit
  have ⟨dom,_,_,gap,_⟩ := good
  have low := after.2.1.1
  have max := dom.2.1
  have pages := dom.1
  cases push : opens a i.toNat with
  | true =>
    have ⟨kind,positive,limit⟩ := openFacts a _ node push
    have small : (marked st).length < 64 := by simp only [markedLength]; refine depthOk push
    have ⟨addr,_,hi⟩ := slotFacts (marked st) small
    have rn : (field b i).toNat = Flight.fieldA a i.toNat := by
      simp only [field,(nodeFacts v a mx b i good after.1 more).2.2.2,BitVec.toNat_ofNat,Nat.mod_eq_of_lt limit]
    have nz : field b i ≠ 0 := by
      refine fun h => ?_
      have z : (field b i).toNat = 0 := congrArg BitVec.toNat h
      omega
    have path := pushAt rest unused (atIndex v a i.toNat) b saved (level (marked st)) p (i+1) (ptr i) (field b i) d
      (by omega : (slot (level (marked st)+1)).toNat+6 ≤ v.1*65536) (by omega : p.toNat+1 ≤ v.1*65536) nz
    have post := pushBuffer v a b p _ _ _ gap after small nz (by omega)
    have idEq : prior a (i.toNat+1) = prior a i.toNat := by simp only [prior,countedText,kind]; refine rfl
    have tagEq : byte (Flight.tagOf a i.toNat) = 5 := congrArg byte kind
    have add : (p+1).toNat = p.toNat+1 := Nat.mod_eq_of_lt (by omega : p.toNat+1 < 2^32)
    simp only [rn,List.append_assoc] at post
    simp only [tagEq] at enter
    simp only [nextHead,advance,segment,push,ite_true,levelCons,atIndex,idEq]
    refine ⟨v,_,_,_,_,_,chain enter path,good,same,post,by omega⟩
  | false =>
    have ⟨_,_,o,q,u,path,span,high,keep⟩ := closedValue v a mx b saved p i d (marked st) good after.1 more node push
      (by omega) room
    have post := outputBuffer v a b o p q _ _ _ gap after keep span
    have small := post.2.2.1
    have start : Steps nestedCode 2 (atPC (world (atIndex v a (i.toNat+1)) o saved (level (marked st))) q (i+1) u 348)
        (atPC (world (atIndex v a (i.toNat+1)) o saved (level (marked st))) q (i+1) u 350 closing) := by
      refine quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have ⟨_,_,out,z,w,closePath,result,space⟩ := unwindAll (atIndex v a (i.toNat+1)) a (marked st) dom gap
      o saved q (i+1) u _ post (by omega : q.toNat+(marked st).length+1 ≤ v.1*65536)
    simp only [List.append_assoc] at result
    simp only [nextHead,advance,segment,push,Bool.false_eq_true,ite_false]
    refine ⟨v,_,_,out,z,w,chain (chain enter path) (chain start closePath),good,same,result,space⟩


-- Forget only the output flag; array frames have no object keys.
def shape (st : Frames) := st.map (fun x => (5,x.2.1,([] : List Row)))

theorem shapeMarked (st : Frames) : shape (marked st) = shape st := by
  cases st <;> refine rfl

theorem shapeClose (st : Frames) (fuel : Nat) (enough : st.length < fuel) :
    Flight.closeShape fuel (shape st) = some (shape (Flight.complete st).2,false) := by
  refine List.rec (motive := fun xs => ∀ f, xs.length < f →
    Flight.closeShape f (shape xs) = some (shape (Flight.complete xs).2,false)) ?_ ?_ st fuel enough
  · refine fun f h => ?_
    cases f with
    | zero => refine False.elim (Nat.not_lt_zero _ h)
    | succ n => refine rfl
  · refine fun x xs ih f h => ?_
    cases f with
    | zero => refine False.elim (Nat.not_lt_zero _ h)
    | succ n =>
      cases x with
      | mk k pair =>
        cases pair with
        | mk r fst =>
          simp only [List.length_cons] at h
          have eq : shape ((k,r,fst)::xs) = (5,r,[])::shape xs := rfl
          cases Decidable.em (r ≤ 1) with
          | inl last =>
            simp only [eq,Flight.closeShape,Flight.complete,ite_eq_left last]
            refine ih n (Nat.lt_of_succ_lt_succ h)
          | inr more => simp only [eq,Flight.closeShape,Flight.complete,ite_eq_right more]; refine rfl

theorem nodeTests (a : Row) (j : Nat) (node : ArrayNode a j ∨ Member a j) :
    (Flight.tagOf a j == Flight.tKey) = false ∧ (Flight.tagOf a j == Flight.tObject) = false ∧
    (Flight.scalar a j (prior a j)).2 = prior a (j+1) := by
  cases node with
  | inl arr => simp only [Flight.scalar,prior,countedText,arr.1]; refine ⟨rfl,rfl,rfl⟩
  | inr val =>
    have h := memberStep a j val
    refine ⟨h.2.1,h.2.2.2,h.1⟩

def Shaped (a : Row) (j n : Nat) (st : Frames) := Flight.shapeGo a (n+1) j (shape st) false = true

theorem shapeStep (a : Row) (j n : Nat) (st : Frames) (small : st.length ≤ 64)
    (more : j < Flight.nodeCount a) (node : ArrayNode a j ∨ Member a j) (ok : Shaped a j (n+1) st) :
    (opens a j = true → st.length < 64) ∧ Shaped a (j+1) n (advance a j st) := by
  have tests := nodeTests a j node
  have no : ¬ j ≥ Flight.nodeCount a := Nat.not_le_of_lt more
  have stepEq : ((Flight.tagOf a j == Flight.tArray || Flight.tagOf a j == Flight.tObject) &&
      decide (Flight.fieldA a j > 0)) = opens a j := by simp only [tests.2.1,Bool.or_false]; refine rfl
  simp only [Shaped,Flight.shapeGo,ite_eq_right no,tests.1,stepEq,Bool.false_eq_true,ite_false] at ok
  cases early : (decide (j > 0) && (shape st).isEmpty) <;>
    cases bad : (!Flight.nodeOk a j) <;>
    simp only [early,bad,Bool.false_eq_true,ite_false,ite_true] at ok
  cases h : opens a j with
  | true =>
    have k := (openFacts a j node h).1
    have len : (shape st).length = st.length := List.length_map _
    simp only [h,ite_true,tests.2.1,len,Flight.maxDepth] at ok
    cases Decidable.em (st.length ≥ 64) with
    | inl full => simp only [ite_eq_left full] at ok; cases ok
    | inr free =>
      simp only [ite_eq_right free,k] at ok
      have eq : shape (advance a j st) = (5,Flight.fieldA a j,[])::shape st := by
        have consEq : shape ((5,Flight.fieldA a j,true)::marked st) = (5,Flight.fieldA a j,[])::shape (marked st) := rfl
        simp only [advance,h,ite_true,consEq,shapeMarked]
      simp only [Shaped,eq]
      refine ⟨?_,ok⟩; refine fun _ => ?_; omega
  | false =>
    have closeEq := shapeClose (marked st) (Flight.maxDepth+1) (by simp only [markedLength,Flight.maxDepth]; omega)
    simp only [shapeMarked] at closeEq
    simp only [h,Bool.false_eq_true,ite_false,closeEq] at ok
    simp only [advance,h,Bool.false_eq_true,ite_false]
    refine ⟨?_,ok⟩; refine fun impossible => ?_; cases impossible

def remaining (a : Row) (j n : Nat) (st : Frames) := Flight.modelGo a n j st (prior a j)

theorem segmentLaw (a : Row) (j n : Nat) (st : Frames) (m : Mem) (live : Live m st)
    (more : j < Flight.nodeCount a) (node : ArrayNode a j ∨ Member a j) :
    remaining a j (n+1) st = segment a j st ++ remaining a (j+1) n (advance a j st) := by
  have tests := nodeTests a j node
  have no : ¬ j ≥ Flight.nodeCount a := Nat.not_le_of_lt more
  have stepEq : ((Flight.tagOf a j == Flight.tArray || Flight.tagOf a j == Flight.tObject) &&
      decide (Flight.fieldA a j > 0)) = opens a j := by simp only [tests.2.1,Bool.or_false]; refine rfl
  have result : ∀ xs : Frames, Live m xs → remaining a j (n+1) xs =
      segment a j xs ++ remaining a (j+1) n (advance a j xs) := by
    refine fun xs h => ?_
    cases xs with
    | nil =>
      simp only [remaining,Flight.modelGo,ite_eq_right no,stepEq,tests.1,Bool.false_eq_true,ite_false,
        advance,segment,tokenAt,tests.2.2,List.append_assoc,comma,marked]
      cases push : opens a j with
      | false => simp only [Bool.false_eq_true,ite_false,List.append_assoc]
      | true =>
        have kind := (openFacts a j node push).1
        have idEq : prior a (j+1) = prior a j := by simp only [prior,countedText,kind]; refine rfl
        simp only [kind,idEq]; refine rfl
    | cons x tail =>
      cases x with
      | mk k pair =>
        cases pair with
        | mk r fst =>
          have kind := h.1
          cases kind
          have yes : (false || (5 : Nat) == Flight.tArray) = true := rfl
          simp only [remaining,Flight.modelGo,ite_eq_right no,stepEq,tests.1,Bool.false_eq_true,ite_false,
            advance,segment,tokenAt,tests.2.2,List.append_assoc,comma,marked,yes,ite_true]
          cases push : opens a j with
          | false => simp only [Bool.false_eq_true,ite_false,List.append_assoc]; refine rfl
          | true =>
            have arr := (openFacts a j node push).1
            have idEq : prior a (j+1) = prior a j := by simp only [prior,countedText,arr]; refine rfl
            simp only [arr,idEq]; refine rfl
  refine result st live

def Nodes (a : Row) := ∀ j, j < Flight.nodeCount a → ArrayNode a j ∨ Member a j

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

theorem walkAll (l : Layout) (a : Row) (mx n : Nat) (nodes : Nodes a) (ok : Arena l a mx) : Walk l a mx n := by
  refine Nat.rec (motive := fun k => ∀ v, Arena v a mx → Walk v a mx k) ?_ ?_ n l ok
  · refine fun v good m saved pos i t pre st count valid buf here fit => ?_
    have endAt : i.toNat ≥ Flight.nodeCount a := Nat.le_of_eq count.symm
    simp only [Shaped,Flight.shapeGo,ite_eq_left endAt] at valid
    cases st with
    | cons x xs => have bad := (Bool.and_eq_true_iff.mp valid).1; cases bad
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
    have ⟨depthOk,validNext⟩ := shapeStep a _ k st buf.2.2.1 more node valid
    have law := segmentLaw a _ k st m buf.2.2.2 more node
    have ⟨v,_,_,o,q,u,path,arena,same,after,space⟩ := nestedStep w a mx m saved pos i t pre st good buf more node
      depthOk here (by omega)
    have before := buf.2.1.1
    have post := after.2.1.1
    simp only [law,List.length_append] at fit
    simp only [same,List.length_append] at post
    have tail := resumeWalk v a mx k o saved q (i+1) u _ _ (opens a i.toNat) arena (ih v arena)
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

theorem nestedModel (l : Layout) (a : Row) (mx : Nat) (nodes : Nodes a) (ok : Flight.WellFormed a)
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
      have valid : Shaped a 0 (Flight.nodeCount a) [] := (Bool.and_eq_true_iff.mp ok).2
      have z : (0 : Word).toNat = 0 := rfl
      have start : atIndex v a 0 = v := by
        have eq : byte (prior a 0) = modelId v := reset.symm
        simp only [atIndex,eq,counted]; refine rfl
      have body := walkAll v a mx (Flight.nodeCount a) nodes grown m saved p 0 t _ [] (Nat.zero_add _) valid post
        (by omega : p.toNat+1 ≤ (resizeTo l (pos.toNat+18)).1*65536) (by simp only [z]; omega)
      simp only [z,start,List.append_assoc] at body
      simp only [nestedRow]
      refine precede prefixPath body

theorem nestedNext (l : Layout) (a : Row) (mx : Nat) (mem : Mem) (nodes : Nodes a) (ok : Flight.WellFormed a)
    (arena : Arena l a mx) (reset : modelId l = 0) (data : DataAt mem a)
    (budget : (base l).toNat+(Flight.encode a).length+6*mx+120 ≤ 2^32) (here : (base l).toNat ≤ l.1*65536) :
    Streams encoder l (call encoder (Resume.returned (passZero l mem) 0)) (Flight.encode a) := by
  have valid : ValidSlices a := by
    refine fun j more str => ?_
    cases nodes j more with
    | inl arr => refine False.elim ((by decide : (5 : Nat) ≠ 4) (Eq.trans arr.1.symm str))
    | inr val => refine memberSlices a j 1 ⟨val,True.intro⟩ j (Nat.le_refl _) (Nat.lt_succ_self _) str
  have tail : ∀ v, Arena v a mx → modelId v = modelId l → AfterScan v a (nestedSpace a mx) (nestedRow a) := by
    refine fun v good eq => ?_
    refine nestedModel v a mx nodes ok good (Eq.trans eq reset)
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
    (nodes : Nodes a) (count : Flight.nodeCount a = n+1) (small : n+1 < 2^27)
    (fit : alignedBase a+65552 ≤ 2^32)
    (width : ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx)
    (budget : alignedBase a+(Flight.encode a).length+6*mx+120 ≤ 2^32) (tab : tables mem) :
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
  have data : DataAt (writeArena mem a) a := ⟨upload,table,literalTable _ table⟩
  refine ⟨prepareArray rest unused mem _ (by omega) (by omega),
    startHeap _ arg a _ (eq_of_beq magic) count size (by omega) (by omega) small upload,
    nestedNext _ a mx _ nodes ok arena rfl data (by simp only [addr]; refine budget) ?_⟩
  have lower := (rounded _ fit).1
  have pages : (heapLayout a arg (n+1)).1 = pageCount (alignedBase a+65552) := by
    simp only [← addr]; refine rfl
  simp only [addr,pages]; omega

end Quote
