namespace Decimal
open IlkLean.Wasm Lit Flat

-- Integral fixed point: copy the coefficient, then fill the remaining zeros.
theorem integral (s : State) (f : Frame) (p d len k n : Word) (bs : Bytes) (src : Source s d bs)
    (size : len.toNat = bs.length) (count : len.toNat+k.toNat ≤ 21) (room : Room s p) :
    Prints s (fmt s f p k d len n 364 (branches 364)) p (bs ++ Flight.zeros k.toNat) :=
  let ls := branches 364
  let t := {s with stack := []}
  let q := p+len
  let m := moved s.mem p d len
  let g := layoutFrame f p k d len n 368 ls
  let atFill := fmt {s with mem := m} f q k d len n 372 ls [.i32 k,.i32 48,.i32 q]
  let o := filled m q k
  let afterFill := fmt {s with mem := o} f q k d len n 373 ls
  by
    have ⟨frames,above,space,cap⟩ := room
    have stop := src.2.2.2
    have addr : q.toNat = p.toNat+len.toNat := by simp only [q,BitVec.toNat_add]; omega
    have endEq : q.toNat+k.toNat = (q+k).toNat := by simp only [BitVec.toNat_add]; omega
    have copy := copyPart t g p d len bs src.1 size (by omega : d.toNat+bs.length ≤ s.pages*65536)
      (by omega : p.toNat+bs.length ≤ s.pages*65536) (by omega)
    have firstPiece : Part (fmt s f p k d len n 364 ls) atFill p q bs := by
      refine surround (a := 4) (b := 4) ?_ copy ?_ rfl rfl <;> refine Flat.quiet _ _ _ _ ?_ <;> refine fun rem log => ?_ <;> refine rfl
    have fill : step code atFill = if inBounds s q.toNat k.toNat then Outcome.next afterFill (writes q k) else .trap "out of bounds memory.fill" := rfl
    have ok : inBounds s q.toNat k.toNat = true := decide_eq_true (by omega)
    have second : Part atFill afterFill q (q+k) (Flight.zeros k.toNat) := precise (single (Eq.trans fill (ite_eq_left ok))) (fillPatch m q k _ endEq)
    have ret : Steps code 4 afterFill {s with mem := o,stack := [.i32 (q+k)]} := by
      cases s with
      | mk stack fs globals mem pages =>
        cases fs with
        | nil => refine False.elim (frames rfl)
        | cons a rest => refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
    refine finishPart (postPart (joinPart above firstPiece second) ret rfl) rfl


theorem fixedDot (s : State) (f : Frame) (p d len k n : Word) (bs : Bytes) (src : Source s d bs)
    (size : len.toNat = bs.length) (lt : n.toNat < len.toNat) (room : Room s p) :
    Prints s (fmt s f p k d len n 386 (branches 386)) p (bs.take n.toNat ++ [46] ++ bs.drop n.toNat) :=
  let ls := branches 386
  let t := {s with stack := []}
  let q := p+n
  let m := moved s.mem p d n
  let g := layoutFrame f p k d len n 390 ls
  let atDot := fmt {s with mem := m} f q k d len n 393 ls [.i32 46,.i32 q]
  let o := writeBytes m q.toNat 1 46
  let afterDot := fmt {s with mem := o} f q k d len n 394 ls
  let u := {t with mem := o}
  let j := layoutFrame f q k d len n 404 ls
  by
    have ⟨frames,above,space,cap⟩ := room
    have ⟨_,_,maxLen,stop⟩ := src
    have ⟨headBytes,headSize,tailBytes,tailAddr⟩ := splitSrc s d n bs src (by omega)
    have addr : q.toNat = p.toNat+n.toNat := by simp only [q,BitVec.toNat_add]; omega
    have next : q.toNat+1 = (q+1).toNat := by simp only [BitVec.toNat_add,show (1 : Word).toNat = 1 from rfl]; omega
    have copy := copyPart t g p d n _ headBytes headSize.symm (by omega : d.toNat+(bs.take n.toNat).length ≤ s.pages*65536)
      (by omega : p.toNat+(bs.take n.toNat).length ≤ s.pages*65536) (by omega)
    have a : Part (fmt s f p k d len n 386 ls) atDot p q (bs.take n.toNat) := by
      refine surround (a := 4) (b := 3) ?_ copy ?_ rfl rfl <;> refine Flat.quiet _ _ _ _ ?_ <;> refine fun rem log => ?_ <;> refine rfl
    have store : step code atDot = if inBounds s (q.toNat+0) 1 then Outcome.next afterDot [⟨q.toNat,1⟩] else .trap "out of bounds store" := rfl
    have ok : inBounds s (q.toNat+0) 1 = true := decide_eq_true (by omega)
    have b : Part atDot afterDot q (q+1) [46] := precise (single (Eq.trans store (ite_eq_left ok))) (bytePatch m q _ 46 next)
    have tailSize : (len-n).toNat = (bs.drop n.toNat).length := by simp only [List.length_drop,BitVec.toNat_sub]; omega
    have tailLen := List.length_drop (i := n.toNat) (l := bs)
    have tailSrc : holds u.mem (d+n).toNat (bs.drop n.toNat) := by
      refine fun i h => ?_
      simp only [u,o,m,keepByte _ _ _ _ (by omega : (d+n).toNat+i < q.toNat),keepMove _ _ _ _ _ (by omega : (d+n).toNat+i < p.toNat)]
      refine tailBytes i h
    have tail := copyPart u j (q+1) (d+n) (len-n) _ tailSrc tailSize (by omega : (d+n).toNat+(bs.drop n.toNat).length ≤ s.pages*65536)
      (by omega : (q+1).toNat+(bs.drop n.toNat).length ≤ s.pages*65536) (by omega)
    have enter : Steps code 10 afterDot (active u j (q+1) (d+n) (len-n) 0) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
    have ret : Steps code 1 (resume u j (q+1) (d+n) (len-n)) {s with mem := moved o (q+1) (d+n) (len-n),stack := [.i32 (q+1+(len-n))]} := by
      cases s with
      | mk stack fs globals mem pages =>
        cases fs with
        | nil => refine False.elim (frames rfl)
        | cons a rest => refine single rfl
    refine finishPart (joinPart above (joinPart above a b) (surround enter tail ret rfl rfl)) rfl


theorem pointPatch (m : Mem) (p q : Word) (size : p.toNat+2 = q.toNat) :
    Patch m (writeBytes m p.toNat 2 11824) p.toNat q.toNat [48,46] [⟨p.toNat,2⟩] := by
  have low : p.toNat ≤ p.toNat ∧ p.toNat < p.toNat+2 := ⟨by omega,by omega⟩
  have high : p.toNat ≤ p.toNat+1 ∧ p.toNat+1 < p.toNat+2 := ⟨by omega,by omega⟩
  simp only [← size]
  refine ⟨joinSpan (singleton 48 ?_) (singleton 46 ?_),?_,?_⟩
  · simp only [writeBytes,ite_eq_left low,Nat.sub_self]; refine rfl
  · simp only [writeBytes,ite_eq_left high,Nat.add_sub_cancel_left]; refine rfl
  · refine fun i out => ?_; simp only [writeBytes,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+2))]
  · refine fun x h => ?_; cases List.mem_singleton.mp h; refine ⟨Nat.le_refl _,Nat.le_refl _⟩

theorem leading (s : State) (f : Frame) (p d len k n : Word) (bs : Bytes) (src : Source s d bs)
    (size : len.toNat = bs.length) (small : (0-n).toNat ≤ 5) (room : Room s p) :
    Prints s (fmt s f p k d len n 414 (branches 414)) p ([48,46] ++ Flight.zeros (0-n).toNat ++ bs) :=
  let ls := branches 414
  let q := p+2
  let r := q-n
  let m := writeBytes s.mem p.toNat 2 11824
  let dot := fmt s f p k d len n 416 ls [.i32 11824,.i32 p]
  let after := fmt {s with mem := m} f p k d len n 417 ls
  let pad := fmt {s with mem := m} f q k d len n 426 ls [.i32 (0-n),.i32 48,.i32 q]
  let o := filled m q (0-n)
  let tail := fmt {s with mem := o} f q k d len n 427 ls
  let u := {s with mem := o,stack := []}
  let g := layoutFrame f q k d len n 433 ls
  by
    have ⟨frames,above,space,cap⟩ := room
    have ⟨_,_,maxLen,stop⟩ := src
    have addr : p.toNat+2 = q.toNat := by simp only [q,BitVec.toNat_add,show (2 : Word).toNat = 2 from rfl]; omega
    have endEq : q.toNat+(0-n).toNat = r.toNat := by simp only [r,BitVec.toNat_sub,show (0 : Word).toNat = 0 from rfl] at small ⊢; omega
    have store : step code dot = if inBounds s (p.toNat+0) 2 then Outcome.next after [⟨p.toNat,2⟩] else .trap "out of bounds store" := rfl
    have ok : inBounds s (p.toNat+0) 2 = true := decide_eq_true (by omega)
    have a : Part (fmt s f p k d len n 414 ls) pad p q [48,46] := by
      have point : Part dot after p q [48,46] := precise (single (Eq.trans store (ite_eq_left ok))) (pointPatch s.mem p q addr)
      refine surround (a := 2) (b := 9) ?_ point ?_ rfl rfl <;> refine Flat.quiet _ _ _ _ ?_ <;> refine fun rem log => ?_ <;> refine rfl
    have fill : step code pad = if inBounds s q.toNat (0-n).toNat then Outcome.next tail (writes q (0-n)) else .trap "out of bounds memory.fill" := rfl
    have fitsPad : inBounds s q.toNat (0-n).toNat = true := decide_eq_true (by omega)
    have b : Part pad tail q r (Flight.zeros (0-n).toNat) := precise (single (Eq.trans fill (ite_eq_left fitsPad))) (fillPatch m q _ r endEq)
    have kept : holds u.mem d.toNat bs := by
      refine fun i h => ?_
      simp only [u,o,filled,m,writeBytes,ite_eq_right (by omega : ¬ (q.toNat ≤ d.toNat+i ∧ d.toNat+i < q.toNat+(0-n).toNat)),
        ite_eq_right (by omega : ¬ (p.toNat ≤ d.toNat+i ∧ d.toNat+i < p.toNat+2))]; refine src.1 i h
    have copy := copyPart u g r d len bs kept size (by omega : d.toNat+bs.length ≤ s.pages*65536)
      (by omega : r.toNat+bs.length ≤ s.pages*65536) (by omega)
    have enter : Steps code 6 tail (active u g r d len 0) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
    have ret : Steps code 1 (resume u g r d len) {s with mem := moved o r d len,stack := [.i32 (r+len)]} := by
      cases s with
      | mk stack fs globals mem pages =>
        cases fs with
        | nil => refine False.elim (frames rfl)
        | cons a rest => refine single rfl
    refine finishPart (joinPart above (joinPart above a b) (surround enter copy ret rfl rfl)) rfl

end Decimal
