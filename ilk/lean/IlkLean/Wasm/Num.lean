-- ILK's WebAssembly model: the numeric operators of the admitted instructions (4.3, "Numerics"). Definitions only;
-- core Lean only. Integers are BitVec; floating-point values are their bits, and the four float operators the model
-- has are written on the bits (sign, exponent, fraction), so no float library enters the trusted base.
import IlkLean.Wasm.Syntax

namespace IlkLean.Wasm

def Width.bits : Width → Nat
  | .w32 => 32
  | .w64 => 64

-- The number of trailing zero bits of n, looking at most `fuel` bits.
def ctzNat : Nat → Nat → Nat
  | 0, _ => 0
  | fuel + 1, n => if n % 2 = 1 then 0 else ctzNat fuel (n / 2) + 1

-- The number of one bits among the low `fuel` bits of n.
def popNat : Nat → Nat → Nat
  | 0, _ => 0
  | fuel + 1, n => n % 2 + popNat fuel (n / 2)

-- iclz, ictz, ipopcnt (4.3.2) of an N-bit integer given as a natural number below 2^N.
def iclz (w n : Nat) : Nat := if n = 0 then w else w - 1 - Nat.log2 n
def ictz (w n : Nat) : Nat := if n = 0 then w else ctzNat w n
def ipopcnt (w n : Nat) : Nat := popNat w n

def iun {w : Nat} (op : IUn) (x : BitVec w) : BitVec w :=
  match op with
  | .clz => BitVec.ofNat w (iclz w x.toNat)
  | .ctz => BitVec.ofNat w (ictz w x.toNat)
  | .popcnt => BitVec.ofNat w (ipopcnt w x.toNat)

-- ibinop (4.3.2): `none` is a trap (div_u by zero). Shift counts are taken modulo N.
def ibin {w : Nat} (op : IBin) (x y : BitVec w) : Option (BitVec w) :=
  match op with
  | .add => some (x + y)
  | .sub => some (x - y)
  | .mul => some (x * y)
  | .divU => if y = 0 then none else some (BitVec.ofNat w (x.toNat / y.toNat))
  | .and => some (x &&& y)
  | .or => some (x ||| y)
  | .shl => some (x <<< (y.toNat % w))
  | .shrU => some (x >>> (y.toNat % w))
  | .shrS => some (x.sshiftRight (y.toNat % w))

-- irelop (4.3.2), as a truth value; the instruction pushes it as an i32 0 or 1.
def irel {w : Nat} (op : IRel) (x y : BitVec w) : Bool :=
  match op with
  | .eq => decide (x = y)
  | .ne => decide (x ≠ y)
  | .ltS => decide (x.toInt < y.toInt)
  | .ltU => decide (x.toNat < y.toNat)
  | .gtS => decide (x.toInt > y.toInt)
  | .gtU => decide (x.toNat > y.toNat)
  | .leS => decide (x.toInt ≤ y.toInt)
  | .leU => decide (x.toNat ≤ y.toNat)
  | .geS => decide (x.toInt ≥ y.toInt)
  | .geU => decide (x.toNat ≥ y.toNat)

def boolI32 (b : Bool) : BitVec 32 := if b then 1 else 0

-- ---------------------------------------------------------------------------------------------- binary64 on bits
def f64Sign (b : BitVec 64) : Bool := b.toNat ≥ 2 ^ 63
def f64Exp (b : BitVec 64) : Nat := b.toNat / 2 ^ 52 % 2 ^ 11
def f64Frac (b : BitVec 64) : Nat := b.toNat % 2 ^ 52
def f64IsNaN (b : BitVec 64) : Bool := f64Exp b = 2047 && f64Frac b ≠ 0
def f64Mag (b : BitVec 64) : Nat := b.toNat % 2 ^ 63

-- The order of non-NaN values as integers: magnitude bits for +, their negation for -, so -0 and +0 are both 0.
def f64Key (b : BitVec 64) : Int := if f64Sign b then -(f64Mag b : Int) else f64Mag b

-- feq and flt (4.3.3): false when either is a NaN; -0 = +0.
def f64Eq (a b : BitVec 64) : Bool := !(f64IsNaN a) && !(f64IsNaN b) && decide (f64Key a = f64Key b)
def f64Lt (a b : BitVec 64) : Bool := !(f64IsNaN a) && !(f64IsNaN b) && decide (f64Key a < f64Key b)

-- ftrunc (4.3.3): toward zero. A NaN result is nondeterministic in the spec (a canonical NaN for a canonical input,
-- else any arithmetic NaN, 4.3.3 "NaN propagation"); the model gives the input with its quiet bit set, which is in
-- that set. Proofs that read a NaN's payload after f64.trunc would hold only for engines that choose as the model.
def f64Trunc (b : BitVec 64) : BitVec 64 :=
  let e := f64Exp b
  if f64IsNaN b then b ||| BitVec.ofNat 64 (2 ^ 51)
  else if e < 1023 then BitVec.ofNat 64 (if f64Sign b then 2 ^ 63 else 0)     -- |x| < 1: a zero of x's sign
  else if e ≥ 1075 then b                                                    -- already an integer, or infinite
  else BitVec.ofNat 64 (b.toNat / 2 ^ (1075 - e) * 2 ^ (1075 - e))           -- clear the fraction's low 1075 - e bits

-- trunc_u to 64 bits (4.3.4): `none` traps (NaN, an infinity, or a value whose integer part is not in [0, 2^64)).
def f64TruncU64 (b : BitVec 64) : Option (BitVec 64) :=
  let e := f64Exp b
  if f64IsNaN b || e = 2047 then none
  else if e < 1023 then some 0                                     -- |x| < 1, either sign: the integer part is 0
  else if f64Sign b then none                                      -- x <= -1
  else if e ≥ 1087 then none                                       -- x >= 2^64
  else
    let m := f64Frac b + 2 ^ 52                                    -- e >= 1023: a normal number, m 2^(e-1075)
    some (BitVec.ofNat 64 (if e ≥ 1075 then m * 2 ^ (e - 1075) else m / 2 ^ (1075 - e)))

-- ---------------------------------------------------------------------------------------------- i8x16 on v128
def lane (v : BitVec 128) (i : Nat) : Nat := v.toNat / 2 ^ (8 * i) % 256

def laneS (x : Nat) : Int := if x ≥ 128 then (x : Int) - 256 else x

def vrelLane (op : VRel) (x y : Nat) : Bool :=
  match op with
  | .eq => decide (x = y)
  | .ltS => decide (laneS x < laneS y)
  | .ltU => decide (x < y)
  | .geU => decide (x ≥ y)

-- The sum over lanes 0..k-1 of f i.
def laneSum (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => laneSum f k + f k

-- vrelop (4.3.5): each lane all ones where the relation holds, else zero.
def vrel (op : VRel) (a b : BitVec 128) : BitVec 128 :=
  BitVec.ofNat 128 (laneSum (fun i => if vrelLane op (lane a i) (lane b i) then 255 * 2 ^ (8 * i) else 0) 16)

-- bitmask (4.4.3.9): bit i is the top bit of lane i.
def vbitmask (v : BitVec 128) : BitVec 32 :=
  BitVec.ofNat 32 (laneSum (fun i => if lane v i ≥ 128 then 2 ^ i else 0) 16)

end IlkLean.Wasm
