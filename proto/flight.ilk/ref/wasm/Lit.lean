-- The driver supplies litBytes from the checked module. Function 6 does not call
-- another function, so leave the rest of the module arbitrary.
namespace Lit
open IlkLean.Wasm

def leaf : Func :=
  ⟨[.i32, .i32, .i32], [.i32], [], (decodeBody litBytes).getD []⟩

def install (m : Module) (a b c d e f : Func) : Module :=
  { m with funcs := a :: b :: c :: d :: e :: f :: leaf :: m.funcs }

def result : RunResult × List Store → Option (BitVec 32)
  | (.done [.i32 v] _, _) => some v
  | _ => none

theorem witness (m : Module) (a b c d e f : Func) (mem : Mem) :
    result (invoke (install m a b c d e f) 6 [.i32 100, .i32 200, .i32 3]
      ⟨[], [], [], mem, 1⟩ 8) = some 103 := rfl

end Lit
