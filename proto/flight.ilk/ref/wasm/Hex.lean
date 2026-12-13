namespace Quote
open IlkLean.Wasm

-- 16 is the first input requiring two digits. Check the preceding byte too.
def boundary (endPos start : Nat) : Bool :=
  let f : Func := ⟨[.i32,.i32],[.i32],[.i32],(decodeBody hexBytes).getD []⟩
  let mem : Mem := fun x => if x = 256 then 48 else if x = 257 then 49 else 0
  match invoke ⟨[],[f],65536⟩ 0 [.i32 512,.i32 16] ⟨[],[],[],mem,1⟩ 80 with
  | (.done [.i32 p] s, [a,b]) =>
    p.toNat == endPos && a.addr == start+1 && b.addr == start &&
    s.mem start == 49 && s.mem (start+1) == 48 && s.mem (start-1) == 0
  | _ => false

theorem hexBoundary : boundary 514 512 = true := by decide +kernel

open Lit Next Flat
def formatter := Resume.code ⟨flightTypes,[{ hexFn with body := hexBody },text,fn] ++ Decimal.numeric,65536⟩ unused
theorem hexBinding : encoder = formatter := by
  have h : hexFn.body = hexBody := ((sameBody hexFn.body hexBody).get (by decide +kernel)).down
  simp only [encoder,Resume.binding,formatter,rest,← h]

def digitsNeeded (x : Word) : Word := (35 - iun .clz x) >>> 2

theorem logStep (n : Nat) (big : 16 ≤ n) : n.log2 = (n/16).log2 + 4 := by
  have half : ∀ x : Nat, 2 ≤ x → x.log2 = (x/2).log2 + 1 := by
    refine fun x h => ?_
    refine Eq.trans (Nat.log2_def x) (ite_eq_left h)
  have a := half n (by omega)
  have b := half (n/2) (by omega)
  have c := half (n/2/2) (by omega)
  have d := half (n/2/2/2) (by omega)
  simp only [a,b,c,d]
  simp only [Nat.div_div_eq_div_mul]

theorem hexSize (k n : Nat) (pos : 0 < n) (fit : n < 16^k) :
    (Flight.hexAux k n).length = (4+n.log2)/4 ∧ n.log2 < 4*k := by
  refine Nat.rec (motive := fun i => ∀ x : Nat, 0 < x → x < 16^i →
    (Flight.hexAux i x).length = (4+x.log2)/4 ∧ x.log2 < 4*i)
    (fun x h l => by simp only [Nat.pow_zero] at l; omega) ?_ k n pos fit
  refine fun i ih x h l => ?_
  cases Nat.lt_or_ge x 16 with
  | inl low =>
    have small : ∀ j : Fin 16, j.val.log2 < 4 := by decide +kernel
    have e : x.log2 < 4 := small ⟨x,low⟩
    simp only [Flight.hexAux,ite_eq_left low,List.length_cons,List.length_nil]
    and_intros <;> omega
  | inr high =>
    simp only [Nat.pow_succ] at l
    have ⟨size,bound⟩ := ih (x/16) (by omega) (by omega)
    simp only [Flight.hexAux,ite_eq_right (Nat.not_lt_of_ge high),List.length_append,
      List.length_cons,List.length_nil,size,logStep x high]
    and_intros <;> omega

theorem widthLaw (x : Word) (pos : 0 < x.toNat) :
    (digitsNeeded x).toNat = (Flight.hex x.toNat).length ∧
    1 ≤ (digitsNeeded x).toNat ∧ (digitsNeeded x).toNat ≤ 8 := by
  have fit : x.toNat < 16^8 := x.isLt
  have small : x.toNat.log2 < 32 := (hexSize 8 _ pos fit).2
  have size : (Flight.hex x.toNat).length = (4+x.toNat.log2)/4 :=
    (hexSize 16 _ pos (Nat.lt_trans fit (by decide))).1
  have eq : (35 : Word).toNat = 35 := rfl
  simp only [digitsNeeded,iun,iclz,ite_eq_right (Nat.ne_of_gt pos),BitVec.toNat_ushiftRight,
    BitVec.toNat_sub,BitVec.toNat_ofNat,eq,Nat.shiftRight_eq_div_pow,size]
  and_intros <;> omega

theorem nibbleLaw (x : Word) :
    (loNibble x).toNat < 16 ∧ digitByte (loNibble x) = Flight.hexDigit (x.toNat%16) ∧
    (x >>> 4).toNat = x.toNat/16 := by
  have mask : (loNibble x).toNat = x.toNat%16 := by
    have f : (15 : Word).toNat = 15 := rfl
    have g : 16 = 2^4 := rfl
    refine Nat.eq_of_testBit_eq ?_
    refine fun i => ?_
    simp only [loNibble,BitVec.toNat_and,f,g,Nat.testBit_and,Nat.testBit_mod_two_pow]
    cases Nat.lt_or_ge i 4 with
    | inl lt =>
      have low : ∀ j : Fin 4, (15 : Nat).testBit j.val = true := by decide +kernel
      have bit : (15 : Nat).testBit i = true := low ⟨i,lt⟩
      simp [bit,lt]
    | inr ge =>
      have bit : (15 : Nat).testBit i = false :=
        Nat.testBit_lt_two_pow (Nat.lt_of_lt_of_le (by decide : 15 < 2^4) (Nat.pow_le_pow_right (by decide) ge))
      simp [bit,Nat.not_lt_of_ge ge]
  have law : ∀ j : Fin 16, digitByte (byte j.val) = Flight.hexDigit j.val := by decide +kernel
  have low : x.toNat%16 < 16 := Nat.mod_lt _ (by decide)
  have eq : loNibble x = byte (x.toNat%16) :=
    BitVec.eq_of_toNat_eq (Eq.trans mask (Nat.mod_eq_of_lt (by omega : x.toNat%16 < 2^32)).symm)
  refine ⟨by omega,?_,?_⟩
  · simp only [eq]
    refine law ⟨_,low⟩
  · simp only [BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow]

-- Half-open intervals compose even when the later store is to the left.
def Piece (mem out : Mem) (p q : Nat) (bs : Row) (log : List Store) :=
  Span out p q bs ∧ FrameOK mem out p (q-p) ∧ Covers p (q-p) log

theorem combine {m n o : Mem} {p q r : Nat} {a b : Row} {l k : List Store}
    (x : Piece m n p q a l) (y : Piece n o q r b k) : Piece m o p r (a++b) (l++k) := by
  have ⟨u,f,g⟩ := x
  have ⟨v,h,i⟩ := y
  have e := u.1
  have d := v.1
  have pre : Span o p q a := by
    refine transfer u ?_
    refine fun j _ lt => ?_
    refine h j (Or.inl lt)
  refine ⟨joinSpan pre v,fun j hj => ?_,fun w hw => ?_⟩
  · refine Eq.trans (h j (by omega)) (f j (by omega))
  · cases List.mem_append.mp hw with
    | inl a => have ⟨lo,hi⟩ := g w a; and_intros <;> omega
    | inr b => have ⟨lo,hi⟩ := i w b; and_intros <;> omega

theorem reverseJoin {m n o : Mem} {p q r : Nat} {a b : Row} {l k : List Store}
    (x : Piece m n q r b k) (y : Piece n o p q a l) : Piece m o p r (a++b) (k++l) := by
  have ⟨u,f,g⟩ := x
  have ⟨v,h,i⟩ := y
  have e := u.1
  have d := v.1
  have post : Span o q r b := by
    refine transfer u ?_
    refine fun j ge _ => ?_
    refine h j (Or.inr (by omega))
  refine ⟨joinSpan v post,fun j hj => ?_,fun w hw => ?_⟩
  · refine Eq.trans (h j (by omega)) (f j (by omega))
  · cases List.mem_append.mp hw with
    | inl a => have ⟨lo,hi⟩ := g w a; and_intros <;> omega
    | inr b => have ⟨lo,hi⟩ := i w b; and_intros <;> omega

theorem keepDigits {m o : Mem} {p q : Nat} {a : Row} {l : List Store}
    (x : Piece m o p q a l) (base : 512 ≤ p) (tab : tables m) : tables o := by
  have len : quoteTable.length = 256 := by decide +kernel
  refine fun j h => ?_
  simp only [x.2.1 (256+j) (Or.inl (by omega))]
  refine tab j h

def hs (s : State) (p x stop : Word) (pc : Nat) (ls : List Label := []) (st : List Val := []) :=
  { s with stack := st, frames := ⟨7,pc,[.i32 p,.i32 x,.i32 stop],ls,0,1⟩ :: s.frames }
def hexLoop (s : State) (p x stop : Word) := hs s p x stop 12 [⟨11,0,0⟩]
def hexExit (s : State) (stop : Word) := { s with stack := [.i32 stop] }
def digitMem (m : Mem) (p x : Word) := digitStore m (p-1).toNat (loNibble x)
def writtenDigit (s : State) (p x : Word) := { s with mem := digitMem s.mem p x }

theorem hexIteration (s : State) (p x stop : Word) (base : 512 < p.toNat)
    (room : p.toNat ≤ s.pages*65536) (tab : tables s.mem) :
    let t := writtenDigit s p x
    Trip formatter (OutSpan (p-1).toNat p.toNat) 15 (hexLoop s p x stop)
      (hs t (p-1) (x >>> 4) stop 27 [⟨11,0,0⟩] [.i32 (x >>> 4)]) [⟨(p-1).toNat,1⟩] ∧
    Piece s.mem t.mem (p-1).toNat p.toNat [Flight.hexDigit (x.toNat%16)] [⟨(p-1).toNat,1⟩] :=
  let q := fun state pc st => hs state (p-1) x stop pc [⟨11,0,0⟩] st
  let t := writtenDigit s p x
  let idx := loNibble x
  by
    have small : idx.toNat < 16 := (nibbleLaw x).1
    have digitEq := (nibbleLaw x).2.1
    have one : (1 : Word).toNat = 1 := rfl
    have addr : (p-1).toNat+1 = p.toNat := by simp only [BitVec.toNat_sub,one]; omega
    have a : Clean formatter 8 (hexLoop s p x stop) (q s 20 [.i32 idx,.i32 (p-1)]) := by
      refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun f log => ?_
      refine rfl
    have b : step formatter (q s 20 [.i32 idx,.i32 (p-1)]) =
        if inBounds s (idx.toNat+256) 1 then Outcome.next
          (q s 21 [.i32 (byte (readBytes s.mem (idx.toNat+256) 1)),.i32 (p-1)]) []
        else .trap "out of bounds load" := rfl
    have c : step formatter (q s 21 [.i32 (digit idx),.i32 (p-1)]) =
        if inBounds s (p-1).toNat 1 then Outcome.next (q t 22 []) [⟨(p-1).toNat,1⟩]
        else .trap "out of bounds store" := rfl
    have d : Clean formatter 5 (q t 22 [])
        (hs t (p-1) (x >>> 4) stop 27 [⟨11,0,0⟩] [.i32 (x >>> 4)]) := by
      refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun f log => ?_
      refine rfl
    have lb : inBounds s (idx.toNat+256) 1 = true :=
      decide_eq_true (by omega : idx.toNat+256+1 ≤ s.pages*65536)
    have sb : inBounds s (p-1).toNat 1 = true := decide_eq_true (Nat.le_trans (Nat.le_of_eq addr) room)
    simp only [ite_eq_left lb,digitRead _ _ small tab] at b
    simp only [ite_eq_left sb] at c
    have init : Span s.mem (p-1).toNat (p-1).toNat [] := ⟨rfl,fun j h => False.elim (Nat.not_lt_zero j h)⟩
    have span := appendDigit _ _ _ _ (loNibble x) init
    simp only [digitEq,addr,List.nil_append] at span
    have width : p.toNat-(p-1).toNat = 1 := by omega
    refine ⟨link (link (plain a) (site b ?_)) (link (site c ?_) (plain d)),span,?_,?_⟩
    · refine fun _ _ _ => ?_
      have yes : inside 256 272 (idx.toNat+256) 1 = true := by
        simp only [inside,decide_eq_true_eq]; and_intros <;> omega
      refine yes
    · refine fun arena n range => ?_
      have ⟨lo,hi⟩ := range
      have yes : inside (alignedBase arena) (alignedBase arena+n) (p-1).toNat 1 = true := by
        simp only [inside,decide_eq_true_eq]; and_intros <;> omega
      refine yes
    · simp only [width]
      refine storeFrame _ _ _ _
    · simp only [width]
      refine oneStore _ _

theorem hexBranch (s : State) (p x stop : Word) :
    step formatter (hs s p x stop 27 [⟨11,0,0⟩] [.i32 x]) =
      if x = 0 then Outcome.next (hs s p x stop 28 [⟨11,0,0⟩]) []
      else Outcome.next (hs s p x stop 11) [] := rfl

def HexRun (s : State) (start : Nat) (p x stop : Word) (k : Nat) :=
  ∃ f log mem, Trip formatter (OutSpan start p.toNat) f (hexLoop s p x stop) (hexExit { s with mem := mem } stop) log ∧
    Piece s.mem mem start p.toNat (Flight.hexAux k x.toNat) log

theorem hexRun (s : State) (start : Nat) (p x stop : Word) (k : Nat)
    (caller : s.frames ≠ []) (tab : tables s.mem) (base : 512 ≤ start)
    (room : p.toNat ≤ s.pages*65536) (pos : 0 < x.toNat) (fit : x.toNat < 16^k)
    (endPos : start+(Flight.hexAux k x.toNat).length = p.toNat) :
    HexRun s start p x stop k := by
  refine Nat.rec (motive := fun i => ∀ t : State, ∀ q y : Word, t.frames ≠ [] → tables t.mem →
    q.toNat ≤ t.pages*65536 → 0 < y.toNat → y.toNat < 16^i →
    start+(Flight.hexAux i y.toNat).length = q.toNat → HexRun t start q y stop i)
    (fun _ _ _ _ _ _ h l _ => False.elim (Nat.not_lt_of_ge h l))
    ?_ k s p x caller tab room pos fit endPos
  refine fun i ih t q y cont table space nz bound last => ?_
  have size := (hexSize i.succ y.toNat nz bound).1
  have one : (1 : Word).toNat = 1 := rfl
  have addr : (q-1).toNat+1 = q.toNat := by simp only [BitVec.toNat_sub,one]; omega
  have ⟨path,piece⟩ := hexIteration t q y stop (by omega) space table
  have shift := (nibbleLaw y).2.2
  have br := hexBranch (writtenDigit t q y) (q-1) (y >>> 4) stop
  cases Nat.lt_or_ge y.toNat 16 with
  | inl small =>
    have zero : y >>> 4 = 0 := BitVec.eq_of_toNat_eq (Eq.trans shift (Nat.div_eq_of_lt small))
    simp only [zero,ite_true] at br
    simp only [zero] at path
    have leave : Clean formatter 3 (hs (writtenDigit t q y) (q-1) 0 stop 28 [⟨11,0,0⟩])
        (hexExit (writtenDigit t q y) stop) := by
      cases t with
      | mk st fs g m pages =>
        cases fs with
        | nil => refine False.elim (cont rfl)
        | cons fr rest =>
          refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
          refine fun f log => ?_
          refine rfl
    have out : Flight.hexAux i.succ y.toNat = [Flight.hexDigit (y.toNat%16)] := by
      simp only [Flight.hexAux,ite_eq_left small,Nat.mod_eq_of_lt small]
    simp only [out,List.length_cons,List.length_nil] at last
    have eq : start = (q-1).toNat := by omega
    simp only [eq]
    refine ⟨_,_,_,link (link path (plain (cleanOne br (by refine fun _ _ => ?_; refine rfl)))) (plain leave),?_⟩
    simp only [out]
    refine piece
  | inr big =>
    have ne : y >>> 4 ≠ 0 := by
      refine fun h => ?_
      have val : (y >>> 4).toNat = 0 := congrArg BitVec.toNat h
      omega
    simp only [ite_eq_right ne] at br
    have loop : Clean formatter 1 (hs (writtenDigit t q y) (q-1) (y >>> 4) stop 11)
        (hexLoop (writtenDigit t q y) (q-1) (y >>> 4) stop) := cleanOne rfl (by refine fun _ _ => ?_; refine rfl)
    have out : Flight.hexAux i.succ y.toNat =
        Flight.hexAux i (y >>> 4).toNat ++ [Flight.hexDigit (y.toNat%16)] := by
      simp only [Flight.hexAux,ite_eq_right (Nat.not_lt_of_ge big),shift]
    simp only [out,List.length_append,List.length_cons,List.length_nil] at last
    simp only [Nat.pow_succ] at bound
    have ⟨f,l,m,run,pre⟩ := ih (writtenDigit t q y) (q-1) (y >>> 4) cont
      (keepDigits piece (by omega) table) (Nat.le_trans (by omega : (q-1).toNat ≤ q.toNat) space)
      (by omega) (by omega) (by omega)
    have lower : start ≤ (q-1).toNat := by omega
    have upper : (q-1).toNat ≤ q.toNat := by omega
    have back := cleanChain (cleanOne br (by refine fun _ _ => ?_; refine rfl)) loop
    refine ⟨_,_,_,link (link (reframe path ?_) (plain back)) (reframe run ?_),?_⟩
    · refine fun a n span => ?_; refine ⟨Nat.le_trans span.1 lower,span.2⟩
    · refine fun a n span => ?_; refine ⟨span.1,Nat.le_trans upper span.2⟩
    simp only [out]
    refine reverseJoin piece pre

theorem formatHex (s : State) (p x : Word) (caller : s.frames ≠ []) (tab : tables s.mem)
    (base : 512 ≤ p.toNat) (pos : 0 < x.toNat)
    (room : p.toNat+8 < s.pages*65536) (max : s.pages ≤ 65536) :
    ∃ f log mem q, Trip encoder (OutSpan p.toNat q.toNat) f (hs s p x 0 0) (hexExit { s with mem := mem } q) log ∧
      Piece s.mem mem p.toNat q.toNat (Flight.hex x.toNat) log ∧ q.toNat ≤ p.toNat+8 := by
  have ⟨law,_,hi⟩ := widthLaw x pos
  have endPos : (p+digitsNeeded x).toNat = p.toNat+(digitsNeeded x).toNat :=
    Nat.mod_eq_of_lt (by omega : p.toNat+(digitsNeeded x).toNat < 2^32)
  have enter : Clean formatter 12 (hs s p x 0 0)
      (hexLoop s (p+digitsNeeded x) x (p+digitsNeeded x)) := by
    refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
    refine fun f log => ?_
    refine rfl
  have ⟨_,_,_,path,bytes⟩ := hexRun s p.toNat (p+digitsNeeded x) x (p+digitsNeeded x) 16
    caller tab base (by omega) pos (Nat.lt_trans x.isLt (by decide))
    (Eq.trans (congrArg (Nat.add p.toNat) law.symm) endPos.symm)
  simp only [hexBinding]
  refine ⟨_,_,_,_,link (plain enter) path,bytes,by omega⟩

end Quote
