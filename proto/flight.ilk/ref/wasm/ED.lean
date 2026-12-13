namespace Quote
open IlkLean.Wasm Lit Next Flat

def edLabels : List Label := ⟨205,0,0⟩ :: loopLabels
def edTail (t : Tail) := current t 237 0
def withCP (t : Tail) (cp : Word) : Tail := (t.1,t.2.1,237,0,cp,t.2.2.2.2.2)
def highSix (y : UInt8) : Word := (byte y.toNat &&& 63) <<< 6
def lowTwelve (y z : UInt8) := highSix y ||| (byte z.toNat &&& 63)

theorem readSingle (mem : Mem) (addr : Nat) (y : UInt8) (h : (mem addr).toNat = y.toNat) :
    byte (readBytes mem addr 1) = byte y.toNat := by
  simp only [readBytes,Nat.mul_zero,Nat.add_zero,h]

theorem edBranch (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (y : UInt8)
    (more : src.toNat+3 ≤ stop.toNat) (input : stop.toNat ≤ s.pages*65536)
    (size : 640 ≤ s.pages*65536) (table : tables s.mem)
    (lead : (s.mem src.toNat).toNat = 237) (second : (s.mem (src.toNat+1)).toNat = y.toNat) :
    Steps encoder 29 (loopState s dst src stop t v 69)
      (loopState s dst src stop (edTail t) v (if y.toNat ≥ 160 then 153 else 193) edLabels) := by
  have a := fetchAny s dst src stop t v 237 (by omega) input size table lead (by decide)
  have b : Steps scan 4 (loopState s dst src stop (edTail t) v 90 loopLabels [.i32 0])
      (loopState s dst src stop (edTail t) v 149 loopLabels [.i32 src]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have c : step scan (loopState s dst src stop (edTail t) v 149 loopLabels [.i32 src]) =
      if inBounds s (src.toNat+1) 1 then Outcome.next (loopState s dst src stop (edTail t) v 150
        loopLabels [.i32 (byte (readBytes s.mem (src.toNat+1) 1))]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds s (src.toNat+1) 1 = true := decide_eq_true (by omega : src.toNat+1+1 ≤ s.pages*65536)
  simp only [ite_eq_left ok,readSingle _ _ _ second] at c
  have d : Steps scan 2 (loopState s dst src stop (edTail t) v 150 loopLabels [.i32 (byte y.toNat)])
      (loopState s dst src stop (edTail t) v 152 loopLabels
        [.i32 (boolI32 (decide ((byte y.toNat).toNat ≥ 160)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have eq : (byte y.toNat).toNat = y.toNat :=
    Nat.mod_eq_of_lt (Nat.lt_trans y.toBitVec.isLt (by decide : 256 < 2^32))
  simp only [eq] at d
  have e : Steps scan 1 (loopState s dst src stop (edTail t) v 152 loopLabels
      [.i32 (boolI32 (decide (y.toNat ≥ 160)))])
      (loopState s dst src stop (edTail t) v (if y.toNat ≥ 160 then 153 else 193) edLabels) := by
    cases Decidable.em (y.toNat ≥ 160) with
    | inl yes => simp only [ite_eq_left yes,decide_eq_true yes]; refine single rfl
    | inr no => simp only [ite_eq_right no,decide_eq_false no]; refine single rfl
  simp only [scanBinding] at a ⊢
  have tail := chain (chain b (single c)) (chain d e)
  refine chain a tail

theorem getCP (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (y z : UInt8)
    (input : src.toNat+3 ≤ s.pages*65536)
    (second : (s.mem (src.toNat+1)).toNat = y.toNat) (third : (s.mem (src.toNat+2)).toNat = z.toNat) :
    Steps scan 12 (loopState s dst src stop (edTail t) v 153 edLabels)
      (loopState s dst src stop (withCP t (lowTwelve y z)) v 165 edLabels) :=
  let q := fun pc st => loopState s dst src stop (edTail t) v pc edLabels st
  by
    have a : Steps scan 1 (q 153 []) (q 154 [.i32 src]) := single rfl
    have b : step scan (q 154 [.i32 src]) =
        if inBounds s (src.toNat+1) 1 then Outcome.next (q 155 [.i32 (byte (readBytes s.mem (src.toNat+1) 1))]) []
        else .trap "out of bounds load" := rfl
    have c : Steps scan 5 (q 155 [.i32 (byte y.toNat)]) (q 160 [.i32 src,.i32 (highSix y)]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have d : step scan (q 160 [.i32 src,.i32 (highSix y)]) =
        if inBounds s (src.toNat+2) 1 then Outcome.next
          (q 161 [.i32 (byte (readBytes s.mem (src.toNat+2) 1)),.i32 (highSix y)]) []
        else .trap "out of bounds load" := rfl
    have e : Steps scan 4 (q 161 [.i32 (byte z.toNat),.i32 (highSix y)])
        (loopState s dst src stop (withCP t (lowTwelve y z)) v 165 edLabels) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have ok : ∀ i, i ≤ 2 → inBounds s (src.toNat+i) 1 = true := by
      refine fun i h => ?_
      refine decide_eq_true (by omega : src.toNat+i+1 ≤ s.pages*65536)
    simp only [ite_eq_left (ok 1 (by decide)),readSingle _ _ _ second] at b
    simp only [ite_eq_left (ok 2 (by decide)),readSingle _ _ _ third] at d
    refine chain (chain (chain a (single b)) c) (chain (single d) e)

def rawTail (y z : UInt8) := byte (y.toNat + 256*z.toNat)
def rawED (mem : Mem) (a : Nat) (y z : UInt8) :=
  writeBytes (writeBytes mem a 1 237) (a+1) 2 (rawTail y z).toNat
def rawLog (a : Nat) : List Store := [⟨a,1⟩,⟨a+1,2⟩]

theorem ordinaryPath (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (y z : UInt8)
    (before : src.toNat+3 ≤ dst.toNat) (room : dst.toNat+3 ≤ s.pages*65536)
    (second : (s.mem (src.toNat+1)).toNat = y.toNat) (third : (s.mem (src.toNat+2)).toNat = z.toNat) :
    Steps scan 18 (loopState s dst src stop (edTail t) v 193 edLabels)
      (loopState { s with mem := rawED s.mem dst.toNat y z } (dst+3) (src+3) stop (edTail t) v 15)
      (rawLog dst.toNat) :=
  let m := put s dst 1 237
  let fin := { s with mem := rawED s.mem dst.toNat y z }
  let q := fun u pc st => loopState u dst src stop (edTail t) v pc edLabels st
  by
    have a : Steps scan 2 (q s 193 []) (q s 195 [.i32 237,.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step scan (q s 195 [.i32 237,.i32 dst]) =
        if inBounds s dst.toNat 1 then Outcome.next (q m 196 []) [⟨dst.toNat,1⟩]
        else .trap "out of bounds store" := rfl
    have c : Steps scan 2 (q m 196 []) (q m 198 [.i32 src,.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have d : step scan (q m 198 [.i32 src,.i32 dst]) =
        if inBounds s (src.toNat+1) 2 then Outcome.next
          (q m 199 [.i32 (byte (readBytes m.mem (src.toNat+1) 2)),.i32 dst]) []
        else .trap "out of bounds load" := rfl
    have e : step scan (q m 199 [.i32 (rawTail y z),.i32 dst]) =
        if inBounds s (dst.toNat+1) 2 then Outcome.next (q fin 200 []) [⟨dst.toNat+1,2⟩]
        else .trap "out of bounds store" := rfl
    have f : Steps scan 11 (q fin 200 []) (loopState fin (dst+3) (src+3) stop (edTail t) v 15) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have keep : FrameOK s.mem m.mem dst.toNat 1 := storeFrame _ _ _ _
    have data : byte (readBytes m.mem (src.toNat+1) 2) = rawTail y z := by
      have addr : src.toNat+1+1 = src.toNat+2 := rfl
      simp only [readBytes,Nat.mul_zero,Nat.add_zero,addr,keep (src.toNat+1) (Or.inl (by omega)),
        keep (src.toNat+2) (Or.inl (by omega)),second,third,rawTail]
    have ok : ∀ x n, x+n ≤ s.pages*65536 → inBounds s x n = true := fun _ _ h => decide_eq_true h
    simp only [ite_eq_left (ok dst.toNat 1 (by omega))] at b
    simp only [ite_eq_left (ok (src.toNat+1) 2 (by omega)),data] at d
    simp only [ite_eq_left (ok (dst.toNat+1) 2 room)] at e
    refine chain (chain (chain a (single b)) c) (chain (chain (single d) (single e)) f)

def upper (cp : Word) := cp >>> 8
def middle (cp : Word) := (cp >>> 4) &&& 15
def digitStore (mem : Mem) (a : Nat) (idx : Word) := writeBytes mem a 1 (digit idx).toNat
def slashD (mem : Mem) (a : Nat) := writeBytes mem a 4 6583644
def digit1 (mem : Mem) (a : Nat) (cp : Word) := digitStore (slashD mem a) (a+3) (upper cp)
def digit2 (mem : Mem) (a : Nat) (cp : Word) := digitStore (digit1 mem a cp) (a+4) (middle cp)
def escapedED (mem : Mem) (a : Nat) (cp : Word) := digitStore (digit2 mem a cp) (a+5) (loNibble cp)
def edLog (a : Nat) : List Store := [⟨a,4⟩,⟨a+3,1⟩,⟨a+4,1⟩,⟨a+5,1⟩]

theorem preserveTable (mem : Mem) (a n data : Nat) (base : 512 ≤ a) (tab : tables mem) :
    tables (writeBytes mem a n data) := by
  have len : quoteTable.length = 256 := by decide +kernel
  refine fun j hj => ?_
  have keep := storeFrame mem a n data (256+j) (Or.inl (by omega))
  simp only [keep]
  refine tab j hj

theorem surrogatePath (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (cp : Word)
    (hi : (upper cp).toNat < 16) (mid : (middle cp).toNat < 16) (lo : (loNibble cp).toNat < 16)
    (base : 512 ≤ dst.toNat) (table : tables s.mem) (room : dst.toNat+6 ≤ s.pages*65536) :
    Steps scan 34 (loopState s dst src stop (withCP t cp) v 165 edLabels)
      (loopState { s with mem := escapedED s.mem dst.toNat cp } (dst+6) (src+3) stop (withCP t cp) v 15)
      (edLog dst.toNat) :=
  let q := fun u pc st => loopState u dst src stop (withCP t cp) v pc edLabels st
  let m := { s with mem := slashD s.mem dst.toNat }
  let n := { s with mem := digit1 s.mem dst.toNat cp }
  let r := { s with mem := digit2 s.mem dst.toNat cp }
  let fin := { s with mem := escapedED s.mem dst.toNat cp }
  by
    have t1 : tables m.mem := preserveTable _ _ _ _ base table
    have t2 : tables n.mem := preserveTable m.mem (dst.toNat+3) 1 (digit (upper cp)).toNat (by omega) t1
    have t3 : tables r.mem := preserveTable n.mem (dst.toNat+4) 1 (digit (middle cp)).toNat (by omega) t2
    have a : Steps scan 2 (q s 165 []) (q s 167 [.i32 6583644,.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step scan (q s 167 [.i32 6583644,.i32 dst]) =
        if inBounds s dst.toNat 4 then Outcome.next (q m 168 []) [⟨dst.toNat,4⟩]
        else .trap "out of bounds store" := rfl
    have d : Steps scan 4 (q m 168 []) (q m 172 [.i32 (upper cp),.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have e : step scan (q m 172 [.i32 (upper cp),.i32 dst]) =
        if inBounds s ((upper cp).toNat+256) 1 then Outcome.next
          (q m 173 [.i32 (byte (readBytes m.mem ((upper cp).toNat+256) 1)),.i32 dst]) []
        else .trap "out of bounds load" := rfl
    have f : step scan (q m 173 [.i32 (digit (upper cp)),.i32 dst]) =
        if inBounds s (dst.toNat+3) 1 then Outcome.next (q n 174 []) [⟨dst.toNat+3,1⟩]
        else .trap "out of bounds store" := rfl
    have g : Steps scan 6 (q n 174 []) (q n 180 [.i32 (middle cp),.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have h : step scan (q n 180 [.i32 (middle cp),.i32 dst]) =
        if inBounds s ((middle cp).toNat+256) 1 then Outcome.next
          (q n 181 [.i32 (byte (readBytes n.mem ((middle cp).toNat+256) 1)),.i32 dst]) []
        else .trap "out of bounds load" := rfl
    have j : step scan (q n 181 [.i32 (digit (middle cp)),.i32 dst]) =
        if inBounds s (dst.toNat+4) 1 then Outcome.next (q r 182 []) [⟨dst.toNat+4,1⟩]
        else .trap "out of bounds store" := rfl
    have k : Steps scan 4 (q r 182 []) (q r 186 [.i32 (loNibble cp),.i32 dst]) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have l : step scan (q r 186 [.i32 (loNibble cp),.i32 dst]) =
        if inBounds s ((loNibble cp).toNat+256) 1 then Outcome.next
          (q r 187 [.i32 (byte (readBytes r.mem ((loNibble cp).toNat+256) 1)),.i32 dst]) []
        else .trap "out of bounds load" := rfl
    have o : step scan (q r 187 [.i32 (digit (loNibble cp)),.i32 dst]) =
        if inBounds s (dst.toNat+5) 1 then Outcome.next (q fin 188 []) [⟨dst.toNat+5,1⟩]
        else .trap "out of bounds store" := rfl
    have p : Steps scan 11 (q fin 188 []) (loopState fin (dst+6) (src+3) stop (withCP t cp) v 15) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have ok : ∀ x y, x+y ≤ s.pages*65536 → inBounds s x y = true := fun _ _ fit => decide_eq_true fit
    simp only [ite_eq_left (ok dst.toNat 4 (by omega))] at b
    simp only [ite_eq_left (ok ((upper cp).toNat+256) 1 (by omega)),digitRead m.mem _ hi t1] at e
    simp only [ite_eq_left (ok (dst.toNat+3) 1 (by omega))] at f
    simp only [ite_eq_left (ok ((middle cp).toNat+256) 1 (by omega)),digitRead n.mem _ mid t2] at h
    simp only [ite_eq_left (ok (dst.toNat+4) 1 (by omega))] at j
    simp only [ite_eq_left (ok ((loNibble cp).toNat+256) 1 (by omega)),digitRead r.mem _ lo t3] at l
    simp only [ite_eq_left (ok (dst.toNat+5) 1 room)] at o
    have start := chain (chain (chain a (single b)) d) (chain (single e) (single f))
    have next := chain (chain g (single h)) (single j)
    have last := chain (chain (chain k (single l)) (single o)) p
    refine chain (chain start next) last

def digitByte (i : Word) := (digit i).toNat.toUInt8
def surrogateBytes (cp : Word) : Row :=
  [92,117,100,digitByte (upper cp),digitByte (middle cp),digitByte (loNibble cp)]

-- All 32 × 64 continuation pairs for U+D800..U+DFFF. No enumeration of strings.
theorem digits : ∀ i : Fin 32, ∀ j : Fin 64,
    let y := (160 + i.val).toUInt8
    let z := (128 + j.val).toUInt8
    let cp := lowTwelve y z
    (upper cp).toNat < 16 ∧ (middle cp).toNat < 16 ∧ (loNibble cp).toNat < 16 ∧
    surrogateBytes cp = Flight.uEscape (pointED y z) := by decide +kernel

theorem digitLaw (y z : UInt8) (hy : cont y) (hz : cont z) (high : y.toNat ≥ 160) :
    let cp := lowTwelve y z
    (upper cp).toNat < 16 ∧ (middle cp).toNat < 16 ∧ (loNibble cp).toNat < 16 ∧
    surrogateBytes cp = Flight.uEscape (pointED y z) := by
  have ⟨_,b⟩ := hy
  have ⟨c,d⟩ := hz
  have eq : ∀ (x : UInt8) (n : Nat), n ≤ x.toNat → (n+(x.toNat-n)).toUInt8 = x := by
    refine fun x n h => ?_
    simp only [Nat.add_sub_of_le h]
    refine UInt8.toNat_inj.mp (Nat.mod_eq_of_lt x.toBitVec.isLt)
  have h := digits ⟨y.toNat-160,by omega⟩ ⟨z.toNat-128,by omega⟩
  simp only [eq y 160 high,eq z 128 c] at h
  refine h

theorem writtenAt (mem : Mem) (a n data j : Nat) (h : j < n) :
    (writeBytes mem a n data (a+j)).toNat = data / 2^(8*j) % 256 := by
  have inside : a ≤ a+j ∧ a+j < a+n := ⟨Nat.le_add_right _ _,Nat.add_lt_add_left h _⟩
  have val : writeBytes mem a n data (a+j) = BitVec.ofNat 8 (data / 2^(8*(a+j-a))) :=
    ite_eq_left inside
  simp only [val,Nat.add_sub_cancel_left]
  refine rfl

theorem rawBytes (mem : Mem) (a : Nat) (y z : UInt8) :
    Span (rawED mem a y z) a (a+3) [237,y,z] ∧ FrameOK mem (rawED mem a y z) a 3 := by
  have h := storeFrame mem a 1 237
  have k := storeFrame (writeBytes mem a 1 237) (a+1) 2 (rawTail y z).toNat
  have pre : Span (writeBytes mem a 1 237) a (a+1) [237] :=
    singleton 237 (writtenAt mem a 1 237 0 (by decide))
  have start : Span (rawED mem a y z) a (a+1) [237] := by
    refine transfer pre ?_
    refine fun i _ lt => ?_
    refine k i (Or.inl lt)
  have ly : y.toNat < 256 := y.toBitVec.isLt
  have lz : z.toNat < 256 := z.toBitVec.isLt
  have val : (rawTail y z).toNat = y.toNat + 256*z.toNat :=
    Nat.mod_eq_of_lt (by omega : y.toNat+256*z.toNat < 2^32)
  have left : (rawED mem a y z (a+1)).toNat = y.toNat := by
    have eq := writtenAt (writeBytes mem a 1 237) (a+1) 2 (rawTail y z).toNat 0 (by decide)
    refine Eq.trans eq ?_
    simp only [val,Nat.mul_zero,Nat.pow_zero,Nat.div_one]
    omega
  have right : (rawED mem a y z (a+2)).toNat = z.toNat := by
    have eq := writtenAt (writeBytes mem a 1 237) (a+1) 2 (rawTail y z).toNat 1 (by decide)
    refine Eq.trans eq ?_
    simp only [val]
    omega
  refine ⟨joinSpan (joinSpan start (singleton y left)) (singleton z right),?_⟩
  refine fun i outside => ?_
  refine Eq.trans (k i (by omega)) (h i (by omega))

theorem appendDigit (mem : Mem) (a p : Nat) (xs : Row) (idx : Word) (pre : Span mem a p xs) :
    Span (digitStore mem p idx) a (p+1) (xs ++ [digitByte idx]) := by
  have h := storeFrame mem p 1 (digit idx).toNat
  have keep : Span (digitStore mem p idx) a p xs := by
    refine transfer pre ?_
    refine fun i _ lt => ?_
    refine h i (Or.inl lt)
  have val : (digitStore mem p idx p).toNat = (digitByte idx).toNat := by
    have eq := writtenAt mem p 1 (digit idx).toNat 0 (by decide)
    simp only [Nat.mul_zero,Nat.pow_zero,Nat.div_one,Nat.add_zero] at eq
    refine eq
  refine joinSpan keep (singleton _ val)

theorem escapedBytes (mem : Mem) (a : Nat) (cp : Word) :
    Span (escapedED mem a cp) a (a+6) (surrogateBytes cp) ∧
    FrameOK mem (escapedED mem a cp) a 6 := by
  have prefixSpan : Span (slashD mem a) a (a+3) [92,117,100] := by
    have x : (slashD mem a a).toNat = 92 := writtenAt mem a 4 6583644 0 (by decide)
    have y : (slashD mem a (a+1)).toNat = 117 := writtenAt mem a 4 6583644 1 (by decide)
    have z : (slashD mem a (a+2)).toNat = 100 := writtenAt mem a 4 6583644 2 (by decide)
    refine joinSpan (joinSpan (singleton 92 x) (singleton 117 y)) (singleton 100 z)
  have x := appendDigit _ _ _ _ (upper cp) prefixSpan
  have y := appendDigit _ _ _ _ (middle cp) x
  have z := appendDigit _ _ _ _ (loNibble cp) y
  refine ⟨z,fun i outside => ?_⟩
  have firstStore := storeFrame mem a 4 6583644
  have d := storeFrame (slashD mem a) (a+3) 1 (digit (upper cp)).toNat
  have e := storeFrame (digit1 mem a cp) (a+4) 1 (digit (middle cp)).toNat
  have f := storeFrame (digit2 mem a cp) (a+5) 1 (digit (loNibble cp)).toNat
  refine Eq.trans (f i (by omega)) (Eq.trans (e i (by omega))
    (Eq.trans (d i (by omega)) (firstStore i (by omega))))

theorem logBounds (a : Nat) : Covers a 3 (rawLog a) ∧ Covers a 6 (edLog a) := by
  refine ⟨fun w h => ?_,fun w h => ?_⟩
  · simp only [rawLog,List.mem_cons,List.not_mem_nil,or_false] at h
    cases h with
    | inl e => cases e; and_intros <;> simp <;> omega
    | inr e => cases e; and_intros <;> simp <;> omega
  · simp only [edLog,List.mem_cons,List.not_mem_nil,or_false] at h
    cases h with
    | inl e => cases e; and_intros <;> simp <;> omega
    | inr e =>
      cases e with
      | inl e => cases e; and_intros <;> simp <;> omega
      | inr e =>
        cases e with
        | inl e => cases e; and_intros <;> simp <;> omega
        | inr e => cases e; and_intros <;> simp <;> omega

theorem emitED (s : State) (dst src stop : Word) (t : Tail) (v : Vec) (y z : UInt8)
    (more : src.toNat+3 ≤ stop.toNat) (before : stop.toNat ≤ dst.toNat)
    (base : 512 ≤ dst.toNat) (table : tables s.mem) (room : dst.toNat+6 ≤ s.pages*65536)
    (lead : (s.mem src.toNat).toNat = 237) (second : (s.mem (src.toNat+1)).toNat = y.toNat)
    (third : (s.mem (src.toNat+2)).toNat = z.toNat) (hy : cont y) (hz : cont z) :
    ∃ (f : Nat) (mem : Mem) (w : Word) (u : Tail) (log : List Store),
      Steps encoder f (loopState s dst src stop t v 69)
        (loopState { s with mem := mem } (dst+w) (src+3) stop u v 15) log ∧
      3 ≤ w.toNat ∧ w.toNat ≤ 6 ∧ Span mem dst.toNat (dst.toNat+w.toNat) (triple y z) ∧
      FrameOK s.mem mem dst.toNat w.toNat ∧ Covers dst.toNat w.toNat log := by
  have a := edBranch s dst src stop t v y more (by omega) (by omega) table lead second
  simp only [scanBinding] at a ⊢
  cases Decidable.em (y.toNat ≥ 160) with
  | inr low =>
    simp only [ite_eq_right low] at a
    have path := chain a (ordinaryPath s dst src stop t v y z (by omega) (by omega) second third)
    have ⟨span,keep⟩ := rawBytes s.mem dst.toNat y z
    simp only [triple,ite_eq_right low]
    refine ⟨_,_,3,_,_,path,by decide,by decide,span,keep,(logBounds _).1⟩
  | inl high =>
    simp only [ite_eq_left high] at a
    have ⟨hi,mid,lo,law⟩ := digitLaw y z hy hz high
    have load := getCP s dst src stop t v y z (by omega) second third
    have path := chain (chain a load) (surrogatePath s dst src stop t v _ hi mid lo base table room)
    have ⟨span,keep⟩ := escapedBytes s.mem dst.toNat (lowTwelve y z)
    simp only [triple,ite_eq_left high,← law]
    refine ⟨_,_,6,_,_,path,by decide,by decide,span,keep,(logBounds _).2⟩

end Quote
