namespace Decimal
open IlkLean.Wasm Lit Flat

def scaleK (q : Word) (narrow : Bool) : Word :=
  let t := q.signExtend 64 * (661971961083 : Bits)
  ((if narrow then t - 274743187321 else t).sshiftRight 41).setWidth 32

def scaleH (q k : Word) := q + 2 + (((0-k).signExtend 64 * (913124641741 : Bits)).sshiftRight 38).setWidth 32
def addrG (k : Word) := 1024 + ((k + 324) <<< 4)
def g1 (m : Mem) (k : Word) := wide (readBytes m (addrG k).toNat 8)
def g0 (m : Mem) (k : Word) := wide (readBytes m ((addrG k).toNat+8) 8)
def factor (m : Mem) (k : Word) := 2^63*(g1 m k).toNat + (g0 m k).toNat

def numerator (q k : Int) := Flight.pow10 (-k) * Flight.pow2 q
def denominator (q k : Int) := Flight.pow10 k * Flight.pow2 (-q)

-- Cross products check both the decimal bin and the upward table error.
def validScale (m : Mem) (e : Int) (narrow : Bool) : Bool :=
  let q := BitVec.ofInt 32 e
  let k := scaleK q narrow
  let h := (scaleH q k).toNat
  let n := numerator e k.toInt
  let d := denominator e k.toInt
  let x := if narrow then 3*n else 4*n
  decide (-324 ≤ k.toInt ∧ k.toInt ≤ 292 ∧ 4*d ≤ x ∧ x < 40*d ∧ 1 ≤ h ∧ h ≤ 5 ∧
    (addrG k).toNat = 1024+16*(k.toInt+324).toNat ∧ (g1 m k).toNat < 2^63 ∧ (g0 m k).toNat < 2^63 ∧
    2^125 ≤ factor m k ∧ factor m k < 2^126 ∧
    n*2^127 < factor m k*2^h*d ∧ factor m k*2^h*d ≤ n*2^127+2^h*d)

theorem scales : ∀ j : Fin 2046, ∀ b : Bool, validScale mem (j.val-1074 : Int) b = true := by decide +kernel

end Decimal
