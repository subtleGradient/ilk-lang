/-! # `flight`: the definitions every law of the package uses (draft, 2026-12-11)

`flight` encodes a value as React Flight rows, byte for byte what React's own encoder writes
(`repos/react` at bd1b10d8, `packages/react-server/src/ReactFlightServer.js`; the README says which function each
definition follows). The value arrives as an **arena**: bytes a host wrote, never JavaScript objects.

This file only defines. The laws are in `number`, `string` and `encode` (`*.ilk.lean` beside it). Numbers are `Nat`
or `Int`, bytes `UInt8`; tags are numbers with names, because a package defines no new types (ilk/lean/SUBSET.md).
Every recursion is structural on a `fuel` argument, so the kernel can evaluate the worked examples. -/

namespace Flight
open IlkLean.Linux

/-! ## Small byte helpers -/

def byteAt (a : Bytes) (i : Nat) : Nat := (a.getD i 0).toNat

/-- `w` bytes at `i`, little-endian. -/
def le (a : Bytes) (i : Nat) : Nat → Nat
  | 0 => 0
  | w + 1 => byteAt a i + 256 * le a (i + 1) w

def u32 (a : Bytes) (i : Nat) : Nat := le a i 4
def u64 (a : Bytes) (i : Nat) : Nat := le a i 8

def concatMap (f : Nat → Bytes) : List Nat → Bytes
  | [] => []
  | x :: xs => f x ++ concatMap f xs

def zeros : Nat → Bytes
  | 0 => []
  | n + 1 => 48 :: zeros n

/-- The decimal digits of `n`, most significant first; `fuel` digits at most (400 cover every value here). -/
def decAux : Nat → Nat → Bytes
  | 0, _ => []
  | fuel + 1, n => if n < 10 then [(48 + n).toUInt8] else decAux fuel (n / 10) ++ [(48 + n % 10).toUInt8]

def dec (n : Nat) : Bytes := decAux 400 n

def hexDigit (d : Nat) : UInt8 := (if d < 10 then 48 + d else 87 + d).toUInt8

def hexAux : Nat → Nat → Bytes
  | 0, _ => []
  | fuel + 1, n => if n < 16 then [hexDigit n] else hexAux fuel (n / 16) ++ [hexDigit (n % 16)]

/-- `n` in lowercase hex without leading zeros: JavaScript's `n.toString(16)`, which React uses for row ids and text
lengths (`serializeByValueID`, `emitTextChunk`). -/
def hex (n : Nat) : Bytes := hexAux 16 n

/-! ## The arena (README "The input arena")

Little-endian. A 16-byte header (`magic`, node count `N`, heap bytes `H`, 0), `N` node records of 16 bytes in
pre-order (`u8 tag, u8 0, u16 0, u32 a, u64 b`), then `H` heap bytes holding strings in WTF-8. -/

def magic : Nat := 0x31544c46
def nodeCount (a : Bytes) : Nat := u32 a 4
def heapBytes (a : Bytes) : Nat := u32 a 8
def heapBase (a : Bytes) : Nat := 16 + 16 * nodeCount a
def tagOf (a : Bytes) (i : Nat) : Nat := byteAt a (16 + 16 * i)
def padOf (a : Bytes) (i : Nat) : Nat := le a (16 + 16 * i + 1) 3
def fieldA (a : Bytes) (i : Nat) : Nat := u32 a (16 + 16 * i + 4)
def fieldB (a : Bytes) (i : Nat) : Nat := u64 a (16 + 16 * i + 8)
/-- A string or key node's bytes: `a` bytes at heap offset `b`. -/
def strOf (a : Bytes) (i : Nat) : Bytes := (a.drop (heapBase a + fieldB a i)).take (fieldA a i)

def tNull : Nat := 0
def tFalse : Nat := 1
def tTrue : Nat := 2
def tNumber : Nat := 3   -- b: the IEEE-754 binary64 bits
def tString : Nat := 4   -- a: byte length, b: heap offset
def tArray : Nat := 5    -- a: item count; the items follow
def tObject : Nat := 6   -- a: member count; each member is a key node, then a value
def tUndefined : Nat := 7
def tKey : Nat := 8      -- a: byte length, b: heap offset; only as a member's first node

/-! ## Strings: WTF-8 in, JSON out

A JavaScript string is UTF-16 and may hold a lone surrogate. The arena holds it as WTF-8: UTF-8, where a surrogate
that is not part of a pair is written in the 3-byte form. -/

/-- The code points of WTF-8 bytes (lone surrogates included). Assumes `wtf8Ok`. -/
def points : Nat → Bytes → List Nat
  | 0, _ => []
  | _ + 1, [] => []
  | fuel + 1, c :: rest =>
    let c := c.toNat
    if c < 0x80 then c :: points fuel rest
    else if c < 0xE0 then
      (((c % 32) * 64) + (byteAt rest 0 % 64)) :: points fuel (rest.drop 1)
    else if c < 0xF0 then
      (((c % 16) * 4096) + (byteAt rest 0 % 64) * 64 + (byteAt rest 1 % 64)) :: points fuel (rest.drop 2)
    else
      (((c % 8) * 262144) + (byteAt rest 0 % 64) * 4096 + (byteAt rest 1 % 64) * 64 + (byteAt rest 2 % 64))
        :: points fuel (rest.drop 3)

def cps (b : Bytes) : List Nat := points b.length b

def isSurrogate (c : Nat) : Bool := 0xD800 ≤ c && c ≤ 0xDFFF
def isHigh (c : Nat) : Bool := 0xD800 ≤ c && c ≤ 0xDBFF
def isLow (c : Nat) : Bool := 0xDC00 ≤ c && c ≤ 0xDFFF

/-- UTF-8 (WTF-8) of one code point. -/
def utf8 (c : Nat) : Bytes :=
  if c < 0x80 then [c.toUInt8]
  else if c < 0x800 then [(0xC0 + c / 64).toUInt8, (0x80 + c % 64).toUInt8]
  else if c < 0x10000 then [(0xE0 + c / 4096).toUInt8, (0x80 + (c / 64) % 64).toUInt8, (0x80 + c % 64).toUInt8]
  else [(0xF0 + c / 262144).toUInt8, (0x80 + (c / 4096) % 64).toUInt8, (0x80 + (c / 64) % 64).toUInt8,
        (0x80 + c % 64).toUInt8]

/-- No high surrogate directly followed by a low one (WTF-8 writes that pair as one 4-byte code point). -/
def noSplitPair : List Nat → Bool
  | [] => true
  | [_] => true
  | x :: y :: rest => !(isHigh x && isLow y) && noSplitPair (y :: rest)

/-- Well-formed WTF-8: the bytes are exactly the shortest-form encoding of their code points, each at most 10FFFF, with
no split pair. (Re-encoding the decoded points gives the bytes back exactly when the input is shortest-form.) -/
def wtf8Ok (b : Bytes) : Bool :=
  let ps := cps b
  ps.all (fun c => c ≤ 0x10FFFF) && concatMap utf8 ps == b && noSplitPair ps

/-- JavaScript's `s.length`: UTF-16 code units. -/
def units (b : Bytes) : Nat := (cps b).foldl (fun n c => n + (if c ≥ 0x10000 then 2 else 1)) 0

/-- JavaScript's `s.isWellFormed()`: no lone surrogate. -/
def wellFormed (b : Bytes) : Bool := (cps b).all (fun c => !isSurrogate c)

/-- `\u` and four lowercase hex digits (ECMA-262 UnicodeEscape). -/
def uEscape (c : Nat) : Bytes := [92, 117, hexDigit (c / 4096 % 16), hexDigit (c / 256 % 16), hexDigit (c / 16 % 16),
  hexDigit (c % 16)]

/-- One code point as JSON.stringify's QuoteJSONString writes it (ECMA-262 §25.5.2.3, ES2019 well-formed stringify),
then as UTF-8 (React's `stringToChunk` is TextEncoder or Buffer's UTF-8). -/
def escapeCp (c : Nat) : Bytes :=
  if c = 0x08 then [92, 98] else if c = 0x09 then [92, 116] else if c = 0x0A then [92, 110]
  else if c = 0x0C then [92, 102] else if c = 0x0D then [92, 114]
  else if c = 0x22 then [92, 34] else if c = 0x5C then [92, 92]
  else if c < 0x20 then uEscape c
  else if isSurrogate c then uEscape c
  else utf8 c

def quote (b : Bytes) : Bytes := [34] ++ concatMap escapeCp (cps b) ++ [34]

/-- ReactFlightServer.js `renderModelDestructive`: `value.length >= 1024 && byteLengthOfChunk !== null` and
`isWellFormedString(value)` send a string as a text row. `byteLengthOfChunk` is set in every server build this law
is about (node, edge). -/
def textMin : Nat := 1024
def isTextRow (b : Bytes) : Bool := textMin ≤ units b && wellFormed b

/-! ## Numbers: ECMA-262 Number::toString, and React's four specials

`x = m · 2^e`, `m < 2^53`. Everything is exact integer arithmetic. -/

def fracOf (bits : Nat) : Nat := bits % 2 ^ 52
def expOf (bits : Nat) : Nat := bits / 2 ^ 52 % 2048
def signOf (bits : Nat) : Nat := bits / 2 ^ 63 % 2
def mantOf (bits : Nat) : Nat := if expOf bits = 0 then fracOf bits else fracOf bits + 2 ^ 52
def exp2Of (bits : Nat) : Int := (if expOf bits = 0 then (1 : Int) else (expOf bits : Int)) - 1075

def pow10 (p : Int) : Nat := 10 ^ p.toNat
def pow2 (p : Int) : Nat := 2 ^ p.toNat

/-- `s · 10^p` compared with `u · 2^sh`, both sides scaled to whole numbers. -/
def cmpScaled (s : Nat) (p : Int) (u : Nat) (sh : Int) : Ordering :=
  compare (s * pow10 p * pow2 (-sh)) (u * pow10 (-p) * pow2 sh)

/-- Rounding `s · 10^p` to binary64 (nearest, ties to even) gives `m · 2^e`. In units of `2^(e-2)` the value is `4m`
and the rounding interval is `(4m-2, 4m+2)`, or `(4m-1, 4m+2)` when `m = 2^52` above the subnormals (the next value
down is twice as close); the ends belong to it when `m` is even. -/
def roundsTo (m : Nat) (e : Int) (s : Nat) (p : Int) : Bool :=
  let hi := 4 * m + 2
  let lo := if m = 2 ^ 52 ∧ e > -1074 then 4 * m - 1 else 4 * m - 2
  let closed := m % 2 == 0
  let c1 := cmpScaled s p lo (e - 2)
  let c2 := cmpScaled s p hi (e - 2)
  (c1 == .gt || (closed && c1 == .eq)) && (c2 == .lt || (closed && c2 == .eq))

/-- Number of decimal digits of `n > 0`. -/
def ndigits (n : Nat) : Nat := (dec n).length

/-- `n0` with `10^(n0-1) ≤ x < 10^n0`, for `x = num / den > 0`. -/
def intDigitsAux : Nat → Nat → Nat → Int → Int
  | 0, _, _, n => n
  | fuel + 1, num, den, n => if num * 10 ^ (1 - n).toNat ≥ den then n else intDigitsAux fuel num den (n - 1)

def intDigits (num den : Nat) : Int :=
  if num ≥ den then (ndigits (num / den) : Int) else intDigitsAux 400 num den 0

/-- `|s · 10^p - num/den|`, scaled the same way for every `s` at one `p`. -/
def dist (s : Nat) (p : Int) (num den : Nat) : Nat :=
  let l := s * pow10 p * den
  let r := num * pow10 (-p)
  if l ≥ r then l - r else r - l

def stripZeros : Nat → Nat → Int → Nat × Int
  | 0, s, p => (s, p)
  | fuel + 1, s, p => if s % 10 = 0 ∧ s > 0 then stripZeros fuel (s / 10) (p + 1) else (s, p)

/-- Try `k` digits, `k = from ... 17`: the candidates `⌊x / 10^p⌋` and one more, `p = n0 - k`; the first `k` with a
candidate that rounds to `x` wins, and of two the closer, then the even. Returns `(s, n)`: the digits and the
decimal exponent of ECMA-262 Number::toString step 5. -/
def shortestAux (m : Nat) (e : Int) (num den : Nat) (n0 : Int) : Nat → Nat → Nat × Int
  | 0, _ => (0, 0)
  | fuel + 1, k =>
    let p : Int := n0 - k
    let fl := num * pow10 (-p) / (den * pow10 p)
    let ok1 := fl > 0 && roundsTo m e fl p
    let ok2 := roundsTo m e (fl + 1) p
    let pick : Option Nat :=
      if ok1 && ok2 then
        (let d1 := dist fl p num den; let d2 := dist (fl + 1) p num den
         if d2 < d1 || (d2 == d1 && (fl + 1) % 2 == 0) then some (fl + 1) else some fl)
      else if ok1 then some fl else if ok2 then some (fl + 1) else none
    match pick with
    | some s => let sp := stripZeros 20 s p; (sp.1, sp.2 + (ndigits sp.1 : Int))
    | none => shortestAux m e num den n0 fuel (k + 1)

def shortest (m : Nat) (e : Int) : Nat × Int :=
  let num := m * pow2 e
  let den := pow2 (-e)
  shortestAux m e num den (intDigits num den) 17 1

/-- ECMA-262 Number::toString(x) steps 6-10 for `x > 0` with digits `s` and exponent `n`, radix 10. -/
def toStringPos (s : Nat) (n : Int) : Bytes :=
  let d := dec s
  let k : Int := d.length
  if k ≤ n ∧ n ≤ 21 then d ++ zeros (n - k).toNat
  else if 0 < n ∧ n ≤ 21 then d.take n.toNat ++ [46] ++ d.drop n.toNat
  else if -6 < n ∧ n ≤ 0 then [48, 46] ++ zeros (-n).toNat ++ d
  else
    let ex := n - 1
    let es : Bytes := (if ex ≥ 0 then [43] else [45]) ++ dec ex.natAbs
    (if k = 1 then d else d.take 1 ++ [46] ++ d.drop 1) ++ [101] ++ es

/-- What React's encoder writes for a number with these bits. ReactFlightServer.js `serializeNumber`: a finite number
other than -0 stays a number, which `JSON.stringify` writes with Number::toString; -0, NaN (every payload), Infinity
and -Infinity become the strings `$-0`, `$NaN`, `$Infinity`, `$-Infinity`, written with their quotes. -/
def numberText (bits : Nat) : Bytes :=
  if expOf bits = 2047 then
    (if fracOf bits ≠ 0 then ascii "\"$NaN\"" else if signOf bits = 1 then ascii "\"$-Infinity\""
     else ascii "\"$Infinity\"")
  else if mantOf bits = 0 then (if signOf bits = 1 then ascii "\"$-0\"" else ascii "0")
  else
    let sn := shortest (mantOf bits) (exp2Of bits)
    (if signOf bits = 1 then [45] else []) ++ toStringPos sn.1 sn.2

/-! ## Well-formed arenas: the encoder's precondition -/

def maxDepth : Nat := 64

/-- A canonical array index (ECMA-262 §6.1.7: a canonical numeric string below 2^32 - 1). JavaScript lists these keys
first, ascending, whatever order they were added in. -/
def indexValue (b : Bytes) : Option Nat :=
  if b.isEmpty || !(b.all (fun c => 48 ≤ c && c ≤ 57)) then none
  else if b.length > 1 && b.head? == some 48 then none
  else if b.length > 10 then none
  else
    let v := b.foldl (fun n c => 10 * n + (c.toNat - 48)) 0
    if v < 2 ^ 32 - 1 then some v else none

/-- JavaScript's own-key order: the index keys, ascending, before every other key. -/
def jsOrdered : List Bytes → Bool
  | [] => true
  | [_] => true
  | x :: y :: rest =>
    (match indexValue x, indexValue y with
     | some i, some j => i < j
     | some _, none => true
     | none, some _ => false
     | none, none => true) && jsOrdered (y :: rest)

def distinct : List Bytes → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && distinct xs

/-- One node's own fields: zero padding, the fields its tag does not use zero, its string inside the heap and WTF-8. -/
def nodeOk (a : Bytes) (i : Nat) : Bool :=
  let t := tagOf a i
  padOf a i == 0 &&
  (if t == tNull || t == tFalse || t == tTrue || t == tUndefined then fieldA a i == 0 && fieldB a i == 0
   else if t == tNumber then fieldA a i == 0
   else if t == tString || t == tKey then
     fieldB a i + fieldA a i ≤ heapBytes a && fieldB a i < 2 ^ 32 && wtf8Ok (strOf a i)
   else if t == tArray || t == tObject then fieldB a i == 0
   else false)

/-- After a value completes: pop every container it was the last value of, checking an object's keys as it closes.
Returns the stack and whether a key must come next. -/
def closeShape : Nat → List (Nat × Nat × List Bytes) → Option (List (Nat × Nat × List Bytes) × Bool)
  | 0, _ => none
  | _ + 1, [] => some ([], false)
  | f + 1, (k, r, ks) :: rest =>
    if r ≤ 1 then
      (if k == tObject && !(distinct ks && jsOrdered ks) then none else closeShape f rest)
    else some ((k, r - 1, ks) :: rest, k == tObject)

/-- The pre-order check, one node at a time, with a stack of open containers `(tag, values still to come, keys so far)`.
`expectKey`: the next node must be a key (an object member starts). -/
def shapeGo (a : Bytes) : Nat → Nat → List (Nat × Nat × List Bytes) → Bool → Bool
  | 0, _, _, _ => false
  | fuel + 1, i, st, expectKey =>
    if i ≥ nodeCount a then st.isEmpty && i > 0
    else if i > 0 && st.isEmpty then false
    else
      let t := tagOf a i
      if !(nodeOk a i) then false
      else if expectKey then
        (if t != tKey then false else
          match st with
          | (k, r, ks) :: rest => shapeGo a fuel (i + 1) ((k, r, ks ++ [strOf a i]) :: rest) false
          | [] => false)
      else if t == tKey then false
      else if (t == tArray || t == tObject) && fieldA a i > 0 then
        (if st.length ≥ maxDepth then false
         else shapeGo a fuel (i + 1) ((t, fieldA a i, []) :: st) (t == tObject))
      else
        -- a value is complete: close every container it was the last value of
        match closeShape (maxDepth + 1) st with
        | none => false
        | some (st', ek) => shapeGo a fuel (i + 1) st' ek

/-- The arena meets the encoder's preconditions: a header with the magic, sizes that add up to the arena's length,
fewer than 2^31 nodes and heap bytes (React's client parses row ids and text-row lengths with 32-bit shifts:
`rowID = (rowID << 4) | ...`), and the nodes are exactly one value
in pre-order: every node well-formed, members key-first, keys distinct and in JavaScript's own order, nesting at most
`maxDepth`. -/
def wellFormedArena (a : Bytes) : Bool :=
  a.length ≥ 16 && u32 a 0 == magic && u32 a 12 == 0 && nodeCount a > 0 && nodeCount a < 2 ^ 31 && heapBytes a < 2 ^ 31 &&
  a.length == heapBase a + heapBytes a && shapeGo a (nodeCount a + 1) 0 [] false

def WellFormed (a : Bytes) : Prop := wellFormedArena a = true

/-! ## The output -/

/-- The text rows, in node order: `id:T<byte length in hex>,<the bytes>`, no newline (ReactFlightServer.js
`emitTextChunk`). Ids count up from 1 in the order React's walk meets the strings, which is pre-order. -/
def textRowsGo (a : Bytes) : Nat → Nat → Nat → Bytes
  | 0, _, _ => []
  | fuel + 1, i, id =>
    if i ≥ nodeCount a then []
    else if tagOf a i == tString && isTextRow (strOf a i) then
      hex (id + 1) ++ ascii ":T" ++ hex (fieldA a i) ++ ascii "," ++ strOf a i ++ textRowsGo a fuel (i + 1) (id + 1)
    else textRowsGo a fuel (i + 1) id

def textRows (a : Bytes) : Bytes := textRowsGo a (nodeCount a) 0 0

/-- A scalar node's JSON (strings: `escapeStringValue`, then a text row's reference `$<id>` instead when it is one),
and the next text row id. -/
def scalar (a : Bytes) (i id : Nat) : Bytes × Nat :=
  let t := tagOf a i
  if t == tNull then (ascii "null", id)
  else if t == tFalse then (ascii "false", id)
  else if t == tTrue then (ascii "true", id)
  else if t == tUndefined then (ascii "\"$undefined\"", id)
  else if t == tNumber then (numberText (fieldB a i), id)
  else if t == tString then
    (let b := strOf a i
     if isTextRow b then (ascii "\"$" ++ hex (id + 1) ++ ascii "\"", id + 1)
     else if b.head? == some 36 then (quote (36 :: b), id)
     else (quote b, id))
  else if t == tArray then (ascii "[]", id)
  else if t == tObject then (ascii "{}", id)
  else ([], id)

def closer (k : Nat) : UInt8 := if k == tArray then 93 else 125

/-- Pop every container whose last value just completed, writing its closing bracket. -/
def complete : List (Nat × Nat × Bool) → Bytes × List (Nat × Nat × Bool)
  | [] => ([], [])
  | (k, r, f) :: rest =>
    if r ≤ 1 then (let c := complete rest; (closer k :: c.1, c.2)) else ([], (k, r - 1, f) :: rest)

/-- The model row's JSON, one node at a time: the same walk as `shapeGo`, with a stack of
`(tag, values still to come, nothing written yet)`. A comma goes before every array item and every member but the
first. -/
def modelGo (a : Bytes) : Nat → Nat → List (Nat × Nat × Bool) → Nat → Bytes
  | 0, _, _, _ => []
  | fuel + 1, i, st, id =>
    if i ≥ nodeCount a then []
    else
      let t := tagOf a i
      let sep : Bytes × List (Nat × Nat × Bool) :=
        match st with
        | (k, r, first) :: rest =>
          if t == tKey || k == tArray then ((if first then [] else [44]), (k, r, false) :: rest) else ([], st)
        | [] => ([], [])
      if t == tKey then sep.1 ++ quote (strOf a i) ++ [58] ++ modelGo a fuel (i + 1) sep.2 id
      else if (t == tArray || t == tObject) && fieldA a i > 0 then
        sep.1 ++ [if t == tArray then 91 else 123] ++ modelGo a fuel (i + 1) ((t, fieldA a i, true) :: sep.2) id
      else
        let v := scalar a i id
        let c := complete sep.2
        sep.1 ++ v.1 ++ c.1 ++ modelGo a fuel (i + 1) c.2 v.2

/-- **The output**: every byte React's encoder writes for the arena's value, in order. The text rows first (React
queues each when its walk meets the string, before the model row is pushed), then row 0, the root model:
`0:<json>\n` (ReactFlightServer.js `retryTask`, `emitModelRowForWire`, `pushModelChunk`). -/
def encode (a : Bytes) : Bytes :=
  textRows a ++ ascii "0:" ++ modelGo a (nodeCount a) 0 [] 0 ++ [10]

/-- Fixed-size pieces of `bs`: each `P` bytes, the last one `1 ... P` bytes. -/
def piecesAux (P : Nat) : Nat → Bytes → List Bytes
  | 0, _ => []
  | _ + 1, [] => []
  | fuel + 1, bs => bs.take P :: piecesAux P fuel (bs.drop P)

def pieces (P : Nat) (bs : Bytes) : List Bytes := piecesAux P bs.length bs

/-- The stated output bound: 3 bytes for `0:` and the newline, a string or key `6L + 32` (the worst escape writes
6 bytes for 1; a text row's header, reference and content fit in `2L + 32`), any other node 32 (the longest number
is 24 bytes, plus a comma and brackets). -/
def boundGo (a : Bytes) : Nat → Nat → Nat
  | 0, _ => 0
  | fuel + 1, i =>
    if i ≥ nodeCount a then 0
    else (if tagOf a i == tString || tagOf a i == tKey then 6 * fieldA a i + 32 else 32) + boundGo a fuel (i + 1)

def bound (a : Bytes) : Nat := 3 + boundGo a (nodeCount a) 0

end Flight
