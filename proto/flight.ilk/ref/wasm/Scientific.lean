namespace Decimal
open IlkLean.Wasm Lit Flat


def sig (bs : Bytes) := if (bs.length : Int) = 1 then bs else bs.take 1 ++ [46] ++ bs.drop 1

theorem firstDigit (s : State) (f : Frame) (p d len k n : Word) (x : UInt8) (xs : Bytes)
    (src : Source s d (x::xs)) (room : Room s p) :
    Part (fmt s f p k d len n 435) (fmt {s with mem := writeBytes s.mem p.toNat 1 x.toNat} f (p+1) k d len n 443) p (p+1) [x] :=
  let a := fmt s f p k d len n 437 [] [.i32 d,.i32 p]
  let b := fun v => fmt s f p k d len n 438 [] [.i32 (w v),.i32 p]
  let m := writeBytes s.mem p.toNat 1 x.toNat
  let c := fmt {s with mem := m} f p k d len n 439
  by
    have ⟨_,above,space,cap⟩ := room
    have stop := src.2.2.2
    have val : readBytes s.mem (d.toNat+0) 1 = x.toNat := by
      have eq : (s.mem (d.toNat+0)).toNat = x.toNat := src.1 0 (by simp only [List.length_cons]; omega)
      simp only [readBytes,Nat.mul_zero,Nat.add_zero] at eq ⊢; refine eq
    have load : step code a = if inBounds s (d.toNat+0) 1 then Outcome.next (b (readBytes s.mem (d.toNat+0) 1)) [] else .trap "out of bounds load" := rfl
    have ok : inBounds s (d.toNat+0) 1 = true := decide_eq_true (by simp only [List.length_cons] at stop; omega)
    simp only [ite_eq_left ok,val] at load
    have put : step code (b x.toNat) = if inBounds s (p.toNat+0) 1 then
        Outcome.next (fmt {s with mem := writeBytes s.mem p.toNat 1 (w x.toNat).toNat} f p k d len n 439) [⟨p.toNat,1⟩] else .trap "out of bounds store" := rfl
    have valid : inBounds s (p.toNat+0) 1 = true := decide_eq_true (by omega)
    have nat : (w x.toNat).toNat = x.toNat := Nat.mod_eq_of_lt (by have h := x.toNat_lt; omega)
    simp only [ite_eq_left valid,nat] at put
    have addr : p.toNat+1 = (p+1).toNat := by simp only [BitVec.toNat_add,show (1 : Word).toNat = 1 from rfl]; omega
    have patch := bytePatch s.mem p _ x.toNat addr
    have back : x.toNat.toUInt8 = x := UInt8.toNat_inj.mp (Nat.mod_eq_of_lt x.toNat_lt)
    simp only [back] at patch
    have mid : Part (b x.toNat) c p (p+1) [x] := precise (single put) patch
    refine surround (a := 2) (b := 4) ?_ (prePart (single load) mid rfl) ?_ rfl rfl <;> refine Flat.quiet _ _ _ _ ?_ <;> refine fun rem log => ?_ <;> refine rfl

theorem sigTail (s : State) (f : Frame) (p d len k n : Word) (xs : Bytes)
    (src : holds s.mem (d+1).toNat xs) (size : len.toNat = xs.length+1) (maxLen : len.toNat ≤ 17)
    (stop : (d+1).toNat+xs.length ≤ 11808) (above : 11808 ≤ p.toNat)
    (space : p.toNat+17 ≤ s.pages*65536) (cap : p.toNat+17 < 2^32) :
    ∃ m q, Part (fmt s f p k d len n 443) (fmt {s with mem := m} f q k d len n 462) p q (if xs.length = 0 then [] else [46] ++ xs) ∧
      ∀ i, i < p.toNat → m i = s.mem i :=
  let test := fun b => fmt s f p k d len n 446 [] [.i32 (boolI32 b)]
  let ls : List Label := [⟨462,0,0⟩]
  let dot := fmt s f p k d len n 449 ls [.i32 46,.i32 p]
  let m := writeBytes s.mem p.toNat 1 46
  let after := fmt {s with mem := m} f p k d len n 450 ls
  let t := {s with mem := m,stack := []}
  let g := layoutFrame f p k d len n 460 ls
  by
    have pre : Steps code 3 (fmt s f p k d len n 443) (test (decide (1 < len.toNat))) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
    cases Decidable.em (xs.length = 0) with
    | inl one =>
      simp only [decide_eq_false (by omega : ¬ 1 < len.toNat)] at pre
      simp only [ite_eq_left one]
      refine ⟨s.mem,p,⟨_,_,chain pre (single rfl),⟨rfl,?_⟩,?_,?_⟩,?_⟩
      · refine fun j lt => ?_; cases lt
      · refine fun _ _ _ => ?_; refine rfl
      · refine fun _ h => ?_; cases h
      · refine fun _ _ => ?_; refine rfl
    | inr many =>
      simp only [decide_eq_true (by omega : 1 < len.toNat)] at pre
      simp only [ite_eq_right many]
      have addr : p.toNat+1 = (p+1).toNat := by simp only [BitVec.toNat_add,show (1 : Word).toNat = 1 from rfl]; omega
      have store : step code dot = if inBounds s (p.toNat+0) 1 then Outcome.next after [⟨p.toNat,1⟩] else .trap "out of bounds store" := rfl
      have ok : inBounds s (p.toNat+0) 1 = true := decide_eq_true (by omega)
      have a : Part dot after p (p+1) [46] := precise (single (Eq.trans store (ite_eq_left ok))) (bytePatch s.mem p _ 46 addr)
      have kept : holds t.mem (d+1).toNat xs := by
        refine fun i h => ?_; simp only [t,m,keepByte _ _ _ _ (by omega : (d+1).toNat+i < p.toNat)]; refine src i h
      have count : (len-1).toNat = xs.length := by simp only [BitVec.toNat_sub,show (1 : Word).toNat = 1 from rfl]; omega
      have copy := copyPart t g (p+1) (d+1) (len-1) xs kept count (by omega : (d+1).toNat+xs.length ≤ s.pages*65536)
        (by omega : (p+1).toNat+xs.length ≤ s.pages*65536) (by omega)
      have enter : Steps code 10 after (active t g (p+1) (d+1) (len-1) 0) := by
        refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl
      refine ⟨moved m (p+1) (d+1) (len-1),p+1+(len-1),?_,?_⟩
      · refine prePart pre (joinPart above (prePart (a := 3) ?_ a rfl) (surround (b := 2) enter copy ?_ rfl rfl)) rfl <;>
          refine Flat.quiet _ _ _ _ ?_ <;> refine fun rem log => ?_ <;> refine rfl
      · refine fun i lt => ?_; simp only [m,keepMove _ _ _ _ i (by omega : i < (p+1).toNat),keepByte _ _ _ _ lt]


theorem significand (s : State) (f : Frame) (p d len k n : Word) (bs : Bytes) (src : Source s d bs)
    (size : len.toNat = bs.length) (room : Room s p) :
    ∃ m q, Part (fmt s f p k d len n 435) (fmt {s with mem := m} f q k d len n 462) p q (sig bs) ∧
      q.toNat ≤ p.toNat+18 ∧ ∀ i, i < p.toNat → m i = s.mem i := by
  have ⟨_,above,space,cap⟩ := room
  have ⟨bytes,lo,hi,stop⟩ := src
  cases bs with
  | nil => cases lo
  | cons x xs =>
    simp only [List.length_cons] at size hi stop
    have addr : (d+1).toNat = d.toNat+1 := by simp only [BitVec.toNat_add,show (1 : Word).toNat = 1 from rfl]; omega
    have a := firstDigit s f p d len k n x xs src room
    have next : (p+1).toNat = p.toNat+1 := (partSize a).symm
    have kept : holds (writeBytes s.mem p.toNat 1 x.toNat) (d+1).toNat xs := by
      refine fun i lt => ?_
      simp only [keepByte _ _ _ _ (by omega : (d+1).toNat+i < p.toNat)]
      simp only [addr,Nat.add_assoc,Nat.add_comm 1 i]
      refine bytes (i+1) (by simp only [List.length_cons]; omega)
    have ⟨m,q,b,same⟩ := sigTail {s with mem := writeBytes s.mem p.toNat 1 x.toNat} f (p+1) d len k n xs kept size
      (by omega) (by omega) (by omega) (by omega : (p+1).toNat+17 ≤ s.pages*65536) (by omega)
    have endEq := partSize b
    refine ⟨m,q,?_,?_,?_⟩
    · have eq : sig (x::xs) = [x] ++ (if xs.length = 0 then [] else [46] ++ xs) := by
        cases xs <;> simp [sig] <;> omega
      simp only [eq]; refine joinPart above a b
    · split at endEq <;> simp only [List.length_append,List.length_singleton,List.length_nil] at endEq <;> omega
    · refine fun i lt => ?_; refine Eq.trans (same i (by omega)) (keepByte _ _ _ _ lt)

def signByte (ex : Int) : Nat := if ex < 0 then 45 else 43

def expMem (m : Mem) (p : Word) (ex : Int) := writeBytes (writeBytes m p.toNat 1 101) (p.toNat+1) 1 (signByte ex)

theorem numLookup : code.funcs[13]? = some num := rfl

theorem lateLookup (i : Nat) (h : 462 ≤ i) : num.body[i]? = (num.body.drop 462)[i-462]? := by
  simp only [List.getElem?_drop,Nat.add_sub_of_le h]

theorem op465 : num.body[465]? = some (.localGet 21) := Eq.trans (lateLookup 465 (by decide)) rfl
theorem op466 : num.body[466]? = some (.i32Const 1) := Eq.trans (lateLookup 466 (by decide)) rfl
theorem op467 : num.body[467]? = some (.iBin .w32 .sub) := Eq.trans (lateLookup 467 (by decide)) rfl
theorem op468 : num.body[468]? = some (.localSet 21) := Eq.trans (lateLookup 468 (by decide)) rfl
theorem op469 : num.body[469]? = some (.localGet 0) := Eq.trans (lateLookup 469 (by decide)) rfl
theorem op470 : num.body[470]? = some (.i32Const 45) := Eq.trans (lateLookup 470 (by decide)) rfl
theorem op471 : num.body[471]? = some (.i32Const 43) := Eq.trans (lateLookup 471 (by decide)) rfl
theorem op472 : num.body[472]? = some (.localGet 21) := Eq.trans (lateLookup 472 (by decide)) rfl
theorem op473 : num.body[473]? = some (.i32Const 0) := Eq.trans (lateLookup 473 (by decide)) rfl
theorem op474 : num.body[474]? = some (.iRel .w32 .ltS) := Eq.trans (lateLookup 474 (by decide)) rfl
theorem op475 : num.body[475]? = some (.select) := Eq.trans (lateLookup 475 (by decide)) rfl
theorem op476 : num.body[476]? = some (.store .i32_8 1) := Eq.trans (lateLookup 476 (by decide)) rfl
theorem op477 : num.body[477]? = some (.i32Const 0) := Eq.trans (lateLookup 477 (by decide)) rfl
theorem op478 : num.body[478]? = some (.localGet 21) := Eq.trans (lateLookup 478 (by decide)) rfl
theorem op479 : num.body[479]? = some (.iBin .w32 .sub) := Eq.trans (lateLookup 479 (by decide)) rfl
theorem op480 : num.body[480]? = some (.localGet 21) := Eq.trans (lateLookup 480 (by decide)) rfl
theorem op481 : num.body[481]? = some (.localGet 21) := Eq.trans (lateLookup 481 (by decide)) rfl
theorem op482 : num.body[482]? = some (.i32Const 0) := Eq.trans (lateLookup 482 (by decide)) rfl
theorem op483 : num.body[483]? = some (.iRel .w32 .ltS) := Eq.trans (lateLookup 483 (by decide)) rfl
theorem op484 : num.body[484]? = some (.select) := Eq.trans (lateLookup 484 (by decide)) rfl
theorem op485 : num.body[485]? = some (.i64ExtendI32 false) := Eq.trans (lateLookup 485 (by decide)) rfl
theorem op486 : num.body[486]? = some (.i32Const 11808) := Eq.trans (lateLookup 486 (by decide)) rfl
theorem op487 : num.body[487]? = some (.call 10) := Eq.trans (lateLookup 487 (by decide)) rfl
theorem op488 : num.body[488]? = some (.localSet 19) := Eq.trans (lateLookup 488 (by decide)) rfl
theorem op489 : num.body[489]? = some (.localGet 0) := Eq.trans (lateLookup 489 (by decide)) rfl
theorem op490 : num.body[490]? = some (.i32Const 2) := Eq.trans (lateLookup 490 (by decide)) rfl
theorem op491 : num.body[491]? = some (.iBin .w32 .add) := Eq.trans (lateLookup 491 (by decide)) rfl
theorem op492 : num.body[492]? = some (.localGet 19) := Eq.trans (lateLookup 492 (by decide)) rfl
theorem op493 : num.body[493]? = some (.i32Const 11808) := Eq.trans (lateLookup 493 (by decide)) rfl
theorem op494 : num.body[494]? = some (.localGet 19) := Eq.trans (lateLookup 494 (by decide)) rfl
theorem op495 : num.body[495]? = some (.iBin .w32 .sub) := Eq.trans (lateLookup 495 (by decide)) rfl
theorem op496 : num.body[496]? = some (.call 6) := Eq.trans (lateLookup 496 (by decide)) rfl
theorem op497 : num.body[497]? = some (.end_) := Eq.trans (lateLookup 497 (by decide)) rfl

theorem exponentSign (s : State) (f : Frame) (p d len k n : Word) (ex : Int) (val : (n-1).toInt = ex)
    (above : 11808 ≤ p.toNat) (space : p.toNat+2 ≤ s.pages*65536) (cap : p.toNat+2 < 2^32) :
    Part (fmt s f p k d len n 462) (fmt {s with mem := expMem s.mem p ex} f p k d len (n-1) 477) p (p+2)
      ([101] ++ (if ex ≥ 0 then [43] else [45])) :=
  let e := fmt s f p k d len n 464 [] [.i32 101,.i32 p]
  let m := writeBytes s.mem p.toNat 1 101
  let t := fmt {s with mem := m} f p k d len n 465
  let atSign := fun v => fmt {s with mem := m} f p k d len (n-1) 476 [] [.i32 v,.i32 p]
  let u := fmt {s with mem := expMem s.mem p ex} f p k d len (n-1) 477
  by
    have store : step code e = if inBounds s (p.toNat+0) 1 then Outcome.next t [⟨p.toNat,1⟩] else .trap "out of bounds store" := rfl
    have ok : inBounds s (p.toNat+0) 1 = true := decide_eq_true (by omega)
    have next : p.toNat+1 = (p+1).toNat := by simp only [BitVec.toNat_add,show (1 : Word).toNat = 1 from rfl]; omega
    have stop : (p+1).toNat+1 = (p+2).toNat := by simp only [BitVec.toNat_add,show (1 : Word).toNat = 1 from rfl,show (2 : Word).toNat = 2 from rfl]; omega
    have a : Part e t p (p+1) [101] := precise (single (Eq.trans store (ite_eq_left ok))) (bytePatch s.mem p _ 101 next)
    have test : Steps code 10 t (fmt {s with mem := m} f p k d len (n-1) 475 [] [.i32 (boolI32 (decide (ex < 0))),.i32 43,.i32 45,.i32 p]) := by
      have a0 : Steps code 1 t (fmt {s with mem := m} f p k d len n 466 [] [.i32 n]) := by
        refine single ?_; simp only [t,step,fmt,layoutFrame,numLookup,op465]; refine rfl
      have a1 : Steps code 1 (fmt {s with mem := m} f p k d len n 466 [] [.i32 n])
          (fmt {s with mem := m} f p k d len n 467 [] [.i32 1,.i32 n]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op466]; refine rfl
      have a2 : Steps code 1 (fmt {s with mem := m} f p k d len n 467 [] [.i32 1,.i32 n])
          (fmt {s with mem := m} f p k d len n 468 [] [.i32 (n-1)]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op467]; refine rfl
      have a3 : Steps code 1 (fmt {s with mem := m} f p k d len n 468 [] [.i32 (n-1)])
          (fmt {s with mem := m} f p k d len (n-1) 469 [] []) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op468]; refine rfl
      have a4 : Steps code 1 (fmt {s with mem := m} f p k d len (n-1) 469 [] [])
          (fmt {s with mem := m} f p k d len (n-1) 470 [] [.i32 p]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op469]; refine rfl
      have a5 : Steps code 1 (fmt {s with mem := m} f p k d len (n-1) 470 [] [.i32 p])
          (fmt {s with mem := m} f p k d len (n-1) 471 [] [.i32 45,.i32 p]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op470]; refine rfl
      have a6 : Steps code 1 (fmt {s with mem := m} f p k d len (n-1) 471 [] [.i32 45,.i32 p])
          (fmt {s with mem := m} f p k d len (n-1) 472 [] [.i32 43,.i32 45,.i32 p]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op471]; refine rfl
      have a7 : Steps code 1 (fmt {s with mem := m} f p k d len (n-1) 472 [] [.i32 43,.i32 45,.i32 p])
          (fmt {s with mem := m} f p k d len (n-1) 473 [] [.i32 (n-1),.i32 43,.i32 45,.i32 p]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op472]; refine rfl
      have a8 : Steps code 1 (fmt {s with mem := m} f p k d len (n-1) 473 [] [.i32 (n-1),.i32 43,.i32 45,.i32 p])
          (fmt {s with mem := m} f p k d len (n-1) 474 [] [.i32 0,.i32 (n-1),.i32 43,.i32 45,.i32 p]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op473]; refine rfl
      have a9 : Steps code 1 (fmt {s with mem := m} f p k d len (n-1) 474 [] [.i32 0,.i32 (n-1),.i32 43,.i32 45,.i32 p])
          (fmt {s with mem := m} f p k d len (n-1) 475 [] [.i32 (boolI32 (decide ((n-1).toInt < 0))),.i32 43,.i32 45,.i32 p]) := by
        refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op474]; refine rfl
      have path := chain a0 (chain a1 (chain a2 (chain a3 (chain a4 (chain a5 (chain a6 (chain a7 (chain a8 a9))))))))
      simp only [val,List.nil_append] at path; refine path
    have valid : inBounds s (p.toNat+1) 1 = true := decide_eq_true (by omega)
    have b : Part t u (p+1) (p+2) (if ex ≥ 0 then [43] else [45]) := by
      have patch := bytePatch m (p+1) (p+2) (signByte ex) stop
      have put : step code (atSign (w (signByte ex))) = if inBounds s (p.toNat+1) 1 then Outcome.next u [⟨p.toNat+1,1⟩] else .trap "out of bounds store" := by
        simp only [atSign,step,fmt,layoutFrame,numLookup,op476]
        cases Decidable.em (ex < 0) with
        | inl h => simp only [u,expMem,signByte,ite_eq_left h]; refine rfl
        | inr h => simp only [u,expMem,signByte,ite_eq_right h]; refine rfl

      have piece : Part (atSign (w (signByte ex))) u (p+1) (p+2) [(signByte ex).toUInt8] := by
        refine precise (single (Eq.trans put (ite_eq_left valid))) ?_
        simp only [← next] at patch ⊢; refine patch
      cases Decidable.em (ex < 0) with
      | inl neg =>
        simp only [decide_eq_true neg] at test
        simp only [ite_eq_right (by omega : ¬ ex ≥ 0)]
        simp only [signByte,ite_eq_left neg] at piece
        refine prePart (chain test (single ?_)) piece rfl; simp only [atSign,step,fmt,layoutFrame,numLookup,op475]; refine rfl
      | inr ge =>
        simp only [decide_eq_false (by omega : ¬ ex < 0)] at test
        simp only [ite_eq_left (by omega : ex ≥ 0)]
        simp only [signByte,ite_eq_right (by omega : ¬ ex < 0)] at piece
        refine prePart (chain test (single ?_)) piece rfl; simp only [atSign,step,fmt,layoutFrame,numLookup,op475]; refine rfl
    refine prePart (a := 2) ?_ (joinPart above a b) rfl
    refine Flat.quiet _ _ _ _ ?_; refine fun rem log => ?_; refine rfl


def expValue (n : Word) := (if boolI32 (decide (n.toInt < 0)) ≠ 0 then 0-n else n).setWidth 64

theorem expAbs (n : Word) : (expValue n).toNat = n.toInt.natAbs := by
  cases Decidable.em (n.toInt < 0) with
  | inl lt =>
    have yes : boolI32 true ≠ 0 := by decide
    simp only [expValue,decide_eq_true lt,ite_eq_left yes,BitVec.toNat_setWidth,BitVec.toNat_sub,show (0 : Word).toNat = 0 from rfl]
    simp only [BitVec.toInt] at lt ⊢; split at lt <;> omega
  | inr ge =>
    have no : ¬ boolI32 false ≠ 0 := by decide
    simp only [expValue,decide_eq_false ge,ite_eq_right no,BitVec.toNat_setWidth]
    simp only [BitVec.toInt] at ge ⊢; split at ge <;> omega

theorem expCall (s : State) (f : Frame) (p k d len n : Word) :
    Steps code 11 (fmt s f p k d len n 477) (regs (fmt s f p k d len n 488) (expValue n) 11808 0 0 0 0 0) := by
  have a0 : Steps code 1 (fmt s f p k d len n 477 [] [])
      (fmt s f p k d len n 478 [] [.i32 0]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op477]; refine rfl
  have a1 : Steps code 1 (fmt s f p k d len n 478 [] [.i32 0])
      (fmt s f p k d len n 479 [] [.i32 n,.i32 0]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op478]; refine rfl
  have a2 : Steps code 1 (fmt s f p k d len n 479 [] [.i32 n,.i32 0])
      (fmt s f p k d len n 480 [] [.i32 (0-n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op479]; refine rfl
  have a3 : Steps code 1 (fmt s f p k d len n 480 [] [.i32 (0-n)])
      (fmt s f p k d len n 481 [] [.i32 n,.i32 (0-n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op480]; refine rfl
  have a4 : Steps code 1 (fmt s f p k d len n 481 [] [.i32 n,.i32 (0-n)])
      (fmt s f p k d len n 482 [] [.i32 n,.i32 n,.i32 (0-n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op481]; refine rfl
  have a5 : Steps code 1 (fmt s f p k d len n 482 [] [.i32 n,.i32 n,.i32 (0-n)])
      (fmt s f p k d len n 483 [] [.i32 0,.i32 n,.i32 n,.i32 (0-n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op482]; refine rfl
  have a6 : Steps code 1 (fmt s f p k d len n 483 [] [.i32 0,.i32 n,.i32 n,.i32 (0-n)])
      (fmt s f p k d len n 484 [] [.i32 (boolI32 (decide (n.toInt < 0))),.i32 n,.i32 (0-n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op483]; refine rfl
  have a7 : Steps code 1 (fmt s f p k d len n 484 [] [.i32 (boolI32 (decide (n.toInt < 0))),.i32 n,.i32 (0-n)])
      (fmt s f p k d len n 485 [] [.i32 (if boolI32 (decide (n.toInt < 0)) ≠ 0 then 0-n else n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op484,push]; split <;> refine rfl
  have a8 : Steps code 1 (fmt s f p k d len n 485 [] [.i32 (if boolI32 (decide (n.toInt < 0)) ≠ 0 then 0-n else n)])
      (fmt s f p k d len n 486 [] [.i64 (expValue n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op485]; refine rfl
  have a9 : Steps code 1 (fmt s f p k d len n 486 [] [.i64 (expValue n)])
      (fmt s f p k d len n 487 [] [.i32 11808,.i64 (expValue n)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op486]; refine rfl
  have a10 : Steps code 1 (fmt s f p k d len n 487 [] [.i32 11808,.i64 (expValue n)])
      (regs (fmt s f p k d len n 488) (expValue n) 11808 0 0 0 0 0) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op487]; refine rfl
  have path := chain a0 (chain a1 (chain a2 (chain a3 (chain a4 (chain a5 (chain a6 (chain a7 (chain a8 (chain a9 (a10))))))))))
  simp only [List.nil_append] at path; refine path

theorem expCopy (s : State) (f : Frame) (p k d len n z : Word) :
    Steps code 9 (fmt s f p k d len n 488 [] [.i32 z])
      (active {s with stack := []} (layoutFrame f p k z len n 497) (p+2) z (11808-z) 0) := by
  have a0 : Steps code 1 (fmt s f p k d len n 488 [] [.i32 z])
      (fmt s f p k z len n 489 [] []) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op488]; refine rfl
  have a1 : Steps code 1 (fmt s f p k z len n 489 [] [])
      (fmt s f p k z len n 490 [] [.i32 p]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op489]; refine rfl
  have a2 : Steps code 1 (fmt s f p k z len n 490 [] [.i32 p])
      (fmt s f p k z len n 491 [] [.i32 2,.i32 p]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op490]; refine rfl
  have a3 : Steps code 1 (fmt s f p k z len n 491 [] [.i32 2,.i32 p])
      (fmt s f p k z len n 492 [] [.i32 (p+2)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op491]; refine rfl
  have a4 : Steps code 1 (fmt s f p k z len n 492 [] [.i32 (p+2)])
      (fmt s f p k z len n 493 [] [.i32 z,.i32 (p+2)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op492]; refine rfl
  have a5 : Steps code 1 (fmt s f p k z len n 493 [] [.i32 z,.i32 (p+2)])
      (fmt s f p k z len n 494 [] [.i32 11808,.i32 z,.i32 (p+2)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op493]; refine rfl
  have a6 : Steps code 1 (fmt s f p k z len n 494 [] [.i32 11808,.i32 z,.i32 (p+2)])
      (fmt s f p k z len n 495 [] [.i32 z,.i32 11808,.i32 z,.i32 (p+2)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op494]; refine rfl
  have a7 : Steps code 1 (fmt s f p k z len n 495 [] [.i32 z,.i32 11808,.i32 z,.i32 (p+2)])
      (fmt s f p k z len n 496 [] [.i32 (11808-z),.i32 z,.i32 (p+2)]) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op495]; refine rfl
  have a8 : Steps code 1 (fmt s f p k z len n 496 [] [.i32 (11808-z),.i32 z,.i32 (p+2)])
      (active {s with stack := []} (layoutFrame f p k z len n 497) (p+2) z (11808-z) 0) := by
    refine single ?_; simp only [step,fmt,layoutFrame,numLookup,op496]; refine rfl
  have path := chain a0 (chain a1 (chain a2 (chain a3 (chain a4 (chain a5 (chain a6 (chain a7 (a8))))))))
  simp only [List.nil_append] at path; refine path

theorem expReturn (s : State) (f : Frame) (p k z len n : Word) (frames : s.frames ≠ []) :
    Steps code 1 (resume {s with stack := []} (layoutFrame f p k z len n 497) (p+2) z (11808-z))
      {s with mem := moved s.mem (p+2) z (11808-z),stack := [.i32 (p+2+(11808-z))]} := by
  cases s with
  | mk stack fs globals mem pages =>
    cases fs with
    | nil => refine False.elim (frames rfl)
    | cons a rest => refine single ?_; simp only [step,resume,layoutFrame,numLookup,op497]; refine rfl


theorem exponentDigits (s : State) (f : Frame) (p k d len n : Word) (frames : s.frames ≠ [])
    (tab : Table s.mem) (nz : 0 < n.toInt.natAbs) (small : n.toInt.natAbs < 1000)
    (above : 11808 ≤ p.toNat) (space : p.toNat+5 ≤ s.pages*65536) (cap : p.toNat+5 < 2^32) :
    Prints s (fmt s f p k d len n 477) (p+2) (Flight.dec n.toInt.natAbs) := by
  have fit : FitsDigits (expValue n) := by simp only [FitsDigits,expAbs]; refine ⟨nz,by omega⟩
  have digitsRun := writeDigits (fmt s f p k d len n 488) _ fit tab (by omega : 1 ≤ s.pages) (by refine fun h => ?_; cases h)
  simp only [expAbs] at digitsRun
  have ⟨_,m,z,log,run,⟨size,bytes⟩,keep,stores⟩ := digitsRun
  have stop : (11808 : Word).toNat = 11808 := rfl
  have length : (Flight.dec n.toInt.natAbs).length ≤ 3 := (width 3 _ 400 small (by decide) nz).2.2
  have count : (11808-z).toNat = (Flight.dec n.toInt.natAbs).length := by simp only [BitVec.toNat_sub,stop]; omega
  have addr : (p+2).toNat = p.toNat+2 := by simp only [BitVec.toNat_add,show (2 : Word).toNat = 2 from rfl]; omega
  have copy := copyPart {s with mem := m,stack := []} (layoutFrame f p k z len n 497) (p+2) z (11808-z) _ bytes count
    (by omega : z.toNat+(Flight.dec n.toInt.natAbs).length ≤ s.pages*65536)
    (by omega : (p+2).toNat+(Flight.dec n.toInt.natAbs).length ≤ s.pages*65536) (by omega)
  have enter := expCopy {s with mem := m} f p k d len n z
  have back := expReturn {s with mem := m} f p k z len n frames
  have ⟨_,_,path,span,unchanged,safe⟩ := surround enter copy back rfl rfl
  refine ⟨_,_,_,_,chain (chain (expCall s f p k d len n) run) path,span,?_,?_⟩
  · refine fun i away out => ?_; refine Eq.trans (unchanged i away out) (keep i (by omega))
  · simp only [List.nil_append]; refine fun w h => ?_; cases List.mem_append.mp h with
    | inl early => have limits := stores w early; refine Or.inl ⟨by omega,by omega⟩
    | inr late => refine safe w late

theorem scientific (s : State) (f : Frame) (p d len k : Word) (n : Int) (bs : Bytes) (src : Source s d bs)
    (size : len.toNat = bs.length) (room : Room s p) (tab : Table s.mem) (nz : n ≠ 1) (lo : -323 ≤ n) (hi : n ≤ 328) :
    Prints s (fmt s f p k d len (iw n) 435) p (sig bs ++ [101] ++ ((if n-1 ≥ 0 then [43] else [45]) ++ Flight.dec (n-1).natAbs)) := by
  have ⟨frames,above,space,cap⟩ := room
  have ⟨m,q,a,limit,keep⟩ := significand s f p d len k (iw n) bs src size room
  have start := partSize a
  have val : (iw n-1).toInt = n-1 := by
    have eq : iw (n-1) = iw n-1 := by refine BitVec.eq_of_toNat_eq ?_; simp only [iw,BitVec.toNat_ofInt,BitVec.toNat_sub,show (1 : Word).toNat = 1 from rfl]; omega
    simp only [← eq,signedWord (n-1) (by omega) (by omega)]
  have b := exponentSign {s with mem := m} f q d len k (iw n) _ val (by omega) (by omega : q.toNat+2 ≤ s.pages*65536) (by omega)
  have pairs : Table (expMem m q (n-1)) := by
    refine tableKeep _ _ tab ?_; refine fun i lt => ?_
    simp only [expMem,writeBytes,ite_eq_right (by omega : ¬ (q.toNat+1 ≤ i ∧ i < q.toNat+1+1)),
      ite_eq_right (by omega : ¬ (q.toNat ≤ i ∧ i < q.toNat+1)),keep i (by omega)]
  have ⟨cost,o,r,log,path,out⟩ := exponentDigits {s with mem := expMem m q (n-1)} f q k d len (iw n-1) frames pairs
    (by omega) (by omega) (by omega) (by omega : q.toNat+5 ≤ s.pages*65536) (by omega)
  have c : Part (fmt {s with mem := expMem m q (n-1)} f q k d len (iw n-1) 477) {s with mem := o,stack := [.i32 r]}
      (q+2) r (Flight.dec (n-1).natAbs) := by
    simp only [val] at out; refine ⟨cost,log,path,out⟩
  have full := joinPart above (joinPart above a b) c
  simp only [List.append_assoc] at full ⊢; refine finishPart full rfl

end Decimal
