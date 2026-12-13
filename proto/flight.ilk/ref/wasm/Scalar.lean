namespace Quote
open IlkLean.Wasm Lit Next Flat

def byte (c : Nat) := BitVec.ofNat 32 c
def codeAt (c : Nat) := byte (Flight.byteAt quoteTable (128+c))
def tables (mem : Mem) := holds mem 256 quoteTable
def current (t : Tail) (c e : Word) : Tail := (t.1,t.2.1,c,e,t.2.2.2.2)
def direct (c e : Word) := boolI32 (decide (e = 0)) &&& boolI32 (irel .ne c 237)

def selected (c : Nat) : Word := if c < 128 then codeAt c else 0

theorem fetchAny (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (c : Nat)
    (more : src.toNat < stop.toNat) (input : stop.toNat ≤ s.pages*65536)
    (size : 640 ≤ s.pages*65536) (table : tables s.mem)
    (value : (s.mem src.toNat).toNat = c) (limit : c < 256) :
    Steps encoder 21 (loopState s dst src stop t v 69)
      (loopState s dst src stop (current t (byte c) (selected c)) v 90 loopLabels
        [.i32 (direct (byte c) (selected c))]) := by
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
  have fit : inBounds s (c+384) 1 = true :=
    decide_eq_true (Nat.le_trans (Nat.add_lt_add_right limit 384) size)
  simp only [small,ite_eq_left fit] at f
  have g : ∀ u, Steps scan 4
      (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 78 loopLabels [.i32 u])
      (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 82 loopLabels
        [.i32 (boolI32 (decide ((byte c).toNat < 128))),.i32 0,.i32 u]) := by
    refine fun u => ?_
    refine quiet _ _ _ _ ?_
    refine fun fuel log => ?_
    refine rfl
  simp only [small] at g
  have h : Steps scan 8
      (loopState s dst src stop (current t (byte c) t.2.2.2.1) v 82 loopLabels
        [.i32 (boolI32 (decide (c < 128))),.i32 0,.i32 (byte (readBytes s.mem (c+384) 1))])
      (loopState s dst src stop (current t (byte c) (selected c)) v 90 loopLabels
        [.i32 (direct (byte c) (selected c))]) := by
    cases Decidable.em (c < 128) with
    | inl ascii =>
      have tab : byte (readBytes s.mem (c+384) 1) = codeAt c := by
        have len : quoteTable.length = 256 := by decide +kernel
        have addr : c+384 = 256+(128+c) := by omega
        simp only [addr,readBytes,Nat.mul_zero,Nat.add_zero,table (128+c) (by omega),codeAt]
      simp only [tab,decide_eq_true ascii,selected,ite_eq_left ascii]
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    | inr high =>
      simp only [decide_eq_false high,selected,ite_eq_right high]
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
  simp only [scanBinding]
  refine chain (chain (chain a b) (single d)) (chain (chain e (single f)) (chain (g _) h))

theorem fetchByte (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (c : Nat)
    (more : src.toNat < stop.toNat) (input : stop.toNat ≤ s.pages*65536)
    (size : 512 ≤ s.pages*65536) (table : tables s.mem)
    (value : (s.mem src.toNat).toNat = c) (ascii : c < 128) :
    Steps encoder 21 (loopState s dst src stop t v 69)
      (loopState s dst src stop (current t (byte c) (codeAt c)) v 90 loopLabels
        [.i32 (direct (byte c) (codeAt c))]) := by
  have enough : 640 ≤ s.pages*65536 := by omega
  have a := fetchAny s dst src stop t v c more input enough table value (by omega)
  simp only [selected,ite_eq_left ascii] at a
  refine a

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

def hiNibble (c : Word) := c >>> 4
def loNibble (c : Word) := c &&& 15
def digit (i : Word) := byte (Flight.byteAt quoteTable i.toNat)
def hexHead (mem : Mem) (a : Nat) := writeBytes mem a 4 808482140
def hexHigh (mem : Mem) (a : Nat) (c : Word) :=
  writeBytes (hexHead mem a) (a+4) 1 (digit (hiNibble c)).toNat
def hexOut (mem : Mem) (a : Nat) (c : Word) :=
  writeBytes (hexHigh mem a c) (a+5) 1 (digit (loNibble c)).toNat
def hexLog (a : Nat) : List Store := [⟨a,4⟩,⟨a+4,1⟩,⟨a+5,1⟩]

theorem digitRead (mem : Mem) (i : Word) (small : i.toNat < 16) (table : tables mem) :
    byte (readBytes mem (i.toNat+256) 1) = digit i := by
  have len : quoteTable.length = 256 := by decide +kernel
  simp only [readBytes,Nat.mul_zero,Nat.add_zero,Nat.add_comm i.toNat 256,
    table i.toNat (by omega),digit]

theorem hexKeep (mem : Mem) (a : Nat) (c : Word) (base : 512 ≤ a) (table : tables mem) :
    tables (hexHead mem a) ∧ tables (hexHigh mem a c) ∧ FrameOK mem (hexOut mem a c) a 6 := by
  have len : quoteTable.length = 256 := by decide +kernel
  have h := storeFrame mem a 4 808482140
  have k := storeFrame (hexHead mem a) (a+4) 1 (digit (hiNibble c)).toNat
  have l := storeFrame (hexHigh mem a c) (a+5) 1 (digit (loNibble c)).toNat
  have t : tables (hexHead mem a) := by
    refine fun j hj => ?_
    simp only [hexHead,h (256+j) (Or.inl (by omega))]
    refine table j hj
  refine ⟨t,?_,fun x hx => ?_⟩
  · refine fun j hj => ?_
    simp only [hexHigh,k (256+j) (Or.inl (by omega))]
    refine t j hj
  · refine Eq.trans (l x (by omega)) (Eq.trans (k x (by omega)) (h x (by omega)))

theorem hexPath (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (c : Word)
    (hi : (hiNibble c).toNat < 16) (lo : (loNibble c).toNat < 16)
    (base : 512 ≤ dst.toNat) (table : tables s.mem) (room : dst.toNat+6 ≤ s.pages*65536) :
    Steps encoder 33 (loopState s dst src stop (current t c 117) v 90 loopLabels [.i32 0])
      (loopState { s with mem := hexOut s.mem dst.toNat c } (dst+6) (src+1) stop (current t c 117) v 15)
      (hexLog dst.toNat) :=
  let u := current t c 117
  let ls := [(⟨142,0,0⟩ : Label),⟨148,0,0⟩] ++ loopLabels
  let q := fun (x : State) (pc : Nat) (st : List Val) => loopState x dst src stop u v pc ls st
  let m := { s with mem := hexHead s.mem dst.toNat }
  let n := { s with mem := hexHigh s.mem dst.toNat c }
  let fin := { s with mem := hexOut s.mem dst.toNat c }
  by
    have ⟨t1,t2,_⟩ := hexKeep s.mem dst.toNat c base table
    have a : Steps scan 9 (loopState s dst src stop u v 90 loopLabels [.i32 0])
        (q s 112 [.i32 808482140,.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step scan (q s 112 [.i32 808482140,.i32 dst]) =
        if inBounds s dst.toNat 4 then Outcome.next (q m 113 []) [⟨dst.toNat,4⟩]
        else .trap "out of bounds store" := rfl
    have d : Steps scan 4 (q m 113 []) (q m 117 [.i32 (hiNibble c),.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have e : step scan (q m 117 [.i32 (hiNibble c),.i32 dst]) =
        if inBounds s ((hiNibble c).toNat+256) 1 then Outcome.next
          (q m 118 [.i32 (byte (readBytes m.mem ((hiNibble c).toNat+256) 1)),.i32 dst]) []
        else .trap "out of bounds load" := rfl
    have f : step scan (q m 118 [.i32 (digit (hiNibble c)),.i32 dst]) =
        if inBounds s (dst.toNat+4) 1 then Outcome.next (q n 119 []) [⟨dst.toNat+4,1⟩]
        else .trap "out of bounds store" := rfl
    have g : Steps scan 4 (q n 119 []) (q n 123 [.i32 (loNibble c),.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have h : step scan (q n 123 [.i32 (loNibble c),.i32 dst]) =
        if inBounds s ((loNibble c).toNat+256) 1 then Outcome.next
          (q n 124 [.i32 (byte (readBytes n.mem ((loNibble c).toNat+256) 1)),.i32 dst]) []
        else .trap "out of bounds load" := rfl
    have j : step scan (q n 124 [.i32 (digit (loNibble c)),.i32 dst]) =
        if inBounds s (dst.toNat+5) 1 then Outcome.next (q fin 125 []) [⟨dst.toNat+5,1⟩]
        else .trap "out of bounds store" := rfl
    have k : Steps scan 11 (q fin 125 []) (loopState fin (dst+6) (src+1) stop u v 15) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have ok : ∀ x y, x+y ≤ s.pages*65536 → inBounds s x y = true :=
      fun _ _ fit => decide_eq_true fit
    simp only [ite_eq_left (ok dst.toNat 4 (by omega))] at b
    simp only [ite_eq_left (ok ((hiNibble c).toNat+256) 1 (by omega)),digitRead m.mem _ hi t1] at e
    simp only [ite_eq_left (ok (dst.toNat+4) 1 (by omega))] at f
    simp only [ite_eq_left (ok ((loNibble c).toNat+256) 1 (by omega)),digitRead n.mem _ lo t2] at h
    simp only [ite_eq_left (ok (dst.toNat+5) 1 (by omega))] at j
    have firstPart := chain (chain (chain a (single b)) d) (chain (single e) (single f))
    have lastPart := chain (chain (chain g (single h)) (single j)) k
    simp only [scanBinding]
    refine chain firstPart lastPart

end Quote
