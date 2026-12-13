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
def formatter := Resume.code ⟨[],[{ hexFn with body := hexBody },text,fn],65536⟩ unused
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

end Quote
