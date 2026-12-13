namespace Quote
open IlkLean.Wasm Lit Flat

open Next

theorem prepareSafe (a : Row) (mem : Mem) (size : Word)
    (lo : 65536 ≤ (outputBase size).toNat) (hi : (outputBase size).toNat + 65552 ≤ 2^32) :
    Confined checked a 0 0 [.i32 size] (Resume.fresh mem) := by
  simp only [moduleBinding,encoder,Resume.binding]
  refine enterSuffix (cleanBefore (prepareRoute rest unused mem size lo hi) ?_)
  refine exitSuffix (fuel := 2) rfl

theorem startSafe (a : Row) (arg : Word) (mem : Mem) (n : Nat)
    (magic : Flight.u32 a 0 = Flight.magic) (count : Flight.nodeCount a = n)
    (size : a.length = 16+16*n+Flight.heapBytes a) (fit : a.length < 2^32)
    (positive : 0 < n) (small : n < 2^27) (upload : holds mem 65536 a) :
    Confined checked a 0 1 [.i32 arg] (Resume.returned (prepared mem (byte a.length)) 65536) := by
  simp only [moduleBinding,encoder,Resume.binding]
  refine enterSuffix (cleanBefore (startHeapRoute mem arg a n magic count size fit positive small upload) ?_)
  refine exitSuffix (fuel := 25) rfl

def outFirst (s : State) := match s.globals[8]? with
  | some x => Outcome.next {s with stack := [x],frames := [⟨2,1,[],[],0,1⟩]} []
  | none => .invalid "global.get"

theorem outSafe (a : Row) (s : State) (len addr : Word)
    (run : invoke checked 2 [] (Resume.returned s len) 2 = Resume.done s addr []) :
    Confined checked a 0 2 [] (Resume.returned s len) := by
  have first : step checked (entryState checked 2 [] (Resume.returned s len)) = outFirst s := rfl
  have actual : runGo checked 2 (entryState checked 2 [] (Resume.returned s len)) [] = Resume.done s addr [] := run
  cases e : s.globals[8]? with
  | none => simp only [outFirst,e] at first; simp only [runGo,first,Resume.done] at actual; cases actual
  | some x =>
    simp only [outFirst,e] at first
    refine enterSuffix (exitSuffix (fuel := 2) ?_)
    have ok : permitted checked a 0 (entryState checked 2 [] (Resume.returned s len)) = true := rfl
    simp only [exits,first,ok]; refine rfl

theorem terminalSafe (a : Row) (l : Layout) (m : Mem) (addr : Word) :
    Confined checked a 0 5 [] (Resume.returned (stopped l m) addr) := by
  simp only [moduleBinding,encoder,Resume.binding]
  refine enterSuffix (exitSuffix (fuel := 17) rfl)

end Quote
