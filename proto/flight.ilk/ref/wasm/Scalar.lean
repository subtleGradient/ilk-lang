namespace Quote
open IlkLean.Wasm Lit Next Flat

def byte (c : Nat) := BitVec.ofNat 32 c
def codeAt (c : Nat) := byte (Flight.byteAt quoteTable (128+c))
def tables (mem : Mem) := holds mem 256 quoteTable
def current (t : Tail) (c e : Word) : Tail := (t.1,t.2.1,c,e,t.2.2.2.2)
def direct (c e : Word) := boolI32 (decide (e = 0)) &&& boolI32 (irel .ne c 237)

theorem fetchByte (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (c : Nat)
    (more : src.toNat < stop.toNat) (input : stop.toNat ≤ s.pages*65536)
    (size : 512 ≤ s.pages*65536) (table : tables s.mem)
    (value : (s.mem src.toNat).toNat = c) (ascii : c < 128) :
    Steps encoder 21 (loopState s dst src stop t v 69)
      (loopState s dst src stop (current t (byte c) (codeAt c)) v 90 loopLabels
        [.i32 (direct (byte c) (codeAt c))]) := by
  have a : Steps scan 3 (loopState s dst src stop t v 69)
      (loopState s dst src stop t v 72 loopLabels [.i32 (boolI32 (decide (src.toNat ≥ stop.toNat)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [decide_eq_false (Nat.not_le_of_gt more)] at a
  have b : Steps scan 2 (loopState s dst src stop t v 72 loopLabels [.i32 0])
      (loopState s dst src stop t v 74 loopLabels [.i32 src]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have d : step scan (loopState s dst src stop t v 74 loopLabels [.i32 src]) =
      if inBounds s src.toNat 1 then Outcome.next
        (loopState s dst src stop t v 75 loopLabels [.i32 (headWord s.mem src)]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds s src.toNat 1 = true := decide_eq_true (by omega : src.toNat+1 ≤ s.pages*65536)
  have val : headWord s.mem src = byte c := by
    simp only [headWord,readBytes,Nat.mul_zero,Nat.add_zero,value,byte]
  simp only [ite_eq_left ok,val] at d
  have e : Steps scan 2 (loopState s dst src stop t v 75 loopLabels [.i32 (byte c)])
      (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 77 loopLabels [.i32 (byte c)]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have f : step scan (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 77 loopLabels [.i32 (byte c)]) =
      if inBounds s ((byte c).toNat+384) 1 then Outcome.next
        (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 78 loopLabels
          [.i32 (byte (readBytes s.mem ((byte c).toNat+384) 1))]) []
      else .trap "out of bounds load" := rfl
  have small : (byte c).toNat = c := Nat.mod_eq_of_lt (by omega : c < 2^32)
  have fit : inBounds s (c+384) 1 = true := decide_eq_true (by omega : c+384+1 ≤ s.pages*65536)
  have tab : byte (readBytes s.mem (c+384) 1) = codeAt c := by
    have len : quoteTable.length = 256 := by decide +kernel
    have addr : c+384 = 256+(128+c) := by omega
    simp only [addr,readBytes,Nat.mul_zero,Nat.add_zero,table (128+c) (by omega),codeAt]
  simp only [small,ite_eq_left fit,tab] at f
  have g : Steps scan 4
      (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 78 loopLabels [.i32 (codeAt c)])
      (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 82 loopLabels
        [.i32 (boolI32 (decide ((byte c).toNat < 128))),.i32 0,.i32 (codeAt c)]) := by
    refine quiet _ _ _ _ ?_
    refine fun fuel log => ?_
    refine rfl
  simp only [small,decide_eq_true ascii] at g
  have h : Steps scan 8
      (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 82 loopLabels
        [.i32 1,.i32 0,.i32 (codeAt c)])
      (loopState s dst src stop (current t (byte c) (codeAt c)) v 90 loopLabels
        [.i32 (direct (byte c) (codeAt c))]) := by
    refine quiet _ _ _ _ ?_
    refine fun fuel log => ?_
    refine rfl
  simp only [scanBinding]
  refine chain (chain (chain a b) (single d)) (chain (chain e (single f)) (chain g h))

def put (s : State) (dst : Word) (width data : Nat) :=
  { s with mem := writeBytes s.mem dst.toNat width data }

theorem plainByte (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (c : Word)
    (room : dst.toNat+1 ≤ s.pages*65536) :
    Steps encoder 14 (loopState s dst src stop (current t c 0) v 90 loopLabels [.i32 1])
      (loopState (put s dst 1 c.toNat) (dst+1) (src+1) stop (current t c 0) v 15)
      [⟨dst.toNat,1⟩] :=
  let u := current t c 0
  let ls := (⟨104,0,0⟩ : Label) :: loopLabels
  by
    have a : Steps scan 3 (loopState s dst src stop u v 90 loopLabels [.i32 1])
        (loopState s dst src stop u v 93 ls [.i32 c,.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step scan (loopState s dst src stop u v 93 ls [.i32 c,.i32 dst]) =
        if inBounds s dst.toNat 1 then Outcome.next
          (loopState (put s dst 1 c.toNat) dst src stop u v 94 ls) [⟨dst.toNat,1⟩]
        else .trap "out of bounds store" := rfl
    have ok : inBounds s dst.toNat 1 = true := decide_eq_true room
    have d : ∀ x, Steps scan 10 (loopState x dst src stop u v 94 ls)
        (loopState x (dst+1) (src+1) stop u v 15) := by
      refine fun x => ?_
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [scanBinding]
    refine chain (chain a (single (Eq.trans b (ite_eq_left ok)))) (d _)

def pair (e : Word) : Word := 92 ||| (e <<< 8)

theorem escapePair (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (c e : Word)
    (nz : e ≠ 0) (short : e ≠ 117) (room : dst.toNat+2 ≤ s.pages*65536) :
    Steps encoder 25 (loopState s dst src stop (current t c e) v 90 loopLabels [.i32 0])
      (loopState (put s dst 2 (pair e).toNat) (dst+2) (src+1) stop (current t c e) v 15)
      [⟨dst.toNat,2⟩] :=
  let u := current t c e
  let ls := (⟨148,0,0⟩ : Label) :: loopLabels
  let alt := (⟨142,0,0⟩ : Label) :: ls
  by
    have a : Steps scan 2 (loopState s dst src stop u v 90 loopLabels [.i32 0])
        (loopState s dst src stop u v 105 loopLabels [.i32 e]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step scan (loopState s dst src stop u v 105 loopLabels [.i32 e]) =
        if e ≠ 0 then Outcome.next (loopState s dst src stop u v 106 ls) []
        else Outcome.next (loopState s dst src stop u v 148) [] := rfl
    have d : Steps scan 3 (loopState s dst src stop u v 106 ls)
        (loopState s dst src stop u v 109 ls [.i32 (boolI32 (decide (e = 117)))]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_false short] at d
    have g : Steps scan 7 (loopState s dst src stop u v 109 ls [.i32 0])
        (loopState s dst src stop u v 136 alt [.i32 (pair e),.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have h : step scan (loopState s dst src stop u v 136 alt [.i32 (pair e),.i32 dst]) =
        if inBounds s dst.toNat 2 then Outcome.next
          (loopState (put s dst 2 (pair e).toNat) dst src stop u v 137 alt) [⟨dst.toNat,2⟩]
        else .trap "out of bounds store" := rfl
    have ok : inBounds s dst.toNat 2 = true := decide_eq_true room
    have j : ∀ x, Steps scan 11 (loopState x dst src stop u v 137 alt)
        (loopState x (dst+2) (src+1) stop u v 15) := by
      refine fun x => ?_
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [scanBinding]
    refine chain (chain (chain a (single (Eq.trans b (ite_eq_left nz)))) d)
      (chain (chain g (single (Eq.trans h (ite_eq_left ok)))) (j _))

end Quote
