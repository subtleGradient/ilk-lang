namespace Decimal
open IlkLean.Wasm Lit Flat

def lo32 (x : Bits) := x &&& 0xffffffff
def hi32 (x : Bits) := x >>> 32
def limbs (a b : Bits) :=
  let u := lo32 a * hi32 b
  let v := hi32 a * lo32 b
  hi32 a * hi32 b + (hi32 u + hi32 v) + hi32 (hi32 (lo32 a * lo32 b) + (lo32 u + lo32 v))

def mulFrame (a b : Bits) (n : Nat) : Frame :=
  ⟨11,0,[.i64 a,.i64 b] ++ List.replicate 6 (.i64 0),[],n,1⟩

theorem mulRun (s : State) (caller : Frame) (a b : Bits) (t : Option Bits) :
    let s := { s with stack := t.toList.map Val.i64 }
    Steps code 52 { s with frames := mulFrame a b s.stack.length :: caller :: s.frames }
      { s with frames := caller :: s.frames,stack := .i64 (limbs a b) :: s.stack } := by
  cases t <;> refine Flat.quiet _ _ _ _ ?_ <;> refine fun f log => ?_ <;> refine rfl

theorem expand (a b : Nat) :
    a*b = a%2^32*(b%2^32) + 2^32*(a%2^32*(b/2^32)) +
      (2^32*(a/2^32*(b%2^32)) + 2^32*(2^32*(a/2^32*(b/2^32)))) := by
  have eq := congr (congrArg (fun x y : Nat => x*y) (Nat.mod_add_div a (2^32)).symm) (Nat.mod_add_div b (2^32)).symm
  simp only [Nat.add_mul,Nat.mul_add,Nat.mul_assoc,Nat.mul_left_comm (a%2^32) (2^32),
    Nat.mul_left_comm (a/2^32) (2^32)] at eq
  omega

theorem lowNat (x : Bits) : (lo32 x).toNat = x.toNat%2^32 := mask x _ 32 rfl (by decide +kernel)
theorem highNat (x : Bits) : (hi32 x).toNat = x.toNat/2^32 := by
  simp only [hi32,BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow]

theorem limbMul (x y : Bits) (hx : x.toNat < 2^32) (hy : y.toNat < 2^32) :
    (x*y).toNat = x.toNat*y.toNat := by
  refine Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_lt_of_lt hx hy) (by decide : 2^32*2^32 ≤ 2^64))

theorem carry (ll lh hl hh ab : Nat) (eq : ab = ll + 2^32*lh + (2^32*hl + 2^32*(2^32*hh)))
    (small : ll < 2^64) (cap : ab < 2^64*2^64) :
    (hh + (lh/2^32 + hl/2^32)%2^64)%2^64 + (ll/2^32 + (lh%2^32 + hl%2^32)%2^64)%2^64/2^32 = ab/2^64 := by
  have mid : (lh%2^32 + hl%2^32)%2^64 = lh%2^32 + hl%2^32 := Nat.mod_eq_of_lt (by omega)
  have mid2 : (ll/2^32 + (lh%2^32 + hl%2^32))%2^64 = ll/2^32 + (lh%2^32 + hl%2^32) := Nat.mod_eq_of_lt (by omega)
  simp only [mid,mid2,Nat.add_mod_mod,Nat.mod_eq_of_lt (by omega : hh+(lh/2^32+hl/2^32) < 2^64)]
  omega

theorem mulExact (a b : Bits) : (limbs a b).toNat = a.toNat*b.toNat/2^64 := by
  have bounds : ∀ x : Bits, (lo32 x).toNat < 2^32 ∧ (hi32 x).toNat < 2^32 := by
    refine fun x => ?_; simp only [lowNat,highNat]; have lt := x.isLt; and_intros <;> omega
  have eq := expand a.toNat b.toNat
  have cap := Nat.mul_lt_mul_of_lt_of_lt a.isLt b.isLt
  have ll := limbMul _ _ (bounds a).1 (bounds b).1
  have lh := limbMul _ _ (bounds a).1 (bounds b).2
  have hl := limbMul _ _ (bounds a).2 (bounds b).1
  have hh := limbMul _ _ (bounds a).2 (bounds b).2
  have small := (lo32 a * lo32 b).isLt
  simp only [limbs,highNat,lowNat,BitVec.toNat_add,lh,hl,ll,hh] at small ⊢
  simp only [carry _ _ _ _ _ eq small cap,Nat.mod_eq_of_lt (by omega : a.toNat*b.toNat/2^64 < 2^64)]

def zword (a b c : Bits) := ((a*c) >>> 1) + limbs b c
def rounded (a b c : Bits) :=
  let z := zword a b c
  (limbs a c + (z >>> 63)) ||| (((z &&& 0x7fffffffffffffff) + 0x7fffffffffffffff) >>> 63)

def rf (a b c z : Bits) (pc : Nat) : Frame := ⟨12,pc,[.i64 a,.i64 b,.i64 c,.i64 z],[],0,1⟩

theorem roundBit (s : State) (a b c z x y : Bits) :
    step code { s with frames := rf a b c z 24 :: s.frames,stack := [.i64 y,.i64 x] } =
      Outcome.next { s with frames := rf a b c z 25 :: s.frames,stack := [.i64 (x ||| y)] } [] := by
  refine rfl

theorem ropRun (s : State) (caller : Frame) (a b c : Bits) :
    Steps code 130 { s with frames := rf a b c 0 0 :: caller :: s.frames,stack := [] }
      { s with frames := caller :: s.frames,stack := [.i64 (rounded a b c)] } := by
  have m := mulRun { s with frames := caller :: s.frames } (rf a b c 0 8) b c (some ((a*c) >>> 1))
  have n := mulRun { s with frames := caller :: s.frames } (rf a b c (zword a b c) 13) a c none
  refine chain (chain (chain (chain (Flat.quiet _ 8 _ _ ?_) m) (Flat.quiet _ 5 _ _ ?_)) n) (Flat.quiet _ 13 _ _ ?_) <;>
    refine fun f log => ?_ <;> refine rfl

-- The sticky test sees bits 64..126, not all 127 discarded bits.
def product (a b c : Bits) := (2^63*a.toNat + b.toNat)*c.toNat
def odd (p : Nat) := p/2^127 ||| (if p/2^64%2^63 = 0 then 0 else 1)

theorem middle (x y p z : Nat) (even : x%2 = 0) (prod : p = 2^63*x+y)
    (eq : z = x%2^64/2+y/2^64) : p/2^64 = 2^63*(x/2^64)+z := by omega

theorem stickyAux (z k : Bits) (value : k.toNat = 2^63-1) :
    ((((z &&& k) + k) >>> 63) : Bits).toNat =
    if z.toNat%2^63 = 0 then 0 else 1 := by
  have low := mask z k 63 value (by decide +kernel)
  simp only [BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow,BitVec.toNat_add,low,value]
  cases Decidable.em (z.toNat%2^63 = 0) with
  | inl h => simp only [ite_eq_left h]; omega
  | inr h => simp only [ite_eq_right h]; omega

theorem ropExact (a b c : Bits) (ha : a.toNat < 2^63) (hb : b.toNat < 2^63) (even : c.toNat%2 = 0) :
    (rounded a b c).toNat = odd (product a b c) := by
  have ac := Nat.mul_lt_mul_of_lt_of_lt ha c.isLt
  have bc := Nat.mul_lt_mul_of_lt_of_lt hb c.isLt
  have z : (zword a b c).toNat = a.toNat*c.toNat%2^64/2 + b.toNat*c.toNat/2^64 := by
    simp only [zword,BitVec.toNat_add,mulExact,BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow,BitVec.toNat_mul]; omega
  have prod : product a b c = 2^63*(a.toNat*c.toNat) + b.toNat*c.toNat := by
    simp only [product,Nat.add_mul,Nat.mul_assoc]
  have e : a.toNat*c.toNat%2 = 0 := by simp only [Nat.mul_mod _ c.toNat 2,even,Nat.mul_zero,Nat.zero_mod]
  have mid := middle _ _ _ _ e prod z
  have hi : (limbs a c + (zword a b c >>> 63)).toNat = product a b c / 2^127 := by
    simp only [BitVec.toNat_add,mulExact,BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow]; omega
  have rem : product a b c/2^64%2^63 = (zword a b c).toNat%2^63 := by omega
  simp only [rounded,BitVec.toNat_or,hi,stickyAux _ 0x7fffffffffffffff rfl,odd,rem]

end Decimal
