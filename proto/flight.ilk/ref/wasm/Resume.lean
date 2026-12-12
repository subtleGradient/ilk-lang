namespace Resume
open IlkLean.Wasm Lit Next

def prep : Func := ⟨[.i32], [.i32], [], (decodeBody prepareBytes).getD []⟩
def beginFn : Func := ⟨[.i32], [.i32], [.i32], (decodeBody startBytes).getD []⟩
def address : Func := ⟨[], [.i32], [], (decodeBody outBytes).getD []⟩

-- Unused functions and type table can be arbitrary.
def code (m : Module) (d : Func) := program m prep beginFn address d

abbrev Key := Bool × Bool
def count (k : Key) : Word := 2 + (pick k).2.2.1
def base : Word := 65632
def cap : Word := 196592

def state (mem : Mem) (chunk pass cursor : Word) : State :=
  ⟨[], [], [.i32 32, .i32 65552, .i32 1, .i32 65568, .i32 cursor, .i32 pass,
    .i32 0, .i32 0, .i32 base, .i32 cap, .i32 chunk], mem, 3⟩

def returned (s : State) (n : Word) := { s with stack := [.i32 n] }
def done (s : State) (n : Word) (log : List Store) : RunResult × List Store :=
  (.done [.i32 n] (returned s n), log)

def newline (mem : Mem) (atPos : Word) := writeBytes mem atPos.toNat 1 10

theorem exhausted (m : Module) (d : Func) (mem : Mem) (chunk : Word) :
    invoke (code m d) 5 [] (state mem chunk 2 1) 17 = done (state mem chunk 2 1) 0 [] := rfl

def ending (s : State) (pos : Word) (tail : List Val) :=
  { s with frames := [⟨5,403,.i32 pos :: .i32 1 :: tail,[⟨413,0,0⟩],0,1⟩] }

def zeros : List Val := List.replicate 6 (.i32 0)

def atLoop (s : State) (pos i : Word) (tail : List Val) :=
  { s with frames := [⟨5,117,.i32 pos :: .i32 i :: tail,outer,0,1⟩] }

def atReturn (s : State) (pos : Word) (tail : List Val) :=
  { s with frames := [⟨5,413,.i32 pos :: .i32 1 :: tail,[],0,1⟩] }

def writeLine (s : State) (pos : Word) (tail : List Val) : State :=
  { s with
    frames := [⟨5,405,.i32 pos :: .i32 1 :: tail,[⟨413,0,0⟩],0,1⟩]
    stack := [.i32 10,.i32 pos] }

def wroteLine (s : State) (pos : Word) (tail : List Val) : State :=
  { s with
    frames := [⟨5,406,.i32 pos :: .i32 1 :: tail,[⟨413,0,0⟩],0,1⟩]
    mem := newline s.mem pos }

theorem lineStore (m : Module) (d : Func) (mem : Mem) (chunk i pos : Word)
    (tail : List Val) (f : Nat) (log : List Store) (ok : pos.toNat + 1 ≤ 196608) :
    runGo (code m d) (f + 10) (ending (state mem chunk 1 i) pos tail) log =
    runGo (code m d) f (atReturn (state (newline mem pos) chunk 2 i) (pos + 1) tail)
      (log ++ [⟨pos.toNat,1⟩]) := by
  have two : runGo (code m d) (f + 10) (ending (state mem chunk 1 i) pos tail) log =
      runGo (code m d) (f + 8) (writeLine (state mem chunk 1 i) pos tail) (pad log 2) := rfl
  have store : step (code m d) (writeLine (state mem chunk 1 i) pos tail) =
      if inBounds (state mem chunk 1 i) pos.toNat 1 then
        Outcome.next (wroteLine (state mem chunk 1 i) pos tail) [⟨pos.toNat,1⟩]
      else .trap "out of bounds store" := rfl
  have one : ∀ n, runGo (code m d) (n + 1) (writeLine (state mem chunk 1 i) pos tail) log =
      runGo (code m d) n (wroteLine (state mem chunk 1 i) pos tail) (log ++ [⟨pos.toNat,1⟩]) := by
    have bounds : inBounds (state mem chunk 1 i) pos.toNat 1 = true := by
      have pages : (state mem chunk 1 i).pages = 3 := rfl
      have limit : 3 * 65536 = 196608 := by decide +kernel
      simp only [inBounds, pages, limit, decide_eq_true ok]
    refine fun n => ?_
    simp only [runGo, store, bounds, ite_true]
  have last : ∀ l, runGo (code m d) (f + 7) (wroteLine (state mem chunk 1 i) pos tail) l =
      runGo (code m d) f (atReturn (state (newline mem pos) chunk 2 i) (pos + 1) tail)
        (pad l 7) := fun _ => rfl
  simp only [two, unpad, one (f + 7), last]

theorem resumed (m : Module) (d : Func) (mem : Mem) (chunk : Word) :
    invoke (code m d) 5 [] (state mem chunk 1 1) 33 =
    done (state (newline mem base) chunk 2 1) 1 [⟨base.toNat,1⟩] := by
  have h : ∀ f, invoke (code m d) 5 [] (state mem chunk 1 1) (f + 13) =
      runGo (code m d) f (atLoop (state mem chunk 1 1) base 1 zeros) [] := fun _ => rfl
  have j : ∀ f, runGo (code m d) (f + 4) (atLoop (state mem chunk 1 1) base 1 zeros) [] =
      runGo (code m d) f (ending (state mem chunk 1 1) base zeros) [] := fun _ => rfl
  refine Eq.trans (h 20) (Eq.trans (j 16) (Eq.trans (lineStore m d mem chunk 1 base zeros 6 [] (by decide +kernel)) ?_))
  refine rfl

def test (mem : Mem) (chunk : Word) (k : Key) (pc : Nat) (stack : List Val) :=
  { state mem chunk 1 0 with
    frames := [frame pc (base + count k) (pick k).1 (.i32 1) (.i32 65552)
      (.i32 0) (.i32 0) (.i32 0) (.i32 0) outer]
    stack := stack }

theorem yieldPath (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key) (log : List Store) :
    runGo (code m d) 22 (test mem chunk k 394 [.i32 0]) log =
    done (state mem chunk 1 1) (count k) log := by
  have h : runGo (code m d) 22 (test mem chunk k 394 [.i32 0]) log =
      done (state mem chunk 1 1) (count k) (pad log 6) := by
    cases k with
    | mk x y => cases x <;> cases y <;> refine rfl
  simp only [h, unpad]

def remaining (k : Key) : List Val := [.i32 65552,.i32 (pick k).1,.i32 0,.i32 0,.i32 0,.i32 0]

theorem finishPath (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key) (log : List Store) :
    runGo (code m d) 22 (test mem chunk k 394 [.i32 1]) log =
    done (state (newline mem (base + count k)) chunk 2 1) (count k + 1)
      (log ++ [⟨(base + count k).toNat,1⟩]) := by
  have h : runGo (code m d) 22 (test mem chunk k 394 [.i32 1]) log =
      runGo (code m d) 16 (ending (state mem chunk 1 0) (base + count k) (remaining k)) (pad log 6) := rfl
  have ok : (base + count k).toNat + 1 ≤ 196608 := by
    cases k with
    | mk x y => cases x <;> cases y <;> decide +kernel
  have last : ∀ l, runGo (code m d) 6 (atReturn (state (newline mem (base + count k)) chunk 2 0)
        (base + count k + 1) (remaining k)) l =
      done (state (newline mem (base + count k)) chunk 2 1) (count k + 1)
        (pad l 5) := by
    refine fun l => ?_
    cases k with
    | mk x y => cases x <;> cases y <;> refine rfl
  simp only [h, unpad, lineStore m d mem chunk 0 _ (remaining k) 6 log ok, last]

theorem threshold (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key) (log : List Store) :
    runGo (code m d) 27 (test mem chunk k 389 []) log =
    if (count k).toNat < chunk.toNat then
      done (state (newline mem (base + count k)) chunk 2 1) (count k + 1)
        (log ++ [⟨(base + count k).toNat,1⟩])
    else done (state mem chunk 1 1) (count k) log := by
  have h : runGo (code m d) 27 (test mem chunk k 389 []) log =
      runGo (code m d) 22 (test mem chunk k 394
        [.i32 (boolI32 (decide ((count k).toNat < chunk.toNat)))]) (pad log 5) := by
    cases k with
    | mk x y => cases x <;> cases y <;> refine rfl
  cases Decidable.em ((count k).toNat < chunk.toNat) with
  | inl lt =>
    simp only [h, unpad, decide_eq_true lt, ite_eq_left lt]
    refine finishPath m d mem chunk k log
  | inr ge =>
    simp only [h, unpad, decide_eq_false ge, ite_eq_right ge]
    refine yieldPath m d mem chunk k log

end Resume
