-- status: UNRATIFIED
/-! # The laws of `flight:number` (draft, 2026-12-11)

The number cell writes one number value as React's encoder does: `numberText bits` (`_flight.ilk.lean`).

Sources, rank 1 (React's own encoder at bd1b10d8): `ReactFlightServer.js` `serializeNumber` turns -0, NaN, Infinity and
-Infinity into the strings `$-0`, `$NaN`, `$Infinity`, `$-Infinity` and leaves every other number a number, which
`JSON.stringify` writes with ECMA-262 Number::toString(x, 10) (SerializeJSONProperty: "If value is a Number ... if
value is finite, return ! ToString(value)"). Number::toString's step 5 allows any shortest digit string; V8 follows the
spec's NOTE 2 (closest to the value, then even), which is the rule here, and conform checks it against Node 26 (V8). -/

open IlkLean.Linux Flight

/-! ## Shape, for the cell -/

/-- Functional law: the bytes the cell writes for the binary64 `bits` are `numberText bits`. HOOK (task-flight-a64):
binds `bits` to the argument register and `out` to the buffer's bytes after the run. -/
def Functional (bits : Nat) (out : Bytes) : Prop := out = numberText bits

/-! ## ECMA-262's rule, stated as a rule (not yet proved equal to `shortest`)

For `x = m · 2^e > 0`: `k` digits `s` (`10^(k-1) ≤ s < 10^k`) and `n` such that `s · 10^(n-k)` rounds to `x`, `k` as
small as possible; among those, `s · 10^(n-k)` closest to `x`, and on a tie the even `s`. -/
def IsShortest (m : Nat) (e : Int) (s : Nat) (n : Int) : Prop :=
  let k := ndigits s
  0 < s ∧ roundsTo m e s (n - k) = true ∧
  (∀ s' : Nat, ∀ n' : Int, 0 < s' → ndigits s' < k → roundsTo m e s' (n' - ndigits s') = false) ∧
  (∀ s' : Nat, ndigits s' = k → roundsTo m e s' (n - k) = true →
    dist s (n - k) (m * pow2 e) (pow2 (-e)) < dist s' (n - k) (m * pow2 e) (pow2 (-e)) ∨
    (dist s (n - k) (m * pow2 e) (pow2 (-e)) = dist s' (n - k) (m * pow2 e) (pow2 (-e)) ∧ s % 2 = 0) ∨ s' = s)

/-- The search `shortest` meets the rule, for one finite nonzero double. Wanted for every `bits`; tested (conform, and
xcheck against an independent shortest-digits algorithm), not proved (README). -/
def ShortestRule (bits : Nat) : Prop :=
  bits < 2 ^ 64 → expOf bits < 2047 → mantOf bits ≠ 0 →
    IsShortest (mantOf bits) (exp2Of bits) (shortest (mantOf bits) (exp2Of bits)).1
      (shortest (mantOf bits) (exp2Of bits)).2

/-- The digits name `x`: they round back to it. Wanted for every `bits`; tested, not proved. -/
def ShortestRounds (bits : Nat) : Prop :=
  bits < 2 ^ 64 → expOf bits < 2047 → mantOf bits ≠ 0 →
    roundsTo (mantOf bits) (exp2Of bits) (shortest (mantOf bits) (exp2Of bits)).1
      ((shortest (mantOf bits) (exp2Of bits)).2 - ndigits (shortest (mantOf bits) (exp2Of bits)).1) = true

/-! ## Worked examples (the bytes React writes; conform shows the reference equal to React on each) -/

/-- Exponent rules, boundaries and the four specials. -/
def ex_numbers : Prop :=
  -- 0.1
  numberText 0x3FB999999999999A = ascii "0.1" ∧
  -- -0.1
  numberText 0xBFB999999999999A = ascii "-0.1" ∧
  -- 1/3
  numberText 0x3FD5555555555555 = ascii "0.3333333333333333" ∧
  -- 123.456
  numberText 0x405EDD2F1A9FBE77 = ascii "123.456" ∧
  -- 0.1 + 0.2
  numberText 0x3FD3333333333334 = ascii "0.30000000000000004" ∧
  -- 1e21: the first exponent form
  numberText 0x444B1AE4D6E2EF50 = ascii "1e+21" ∧
  -- the double below 1e21: still 21 digits
  numberText 0x444B1AE4D6E2EF4F = ascii "999999999999999900000" ∧
  -- 1e-7: exponent form
  numberText 0x3E7AD7F29ABCAF48 = ascii "1e-7" ∧
  -- 1e-6: the last 0.0... form
  numberText 0x3EB0C6F7A0B5ED8D = ascii "0.000001" ∧
  -- 1.5e-7
  numberText 0x3E8421F5F40D8376 = ascii "1.5e-7" ∧
  -- 123e-20
  numberText 0x3C36B082C2148B8E = ascii "1.23e-18" ∧
  -- the least subnormal
  numberText 0x0000000000000001 = ascii "5e-324" ∧
  -- the greatest double
  numberText 0x7FEFFFFFFFFFFFFF = ascii "1.7976931348623157e+308" ∧
  -- the least normal
  numberText 0x0010000000000000 = ascii "2.2250738585072014e-308" ∧
  -- the greatest subnormal
  numberText 0x000FFFFFFFFFFFFF = ascii "2.225073858507201e-308" ∧
  -- 2^53 (asymmetric interval)
  numberText 0x4340000000000000 = ascii "9007199254740992" ∧
  -- 2^53 + 2
  numberText 0x4340000000000001 = ascii "9007199254740994" ∧
  -- 1e23 (not exactly representable)
  numberText 0x44B52D02C7E14AF6 = ascii "1e+23" ∧
  -- 2^-1000 (asymmetric interval)
  numberText 0x0170000000000000 = ascii "9.332636185032189e-302" ∧
  -- 1e16
  numberText 0x4341C37937E08000 = ascii "10000000000000000" ∧
  -- 100
  numberText 0x4059000000000000 = ascii "100" ∧
  -- -1
  numberText 0xBFF0000000000000 = ascii "-1" ∧
  -- 1e20
  numberText 0x4415AF1D78B58C40 = ascii "100000000000000000000" ∧
  -- 2^1023 (asymmetric interval)
  numberText 0x7FE0000000000000 = ascii "8.98846567431158e+307" ∧
  -- 5e-310 (subnormal)
  numberText 0x00005C0AB9347ED7 = ascii "5e-310" ∧
  -- +0
  numberText 0x0000000000000000 = ascii "0" ∧
  -- -0
  numberText 0x8000000000000000 = ascii "\"$-0\"" ∧
  -- NaN
  numberText 0x7FF8000000000000 = ascii "\"$NaN\"" ∧
  -- NaN with sign and another payload
  numberText 0xFFF0000000000001 = ascii "\"$NaN\"" ∧
  -- Infinity
  numberText 0x7FF0000000000000 = ascii "\"$Infinity\"" ∧
  -- -Infinity
  numberText 0xFFF0000000000000 = ascii "\"$-Infinity\""
