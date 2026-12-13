namespace Quote
open IlkLean.Wasm Lit Next Flat

-- Little-endian lane extraction, including the truncation in v128.load.
theorem readLimit (mem : Mem) (p n : Nat) : readBytes mem p n < 2^(8*n) := by
  refine Nat.rec (motive := fun k => ∀ a, readBytes mem a k < 2^(8*k))
    (fun _ => by simp only [readBytes,Nat.mul_zero,Nat.pow_zero]; omega) ?_ n p
  refine fun k ih a => ?_
  have lt := ih (a+1)
  have byte := (mem a).isLt
  have pow : 2^(8*(k+1)) = 2^(8*k)*256 := Nat.pow_add 2 (8*k) 8
  simp only [readBytes,pow]
  omega

theorem readLane (mem : Mem) (p n j : Nat) (inside : j < n) :
    readBytes mem p n / 2^(8*j) % 256 = (mem (p+j)).toNat := by
  refine Nat.rec (motive := fun i => ∀ a k, i < k →
    readBytes mem a k / 2^(8*i) % 256 = (mem (a+i)).toNat) ?_ ?_ j p n inside
  · refine fun a k h => ?_
    cases k with
    | zero => omega
    | succ k =>
      have byte := (mem a).isLt
      simp only [readBytes,Nat.mul_zero,Nat.pow_zero,Nat.div_one,Nat.add_zero]
      omega
  · refine fun i ih a k h => ?_
    cases k with
    | zero => omega
    | succ k =>
      have eq : readBytes mem a (k+1) / 2^8 = readBytes mem (a+1) k := by
        have byte := (mem a).isLt
        simp only [readBytes]
        omega
      have addr : a+(i+1) = a+1+i := by omega
      simp only [Nat.mul_succ,Nat.add_comm (8*i) 8,Nat.pow_add,← Nat.div_div_eq_div_mul,
        eq,addr,ih (a+1) k (by omega)]

theorem loaded (s : State) (src : Word) (j : Nat) (h : j < 16) :
    lane (blockWord s src) j = (s.mem (src.toNat+j)).toNat := by
  have value : (blockWord s src).toNat = readBytes s.mem src.toNat 16 :=
    Nat.mod_eq_of_lt (readLimit _ _ 16)
  simp only [lane,value,readLane _ _ _ _ h]

def copied (s : State) (dst src : Word) :=
  { s with mem := writeBytes s.mem dst.toNat 16 (blockWord s src).toNat }

theorem copyLane (s : State) (dst src : Word) (j : Nat) (h : j < 16) :
    (copied s dst src).mem (dst.toNat+j) = s.mem (src.toNat+j) := by
  have inside : dst.toNat ≤ dst.toNat+j ∧ dst.toNat+j < dst.toNat+16 :=
    ⟨Nat.le_add_right _ _,Nat.add_lt_add_left h _⟩
  have val : (copied s dst src).mem (dst.toNat+j) =
      BitVec.ofNat 8 ((blockWord s src).toNat / 2^(8*(dst.toNat+j-dst.toNat))) :=
    ite_eq_left inside
  simp only [Nat.add_sub_cancel_left] at val
  refine Eq.trans val (BitVec.eq_of_toNat_eq (loaded s src j h))

-- Values below the output cursor include the tables, source and committed bytes.
-- A speculative store may change the uncommitted suffix, never the frozen prefix.
def FrameOK (before after : Mem) (dst width : Nat) :=
  ∀ x, x < dst ∨ dst+width ≤ x → after x = before x

theorem storeFrame (mem : Mem) (dst width data : Nat) :
    FrameOK mem (writeBytes mem dst width data) dst width := by
  refine fun x outside => ?_
  have no : ¬ (dst ≤ x ∧ x < dst+width) := by omega
  simp only [writeBytes,ite_eq_right no]

-- n counts bytes left, not code points. Keep the trailing quote and return
-- address representable even when the physical memory ends at 2^32.
def Window (pages : Nat) (dst src stop : Word) (n : Nat) :=
  src.toNat+n = stop.toNat ∧ stop.toNat ≤ dst.toNat ∧ n < 2^31 ∧
  dst.toNat + 6*n + 2 ≤ pages*65536 ∧ pages ≤ 65536

-- The reservation precedes the optional array comma, which uses one byte.
theorem initialWindow (pages : Nat) (pos src len dollar : Word)
    (before : src.toNat+len.toNat ≤ pos.toNat) (flag : dollar.toNat ≤ 1)
    (reserved : pos.toNat+len.toNat*6+119 ≤ pages*65536) (max : pages ≤ 65536) :
    Window pages (pos+1+dollar) src (src+len) len.toNat ∧ src.toNat+1 ≤ pages*65536 := by
  have one : (1 : Word).toNat = 1 := rfl
  simp only [Window,BitVec.toNat_add,one]
  and_intros <;> omega

theorem emptyDollar (c : Word) : extra 0 c = 0 := by
  have zero : boolI32 (irel .ne (0 : Word) 0) = 0 := rfl
  simp only [extra,zero]
  cases h : irel .eq c 36 <;> refine rfl

theorem slide (pages : Nat) (dst src stop : Word) (n : Nat) (used wrote : Word)
    (w : Window pages dst src stop n) (enough : used.toNat ≤ n)
    (budget : wrote.toNat ≤ 6*used.toNat) :
    Window pages (dst+wrote) (src+used) stop (n-used.toNat) ∧
    (dst+wrote).toNat = dst.toNat+wrote.toNat ∧ (src+used).toNat = src.toNat+used.toNat := by
  have ⟨a,b,c,d,e⟩ := w
  simp only [Window,BitVec.toNat_add]
  and_intros <;> omega

def Prefix (s : State) (dst src : Word) (k : Nat) :=
  ∀ j, j < k → (copied s dst src).mem (dst.toNat+j) = s.mem (src.toNat+j) ∧
    special (s.mem (src.toNat+j)).toNat = false

theorem blockProgress (s : State) (dst src stop : Word) (n : Nat)
    (w : Window s.pages dst src stop n) (many : 16 ≤ n) :
    let k := advanceBy (blockWord s src)
    let u := copied s dst src
    Prefix s dst src k.toNat ∧ FrameOK s.mem u.mem dst.toNat 16 ∧
    Window u.pages (dst+k) (src+k) stop (n-k.toNat) ∧
    (dst+k).toNat = dst.toNat+k.toNat ∧ (src+k).toNat = src.toNat+k.toNat ∧
    (k.toNat = 16 ∨ (k.toNat < 16 ∧ k.toNat < n ∧ special (u.mem (src+k).toNat).toNat = true)) :=
  let k := advanceBy (blockWord s src)
  by
    have ⟨limit,plain,hit⟩ := earliest (blockWord s src)
    have bound : k.toNat ≤ 16 := limit
    have ⟨post,dest,next⟩ := slide _ _ _ _ n k k w (by omega) (by omega)
    have frame : FrameOK s.mem (copied s dst src).mem dst.toNat 16 := storeFrame _ _ _ _
    refine ⟨?_,frame,post,dest,next,?_⟩
    · refine fun j hj => ⟨copyLane _ _ _ j (by omega),?_⟩
      have h := plain j hj
      simp only [loaded s src j (by omega)] at h
      refine h
    · cases Nat.eq_or_lt_of_le bound with
      | inl eq => refine Or.inl eq
      | inr lt =>
        have h : special (lane (blockWord s src) k.toNat) = true := hit lt
        have ⟨a,b,_⟩ := w
        have keep := frame (src.toNat+k.toNat) (Or.inl (by omega))
        simp only [loaded s src _ lt] at h
        refine Or.inr ⟨lt,Nat.lt_of_lt_of_le lt many,?_⟩
        have use : special ((copied s dst src).mem (src+k).toNat).toNat = true := by
          simp only [keep,next]
          refine h
        refine use

def Covers (dst width : Nat) (writes : List Store) :=
  ∀ w, w ∈ writes → dst ≤ w.addr ∧ w.addr+w.len ≤ dst+width

end Quote
