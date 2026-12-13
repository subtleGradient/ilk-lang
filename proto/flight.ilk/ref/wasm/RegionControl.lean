namespace Quote
open IlkLean.Wasm Flat Lit

-- Inspect the first forbidden instruction, before its store. Require
-- a successful, in-page machine step with exactly the offending log.
def scratchFault (M : Module) : Nat → State → Bool
  | 0, _ => false
  | k+1, s => match step M s with
    | .next t ws => if permitted M intArena 5 s then scratchFault M k t else
        match s.frames, ws with
        | f::_, [w] => f.func == 10 && w.addr == 11807 && w.len == 2 &&
            inBounds s w.addr w.len && (t.mem 11808).toNat == 50
        | _, _ => false
    | _ => false

def firstFault (M : Module) :=
  match inspect M intArena 0 58 0 [.i32 32] (Resume.fresh Decimal.mem) with
  | none => false
  | some t => match inspect M intArena 0 58 1 [.i32 64] {t with mem := writeArena t.mem intArena} with
    | none => false
    | some u => match invoke M 5 [] u 0 with
      | (.fuel s,_) => scratchFault M 1000 s
      | _ => false

theorem denyShift : inspectStream shifted intArena 64 1000 [5] = false := by decide +kernel
theorem shiftSite : firstFault shifted = true := by decide +kernel

end Quote
