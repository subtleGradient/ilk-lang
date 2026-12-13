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

end Quote
