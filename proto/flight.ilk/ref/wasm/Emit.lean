namespace Quote
open IlkLean.Wasm Lit Next Flat

-- Both passes carry the number of text nodes already visited in global 6.
def textWorld (l : Layout) (mem : Mem) (saved pass id sp : Word) : State :=
  ⟨[],[],[.i32 (16 + 16 * total l),.i32 65552,.i32 (total l),.i32 (65552 + 16 * total l),
    .i32 saved,.i32 pass,.i32 id,.i32 sp,.i32 (base l),.i32 (cap l),.i32 (chunk l)],mem,l.1⟩

theorem streamAfter (l : Layout) (mem : Mem) (saved pass id sp : Word) (goal : Nat) :
    ensured (textWorld l mem saved pass id sp) sp (cap l) goal =
      textWorld (layoutAfter l goal) mem saved pass id sp ∧
    total (layoutAfter l goal) = total l := by
  cases Decidable.em (goal ≤ (cap l).toNat) with
  | inl hit =>
    simp only [ensured,layoutAfter,ite_eq_left hit]
    refine ⟨rfl,True.intro⟩
  | inr miss =>
    simp only [ensured,layoutAfter,ite_eq_right miss]
    refine ⟨rfl,rfl⟩

def rowNeed (len : Word) : Wide := len.setWidth 64 + 32
def rowGoal (p len : Word) := p.toNat+len.toNat+48

theorem reserveRow (l : Layout) (mem : Mem) (saved id pos i src len : Word) (t : Tail)
    (max : l.1 ≤ 65536) (valid : (cap l).toNat ≤ l.1*65536)
    (fit : rowGoal pos len ≤ 2^32) :
    let v := layoutAfter l (rowGoal pos len)
    Steps encoder (ensureCost l.1 (cap l) (rowGoal pos len) + 17)
      (rowAt (textWorld l mem saved 0 id 0) pos i src len t 40)
      (rowAt (textWorld v mem saved 0 id 0) pos i src len t 46) ∧
    rowGoal pos len ≤ v.1*65536 ∧ l.1 ≤ v.1 ∧ v.1 ≤ 65536 :=
  let s := textWorld l mem saved 0 id 0
  let fr : Frame := ⟨5,46,.i32 pos :: .i32 i :: locals (t.1,t.2.1,len,src,t.2.2.2.2),rowLabels,0,1⟩
  by
    have a : Steps (Resume.code rest unused) 17 (rowAt s pos i src len t 40)
        (ensuring (env s (cap l) 0) fr pos (rowNeed len) 11 0
          [.i32 (boolI32 (irel .leU (wanted pos (rowNeed len)) ((cap l).setWidth 64)))]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have wide : (32 : Wide).toNat = 32 := rfl
    have goal : pos.toNat+(rowNeed len).toNat+16 = rowGoal pos len := by
      simp only [rowNeed,rowGoal,BitVec.toNat_add,BitVec.toNat_setWidth,wide]
      omega
    have plan := ensurePlan rest unused s fr pos (cap l) 0 (rowNeed len) max valid
      (Nat.le_trans (Nat.le_of_eq goal) fit)
    have eq : ensured s 0 (cap l) (rowGoal pos len) =
        textWorld (layoutAfter l (rowGoal pos len)) mem saved 0 id 0 := (streamAfter _ _ _ _ _ _ _).1
    simp only [goal,eq] at plan
    simp only [encoder,Resume.binding]
    refine ⟨chain a plan.1,plan.2.1,plan.2.2.1,plan.2.2.2.1⟩

theorem pairPiece (mem : Mem) (p data : Nat) (a b : UInt8) (lo : data%256 = a.toNat)
    (hi : data/256%256 = b.toNat) :
    Piece mem (writeBytes mem p 2 data) p (p+2) [a,b] [⟨p,2⟩] := by
  have x : (writeBytes mem p 2 data p).toNat = a.toNat := by
    have h := writtenAt mem p 2 data 0 (by decide)
    simp only [Nat.add_zero,Nat.mul_zero,Nat.pow_zero,Nat.div_one,lo] at h
    refine h
  have y : (writeBytes mem p 2 data (p+1)).toNat = b.toNat :=
    Eq.trans (writtenAt mem p 2 data 1 (by decide)) hi
  simp only [Piece,Nat.add_sub_cancel_left]
  refine ⟨joinSpan (singleton _ x) (singleton _ y),storeFrame _ _ _ _,oneStore _ _⟩

theorem rowId (l : Layout) (mem : Mem) (saved id pos i src len : Word) (t : Tail)
    (next : id.toNat+1 < 2^32) (tab : tables mem) (base : 512 ≤ pos.toNat)
    (room : pos.toNat+8 < l.1*65536) (max : l.1 ≤ 65536) :
    ∃ f log m p, Steps encoder f (rowAt (textWorld l mem saved 0 id 0) pos i src len t 46)
        (rowAt (textWorld l m saved 0 (id+1) 0) pos i src len t 53 rowLabels [.i32 p]) log ∧
      Piece mem m pos.toNat p.toNat (Flight.hex (id.toNat+1)) log ∧ p.toNat ≤ pos.toNat+8 :=
  let caller := rowAt (textWorld l mem saved 0 (id+1) 0) pos i src len t 53
  by
    have enter : Steps encoder 7 (rowAt (textWorld l mem saved 0 id 0) pos i src len t 46)
        (hs caller pos (id+1) 0 0) := by
      simp only [hexBinding]
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have eq : (id+1).toNat = id.toNat+1 := Nat.mod_eq_of_lt next
    have ⟨_,_,_,_,path,piece,hi⟩ := formatHex caller pos (id+1) (List.cons_ne_nil _ _)
      tab base (by omega) room max
    simp only [eq] at piece
    refine ⟨_,_,_,_,chain enter path,piece,hi⟩

theorem rowLength (s : State) (pos p i src len : Word) (t : Tail)
    (nz : 0 < len.toNat) (tab : tables s.mem) (base : 512 ≤ p.toNat)
    (room : p.toNat+10 < s.pages*65536) (max : s.pages ≤ 65536) :
    ∃ f log m q, Steps encoder f (rowAt s pos i src len t 53 rowLabels [.i32 p])
        (rowAt { s with mem := m } p i src len t 62 rowLabels [.i32 q]) log ∧
      Piece s.mem m p.toNat q.toNat (IlkLean.Linux.ascii ":T" ++ Flight.hex len.toNat) log ∧
      q.toNat ≤ p.toNat+10 :=
  let u := put s p 2 21562
  let caller := rowAt u p i src len t 62
  by
    have a : Steps formatter 3 (rowAt s pos i src len t 53 rowLabels [.i32 p])
        (rowAt s p i src len t 56 rowLabels [.i32 21562,.i32 p]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step formatter (rowAt s p i src len t 56 rowLabels [.i32 21562,.i32 p]) =
        if inBounds s p.toNat 2 then Outcome.next (rowAt u p i src len t 57) [⟨p.toNat,2⟩]
        else .trap "out of bounds store" := rfl
    have fit : inBounds s p.toNat 2 = true := decide_eq_true (by omega : p.toNat+2 ≤ s.pages*65536)
    have c : Steps formatter 5 (rowAt u p i src len t 57) (hs caller (p+2) len 0 0) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have enter := chain (chain a (single (Eq.trans b (ite_eq_left fit)))) c
    have two : (2 : Word).toNat = 2 := rfl
    have add : (p+2).toNat = p.toNat+2 := by simp only [BitVec.toNat_add,two]; omega
    have sep : Piece s.mem caller.mem p.toNat (p+2).toNat (IlkLean.Linux.ascii ":T") [⟨p.toNat,2⟩] := by
      simp only [add]
      refine pairPiece _ _ 21562 58 84 rfl rfl
    have ⟨_,_,_,_,path,piece,hi⟩ := formatHex caller (p+2) len (List.cons_ne_nil _ _)
      (keepDigits sep base tab) (by omega) nz (by omega : (p+2).toNat+8 < s.pages*65536) max
    simp only [hexBinding] at path ⊢
    refine ⟨_,_,_,_,chain enter path,combine sep piece,by omega⟩

theorem emitRow (l : Layout) (mem : Mem) (saved id pos i src len : Word) (t : Tail)
    (a : Row) (index fuel : Nat) (more : index < Flight.nodeCount a)
    (tag : Flight.tagOf a index = Flight.tString) (valid : Flight.wtf8Ok (Flight.strOf a index) = true)
    (textual : Flight.isTextRow (Flight.strOf a index) = true)
    (field : len.toNat = Flight.fieldA a index) (size : len.toNat = (Flight.strOf a index).length)
    (read : holds mem src.toNat (Flight.strOf a index))
    (small : len.toNat < 2^31) (input : src.toNat+len.toNat ≤ l.1*65536)
    (before : src.toNat+len.toNat ≤ pos.toNat) (base : 512 ≤ pos.toNat) (tab : tables mem)
    (next : id.toNat+1 < 2^32) (max : l.1 ≤ 65536) (cache : (cap l).toNat ≤ l.1*65536)
    (fit : rowGoal pos len ≤ 2^32) :
    let v := layoutAfter l (rowGoal pos len)
    let row := rowHeader a index id.toNat ++ (44 :: Flight.strOf a index)
    ∃ f log m q, Steps encoder f (rowAt (textWorld l mem saved 0 id 0) pos i src len t 36 stringLabels)
        (rowAt (textWorld v m saved 0 (id+1) 0) q i src len t 80 Resume.scanLabels) log ∧
      Piece mem m pos.toNat q.toNat row log ∧ (id+1).toNat = id.toNat+1 ∧
      q.toNat+16 ≤ v.1*65536 ∧ l.1 ≤ v.1 ∧ v.1 ≤ 65536 ∧
      Flight.textRowsGo a (fuel+1) index id.toNat =
        row ++ Flight.textRowsGo a fuel (index+1) (id.toNat+1) :=
  let v := layoutAfter l (rowGoal pos len)
  let bs := Flight.strOf a index
  by
    have ⟨_,test⟩ := routeRow (textWorld l mem saved 0 id 0) pos i src len t bs valid size small input max read
    have yes : Flight.isTextRow bs = true := textual
    simp only [yes,ite_true] at test
    have ⟨reserved,space,mono,limit⟩ := reserveRow l mem saved id pos i src len t max cache fit
    have room : pos.toNat+len.toNat+48 ≤ v.1*65536 := space
    have ceiling : v.1 ≤ 65536 := limit
    have nz : 0 < len.toNat := by
      have law : (decide (1024 ≤ Flight.units bs) && Flight.wellFormed bs) = true := yes
      have units : 1024 ≤ Flight.units bs := of_decide_eq_true (Bool.and_eq_true_iff.mp law).1
      have le : Flight.units bs ≤ len.toNat := Nat.le_trans (unitsBound bs valid) (Nat.le_of_eq size.symm)
      omega
    have ⟨_,_,m,p,firstPath,firstPiece,hi⟩ := rowId v mem saved id pos i src len t next tab base (by omega) limit
    have left := firstPiece.1.1
    have ⟨_,_,n,q,secondPath,secondPiece,bound⟩ :=
      rowLength (textWorld v m saved 0 (id+1) 0) pos p i src len t nz (keepDigits firstPiece base tab)
        (by omega) (by omega : p.toNat+10 < v.1*65536) limit
    have header := combine firstPiece secondPiece
    have eq : Flight.hex (id.toNat+1) ++ (IlkLean.Linux.ascii ":T" ++ Flight.hex len.toNat) =
        rowHeader a index id.toNat := by simp only [rowHeader,field,List.append_assoc]
    simp only [eq] at header
    have orig : holds n src.toNat bs := by
      refine fun j hj => ?_
      have lenEq : len.toNat = bs.length := size
      have keep : n (src.toNat+j) = mem (src.toNat+j) := header.2.1 _ (Or.inl (by omega))
      simp only [keep]
      refine read j hj
    have ⟨copy,_,preserved,stores,law⟩ := completeRow (textWorld v n saved 0 (id+1) 0) p q i src len t
      a index id.toNat fuel pos.toNat more tag textual size orig header.1 before
      (by omega : q.toNat+1+len.toNat < v.1*65536) limit
    have path := chain (chain (chain (chain test reserved) firstPath) secondPath) copy
    have one : (1 : Word).toNat = 1 := rfl
    have endPos : (q+1+len).toNat = q.toNat+1+len.toNat := by
      simp only [BitVec.toNat_add,one]
      omega
    have suffix := rowSuffix (textWorld v n saved 0 (id+1) 0) q src len bs size orig
      (by have eq := header.1.1; omega) (by omega : q.toNat+1+len.toNat < v.1*65536) limit
    have diff : (q+1+len).toNat-q.toNat = 1+len.toNat := by omega
    have piece : Piece n (rowMem n q src len) q.toNat (q+1+len).toNat (44::bs)
        (⟨q.toNat,1⟩ :: writes (q+1) len) := by
      simp only [Piece,diff]
      refine ⟨suffix,preserved,stores⟩
    have slack : (q+1+len).toNat+16 ≤ v.1*65536 := by omega
    refine ⟨_,_,_,_,path,combine header piece,Nat.mod_eq_of_lt next,slack,mono,ceiling,law⟩

end Quote
