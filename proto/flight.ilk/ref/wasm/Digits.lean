namespace Decimal
open IlkLean.Wasm Lit Flat
abbrev Bytes := IlkLean.Linux.Bytes
abbrev w := BitVec.ofNat 32
abbrev wide := BitVec.ofNat 64

def regs (s : State) (v : Bits) (e x q j : Word) (hi : Bits) (pc : Nat) (ls : List Label := [])
    (st : List Val := []) : State :=
  { s with stack := st, frames := ⟨10,pc,[.i64 v,.i32 e,.i32 x,.i32 q,.i32 j,.i64 hi],ls,0,1⟩ :: s.frames }

def splitLabels : List Label := [⟨57,0,0⟩]
def lowLabels : List Label := ⟨17,0,0⟩ :: splitLabels
def highLabels : List Label := [⟨58,0,0⟩,⟨90,0,0⟩]
def lastLabels : List Label := [⟨115,0,0⟩]

def quotient (x : Word) := ((x.setWidth 64 * wide 1374389535) >>> 37).setWidth 32

theorem quotNat (x : Word) : (quotient x).toNat = x.toNat / 100 := by
  have aux : ∀ (k : Bits) (n : Nat), k.toNat = n → x.toNat*n < 2^64 → x.toNat*n / 2^37 = x.toNat/100 →
      (((x.setWidth 64 * k) >>> 37).setWidth 32).toNat = x.toNat / 100 := by
    refine fun k n eq fit div => ?_
    have big : x.toNat < 2^64 := Nat.lt_of_lt_of_le x.isLt (by decide)
    have small := Nat.lt_of_le_of_lt (Nat.div_le_self x.toNat 100) x.isLt
    simp only [BitVec.toNat_setWidth,BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow,BitVec.toNat_mul,eq,
      Nat.mod_eq_of_lt big,Nat.mod_eq_of_lt fit,div,Nat.mod_eq_of_lt small]
  have ⟨fit,div⟩ := div100 _ x.isLt
  refine aux (wide 1374389535) _ rfl fit div

def digit (x : Nat) := (48+x).toUInt8
def pair (x : Nat) : Bytes := [digit (x/10),digit (x%10)]
def packed (x : Nat) := 48+x/10 + 256*(48+x%10)
def Table (m : Mem) := ∀ x : Nat, x < 100 → readBytes m (2*x) 2 = packed x

theorem tablePairs : Table mem := by
  have all : ∀ i : Fin 100, readBytes mem (2*i.val) 2 = packed i.val := by decide +kernel
  refine fun x h => all ⟨x,h⟩

theorem decPair (x : Nat) (big : 100 ≤ x) (small : x < 10^17) :
    Flight.dec x = Flight.dec (x/100) ++ pair (x%100) := by
  have one : ∀ n : Nat, 10 ≤ n → n < 10^17 → Flight.dec n = Flight.dec (n/10) ++ [digit (n%10)] := by
    refine fun n lo hi => ?_
    have step : ∀ f, Flight.decAux (f+1) n = Flight.decAux f (n/10) ++ [digit (n%10)] := by
      refine fun f => ?_; simp only [Flight.decAux,ite_eq_right (Nat.not_lt_of_ge lo)]; refine rfl
    have eq := (width 17 (n/10) 399 (by omega) (by decide) (by omega)).1
    refine Eq.trans (step 399) (congrArg (fun xs => xs ++ [digit (n%10)]) eq.symm)
  refine Eq.trans (one x (by omega) small) ?_
  simp only [one (x/10) (by omega) (by omega),pair,show x/10/10 = x/100 from by omega,
    show x/10%10 = x%100/10 from by omega,show x%100%10 = x%10 from by omega,List.append_assoc]
  refine rfl

def labels (low : Bool) := if low then lowLabels else highLabels
def offset (low : Bool) := if low then 18 else 63

theorem remainder (x y : Word) (eq : y.toNat = x.toNat/100) : (x - y * 100) <<< 1 = w (2*(x.toNat%100)) := by
    refine BitVec.eq_of_toNat_eq ?_
    have k : (100 : Word).toNat = 100 := rfl
    simp only [BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,BitVec.toNat_sub,BitVec.toNat_mul,eq,k,w,BitVec.toNat_ofNat]
    omega

theorem calculate (s : State) (v : Bits) (e x q j : Word) (hi : Bits) (low : Bool) :
    Steps code 20 (regs s v e x q j hi (offset low) (labels low))
      (regs s v (e-2) x (quotient x) j hi (offset low+20) (labels low)
        [.i32 (w (2*(x.toNat%100))),.i32 (e-2)]) := by
  have rem := remainder x _ (quotNat x)
  simp only [← rem]
  refine Flat.quiet _ _ _ _ ?_
  refine fun f log => ?_; cases low <;> refine rfl

def put (m : Mem) (d : Word) (x : Nat) := writeBytes m d.toNat 2 (packed x)

theorem putPair (s : State) (v : Bits) (d x q j : Word) (hi : Bits) (pc : Nat) (ls : List Label)
    (a : Nat) (small : a < 100) (tab : Table s.mem) (pages : 1 ≤ s.pages) (room : d.toNat+2 ≤ 11808)
    (site : (pc = 38 ∧ ls = lowLabels) ∨ (pc = 83 ∧ ls = highLabels) ∨ (pc = 102 ∧ ls = lastLabels)) :
    Steps code 2 (regs s v d x q j hi pc ls [.i32 (w (2*a)),.i32 d])
      (regs { s with mem := put s.mem d a } v d x q j hi (pc+2) ls) [⟨d.toNat,2⟩] :=
  let src := w (2*a)
  let val := w (readBytes s.mem src.toNat 2)
  let mid := regs s v d x q j hi (pc+1) ls [.i32 val,.i32 d]
  by
    have load : step code (regs s v d x q j hi pc ls [.i32 src,.i32 d]) =
        if inBounds s src.toNat 2 then Outcome.next mid [] else .trap "out of bounds load" := by
      cases site with
      | inl h => cases h.1; refine rfl
      | inr h => cases h with
        | inl g => cases g.1; refine rfl
        | inr g => cases g.1; refine rfl
    have store : step code mid = if inBounds s d.toNat 2 then
        Outcome.next (regs { s with mem := writeBytes s.mem d.toNat 2 val.toNat } v d x q j hi (pc+2) ls)
          [⟨d.toNat,2⟩] else .trap "out of bounds store" := by
      cases site with
      | inl h => cases h.1; refine rfl
      | inr h => cases h with
        | inl g => cases g.1; refine rfl
        | inr g => cases g.1; refine rfl
    have addr : src.toNat = 2*a := Nat.mod_eq_of_lt (by omega)
    have bytes : val.toNat = packed a := by
      simp only [val,addr,tab a small,w,BitVec.toNat_ofNat,packed]; omega
    have readOk : inBounds s src.toNat 2 = true := decide_eq_true (by omega)
    have writeOk : inBounds s d.toNat 2 = true := decide_eq_true (by omega)
    simp only [readOk,ite_true] at load
    simp only [writeOk,ite_true,bytes] at store
    refine chain (single load) (single store)

-- The pieces grow to the left; the subsequent prefix cannot disturb
-- the pair just stored. The log is confined to exactly the same span.
def Patch (m o : Mem) (d e : Nat) (bs : Bytes) (log : List Store) :=
  Span o d e bs ∧ (∀ i, i < d ∨ e ≤ i → o i = m i) ∧
  ∀ a, a ∈ log → d ≤ a.addr ∧ a.addr+a.len ≤ e

theorem combine {m o u : Mem} {d e f : Nat} {xs ys : Bytes} {a b : List Store}
    (tail : Patch m o e f ys a) (head : Patch o u d e xs b) : Patch m u d f (xs ++ ys) (a ++ b) := by
  have ⟨one,keep,earlier⟩ := tail
  have ⟨two,stay,last⟩ := head
  have l := one.1
  have r := two.1
  refine ⟨joinSpan two (transfer one (by refine fun i lo _ => ?_; refine stay i (Or.inr lo))),?_,?_⟩
  · refine fun i outside => ?_
    refine Eq.trans (stay i (by omega)) (keep i (by omega))
  · refine fun w h => ?_
    cases List.mem_append.mp h with
    | inl early =>
      have bounds := earlier w early; refine ⟨by omega,by omega⟩
    | inr late =>
      have bounds := last w late; refine ⟨by omega,by omega⟩

theorem patchPair (m : Mem) (d : Word) (a : Nat) (small : a < 100) :
    Patch m (put m d a) d.toNat (d.toNat+2) (pair a) [⟨d.toNat,2⟩] := by
  have bytes : ∀ i : Fin 100, packed i.val % 256 = (digit (i.val/10)).toNat ∧
      (packed i.val / 256) % 256 = (digit (i.val%10)).toNat := by decide +kernel
  have ⟨l,r⟩ := bytes ⟨a,small⟩
  have low : d.toNat ≤ d.toNat ∧ d.toNat < d.toNat+2 := ⟨by omega,by omega⟩
  have high : d.toNat ≤ d.toNat+1 ∧ d.toNat+1 < d.toNat+2 := ⟨by omega,by omega⟩
  refine ⟨joinSpan (singleton (digit (a/10)) ?_) (singleton (digit (a%10)) ?_),?_,?_⟩
  · simp only [put,writeBytes,ite_eq_left low,Nat.sub_self,Nat.mul_zero,Nat.pow_zero,Nat.div_one,BitVec.toNat_ofNat]
    refine l
  · simp only [put,writeBytes,ite_eq_left high,Nat.add_sub_cancel_left,BitVec.toNat_ofNat]; refine r
  · refine fun i out => ?_; simp only [put,writeBytes,ite_eq_right (by omega : ¬ (d.toNat ≤ i ∧ i < d.toNat+2))]
  · refine fun x h => ?_; cases List.mem_singleton.mp h; refine ⟨Nat.le_refl _,Nat.le_refl _⟩

def Done (s fromState : State) (e : Word) (bs : Bytes) :=
  ∃ fuel m d log, Steps code fuel fromState { s with mem := m,stack := [.i32 d] } log ∧
    Patch s.mem m d.toNat e.toNat bs log

theorem before {s a b : State} {e : Word} {bs : Bytes} {f : Nat}
    (pre : Steps code f a b) (out : Done s b e bs) : Done s a e bs := by
  have ⟨_,_,_,_,run,patch⟩ := out
  refine ⟨_,_,_,_,chain pre run,patch⟩

theorem prependPair {s a b : State} {d e : Word} {n f : Nat} {bs : Bytes}
    (small : n < 100) (size : d.toNat+2 = e.toNat)
    (pre : Steps code f a b [⟨d.toNat,2⟩])
    (out : Done { s with mem := put s.mem d n } b d bs) : Done s a e (bs ++ pair n) := by
  have ⟨_,_,_,_,run,patch⟩ := out
  have tail := patchPair s.mem d n small
  simp only [size] at tail
  refine ⟨_,_,_,_,chain pre run,combine tail patch⟩

def Ready (s : State) (e : Word) (bs : Bytes) := Table s.mem ∧ 1 ≤ s.pages ∧ s.frames ≠ [] ∧
  11776 + bs.length ≤ e.toNat ∧ e.toNat ≤ 11808

theorem shrink (s : State) (e : Word) (xs : Bytes) (n : Nat) (ok : Ready s e (xs ++ pair n)) :
    (e-2).toNat+2 = e.toNat ∧ Ready { s with mem := put s.mem (e-2) n } (e-2) xs := by
  have ⟨tab,pages,frame,lo,hi⟩ := ok
  have len : (pair n).length = 2 := rfl
  simp only [List.length_append,len] at lo
  have k : (2 : Word).toNat = 2 := rfl
  have eq : (e-2).toNat+2 = e.toNat := by simp only [BitVec.toNat_sub,k]; omega
  refine ⟨eq,?_,pages,frame,by omega,by omega⟩
  refine fun i small => ?_
  have same : ∀ a : Nat, a < 200 → put s.mem (e-2) n a = s.mem a := by
    refine fun a low => ?_
    simp only [put,writeBytes,ite_eq_right (by omega : ¬ ((e-2).toNat ≤ a ∧ a < (e-2).toNat+2))]
  refine Eq.trans (b := readBytes s.mem (2*i) 2) ?_ (tab i small)
  simp only [readBytes,same (2*i) (by omega),same (2*i+1) (by omega)]

theorem leaveDigits (s : State) (v : Bits) (d x q j : Word) (hi : Bits) (frame : s.frames ≠ []) :
    Steps code 3 (regs s v d x q j hi 104 lastLabels) { s with stack := [.i32 d] } ∧
    Steps code 3 (regs s v d x q j hi 114 lastLabels) { s with stack := [.i32 d] } := by
  cases s with
  | mk stack frames globals mem pages =>
    cases frames with
    | nil => refine False.elim (frame rfl)
    | cons head tail =>
      refine ⟨Flat.quiet _ _ _ _ ?_,Flat.quiet _ _ _ _ ?_⟩ <;> refine fun f log => ?_ <;> refine rfl

theorem lastOne (s : State) (v : Bits) (e x q j : Word) (hi : Bits) (_small : x.toNat < 10)
    (ok : Ready s e [digit x.toNat]) : Done s (regs s v e x q j hi 105 lastLabels) e [digit x.toNat] :=
  let d := e-1
  let o := writeBytes s.mem d.toNat 1 (x+48).toNat
  by
    have ⟨_,pages,frame,lo,high⟩ := ok
    have k : (1 : Word).toNat = 1 := rfl
    have eq : d.toNat+1 = e.toNat := by simp only [d,BitVec.toNat_sub,k]; omega
    have pre : Steps code 8 (regs s v e x q j hi 105 lastLabels)
        (regs s v d x q j hi 113 lastLabels [.i32 (x+48),.i32 d]) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have store : step code (regs s v d x q j hi 113 lastLabels [.i32 (x+48),.i32 d]) =
        if inBounds s d.toNat 1 then Outcome.next (regs { s with mem := o } v d x q j hi 114 lastLabels)
          [⟨d.toNat,1⟩] else .trap "out of bounds store" := rfl
    have bound : inBounds s d.toNat 1 = true := decide_eq_true (by omega)
    have endPath := (leaveDigits { s with mem := o } v d x q j hi frame).2
    refine ⟨_,o,d,_,chain (chain pre (single (Eq.trans store (ite_eq_left bound)))) endPath,?_,?_,?_⟩
    · simp only [← eq]
      refine singleton _ ?_
      have val : (digit x.toNat).toNat = (48+x.toNat)%256 := rfl
      have c : (48 : Word).toNat = 48 := rfl
      have hit : d.toNat ≤ d.toNat ∧ d.toNat < d.toNat+1 := ⟨by omega,by omega⟩
      simp only [o,writeBytes,ite_eq_left hit,Nat.sub_self,Nat.mul_zero,Nat.pow_zero,Nat.div_one,
        BitVec.toNat_ofNat,BitVec.toNat_add,c,val]; omega
    · refine fun i out => ?_
      simp only [o,writeBytes,ite_eq_right (by omega : ¬ (d.toNat ≤ i ∧ i < d.toNat+1))]
    · refine fun a h => ?_; cases List.mem_singleton.mp h; refine ⟨Nat.le_refl _,Nat.le_of_eq eq⟩

theorem lastTwo (s : State) (v : Bits) (e x q j : Word) (hi : Bits) (small : x.toNat < 100)
    (ok : Ready s e (pair x.toNat)) : Done s (regs s v e x q j hi 94 lastLabels) e (pair x.toNat) := by
  have ⟨tab,pages,frame,lo,high⟩ := ok
  have k : (2 : Word).toNat = 2 := rfl
  have eq : (e-2).toNat+2 = e.toNat := by simp only [BitVec.toNat_sub,k]; omega
  have pre : Steps code 8 (regs s v e x q j hi 94 lastLabels)
      (regs s v (e-2) x q j hi 102 lastLabels [.i32 (w (2*x.toNat)),.i32 (e-2)]) := by
    have addr : w (2*x.toNat) = x <<< 1 := by
      refine BitVec.eq_of_toNat_eq ?_
      simp only [w,BitVec.toNat_ofNat,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq]; omega
    simp only [addr]; refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
  have putStep := putPair s v (e-2) x q j hi 102 lastLabels _ small tab pages (by omega) (Or.inr (Or.inr ⟨rfl,rfl⟩))
  have endPath := (leaveDigits { s with mem := put s.mem (e-2) x.toNat } v (e-2) x q j hi frame).1
  have patch := patchPair s.mem (e-2) x.toNat small
  simp only [eq] at patch
  refine ⟨_,_,_,_,chain (chain pre putStep) endPath,patch⟩

theorem finalDigits (s : State) (v : Bits) (e x q j : Word) (hi : Bits) (small : x.toNat < 100)
    (ok : Ready s e (Flight.dec x.toNat)) : Done s (regs s v e x q j hi 90) e (Flight.dec x.toNat) := by
  have pre : Steps code 3 (regs s v e x q j hi 90)
      (regs s v e x q j hi 93 [] [.i32 (boolI32 (irel .geU x 10))]) := by
    refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
  have k : (10 : Word).toNat = 10 := rfl
  cases Nat.lt_or_ge x.toNat 10 with
  | inl lt =>
    have one : ∀ i : Fin 10, Flight.dec i.val = [digit i.val] := by decide +kernel
    have eq : Flight.dec x.toNat = [digit x.toNat] := one ⟨_,lt⟩
    simp only [eq] at ok ⊢
    simp only [irel,k,decide_eq_false (Nat.not_le_of_lt lt)] at pre
    refine before pre (before (f := 1) ?_ (lastOne s v e x q j hi lt ok))
    refine single rfl
  | inr ge =>
    have two : ∀ i : Fin 90, Flight.dec (i.val+10) = pair (i.val+10) := by decide +kernel
    have eq := two ⟨x.toNat-10,by omega⟩
    simp only [Nat.sub_add_cancel ge] at eq
    simp only [eq] at ok ⊢
    simp only [irel,k,decide_eq_true ge] at pre
    refine before pre (before (f := 1) ?_ (lastTwo s v e x q j hi small ok))
    refine single rfl

theorem loopWrite (s : State) (v : Bits) (e x q j : Word) (hi : Bits) (low : Bool)
    (tab : Table s.mem) (pages : 1 ≤ s.pages) (room : (e-2).toNat+2 ≤ 11808) :
    Steps code 22 (regs s v e x q j hi (offset low) (labels low))
      (regs { s with mem := put s.mem (e-2) (x.toNat%100) } v (e-2) x (quotient x) j hi
        (offset low+22) (labels low)) [⟨(e-2).toNat,2⟩] := by
  have mid := calculate s v e x q j hi low
  refine chain mid (putPair s v _ _ _ _ _ _ _ _ (by omega) tab pages room ?_)
  cases low with
  | true => refine Or.inl ⟨rfl,rfl⟩
  | false => refine Or.inr (Or.inl ⟨rfl,rfl⟩)

def topLoop (s : State) (v : Bits) (e x q : Word) (hi : Bits) := regs s v e x q 0 hi 58 [⟨90,0,0⟩]

theorem highLoop (v hi : Bits) (fuel : Nat) (s : State) (e x q : Word) (budget : x.toNat < fuel)
    (ok : Ready s e (Flight.dec x.toNat)) : Done s (topLoop s v e x q hi) e (Flight.dec x.toNat) := by
  refine Nat.rec (motive := fun k => ∀ a d (y : Word) t, y.toNat < k → Ready a d (Flight.dec y.toNat) →
    Done a (topLoop a v d y t hi) d (Flight.dec y.toNat)) ?_ ?_ fuel s e x q budget ok
  · refine fun _ _ y _ bound _ => ?_; refine False.elim (Nat.not_lt_zero _ bound)
  · refine fun k ih a d y t bound ready => ?_
    have pre : Steps code 4 (topLoop a v d y t hi)
        (regs a v d y t 0 hi 62 highLabels [.i32 (boolI32 (irel .ltU y 100))]) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have c : (100 : Word).toNat = 100 := rfl
    cases Nat.lt_or_ge y.toNat 100 with
    | inl lt =>
      simp only [irel,c,decide_eq_true lt] at pre
      refine before pre (before (f := 1) ?_ (finalDigits a v d y t 0 hi lt ready))
      refine single rfl
    | inr big =>
      simp only [irel,c,decide_eq_false (Nat.not_lt_of_ge big)] at pre
      have step := decPair y.toNat big (by omega)
      simp only [step] at ready ⊢
      have ⟨size,post⟩ := shrink a d _ _ ready
      have write := loopWrite a v d y t 0 hi false ready.1 ready.2.1 (Nat.le_trans (Nat.le_of_eq size) ready.2.2.2.2)
      have again : Steps code 3
          (regs { a with mem := put a.mem (d-2) (y.toNat%100) } v (d-2) y (quotient y) 0 hi 85 highLabels)
          (topLoop { a with mem := put a.mem (d-2) (y.toNat%100) } v (d-2) (quotient y) (quotient y) hi) := by
        refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
      have next := ih _ _ (quotient y) (quotient y) (by simp only [quotNat]; omega)
        (by simp only [quotNat]; refine post)
      simp only [quotNat] at next
      refine before pre (before (f := 1) ?_ (prependPair (by omega) size (chain write again) next))
      refine single rfl

-- During the fixed four iterations the high part remains in local 5.
-- The number still to be written is hi * 100^j + x, even when x = 0.
def bottom (s : State) (v : Bits) (e x q : Word) (hi : Bits) (j : Nat) :=
  if j = 0 then regs s v e x q 0 hi 48 lowLabels else regs s v e x q (w j) hi 17 splitLabels

theorem nextLow (s : State) (v : Bits) (e x q : Word) (hi : Bits) (j : Nat) (bound : j < 4) :
    Steps code 8 (regs s v e x q (w (j+1)) hi 40 lowLabels) (bottom s v e q q hi j) := by
  have paths : ∀ i : Fin 4, i.val = 0 ∨ i.val = 1 ∨ i.val = 2 ∨ i.val = 3 := by decide +kernel
  refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_
  have which : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 := paths ⟨j,bound⟩
  cases which with
  | inl h => cases h; refine rfl
  | inr rest => cases rest with
    | inl h => cases h; refine rfl
    | inr tail => cases tail with
      | inl h => cases h; refine rfl
      | inr h => cases h; refine rfl

theorem lowLoop (v hi : Bits) (positive : 0 < hi.toNat) (fitsHi : hi.toNat < 2^32)
    (j : Nat) (s : State) (e x q : Word) (n : Nat) (count : j ≤ 4)
    (eq : n = hi.toNat * 100^j + x.toNat) (low : x.toNat < 100^j) (small : n < 10^17)
    (ok : Ready s e (Flight.dec n)) : Done s (bottom s v e x q hi j) e (Flight.dec n) := by
  refine Nat.rec (motive := fun k => ∀ a d (y : Word) t r, k ≤ 4 → r = hi.toNat*100^k+y.toNat →
    y.toNat < 100^k → r < 10^17 → Ready a d (Flight.dec r) →
    Done a (bottom a v d y t hi k) d (Flight.dec r)) ?_ ?_ j s e x q n count eq low small ok
  · refine fun a d y t r _ same rem _ ready => ?_
    simp only [Nat.pow_zero,Nat.mul_one] at same rem
    have h : (hi.setWidth 32).toNat = r := by simp only [BitVec.toNat_setWidth]; omega
    have path : Steps code 6 (bottom a v d y t hi 0) (topLoop a v d (hi.setWidth 32) t hi) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have tail := highLoop v hi (r+1) a d (hi.setWidth 32) t (by omega) (by simp only [h]; refine ready)
    simp only [h] at tail; refine before path tail
  · refine fun k ih a d y t r lim same rem cap ready => ?_
    simp only [Nat.pow_succ,← Nat.mul_assoc] at same rem
    have pos := Nat.mul_pos positive (Nat.pow_pos (by decide : 0 < 100) (n := k))
    have step := decPair r (by omega) cap
    have modEq : r%100 = y.toNat%100 := by omega
    simp only [step,modEq] at ready ⊢
    have ⟨size,post⟩ := shrink a d _ _ ready
    have write := loopWrite a v d y t (w (k+1)) hi true ready.1 ready.2.1 (Nat.le_trans (Nat.le_of_eq size) ready.2.2.2.2)
    have again := nextLow { a with mem := put a.mem (d-2) (y.toNat%100) } v (d-2) y (quotient y) hi k (by omega)
    have next := ih _ _ (quotient y) (quotient y) (r/100) (by omega) (by simp only [quotNat]; omega)
      (by simp only [quotNat]; omega) (by omega) post
    refine before (f := 1) ?_ (prependPair (by omega) size (chain write again) next)
    refine single rfl

def topPart (v : Bits) := wide (v.toNat / 100000000)
def bottomPart (v : Bits) := (v - topPart v * 100000000).setWidth 32

theorem divisor (s : State) (v : Bits) (e : Word) :
    Steps code 2 (regs s v e 0 0 0 0 4 splitLabels)
      (regs s v e 0 0 0 0 6 splitLabels [.i64 100000000,.i64 v]) := by
  refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl

theorem splitEight (s : State) (v : Bits) (e : Word) :
    Steps code 13 (regs s v e 0 0 0 0 4 splitLabels)
      (bottom s v e (bottomPart v) 0 (topPart v) 4) := by
  refine chain (divisor s v e) ?_
  refine Flat.quiet _ 11 _ _ ?_; refine fun f log => ?_; refine rfl

theorem bottomNat (v h k : Bits) (c : k.toNat = 100000000) (top : h.toNat = v.toNat / 100000000) :
    ((v - h * k).setWidth 32).toNat = v.toNat % 100000000 := by
  simp only [BitVec.toNat_setWidth,BitVec.toNat_sub,BitVec.toNat_mul,top,c]; omega

theorem digits (s : State) (v : Bits) (e : Word) (cap : v.toNat < 10^17)
    (ok : Ready s e (Flight.dec v.toNat)) : Done s (regs s v e 0 0 0 0 0) e (Flight.dec v.toNat) := by
  have pre : Steps code 3 (regs s v e 0 0 0 0 0)
      (regs s v e 0 0 0 0 3 [] [.i32 (boolI32 (irel .geU v 100000000))]) := by
    refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
  have c : (100000000 : Bits).toNat = 100000000 := rfl
  cases Nat.lt_or_ge v.toNat 100000000 with
  | inl lt =>
    simp only [irel,c,decide_eq_false (Nat.not_le_of_lt lt)] at pre
    have eq : (v.setWidth 32).toNat = v.toNat := by simp only [BitVec.toNat_setWidth]; omega
    have tail := highLoop v 0 (v.toNat+1) s e (v.setWidth 32) 0 (by omega) (by simp only [eq]; refine ok)
    simp only [eq] at tail
    refine before pre (before (f := 6) ?_ tail)
    refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
  | inr ge =>
    simp only [irel,c,decide_eq_true ge] at pre
    have top : (topPart v).toNat = v.toNat / 100000000 := Nat.mod_eq_of_lt (by omega)
    have bot : (bottomPart v).toNat = v.toNat % 100000000 := bottomNat v _ _ c top
    have path := splitEight s v e
    refine before pre (before (f := 1) ?_ (before path ?_))
    · refine single rfl
    · refine lowLoop v _ (by omega) (by omega) 4 s e _ 0 _ (by decide) ?_ ?_ cap ok
      · simp only [top,bot]; omega
      · simp only [bot]; omega

theorem scratch (s : State) (p : Word) (b : Bits) (n : Nat) (nz : 0 < n) (small : n < 10^17)
    (tab : Table s.mem) (pages : 1 ≤ s.pages) :
    Done (point s p b 83 [] 0 0 [⟨92,0,0⟩]) (digitsEntry s p b n) 11808 (Flight.dec n) := by
  have val : (wide n).toNat = n := Nat.mod_eq_of_lt (by omega)
  have endNat : (11808 : Word).toNat = 11808 := rfl
  have len : (Flight.dec n).length ≤ 17 := (width 17 n 400 small (by decide) nz).2.2
  have ok : Ready (point s p b 83 [] 0 0 [⟨92,0,0⟩]) 11808 (Flight.dec (wide n).toNat) := by
    simp only [val]
    refine ⟨tab,pages,?_,by omega,by omega⟩
    refine fun bad => ?_; cases bad
  have run := digits _ (wide n) 11808 (by omega) ok
  simp only [val] at run; refine run

def copied (p : Word) (b : Bits) (d : Word) : Frame :=
  ⟨13,90,[.i32 p,.i64 b,.i64 (mag b),.i64 0] ++ List.replicate 4 (.i32 0) ++ List.replicate 9 (.i64 0) ++
    [.i32 0,.i32 0,.i32 d,.i32 0,.i32 0,.f64 (mag b)],[⟨92,0,0⟩],0,1⟩

theorem copyReturn (s : State) (p : Word) (b : Bits) (d : Word) (frames : s.frames ≠ [])
    (room : fits s p d (11808-d) = true) :
    Steps code 16 { point s p b 83 [] 0 0 [⟨92,0,0⟩] with stack := [.i32 d] }
      { s with stack := [.i32 (p+(11808-d))],mem := moved s.mem p d (11808-d) } (writes p (11808-d)) :=
  let base : State := { s with stack := [] }
  let frame := copied p b d
  by
    have call : Steps code 7 { point s p b 83 [] 0 0 [⟨92,0,0⟩] with stack := [.i32 d] }
        (active base frame p d (11808-d) 0) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have copy : Steps code 8 (active base frame p d (11808-d) 0) (resume base frame p d (11808-d))
        (writes p (11808-d)) := by
      refine fun f log => ?_
      refine internal suffix Resume.prep Resume.beginFn Resume.address Quote.unused Next.ensure Next.nextFn
        base frame p d (11808-d) f log room
    have ret : Steps code 1 (resume base frame p d (11808-d))
        { s with stack := [.i32 (p+(11808-d))],mem := moved s.mem p d (11808-d) } := by
      cases s with
      | mk stack fs globals mem pages =>
        cases fs with
        | nil => refine False.elim (frames rfl)
        | cons a rest => refine single rfl
    have run := chain (chain call copy) ret
    simp only [List.nil_append,List.append_nil] at run; refine run

def Safe (d e : Nat) (w : Store) :=
  (11776 ≤ w.addr ∧ w.addr + w.len ≤ 11808) ∨ (d ≤ w.addr ∧ w.addr + w.len ≤ e)

def Output (m o : Mem) (p q : Word) (bs : Bytes) (log : List Store) :=
  Span o p.toNat q.toNat bs ∧
  (∀ i, (i < 11776 ∨ 11808 ≤ i) → (i < p.toNat ∨ q.toNat ≤ i) → o i = m i) ∧
  ∀ a, a ∈ log → Safe p.toNat q.toNat a

def Prints (s a : State) (p : Word) (bs : Bytes) :=
  ∃ f o q log, Steps code f a { s with mem := o,stack := [.i32 q] } log ∧ Output s.mem o p q bs log

theorem magnitude (s : State) (p : Word) (b : Bits) (n : Nat) (nz : 0 < n) (small : n < 10^17)
    (tab : Table s.mem) (pages : 1 ≤ s.pages) (frame : s.frames ≠ [])
    (space : p.toNat+17 ≤ s.pages*65536) (limit : p.toNat+17 < 2^32) :
    Prints s (digitsEntry s p b n) p (Flight.dec n) := by
  have ⟨f,m,d,log,path,span,keep,stores⟩ := scratch s p b n nz small tab pages
  have ⟨size,bytes⟩ := span
  have len : 1 ≤ (Flight.dec n).length ∧ (Flight.dec n).length ≤ 17 := (width 17 n 400 small (by decide) nz).2
  have stop : (11808 : Word).toNat = 11808 := rfl
  have count : (11808-d).toNat = (Flight.dec n).length := by simp only [BitVec.toNat_sub,stop]; omega
  have last : (p+(11808-d)).toNat = p.toNat+(Flight.dec n).length := by simp only [BitVec.toNat_add,count]; omega
  have room : fits { s with mem := m } p d (11808-d) = true := by
    refine Bool.and_eq_true_iff.mpr ⟨decide_eq_true (by omega : d.toNat+(11808-d).toNat ≤ s.pages*65536),
      decide_eq_true (by omega : p.toNat+(11808-d).toNat ≤ s.pages*65536)⟩
  have copy := copyReturn { s with mem := m } p b d frame room
  refine ⟨_,_,_,_,chain path copy,⟨last.symm,?_⟩,?_,?_⟩
  · refine fun i hi => ?_
    have inside : p.toNat ≤ p.toNat+i ∧ p.toNat+i < p.toNat+(11808-d).toNat := ⟨by omega,by omega⟩
    simp only [moved,ite_eq_left inside,Nat.add_sub_cancel_left]; refine bytes i hi
  · refine fun i safe outside => ?_
    simp only [moved,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+(11808-d).toNat))]
    refine keep i (by omega)
  · refine fun a h => ?_
    cases List.mem_append.mp h with
    | inl early =>
      have pair := stores a early
      refine Or.inl ⟨by omega,by omega⟩
    | inr late =>
      simp only [writes,ite_eq_right (by omega : (11808-d).toNat ≠ 0)] at late
      cases List.mem_singleton.mp late
      refine Or.inr ⟨Nat.le_refl _,?_⟩; simp only [last,count,Nat.le_refl]

theorem minusOutput (m o : Mem) (p q : Word) (bs : Bytes) (log : List Store)
    (above : 11808 ≤ p.toNat) (limit : p.toNat+1 < 2^32)
    (tail : Output (writeBytes m p.toNat 1 45) o (p+1) q bs log) :
    Output m o p q (45 :: bs) (⟨p.toNat,1⟩ :: log) := by
  have ⟨span,keep,writesOk⟩ := tail
  have k : (1 : Word).toNat = 1 := rfl
  have next : (p+1).toNat = p.toNat+1 := by simp only [BitVec.toNat_add,k]; omega
  have len := span.1
  have byte : (o p.toNat).toNat = (45 : UInt8).toNat := by
    have hit : p.toNat ≤ p.toNat ∧ p.toNat < p.toNat+1 := ⟨by omega,by omega⟩
    simp only [keep p.toNat (Or.inr above) (Or.inl (by omega)),writeBytes,ite_eq_left hit,Nat.sub_self]; refine rfl
  simp only [next] at span
  refine ⟨joinSpan (singleton 45 byte) span,?_,?_⟩
  · refine fun i safe outside => ?_
    simp only [keep i safe (by omega),writeBytes,ite_eq_right (by omega : ¬ (p.toNat ≤ i ∧ i < p.toNat+1))]
  · refine fun a h => ?_
    cases List.mem_cons.mp h with
    | inl firstStore => cases firstStore; refine Or.inr ⟨Nat.le_refl _,(by omega : p.toNat+1 ≤ q.toNat)⟩
    | inr rest =>
      cases writesOk a rest with
      | inl scratchStore => refine Or.inl scratchStore
      | inr outputStore => refine Or.inr ⟨by omega,outputStore.2⟩

theorem exactPrint (s : State) (p : Word) (b : Bits) (x : Nat) (ok : Exact b x)
    (tab : Table s.mem) (frame : s.frames ≠ []) (above : 11808 ≤ p.toNat)
    (space : p.toNat+18 ≤ s.pages*65536) (limit : p.toNat+18 < 2^32) :
    Prints s (entry s p b) p (Flight.numberText b.toNat) := by
  have ⟨low,_,eq⟩ := ok
  have f : Flight.fracOf b.toNat < 2^52 := Nat.mod_lt _ (by decide)
  simp only [Flight.mantOf,ite_eq_right (by omega : Flight.expOf b.toNat ≠ 0)] at eq
  have den : 0 < 2^(1075-Flight.expOf b.toNat) := Nat.pow_pos (by decide)
  have nz : 0 < x := Nat.pos_of_mul_pos_right (by omega : 0 < x*2^(1075-Flight.expOf b.toNat))
  have cap : x < 10^17 := by have le := Nat.mul_le_mul_left x den; omega
  have room : inBounds s p.toNat 1 = true := decide_eq_true (by omega)
  have law := integerLaw b x ok
  cases Decidable.em (Flight.signOf b.toNat = 1) with
  | inr pos =>
    have ⟨n,o,q,log,path,out⟩ := magnitude s p b x nz cap tab (by omega) frame (by omega) (by omega)
    simp only [ite_eq_right pos,List.nil_append] at law
    simp only [law]
    refine ⟨n+31,o,q,log,?_,out⟩
    refine fun fuel prior => ?_
    have start := (exactEntry s p b x (fuel+n) prior ok room).2
    simp only [ite_eq_right pos] at start
    simp only [← Nat.add_assoc]; refine Eq.trans start (path fuel prior)
  | inl neg =>
    have k : (1 : Word).toNat = 1 := rfl
    have next : (p+1).toNat = p.toNat+1 := by simp only [BitVec.toNat_add,k]; omega
    have table : Table (writeBytes s.mem p.toNat 1 45) := by
      refine fun i lt => ?_
      have keep : ∀ a : Nat, a < 200 → writeBytes s.mem p.toNat 1 45 a = s.mem a := by
        refine fun a h => ?_; simp only [writeBytes,ite_eq_right (by omega : ¬ (p.toNat ≤ a ∧ a < p.toNat+1))]
      refine Eq.trans (b := readBytes s.mem (2*i) 2) ?_ (tab i lt)
      simp only [readBytes,keep (2*i) (by omega),keep (2*i+1) (by omega)]
    have ⟨n,o,q,log,path,out⟩ := magnitude { s with mem := writeBytes s.mem p.toNat 1 45 } (p+1) b x nz cap
      table (by omega : 1 ≤ s.pages) frame (by omega : (p+1).toNat+17 ≤ s.pages*65536) (by omega)
    simp only [ite_eq_left neg,List.cons_append,List.nil_append] at law
    simp only [law]
    refine ⟨n+39,o,q,_,?_,minusOutput _ _ _ _ _ _ above (by omega) out⟩
    refine fun fuel prior => ?_
    have start := (exactEntry s p b x (fuel+n) prior ok room).2
    simp only [ite_eq_left neg] at start
    simp only [← Nat.add_assoc]
    refine Eq.trans start (Eq.trans (path fuel (prior ++ [⟨p.toNat,1⟩])) ?_)
    simp only [List.append_assoc,List.cons_append,List.nil_append]

theorem negZero : check 0x8000000000000000 40 = true := by decide +kernel
theorem one : check 0x3ff0000000000000 100 = true := by decide +kernel
theorem big : check 0x433fffffffffffff 450 = true := by decide +kernel
theorem posZero : check 0 40 = true := by decide +kernel
theorem posInf : check 0x7ff0000000000000 40 = true := by decide +kernel
theorem negInf : check 0xfff0000000000000 40 = true := by decide +kernel
theorem payload : check 0xfff0000000000001 25 = true := by decide +kernel
theorem negative : check 0xc024000000000000 120 = true := by decide +kernel
theorem splitLow : check 0x4197d783fc000000 300 = true := by decide +kernel
theorem splitHigh : check 0x4197d78400000000 300 = true := by decide +kernel
-- Schubfach witnesses: nonintegral, asymmetric boundary at 2^53,
-- least subnormal and largest finite. Compare to the search, not V8.
theorem tenth : check 0x3fb999999999999a 1400 = true := by decide +kernel
theorem limit : check 0x4340000000000000 1600 = true := by decide +kernel
theorem tiny : check 1 1400 = true := by decide +kernel
theorem huge : check 0x7fefffffffffffff 1600 = true := by decide +kernel

end Decimal
