-- Print Lean's decoder's reading of each word in a file, for ilk/mc/leancheck.py (the listing table's cross-check).
--   lake env lean --run test/TableWords.lean WORDS      (from ilk/lean, after `lake build IlkLean.A64.Decode`)
-- WORDS holds one 8-digit lowercase hex word per line. Each output line is the word, then `repr (decode word)`.
-- A test file: the decoder it prints is IlkLean.A64.decode, unchanged. `Repr` is derived here, not in the library.
import IlkLean.A64.Decode
open IlkLean.A64

deriving instance Repr for Inst

def hexNat (s : String) : Nat :=
  s.foldl (fun n c => n * 16 + (if c.isDigit then c.toNat - 48 else c.toNat - 87)) 0

def main (args : List String) : IO UInt32 := do
  let text ← IO.FS.readFile (args.headD "")
  for ln in text.splitOn "\n" do
    if ln.isEmpty then continue
    IO.println s!"{ln} {Std.Format.pretty (repr (decode (BitVec.ofNat 32 (hexNat ln)))) 100000}"
  return 0
