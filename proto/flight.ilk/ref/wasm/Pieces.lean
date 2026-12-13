namespace Decimal
open IlkLean.Wasm Lit Flat

-- Cursor-indexed fragments permit a later exponent conversion to reuse
-- scratch, without weakening the output frame or the store-log bound.
def Part (s t : State) (p q : Word) (bs : Bytes) :=
  ∃ fuel log, Steps code fuel s t log ∧ Output s.mem t.mem p q bs log

theorem partSize {s t : State} {p q : Word} {bs : Bytes} (x : Part s t p q bs) : p.toNat+bs.length = q.toNat := by
  have ⟨_,_,_,h⟩ := x; refine h.1.1

theorem joinPart {s t u : State} {p q r : Word} {a b : Bytes} (above : 11808 ≤ p.toNat)
    (x : Part s t p q a) (y : Part t u q r b) : Part s u p r (a++b) := by
  have ⟨_,_,pre,left,h,i⟩ := x
  have ⟨_,_,post,right,j,k⟩ := y
  have l := left.1; have m := right.1
  refine ⟨_,_,chain pre post,joinSpan (transfer left ?_) right,?_,?_⟩
  · refine fun w low hi => ?_; refine j w (Or.inr (by omega)) (Or.inl hi)
  · refine fun w safe out => ?_; refine Eq.trans (j w safe (by omega)) (h w safe (by omega))
  · refine fun w hw => ?_
    cases List.mem_append.mp hw with
    | inl a => cases i w a with
      | inl scratch => refine Or.inl scratch
      | inr dest => refine Or.inr ⟨dest.1,by omega⟩
    | inr b => cases k w b with
      | inl scratch => refine Or.inl scratch
      | inr dest => refine Or.inr ⟨by omega,dest.2⟩

theorem surround {s t u v : State} {p q : Word} {bs : Bytes} {a b : Nat}
    (firstStep : Steps code a s t) (mid : Part t u p q bs) (lastStep : Steps code b u v)
    (same : s.mem = t.mem) (endMem : u.mem = v.mem) : Part s v p q bs := by
  have ⟨_,_,run,out⟩ := mid
  refine ⟨_,_,chain (chain firstStep run) lastStep,?_⟩
  simp only [same,← endMem,List.nil_append,List.append_nil]; refine out

theorem precise {s t : State} {p q : Word} {bs : Bytes} {fuel : Nat} {log : List Store}
    (run : Steps code fuel s t log) (patch : Patch s.mem t.mem p.toNat q.toNat bs log) : Part s t p q bs := by
  refine ⟨_,_,run,patch.1,?_,?_⟩
  · refine fun i _ out => ?_; refine patch.2.1 i out
  · refine fun w hw => ?_; refine Or.inr (patch.2.2 w hw)

theorem copyPart (s : State) (f : Frame) (p d n : Word) (bs : Bytes) (src : holds s.mem d.toNat bs)
    (len : n.toNat = bs.length) (fromMem : d.toNat+bs.length ≤ s.pages*65536)
    (space : p.toNat+bs.length ≤ s.pages*65536) (cap : p.toNat+bs.length < 2^32) :
    Part (active s f p d n 0) (resume s f p d n) p (p+n) bs := by
  have fitsNow : fits s p d n = true := Bool.and_eq_true_iff.mpr ⟨decide_eq_true (by omega),decide_eq_true (by omega)⟩
  have path : Steps code 8 (active s f p d n 0) (resume s f p d n) (writes p n) := by
    refine fun fuel log => ?_
    refine internal suffix Resume.prep Resume.beginFn Resume.address Quote.unused Next.ensure Next.nextFn s f p d n fuel log fitsNow
  have size : p.toNat+bs.length = (p+n).toNat := by simp only [BitVec.toNat_add]; omega
  refine precise path ⟨⟨size,?_⟩,?_,?_⟩
  · refine fun i lt => ?_
    have ok : p.toNat ≤ p.toNat+i ∧ p.toNat+i < p.toNat+n.toNat := ⟨by omega,by omega⟩
    simp only [resume,moved,ite_eq_left ok,Nat.add_sub_cancel_left]; refine src i lt
  · refine fun i out => ?_; simp only [resume,active,moved,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+n.toNat))]
  · refine fun a ha => ?_; simp only [writes] at ha; split at ha
    · cases ha
    · cases List.mem_singleton.mp ha; refine ⟨Nat.le_refl _,(by omega : p.toNat+n.toNat ≤ (p+n).toNat)⟩

def filled (m : Mem) (p n : Word) : Mem := fun i => if p.toNat ≤ i ∧ i < p.toNat+n.toNat then 48 else m i

theorem zeroBytes (n : Nat) : (Flight.zeros n).length = n ∧ ∀ i, i < n → Flight.byteAt (Flight.zeros n) i = 48 := by
  refine Nat.rec (motive := fun a => (Flight.zeros a).length = a ∧ ∀ i, i < a → Flight.byteAt (Flight.zeros a) i = 48) ?_ ?_ n
  · refine ⟨rfl,?_⟩; refine fun i h => ?_; cases h
  · refine fun a ih => ?_; refine ⟨by simp only [Flight.zeros,List.length_cons,ih.1],?_⟩
    refine fun i h => ?_; cases i with
    | zero => refine rfl
    | succ i => refine ih.2 i (by omega)

theorem fillPatch (m : Mem) (p n q : Word) (size : p.toNat+n.toNat = q.toNat) :
    Patch m (filled m p n) p.toNat q.toNat (Flight.zeros n.toNat) (writes p n) := by
  have ⟨len,bytes⟩ := zeroBytes n.toNat
  refine ⟨⟨by omega,?_⟩,?_,?_⟩
  · refine fun i lt => ?_
    have ok : p.toNat ≤ p.toNat+i ∧ p.toNat+i < p.toNat+n.toNat := ⟨by omega,by omega⟩
    simp only [filled,ite_eq_left ok,bytes i (by omega)]; refine rfl
  · refine fun i out => ?_; simp only [filled,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+n.toNat))]
  · refine fun a ha => ?_; simp only [writes] at ha; split at ha
    · cases ha
    · cases List.mem_singleton.mp ha; refine ⟨Nat.le_refl _,Nat.le_of_eq size⟩

theorem bytePatch (m : Mem) (p q : Word) (x : Nat) (size : p.toNat+1 = q.toNat) :
    Patch m (writeBytes m p.toNat 1 x) p.toNat q.toNat [x.toUInt8] [⟨p.toNat,1⟩] := by
  refine ⟨?_,?_,?_⟩
  · simp only [← size]; refine singleton _ ?_
    have ok : p.toNat ≤ p.toNat ∧ p.toNat < p.toNat+1 := ⟨by omega,by omega⟩
    simp only [writeBytes,ite_eq_left ok,Nat.sub_self,Nat.mul_zero,Nat.pow_zero,Nat.div_one]; refine rfl
  · refine fun i out => ?_; simp only [writeBytes,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+1))]
  · refine fun a ha => ?_; cases List.mem_singleton.mp ha; refine ⟨Nat.le_refl _,Nat.le_of_eq size⟩


theorem prePart {s t u : State} {p q : Word} {bs : Bytes} {a : Nat}
    (run : Steps code a s t) (mid : Part t u p q bs) (same : s.mem = t.mem) : Part s u p q bs := by
  have ⟨_,_,path,out⟩ := mid
  refine ⟨_,_,chain run path,?_⟩; simp only [same,List.nil_append]; refine out

theorem postPart {s t u : State} {p q : Word} {bs : Bytes} {a : Nat}
    (mid : Part s t p q bs) (run : Steps code a t u) (same : t.mem = u.mem) : Part s u p q bs := by
  have ⟨_,_,path,out⟩ := mid
  refine ⟨_,_,chain path run,?_⟩; simp only [← same,List.append_nil]; refine out

theorem finishPart {s start : State} {m : Mem} {p q : Word} {bs : Bytes}
    (part : Part start {s with mem := m,stack := [.i32 q]} p q bs) (same : start.mem = s.mem) : Prints s start p bs := by
  have ⟨_,_,run,out⟩ := part
  simp only [same] at out; refine ⟨_,_,_,_,run,out⟩

def Room (s : State) (p : Word) := s.frames ≠ [] ∧ 11808 ≤ p.toNat ∧ p.toNat+24 ≤ s.pages*65536 ∧ p.toNat+24 < 2^32

def Source (s : State) (d : Word) (bs : Bytes) := holds s.mem d.toNat bs ∧ 1 ≤ bs.length ∧ bs.length ≤ 17 ∧ d.toNat+bs.length ≤ 11808


theorem splitSrc (s : State) (d i : Word) (bs : Bytes) (src : Source s d bs) (lt : i.toNat < bs.length) :
    holds s.mem d.toNat (bs.take i.toNat) ∧ (bs.take i.toNat).length = i.toNat ∧
    holds s.mem (d+i).toNat (bs.drop i.toNat) ∧ (d+i).toNat = d.toNat+i.toNat := by
  have endPos := src.2.2.2
  have addr : (d+i).toNat = d.toNat+i.toNat := by simp only [BitVec.toNat_add]; omega
  refine ⟨?_,by simp only [List.length_take,Nat.min_eq_left (Nat.le_of_lt lt)],?_,addr⟩
  · refine fun j h => ?_; simp only [List.length_take] at h
    simp only [Flight.byteAt,List.getD,List.getElem?_take,ite_eq_left (by omega : j < i.toNat)]
    refine src.1 j (by omega)
  · refine fun j h => ?_; simp only [List.length_drop] at h
    simp only [Flight.byteAt,List.getD,List.getElem?_drop,addr,Nat.add_assoc]; refine src.1 _ (by omega)


theorem keepMove (m : Mem) (p d len : Word) (i : Nat) (lt : i < p.toNat) : moved m p d len i = m i := by
  simp only [moved,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+len.toNat))]

theorem keepByte (m : Mem) (p : Word) (x i : Nat) (lt : i < p.toNat) : writeBytes m p.toNat 1 x i = m i := by
  simp only [writeBytes,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+1))]

end Decimal
