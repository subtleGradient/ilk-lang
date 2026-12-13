namespace Quote
open IlkLean.Wasm Lit Next Flat

def stringLabels : List Label := ⟨80,0,0⟩ :: Resume.scanLabels
def rowLabels : List Label := ⟨79,0,0⟩ :: stringLabels
def rowAt (s : State) (pos i src len : Word) (t : Tail) (pc : Nat)
    (ls : List Label := rowLabels) (st : List Val := []) :=
  atPC s pos i (t.1,t.2.1,len,src,t.2.2.2.2) pc ls st

-- The source and byte length are already in locals. Neither branch has
-- touched memory or incremented the row id at this point.
theorem routeRow (s : State) (pos i src len : Word) (t : Tail) (a : Row)
    (valid : Flight.wtf8Ok a = true) (size : len.toNat = a.length) (small : len.toNat < 2^31)
    (room : src.toNat+len.toNat ≤ s.pages*65536) (max : s.pages ≤ 65536)
    (read : holds s.mem src.toNat a) :
    ∃ f, Steps encoder f (rowAt s pos i src len t 36 stringLabels)
      (if Flight.isTextRow a then rowAt s pos i src len t 40
       else rowAt s pos i src len t 80 Resume.scanLabels) :=
  let caller := rowAt s pos i src len t 39 stringLabels
  by
    have enter : Steps classifier 3 (rowAt s pos i src len t 36 stringLabels)
        (textEntry caller src len) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have ⟨_,test⟩ := classify caller src len a valid (List.cons_ne_nil _ _) size small room max read
    simp only [textBinding] at test ⊢
    have path := chain enter test
    cases e : Flight.isTextRow a with
    | false =>
      simp only [e] at path
      have skip : Steps classifier 2 (result caller false) (rowAt s pos i src len t 80 Resume.scanLabels) := by
        refine quiet _ _ _ _ ?_
        refine fun f log => ?_
        refine rfl
      refine ⟨_,chain path skip⟩
    | true =>
      simp only [e] at path
      have take : Steps classifier 1 (result caller true) (rowAt s pos i src len t 40) := single rfl
      refine ⟨_,chain path take⟩

def rowMem (mem : Mem) (dst src len : Word) :=
  moved (writeBytes mem dst.toNat 1 44) (dst+1) src len

theorem rowCopy (s : State) (old dst i src len : Word) (t : Tail)
    (before : src.toNat+len.toNat ≤ dst.toNat)
    (room : dst.toNat+1+len.toNat < s.pages*65536) :
    Steps encoder 18 (rowAt s old i src len t 62 rowLabels [.i32 dst])
      (rowAt { s with mem := rowMem s.mem dst src len } (dst+1+len) i src len t 80 Resume.scanLabels)
      (⟨dst.toNat,1⟩ :: writes (dst+1) len) :=
  let m := put s dst 1 44
  let out := { s with mem := rowMem s.mem dst src len }
  let q := fun state pos pc st => rowAt state pos i src len t pc rowLabels st
  by
    have a : Steps classifier 3 (q s old 62 [.i32 dst]) (q s dst 65 [.i32 44,.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step classifier (q s dst 65 [.i32 44,.i32 dst]) =
        if inBounds s dst.toNat 1 then Outcome.next (q m dst 66 []) [⟨dst.toNat,1⟩]
        else .trap "out of bounds store" := rfl
    have c : Steps classifier 7 (q m dst 66 []) (q m (dst+1) 73 [.i32 len,.i32 src,.i32 (dst+1)]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have d : step classifier (q m (dst+1) 73 [.i32 len,.i32 src,.i32 (dst+1)]) =
        if fits s (dst+1) src len then Outcome.next (q out (dst+1) 74 []) (writes (dst+1) len)
        else .trap "out of bounds memory.copy" := rfl
    have e : Steps classifier 6 (q out (dst+1) 74 [])
        (rowAt out (dst+1+len) i src len t 80 Resume.scanLabels) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have one : (1 : Word).toNat = 1 := rfl
    have ok : inBounds s dst.toNat 1 = true := decide_eq_true (by omega : dst.toNat+1 ≤ s.pages*65536)
    have both : fits s (dst+1) src len = true := by
      simp only [fits,inBounds,Bool.and_eq_true,decide_eq_true_eq,BitVec.toNat_add,one]
      and_intros <;> omega
    simp only [ite_eq_left ok] at b
    simp only [ite_eq_left both] at d
    simp only [textBinding]
    have path := chain (chain (chain a (single b)) c) (chain (single d) e)
    simp only [List.append_nil,List.nil_append,List.cons_append] at path
    refine path

theorem rowSuffix (s : State) (dst src len : Word) (a : Row)
    (size : len.toNat = a.length) (read : holds s.mem src.toNat a)
    (before : src.toNat+len.toNat ≤ dst.toNat)
    (room : dst.toNat+1+len.toNat < s.pages*65536) (max : s.pages ≤ 65536) :
    let out := rowMem s.mem dst src len
    Span out dst.toNat (dst+1+len).toNat (44::a) :=
  let m := writeBytes s.mem dst.toNat 1 44
  let out := rowMem s.mem dst src len
  by
    have one : (1 : Word).toNat = 1 := rfl
    have start : (dst+1).toNat = dst.toNat+1 := by simp only [BitVec.toNat_add,one]; omega
    have finish : (dst+1+len).toNat = dst.toNat+1+len.toNat :=
      Eq.trans (Nat.mod_eq_of_lt (by omega : (dst+1).toNat+len.toNat < 2^32)) (by omega)
    have keep : FrameOK s.mem m dst.toNat 1 := storeFrame _ _ _ _
    have comma : (out dst.toNat).toNat = 44 := by
      have no : ¬ ((dst+1).toNat ≤ dst.toNat ∧ dst.toNat < (dst+1).toNat+len.toNat) := by
        refine fun h => ?_
        refine Nat.not_le_of_gt (by omega : dst.toNat < (dst+1).toNat) h.1
      simp only [out,rowMem,moved,ite_eq_right no]
      refine writtenAt s.mem dst.toNat 1 44 0 (by decide)
    have payload : Span out (dst.toNat+1) (dst+1+len).toNat a := by
      refine ⟨by omega,fun j hj => ?_⟩
      have inside : dst.toNat+1 ≤ dst.toNat+1+j ∧ dst.toNat+1+j < dst.toNat+1+len.toNat :=
        ⟨Nat.le_add_right _ _,Nat.add_lt_add_left (by omega : j < len.toNat) _⟩
      have eq : m (src.toNat+j) = s.mem (src.toNat+j) := keep _ (Or.inl (by omega))
      simp only [out,rowMem,moved,start,ite_eq_left inside,Nat.add_sub_cancel_left]
      refine Eq.trans (congrArg BitVec.toNat eq) (read j hj)
    refine joinSpan (singleton 44 comma) payload

theorem rowFrame (s : State) (dst src len : Word) (start : (dst+1).toNat = dst.toNat+1) :
    FrameOK s.mem (rowMem s.mem dst src len) dst.toNat (1+len.toNat) :=
  let m := writeBytes s.mem dst.toNat 1 44
  by
    refine fun x hx => ?_
    have keep : FrameOK s.mem m dst.toNat 1 := storeFrame _ _ _ _
    cases hx with
    | inl low =>
      have no : ¬ ((dst+1).toNat ≤ x ∧ x < (dst+1).toNat+len.toNat) := by
        refine fun h => ?_
        refine Nat.not_le_of_gt (by omega : x < (dst+1).toNat) h.1
      refine Eq.trans (ite_eq_right no) (keep x (Or.inl low))
    | inr high =>
      have no : ¬ ((dst+1).toNat ≤ x ∧ x < (dst+1).toNat+len.toNat) := by
        refine fun h => ?_
        refine Nat.not_lt_of_ge (by omega : (dst+1).toNat+len.toNat ≤ x) h.2
      refine Eq.trans (ite_eq_right no) (keep x (Or.inr (by omega)))

theorem rowStores (dst len : Word) (start : (dst+1).toNat = dst.toNat+1) :
    Covers dst.toNat (1+len.toNat) (⟨dst.toNat,1⟩ :: writes (dst+1) len) := by
    refine fun w hw => ?_
    simp only [List.mem_cons] at hw
    cases hw with
      | inl eq => cases eq; and_intros <;> simp <;> omega
      | inr e =>
        simp only [writes] at e
        split at e
        · cases e
        · simp only [List.mem_singleton] at e
          cases e
          and_intros <;> simp <;> omega

def rowHeader (a : Row) (index id : Nat) :=
  Flight.hex (id+1) ++ IlkLean.Linux.ascii ":T" ++ Flight.hex (Flight.fieldA a index)

theorem rowLaw (a : Row) (index id fuel : Nat)
    (more : index < Flight.nodeCount a) (tag : Flight.tagOf a index = Flight.tString)
    (textual : Flight.isTextRow (Flight.strOf a index) = true) :
    Flight.textRowsGo a (fuel+1) index id =
      (rowHeader a index id ++ (44 :: Flight.strOf a index)) ++ Flight.textRowsGo a fuel (index+1) (id+1) := by
  have yes : (Flight.tString == Flight.tString) = true := rfl
  simp only [Flight.textRowsGo,ite_eq_right (Nat.not_le_of_gt more),tag,yes,textual,
    Bool.true_and,ite_true,rowHeader,List.append_assoc]
  refine rfl

-- Start at the return from the second hex call. emitRow supplies this
-- header from the two checked formatter calls and the intervening store.
theorem completeRow (s : State) (old dst i src len : Word) (t : Tail)
    (a : Row) (index id fuel start : Nat)
    (more : index < Flight.nodeCount a) (tag : Flight.tagOf a index = Flight.tString)
    (textual : Flight.isTextRow (Flight.strOf a index) = true)
    (size : len.toNat = (Flight.strOf a index).length)
    (read : holds s.mem src.toNat (Flight.strOf a index))
    (header : Span s.mem start dst.toNat (rowHeader a index id))
    (before : src.toNat+len.toNat ≤ start)
    (room : dst.toNat+1+len.toNat < s.pages*65536) (max : s.pages ≤ 65536) :
    let out := rowMem s.mem dst src len
    let log := ⟨dst.toNat,1⟩ :: writes (dst+1) len
    let row := rowHeader a index id ++ (44 :: Flight.strOf a index)
    Steps encoder 18 (rowAt s old i src len t 62 rowLabels [.i32 dst])
      (rowAt { s with mem := out } (dst+1+len) i src len t 80 Resume.scanLabels) log ∧
    Span out start (dst+1+len).toNat row ∧
    FrameOK s.mem out dst.toNat (1+len.toNat) ∧ Covers dst.toNat (1+len.toNat) log ∧
    Flight.textRowsGo a (fuel+1) index id = row ++ Flight.textRowsGo a fuel (index+1) (id+1) := by
  have prefixLen := header.1
  have sep : src.toNat+len.toNat ≤ dst.toNat := by omega
  have one : (1 : Word).toNat = 1 := rfl
  have next : (dst+1).toNat = dst.toNat+1 := by simp only [BitVec.toNat_add,one]; omega
  have frame := rowFrame s dst src len next
  have pre : Span (rowMem s.mem dst src len) start dst.toNat (rowHeader a index id) := by
    refine transfer header ?_
    refine fun x _ h => ?_
    refine frame x (Or.inl h)
  refine ⟨rowCopy s old dst i src len t sep room,
    joinSpan pre (rowSuffix s dst src len _ size read sep room max),frame,rowStores dst len next,
    rowLaw a index id fuel more tag textual⟩

end Quote
