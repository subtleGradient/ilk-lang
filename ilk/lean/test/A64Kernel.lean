/-
The model's definitions reduce in Lean's kernel: closed facts about the cell hold by `rfl`, with no tactic.
Not a proof file of the library; a test that the semantics stay usable inside the subset, where
`native_decide` and `bv_decide` are forbidden. test/run.sh runs `lake env lean test/A64Kernel.lean` and
requires every `#print axioms` line to show exactly the two allowed axioms, `propext` and `Quot.sound`
(they arrive through core's `BitVec` and `Nat` instances, not through anything here).
-/
import IlkLean.A64
import IlkLean.A64.Cell.MayazBiasAarch64

open IlkLean.A64

-- Decoding a word of the cell is a kernel computation.
theorem decode_lsl : decode 0xd37ef4cb = .ubfm 62 61 6 11 := rfl
theorem decode_and : decode 0x927cecc6 = .andImm true 60 59 6 6 := rfl
theorem decode_st1 : decode 0x4c9f79a6 = .st1Post4s 13 6 := rfl
theorem decode_other : decode 0x11003cc6 = .unsupported 0x11003cc6 := rfl

-- AND x6, x6, #-16: the logical immediate is what the assembler was given.
theorem and_imm : decodeBitMasks true 59 60 true = some (0xfffffffffffffff0, 0xffffffffffffffff) := rfl

-- A whole state cannot be compared (it holds functions), so observe one after a run.
def entry (lq : BitVec 64) : State :=
  { x := fun i => if i.val = 5 then lq else if i.val = 6 then 32 else 0
    sp := 0x7ffffff0, pc := 0x400000, nzcv := { n := false, z := false, c := false, v := false }
    v := fun _ => 0, fpcr := 0, mem := fun _ => 0 }

def env : Env := { base := 0x400000, code := Cell.MayazBiasAarch64.words, allow := allowAll }

def observe (r : Except Fault (State × List Access)) : Option (BitVec 64 × BitVec 64 × BitVec 64 × Nat) :=
  match r with
  | .ok (s, log) => some (s.pc, s.sp, s.xn 8, log.length)
  | .error _ => none

-- The cell's first eight instructions, from Lq = 16: SP drops by 8 Lq, x8 = SP + 4 Lq, PC is at the loop.
theorem prologue : observe (run env 8 (entry 16)) = some (0x400020, 0x7fffff70, 0x7fffffb0, 0) := rfl

-- Sixteen more: one turn of the copy loop with L = 0 stores the pad values, 0 and -1, in the scratch.
theorem first_pad_stores :
    (match run env 16 (entry 16) with
     | .ok (s, log) => some (s.wordAt 0x7fffff70, s.wordAt 0x7fffffb0, log.map (fun a => (a.store, a.addr, a.bytes)))
     | .error _ => none)
    = some (0, 0xffffffff, [(true, 0x7fffff70, 4), (true, 0x7fffffb0, 4)]) := rfl

#print axioms decode_lsl
#print axioms and_imm
#print axioms prologue
#print axioms first_pad_stores
#print axioms IlkLean.A64.step
#print axioms IlkLean.A64.run
#print axioms IlkLean.A64.Returns
