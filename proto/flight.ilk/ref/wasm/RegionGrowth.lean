open Quote
-- Extra executable test, not a kernel witness. A large unused heap tail
-- positions the base at 131040. The text row fits on page three, but
-- the 6*12000 reservation after resumption forces page four.
def largeArena : Row := [70,76,84,49,1,0,0,0,128,255,0,0,0,0,0,0,
  4,0,0,0,224,46,0,0,0,0,0,0,0,0,0,0] ++ List.replicate 65408 65

def growthPages : Option (Nat × Nat) := do
  let ready ← inspect checked largeArena 0 58 0 [.i32 (byte largeArena.length)] (Resume.fresh Decimal.mem)
  let started ← inspect checked largeArena 0 58 1 [.i32 1] {ready with mem := Flat.writeArena ready.mem largeArena}
  let first ← inspect checked largeArena 12008 60000 5 [] started
  let resume ← inspect checked largeArena 0 2 2 [] first
  let second ← inspect checked largeArena 6 60000 5 [] resume
  return (first.pages, second.pages)

def main : IO Unit := do
  if !inspectStream checked largeArena 1 60000 [12008,6,1] || growthPages != some (3,4) then
    throw (IO.userError "growth region witness rejected")
  IO.println "growth region witness: 12008,6,1,0; pages 3 -> 4"
