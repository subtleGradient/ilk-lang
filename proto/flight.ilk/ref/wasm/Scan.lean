namespace Quote
open IlkLean.Wasm Lit Next Flat

-- The same little-endian packing argument for comparison bytes and mask bits.
def packed (w : Nat) (p : Nat → Bool) :=
  laneSum (fun j => if p j then (2^w-1)*2^(w*j) else 0)

theorem packing (w : Nat) (p : Nat → Bool) (n : Nat) (pos : 0 < w)
    (full : (2^w-1 : Nat).testBit (w-1) = true) :
    packed w p n < 2^(w*n) ∧
    ∀ i, i < n → (packed w p n).testBit (w*i+(w-1)) = p i := by
  refine Nat.rec (motive := fun k => packed w p k < 2^(w*k) ∧
    ∀ i, i < k → (packed w p k).testBit (w*i+(w-1)) = p i)
    ⟨by simp only [packed,laneSum,Nat.mul_zero,Nat.pow_zero]; omega,fun i h => False.elim (Nat.not_lt_zero i h)⟩ ?_ n
  refine fun k ih => ?_
  have eq : packed w p (k+1) = 2^(w*k)*(if p k then 2^w-1 else 0) + packed w p k := by
    cases h : p k <;> simp only [packed,laneSum,h,Bool.false_eq_true,ite_false,ite_true,
      Nat.zero_mul,Nat.add_comm,Nat.mul_comm]
  simp only [eq]
  refine ⟨?_,fun i hi => ?_⟩
  · have h : (if p k then 2^w-1 else 0)+1 ≤ 2^w := by
      have a : 0 < 2^w := Nat.two_pow_pos _
      split <;> omega
    have a := Nat.mul_le_mul_left (2^(w*k)) h
    simp only [Nat.mul_add,Nat.mul_one] at a
    simp only [Nat.mul_succ,Nat.pow_add]
    omega
  · simp only [Nat.testBit_two_pow_mul_add _ ih.1]
    cases Decidable.em (i < k) with
    | inl lt =>
      have low : w*i+(w-1) < w*k := by
        have a := Nat.mul_le_mul_left w lt
        simp only [Nat.mul_succ] at a
        omega
      simp only [ite_eq_left low,ih.2 i lt]
    | inr ge =>
      have e : i = k := by omega
      have high : ¬ w*k+(w-1) < w*k := by omega
      simp only [e,ite_eq_right high,Nat.add_sub_cancel_left]
      cases p k <;> simp only [Bool.false_eq_true,ite_false,ite_true,full]
      refine Nat.testBit_lt_two_pow (Nat.two_pow_pos _)

def topBit (v : Vec) (i : Nat) := v.toNat.testBit (8*i+7)

theorem compareBit (op : VRel) (v u : Vec) (i : Nat) (h : i < 16) :
    topBit (vrel op v u) i = vrelLane op (lane v i) (lane u i) := by
  have a := packing 8 (fun j => vrelLane op (lane v j) (lane u j)) 16 (by decide) rfl
  have eq : (vrel op v u).toNat = packed 8 (fun j => vrelLane op (lane v j) (lane u j)) 16 :=
    Nat.mod_eq_of_lt a.1
  simp only [topBit,eq]
  refine a.2 i h

theorem byteHigh : ∀ x : Fin 256, decide (x.val ≥ 128) = x.val.testBit 7 := by decide +kernel

theorem highBit (v : Vec) (i : Nat) : decide (lane v i ≥ 128) = topBit v i := by
  refine Eq.trans (byteHigh ⟨lane v i,Nat.mod_lt _ (by decide : 0 < 256)⟩) ?_
  have eq : lane v i = v.toNat / 2^(8*i) % 2^8 := rfl
  simp only [eq,Nat.testBit_mod_two_pow,topBit,Nat.add_comm (8*i) 7,Nat.testBit_add]
  refine rfl

def flags (v : Vec) :=
  (vrel .ltU v spaces ||| vrel .eq v quotes) ||| (vrel .eq v slashes ||| vrel .eq v eds)
def mask (v : Vec) := vbitmask (flags v)
def special (c : Nat) := (decide (c < 32) || decide (c = 34)) || (decide (c = 92) || decide (c = 237))

theorem constants : ∀ i : Fin 16, lane spaces i.val = 32 ∧ lane quotes i.val = 34 ∧
    lane slashes i.val = 92 ∧ lane eds i.val = 237 := by decide +kernel

theorem flagBit (v : Vec) (i : Nat) (h : i < 16) :
    decide (lane (flags v) i ≥ 128) = special (lane v i) := by
  have join : ∀ a b : Vec, topBit (a ||| b) i = (topBit a i || topBit b i) := by
    refine fun a b => ?_
    simp only [topBit,BitVec.toNat_or,Nat.testBit_or]
  have ⟨a,b,c,d⟩ : lane spaces i = 32 ∧ lane quotes i = 34 ∧ lane slashes i = 92 ∧
      lane eds i = 237 := constants ⟨i,h⟩
  refine Eq.trans (highBit (flags v) i) ?_
  simp only [flags,join,compareBit _ _ _ i h,a,b,c,d]
  refine rfl

theorem maskBits (v : Vec) : (mask v).toNat < 65536 ∧
    ∀ i, i < 16 → (mask v).toNat.testBit i = special (lane v i) := by
  have a := packing 1 (fun j => decide (lane (flags v) j ≥ 128)) 16 (by decide) rfl
  have eq : (mask v).toNat = packed 1 (fun j => decide (lane (flags v) j ≥ 128)) 16 := by
    have b : packed 1 (fun j => decide (lane (flags v) j ≥ 128)) 16 < 2^32 :=
      Nat.lt_trans a.1 (by decide)
    have one : 2^1-1 = 1 := rfl
    simp only [mask,vbitmask,BitVec.toNat_ofNat,packed,one,Nat.one_mul,decide_eq_true_eq] at b ⊢
    refine Nat.mod_eq_of_lt b
  simp only [eq]
  refine ⟨a.1, fun i h => ?_⟩
  have bit := a.2 i h
  simp only [Nat.one_mul,Nat.sub_self,Nat.add_zero] at bit
  refine Eq.trans bit (flagBit v i h)

theorem trailing (fuel n : Nat) (nz : n ≠ 0) (fit : n < 2^fuel) :
    n.testBit (ctzNat fuel n) = true ∧ ∀ i, i < ctzNat fuel n → n.testBit i = false := by
  refine Nat.rec (motive := fun k => ∀ x : Nat, x ≠ 0 → x < 2^k →
    x.testBit (ctzNat k x) = true ∧ ∀ i, i < ctzNat k x → x.testBit i = false)
    (fun x h lt => by simp only [Nat.pow_zero] at lt; omega) ?_ fuel n nz fit
  refine fun k ih x ne lt => ?_
  cases Decidable.em (x % 2 = 1) with
  | inl odd =>
    simp only [ctzNat,ite_eq_left odd,Nat.testBit_zero,decide_eq_true odd]
    refine ⟨True.intro,fun i h => ?_⟩
    omega
  | inr even =>
    simp only [Nat.pow_succ] at lt
    have ⟨bit,low⟩ := ih (x/2) (by omega) (by omega)
    simp only [ctzNat,ite_eq_right even,Nat.testBit_succ,bit]
    refine ⟨True.intro,fun i h => ?_⟩
    cases i with
    | zero => simp only [Nat.testBit_zero,decide_eq_false even]
    | succ j => simp only [Nat.testBit_succ,low j (by omega)]

def advanceBy (v : Vec) : Word := if mask v = 0 then 16 else iun .ctz (mask v)

theorem earliest (v : Vec) :
    (advanceBy v).toNat ≤ 16 ∧
    (∀ j, j < (advanceBy v).toNat → special (lane v j) = false) ∧
    ((advanceBy v).toNat < 16 → special (lane v (advanceBy v).toNat) = true) := by
  have ⟨fit,bits⟩ := maskBits v
  cases Decidable.em (mask v = 0) with
  | inl z =>
    have a : (advanceBy v).toNat = 16 := by simp only [advanceBy,ite_eq_left z]; refine rfl
    simp only [a]
    refine ⟨Nat.le_refl _,fun j h => ?_,fun h => ?_⟩
    · refine Eq.trans (bits j h).symm (Nat.testBit_lt_two_pow ?_)
      simp only [z]
      refine Nat.two_pow_pos _
    · omega
  | inr nz =>
    have ne : (mask v).toNat ≠ 0 := by
      refine fun e => ?_
      refine nz (BitVec.eq_of_toNat_eq e)
    have ⟨one,low⟩ := trailing 32 _ ne (mask v).isLt
    have lt : ctzNat 32 (mask v).toNat < 16 := by
      cases Decidable.em (ctzNat 32 (mask v).toNat < 16) with
      | inl h => refine h
      | inr h =>
        have b := Nat.testBit_lt_two_pow (Nat.lt_of_lt_of_le fit
          (Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_of_not_gt h)))
        simp only [one] at b
        cases b
    have a : (advanceBy v).toNat = ctzNat 32 (mask v).toNat := by
      simp only [advanceBy,ite_eq_right nz,iun,ictz,ite_eq_right ne,BitVec.toNat_ofNat]
      omega
    simp only [a]
    refine ⟨Nat.le_of_lt lt,fun j h => ?_,fun _ => ?_⟩
    · refine Eq.trans (bits j (by omega)).symm (low j h)
    · refine Eq.trans (bits _ lt).symm one

def masked (t : Tail) (m : Word) : Tail := (t.1,t.2.1,t.2.2.1,t.2.2.2.1,t.2.2.2.2.1,m)
def scanCost (v : Vec) := if mask v = 0 then 30 else 32
def scanned (s : State) (dst src stop : Word) (t : Tail) (v : Vec) :=
  if mask v = 0 then loopState s (dst+16) (src+16) stop (masked t 0) v 15
  else loopState s (dst+advanceBy v) (src+advanceBy v) stop (masked t (advanceBy v)) v 69

theorem scanPath (s : State) (dst src stop : Word) (t : Tail) (v : Vec) :
    Steps encoder (scanCost v) (loopState s dst src stop t v 27 fastLabels)
      (scanned s dst src stop t v) := by
  have a : Steps scan 19 (loopState s dst src stop t v 27 fastLabels)
      (loopState s dst src stop (masked t (mask v)) v 46 fastLabels
        [.i32 (boolI32 (decide (mask v = 0)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [scanBinding]
  cases Decidable.em (mask v = 0) with
  | inl z =>
    simp only [z,decide_true] at a
    have b : Steps scan 11 (loopState s dst src stop (masked t 0) v 46 fastLabels [.i32 1])
        (loopState s (dst+16) (src+16) stop (masked t 0) v 15) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [scanCost,scanned,ite_eq_left z]
    refine chain a b
  | inr nz =>
    simp only [decide_eq_false nz] at a
    have b : Steps scan 13 (loopState s dst src stop (masked t (mask v)) v 46 fastLabels [.i32 0])
        (loopState s (dst+iun .ctz (mask v)) (src+iun .ctz (mask v)) stop
          (masked t (iun .ctz (mask v))) v 69) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [scanCost,scanned,advanceBy,ite_eq_right nz]
    refine chain a b

end Quote
