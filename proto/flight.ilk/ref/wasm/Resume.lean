namespace Resume
open IlkLean.Wasm Lit Next

def prep : Func := ⟨[.i32], [.i32], [], (decodeBody prepareBytes).getD []⟩
def beginFn : Func := ⟨[.i32], [.i32], [.i32], startBody⟩
def address : Func := ⟨[], [.i32], [], (decodeBody outBytes).getD []⟩

-- Unused functions and type table can be arbitrary.
def code (m : Module) (d : Func) := program m prep beginFn address d

def actual (m : Module) (d : Func) :=
  decoded m prep ⟨[.i32],[.i32],[.i32],(decodeBody startBytes).getD []⟩ address d

def checkedStart := sameBody ((decodeBody startBytes).getD []) startBody

theorem binding (m : Module) (d : Func) : actual m d = code m d := by
  have eq : (decodeBody startBytes).getD [] = startBody :=
    (checkedStart.get (by decide +kernel)).down
  simp only [actual, Next.binding, eq, code, beginFn]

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

def arena (k : Key) : IlkLean.Linux.Bytes :=
  [70,76,84,49,1,0,0,0,0,0,0,0,0,0,0,0,UInt8.ofNat (pick k).1.toNat] ++ List.replicate 15 0

def input (mem : Mem) (k : Key) : Mem := fun x =>
  if 65536 ≤ x ∧ x < 65568 then ((arena k).getD (x - 65536) 0).toBitVec else mem x

theorem canonical (k : Key) :
    Flight.wellFormedArena (arena k) = true ∧ (arena k).length = 32 ∧
    Flight.tagOf (arena k) 0 = (pick k).1.toNat ∧
    Flight.encode (arena k) = [48,58] ++ bytesFor k ++ [10] := by
  cases k with
  | mk x y => cases x <;> cases y <;> decide +kernel

def fresh (mem : Mem) : State := ⟨[],[],List.replicate 11 (.i32 0),mem,2⟩
def setup (mem : Mem) (pages : Nat) (limit : Word) : State :=
  ⟨[],[],[.i32 32,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0,
    .i32 base,.i32 limit,.i32 0],mem,pages⟩

def prepAt (mem : Mem) (pages pc : Nat) (stack : List Val) (haveBytes : Wide)
    (ls : List Label) : State :=
  { setup mem pages 0 with
    frames := [⟨4,pc,[.i32 base,.i64 65536,.i64 131184,.i64 haveBytes],ls,0,0⟩,
               ⟨0,15,[.i32 32],[],0,1⟩]
    stack := stack }

theorem prepareEnter (m : Module) (d : Func) (mem : Mem) :
    invoke (code m d) 0 [.i32 32] (fresh mem) 58 =
      runGo (code m d) 31 (prepAt mem 2 14 [] 0 []) [] := by
  have a : ∀ f, invoke (code m d) 0 [.i32 32] (fresh mem) (f + 15) =
      runGo (code m d) f { setup mem 2 0 with
        frames := [⟨4,0,[.i32 base,.i64 65536,.i64 0,.i64 0],[],0,0⟩,
                   ⟨0,15,[.i32 32],[],0,1⟩] } [] := fun _ => rfl
  have b : ∀ f, runGo (code m d) (f + 12) { setup mem 2 0 with
        frames := [⟨4,0,[.i32 base,.i64 65536,.i64 0,.i64 0],[],0,0⟩,
                   ⟨0,15,[.i32 32],[],0,1⟩] } [] =
      runGo (code m d) f (prepAt mem 2 14 [] 0 []) [] := fun _ => rfl
  refine Eq.trans (a 43) (b 31)

theorem prepareMeasure (m : Module) (d : Func) (mem : Mem) (f : Nat) :
    runGo (code m d) (f + 9) (prepAt mem 2 14 [] 0 []) [] =
    runGo (code m d) f (prepAt mem 2 23 [] 131072 [⟨38,0,0⟩]) [] := by
  have h : ∀ n, runGo (code m d) (n + 5) (prepAt mem 2 14 [] 0 []) [] =
      runGo (code m d) n (prepAt mem 2 19 [] (capacity 2) []) [] := fun _ => rfl
  have size : capacity 2 = 131072 := by decide +kernel
  refine Eq.trans (h (f + 4)) ?_
  simp only [size]
  refine rfl

theorem prepareGrow (m : Module) (d : Func) (mem : Mem) (f : Nat) :
    runGo (code m d) (f + 9) (prepAt mem 2 23 [] 131072 [⟨38,0,0⟩]) [] =
    runGo (code m d) f (prepAt mem 3 32 [.i32 2] 131072 [⟨38,0,0⟩]) [] := by
  have h : ∀ n, runGo (code m d) (n + 8) (prepAt mem 2 23 [] 131072 [⟨38,0,0⟩]) [] =
      runGo (code m d) n (prepAt mem 2 31
        [.i32 (((131184 - 131072 + 65535 : Wide) >>> 16).setWidth 32)] 131072 [⟨38,0,0⟩]) [] :=
    fun _ => rfl
  have size : ((131184 - 131072 + 65535 : Wide) >>> 16).setWidth 32 = 1 := by decide +kernel
  refine Eq.trans (h (f + 1)) ?_
  simp only [size]
  refine rfl

theorem prepare (m : Module) (d : Func) (mem : Mem) :
    invoke (code m d) 0 [.i32 32] (fresh mem) 58 =
    done (setup mem 3 cap) 65536 [] := by
  refine Eq.trans (prepareEnter m d mem) (Eq.trans (prepareMeasure m d mem 22)
    (Eq.trans (prepareGrow m d mem 13) ?_))
  have h : runGo (code m d) 13 (prepAt mem 3 32 [.i32 2] 131072 [⟨38,0,0⟩]) [] =
      done (setup mem 3 (cached 3)) 65536 [] := rfl
  have limit : cached 3 = cap := by decide +kernel
  simp only [h, limit]

theorem out (m : Module) (d : Func) (mem : Mem) (chunk pass cursor : Word) :
    invoke (code m d) 2 [] (state mem chunk pass cursor) 2 =
    done (state mem chunk pass cursor) base [] := rfl

def normalized (chunk : Word) : Word := if chunk ≠ 0 then chunk else 1

def startAt (mem : Mem) (chunk : Word) (pc : Nat) (n : Word) : State :=
  { setup mem 3 cap with frames := [⟨1,pc,[.i32 chunk,.i32 n],[],0,1⟩] }

def header (mem : Mem) (chunk : Word) (pc : Nat) (n x : Word) (st : List Val) :=
  { startAt mem chunk pc n with stack := .i32 x :: st }

theorem loadHeader (m : Module) (d : Func) (mem : Mem) (chunk : Word)
    (pc : Nat) (n x : Word) (st : List Val) (which : pc = 8 ∨ pc = 16 ∨ pc = 38)
    (ok : x.toNat + 4 ≤ 196608) (f : Nat) :
    runGo (code m d) (f + 1) (header mem chunk pc n x st) [] =
    runGo (code m d) f (header mem chunk (pc+1) n (BitVec.ofNat 32 (readBytes mem x.toNat 4)) st) [] := by
  have h : step (code m d) (header mem chunk pc n x st) =
      if inBounds (setup mem 3 cap) x.toNat 4 then
        Outcome.next (header mem chunk (pc+1) n (BitVec.ofNat 32 (readBytes mem x.toNat 4)) st) []
      else .trap "out of bounds load" := by
    cases which with
    | inl a => cases a <;> refine rfl
    | inr b => cases b with
      | inl a => cases a <;> refine rfl
      | inr a => cases a <;> refine rfl
  have pages : (setup mem 3 cap).pages = 3 := rfl
  have limit : 3 * 65536 = 196608 := by decide +kernel
  have bounds : inBounds (setup mem 3 cap) x.toNat 4 = true := by
    simp only [inBounds, pages, limit, decide_eq_true ok]
  refine advance _ _ _ _ _ (Eq.trans h (ite_eq_left bounds))

theorem magic (mem : Mem) (k : Key) :
    BitVec.ofNat 32 (readBytes (input mem k) (65536 : Word).toNat 4) = 827608134 := by
  have h : readBytes (input mem k) (65536 : Word).toNat 4 =
      70 + 256 * (76 + 256 * (84 + 256 * (49 + 256 * 0))) := by
    have a : (input mem k 65536).toNat = 70 := rfl
    have b : (input mem k 65537).toNat = 76 := rfl
    have c : (input mem k 65538).toNat = 84 := rfl
    have d : (input mem k 65539).toNat = 49 := rfl
    have addr : (65536 : Word).toNat = 65536 := rfl
    simp only [addr, readBytes, Nat.reduceAdd, a, b, c, d]
  simp only [h]
  decide +kernel

theorem checkHeader (m : Module) (d : Func) (mem : Mem) (k : Key) (chunk : Word) (f : Nat) :
    invoke (code m d) 1 [.i32 chunk] (setup (input mem k) 3 cap) (f + 12) =
    runGo (code m d) f (startAt (input mem k) chunk 18 1) [] := by
  have a : ∀ n, invoke (code m d) 1 [.i32 chunk] (setup (input mem k) 3 cap) (n + 5) =
      runGo (code m d) n (header (input mem k) chunk 8 0 65536 []) [] := fun _ => rfl
  have b : ∀ n, runGo (code m d) (n + 4) (header (input mem k) chunk 9 0 827608134 []) [] =
      runGo (code m d) n (header (input mem k) chunk 16 0 65540 []) [] := fun _ => rfl
  refine Eq.trans (a (f + 7)) (Eq.trans (loadHeader m d (input mem k) chunk 8 0 65536 []
    (.inl rfl) (by decide +kernel) (f + 6)) ?_)
  simp only [magic]
  refine Eq.trans (b (f + 2)) (Eq.trans (loadHeader m d (input mem k) chunk 16 0 65540 []
    (.inr (.inl rfl)) (by decide +kernel) (f + 1)) ?_)
  refine rfl

theorem start (m : Module) (d : Func) (mem : Mem) (k : Key) (chunk : Word) :
    invoke (code m d) 1 [.i32 chunk] (setup (input mem k) 3 cap) 58 =
    done (state (input mem k) (normalized chunk) 0 0) 0 [] := by
  have b : ∀ f, runGo (code m d) (f + 7) (startAt (input mem k) chunk 18 1) [] =
      runGo (code m d) f (startAt (input mem k) chunk 31 1) [] := fun _ => rfl
  have c : ∀ f, runGo (code m d) (f + 7) (startAt (input mem k) chunk 31 1) [] =
      runGo (code m d) f (header (input mem k) chunk 38 1 65544 [.i64 32]) [] := fun _ => rfl
  have e : ∀ f, runGo (code m d) (f + 6) (header (input mem k) chunk 39 1 0 [.i64 32]) [] =
      runGo (code m d) f (startAt (input mem k) chunk 48 1) [] := fun _ => rfl
  refine Eq.trans (checkHeader m d mem k chunk 46) (Eq.trans (b 39) (Eq.trans (c 32) ?_))
  refine Eq.trans (loadHeader m d (input mem k) chunk 38 1 65544 [.i64 32]
    (.inr (.inr rfl)) (by decide +kernel) 31) (Eq.trans (e 25) ?_)
  have selected : (if chunk ≠ 0 then Val.i32 chunk else Val.i32 1) = .i32 (normalized chunk) := by
    cases Decidable.em (chunk ≠ 0) with
    | inl h => simp only [normalized, ite_eq_left h]
    | inr h => simp only [normalized, ite_eq_right h]
  have last : runGo (code m d) 25 (startAt (input mem k) chunk 48 1) [] =
      done { state (input mem k) 0 0 0 with
        globals := [.i32 32,.i32 65552,.i32 1,.i32 65568,.i32 0,.i32 0,.i32 0,.i32 0,
          .i32 base,.i32 cap,if chunk ≠ 0 then Val.i32 chunk else Val.i32 1] } 0 [] := rfl
  simp only [last, selected]
  refine rfl

def scanLocals : List Val := [.i32 65552,.i32 0,.i32 0,.i32 0,.i32 0,.i32 0]
def scanLabels : List Label := [⟨8,0,0⟩,⟨94,0,0⟩,⟨111,0,0⟩]

def scan (mem : Mem) (chunk : Word) (pc : Nat) (stack : List Val) (labels : List Label) :=
  { state mem chunk 0 0 with
    frames := [⟨5,pc,.i32 base :: .i32 1 :: scanLocals,labels,0,1⟩]
    stack := stack }

theorem scanLoad (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key) :
    step (code m d) (scan (input mem k) chunk 24 [.i32 65552] scanLabels) =
      .next (scan (input mem k) chunk 25 [.i32 (pick k).1] scanLabels) [] := by
  have h : step (code m d) (scan (input mem k) chunk 24 [.i32 65552] scanLabels) =
      if inBounds (state mem chunk 0 0) 65552 1 then
        Outcome.next (scan (input mem k) chunk 25 [.i32 (loadedTag (input mem k))] scanLabels) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds (state mem chunk 0 0) 65552 1 = true := by
    have pages : (state mem chunk 0 0).pages = 3 := rfl
    simp only [inBounds, pages]
    decide +kernel
  have tag : loadedTag (input mem k) = (pick k).1 := by
    cases k with
    | mk x y => cases x <;> cases y <;> refine rfl
  simp only [h, ok, ite_true, tag]

theorem scanRoot (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key)
    (f : Nat) (positive : 0 < chunk.toNat) :
    invoke (code m d) 5 [] (state (input mem k) chunk 0 0) (f + 39) =
    runGo (code m d) f (scan (input mem k) chunk 94 [] [⟨111,0,0⟩]) [] := by
  have a : ∀ n, invoke (code m d) 5 [] (state (input mem k) chunk 0 0) (n + 24) =
      runGo (code m d) n (scan (input mem k) chunk 24 [.i32 65552] scanLabels) [] := fun _ => rfl
  have b : ∀ n, runGo (code m d) (n + 8)
      (scan (input mem k) chunk 25 [.i32 (pick k).1] scanLabels) [] =
      runGo (code m d) n (scan (input mem k) chunk 85
        [.i32 (boolI32 (decide (0 < chunk.toNat)))] scanLabels) [] := by
    refine fun n => ?_
    cases k with
    | mk x y => cases x <;> cases y <;> refine rfl
  refine Eq.trans (a (f + 15)) (Eq.trans (advance _ _ _ (f + 14) [] (scanLoad m d mem chunk k))
    (Eq.trans (b (f + 6)) ?_))
  simp only [decide_eq_true positive]
  refine rfl

def row (mem : Mem) := writeBytes mem base.toNat 2 14896
def rowLog : List Store := [⟨base.toNat,2⟩]

theorem rowStart (m : Module) (d : Func) (mem : Mem) (chunk : Word) (f : Nat) :
    runGo (code m d) (f + 36) (scan mem chunk 94 [] [⟨111,0,0⟩]) [] =
    runGo (code m d) f (atLoop (state (row mem) chunk 1 0) (base + 2) 0 scanLocals) rowLog := by
  have before : ∀ n, runGo (code m d) (n + 18) (scan mem chunk 94 [] [⟨111,0,0⟩]) [] =
      runGo (code m d) n (scan mem chunk 99 [.i32 14896,.i32 base] [⟨111,0,0⟩]) [] := fun _ => rfl
  have store : step (code m d) (scan mem chunk 99 [.i32 14896,.i32 base] [⟨111,0,0⟩]) =
      if inBounds (state mem chunk 0 0) base.toNat 2 then
        Outcome.next (scan (row mem) chunk 100 [] [⟨111,0,0⟩]) rowLog
      else .trap "out of bounds store" := rfl
  have ok : inBounds (state mem chunk 0 0) base.toNat 2 = true := by
    have pages : (state mem chunk 0 0).pages = 3 := rfl
    simp only [inBounds, pages]
    decide +kernel
  have write : ∀ n, runGo (code m d) (n + 1)
      (scan mem chunk 99 [.i32 14896,.i32 base] [⟨111,0,0⟩]) [] =
      runGo (code m d) n (scan (row mem) chunk 100 [] [⟨111,0,0⟩]) rowLog := by
    refine fun n => ?_
    simp only [runGo, store, ok, ite_true, List.nil_append]
  refine Eq.trans (before (f + 18)) (Eq.trans (write (f + 17)) ?_)
  refine rfl

theorem positive (chunk : Word) : 0 < (normalized chunk).toNat := by
  cases Decidable.em (chunk ≠ 0) with
  | inl h =>
    simp only [normalized, ite_eq_left h]
    have nz : chunk.toNat ≠ 0 := by
      refine fun eq => ?_
      refine h (BitVec.eq_of_toNat_eq eq)
    omega
  | inr h =>
    simp only [normalized, ite_eq_right h]
    decide +kernel

def bodyMem (mem : Mem) (k : Key) := row (input mem k)
def scalarMem (mem : Mem) (k : Key) :=
  moved (bodyMem mem k) (base + 2) (pick k).2.1 (pick k).2.2.1
def scalarLog (k : Key) := rowLog ++ writes (base + 2) (pick k).2.2.1

theorem arenaBytes (mem : Mem) (k : Key) : holds (bodyMem mem k) 65536 (arena k) := by
  refine fun j hj => ?_
  have len := (canonical k).2.1
  have bound : j < 32 := len ▸ hj
  have lt : 65536 + j < 65568 := Nat.add_lt_add_left bound 65536
  have outside : ¬ (base.toNat ≤ 65536 + j ∧ 65536 + j < base.toNat + 2) := by
    refine fun h => ?_
    refine Nat.not_le_of_gt (Nat.lt_trans lt (by decide +kernel : 65568 < base.toNat)) h.1
  have inside : 65536 ≤ 65536 + j ∧ 65536 + j < 65568 := ⟨Nat.le_add_right _ _, lt⟩
  simp only [bodyMem, row, writeBytes, ite_eq_right outside, input, ite_eq_left inside,
    Nat.add_sub_cancel_left]
  refine rfl

theorem tableBytes (mem : Mem) (k : Key) (tableOk : holds mem 288 litTable) :
    holds (bodyMem mem k) 288 litTable := by
  refine fun j hj => ?_
  have len : litTable.length = 59 := rfl
  have lo : base.toNat = 65632 := rfl
  have outside : ¬ (base.toNat ≤ 288 + j ∧ 288 + j < base.toNat + 2) := by omega
  have before : ¬ (65536 ≤ 288 + j ∧ 288 + j < 65568) := by omega
  simp only [bodyMem, row, writeBytes, ite_eq_right outside, input, ite_eq_right before]
  refine tableOk j hj

def rootState (mem : Mem) (chunk : Word) (k : Key) :=
  root (bodyMem mem k) 3 32 65568 0 0 base chunk

theorem assembled (mem : Mem) (chunk : Word) (k : Key) :
    { clean (state mem chunk 1 0) with
      frames := [frame 389 (base + count k) (pick k).1 (.i32 1) (.i32 65552)
        (.i32 0) (.i32 0) (.i32 0) (.i32 0) outer]
      mem := moved mem (base + 2) (pick k).2.1 (pick k).2.2.1 } =
    test (moved mem (base + 2) (pick k).2.1 (pick k).2.2.1) chunk k 389 [] := rfl

theorem testState (mem : Mem) (chunk : Word) (k : Key) :
    chunkTest (rootState mem chunk k) (base + 2) cap (.i32 0) (.i32 0) (.i32 0) k =
    test (scalarMem mem k) chunk k 389 [] := by
  have hit : (base + 2).toNat + 120 ≤ cap.toNat := by decide +kernel
  have zero : loadedA (rootState mem chunk k).mem = 0 := rfl
  have pos : base + 2 + (pick k).2.2.1 = base + count k := BitVec.add_assoc _ _ _
  have r : ready (rootState mem chunk k) (base + 2) cap = state (bodyMem mem k) chunk 1 0 := by
    refine Eq.trans (ite_eq_left hit) ?_
    refine rfl
  have bytes : (state (bodyMem mem k) chunk 1 0).mem = bodyMem mem k := rfl
  simp only [chunkTest, joined, r, zero, pos, bytes, scalarMem]
  refine assembled (bodyMem mem k) chunk k

theorem traversal (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key)
    (tableOk : holds mem 288 litTable) :
    runGo (code m d) 109 (atLoop (state (bodyMem mem k) chunk 1 0) (base + 2) 0 scanLocals) rowLog =
    runGo (code m d) 27 (test (scalarMem mem k) chunk k 389 []) (scalarLog k) := by
  have ⟨_,len,tag,_⟩ := canonical k
  have afterArena : 65536 + (arena k).length ≤ (base + 2).toNat := by
    simp only [len]
    decide +kernel
  have h := (traverseRoot m prep beginFn address d (bodyMem mem k) 3 32 65568 0 0 base chunk
    (base + 2) cap 0 (.i32 65552) (.i32 0) (.i32 0) (.i32 0) (.i32 0) 27 rowLog (arena k) k
    (arenaBytes mem k) (Nat.le_of_eq len.symm) tag (tableBytes mem k tableOk)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) afterArena
    (by decide +kernel) (by decide +kernel)).1
  have hit : (base + 2).toNat + 120 ≤ cap.toNat := by decide +kernel
  simp only [Next.binding, cost, ite_eq_left hit] at h
  refine Eq.trans h ?_
  refine congrArg (fun s => runGo (code m d) 27 s (scalarLog k)) (testState mem chunk k)

theorem firstCall (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key)
    (tableOk : holds mem 288 litTable) (pos : 0 < chunk.toNat) :
    invoke (code m d) 5 [] (state (input mem k) chunk 0 0) 184 =
    if (count k).toNat < chunk.toNat then
      done (state (newline (scalarMem mem k) (base + count k)) chunk 2 1) (count k + 1)
        (scalarLog k ++ [⟨(base + count k).toNat,1⟩])
    else done (state (scalarMem mem k) chunk 1 1) (count k) (scalarLog k) := by
  refine Eq.trans (scanRoot m d mem chunk k 145 pos) (Eq.trans (rowStart m d (input mem k) chunk 109)
    (Eq.trans (traversal m d mem chunk k tableOk) (threshold m d (scalarMem mem k) chunk k (scalarLog k))))

def headBytes (k : Key) : IlkLean.Linux.Bytes := [48,58] ++ bytesFor k
def piece (mem : Mem) (n : Word) (bs : IlkLean.Linux.Bytes) :=
  n.toNat = bs.length ∧ holds mem base.toNat bs

theorem headPiece (mem : Mem) (k : Key) (tableOk : holds mem 288 litTable) :
    piece (scalarMem mem k) (count k) (headBytes k) := by
  have payload : holds (scalarMem mem k) (base + 2).toNat (bytesFor k) :=
    (output (bodyMem mem k) (base + 2) k (tableBytes mem k tableOk) (by decide +kernel)).1
  refine ⟨?_, fun j hj => ?_⟩
  · cases k with
    | mk x y => cases x <;> cases y <;> decide +kernel
  · cases j with
    | zero => refine rfl
    | succ j => cases j with
      | zero => refine rfl
      | succ j =>
        have n : (headBytes k).length = (bytesFor k).length + 2 := rfl
        have lt : j < (bytesFor k).length := Nat.lt_of_add_lt_add_right (n ▸ hj)
        have eq : base.toNat + (j + 2) = (base + 2).toNat + j := by
          have b : base.toNat = 65632 := rfl
          have p : (base + 2).toNat = 65634 := by decide +kernel
          omega
        refine Eq.trans (congrArg BitVec.toNat (congrArg (scalarMem mem k) eq)) (payload j lt)

theorem lastByte (mem : Mem) (p : Word) : (newline mem p p.toNat).toNat = 10 := by
  have inside : p.toNat ≤ p.toNat ∧ p.toNat < p.toNat + 1 := ⟨Nat.le_refl _, Nat.lt_succ_self _⟩
  simp only [newline, writeBytes, ite_eq_left inside, Nat.sub_self]
  refine rfl

theorem tailPiece (mem : Mem) : piece (newline mem base) 1 [10] := by
  refine ⟨rfl, fun j hj => ?_⟩
  have eq : j = 0 := Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hj)
  cases eq
  refine lastByte mem base

theorem fullPiece (mem : Mem) (k : Key) (tableOk : holds mem 288 litTable) :
    piece (newline (scalarMem mem k) (base + count k)) (count k + 1)
      (headBytes k ++ [10]) := by
  have ⟨len,head⟩ := headPiece mem k tableOk
  have addr : (base + count k).toNat = base.toNat + (count k).toNat := by
    cases k with
    | mk x y => cases x <;> cases y <;> decide +kernel
  have content : (∀ j : Fin (headBytes k).length,
      Flight.byteAt (headBytes k ++ [10]) j.val = Flight.byteAt (headBytes k) j.val) ∧
      Flight.byteAt (headBytes k ++ [10]) (headBytes k).length = 10 := by
    cases k with
    | mk x y => cases x <;> cases y <;> decide +kernel
  refine ⟨?_, fun j hj => ?_⟩
  · cases k with
    | mk x y => cases x <;> cases y <;> decide +kernel
  · simp only [List.length_append, List.length_cons, List.length_nil] at hj
    cases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hj) with
    | inl eq =>
      cases eq
      have e := Eq.trans addr (congrArg (Nat.add base.toNat) len)
      refine Eq.trans (congrArg BitVec.toNat (congrArg (newline (scalarMem mem k) (base + count k)) e.symm))
        (Eq.trans (lastByte _ _) content.2.symm)
    | inr lt =>
      have before : base.toNat + j < (base + count k).toNat := by
        simp only [addr, len]
        refine Nat.add_lt_add_left lt _
      have outside : ¬ ((base + count k).toNat ≤ base.toNat + j ∧
          base.toNat + j < (base + count k).toNat + 1) := by
        refine fun h => ?_
        refine Nat.not_le_of_gt before h.1
      simp only [newline, writeBytes, ite_eq_right outside]
      refine Eq.trans (head j lt) (content.1 ⟨j,lt⟩).symm

-- Each entry predicts a nonempty next result, including its entire post-state
-- and write log. Read the bytes before handing the buffer back. The remaining
-- list length decreases on every positive return; [] requires an actual zero.
abbrev Entry := Nat × Word × State × List Store × IlkLean.Linux.Bytes

def trace (machine : Module) : State → List Entry → IlkLean.Linux.Bytes → Prop
  | s, [], bs =>
    bs = [] ∧ invoke machine 5 [] s 17 = done (clean s) 0 []
  | s, (fuel,n,t,log,part) :: rest, bs =>
    0 < n.toNat ∧ invoke machine 5 [] s fuel = done t n log ∧
    invoke machine 2 [] (returned t n) 2 = done t base [] ∧
    piece t.mem n part ∧
    ∃ tail, bs = part ++ tail ∧ trace machine (returned t base) rest tail

def schedule (mem : Mem) (chunk : Word) (k : Key) : List Entry :=
  if (count k).toNat < chunk.toNat then
    [(184, count k + 1, state (newline (scalarMem mem k) (base + count k)) chunk 2 1,
      scalarLog k ++ [⟨(base + count k).toNat,1⟩], headBytes k ++ [10])]
  else
    [(184, count k, state (scalarMem mem k) chunk 1 1, scalarLog k, headBytes k),
     (33, 1, state (newline (scalarMem mem k) base) chunk 2 1, [⟨base.toNat,1⟩], [10])]

theorem collect (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key)
    (tableOk : holds mem 288 litTable) (pos : 0 < chunk.toNat) :
    trace (code m d) (returned (state (input mem k) chunk 0 0) 0)
      (schedule mem chunk k) (Flight.encode (arena k)) := by
  have bytes : Flight.encode (arena k) = headBytes k ++ [10] := (canonical k).2.2.2
  have firstRun := firstCall m d mem chunk k tableOk pos
  have nonempty : 0 < (count k).toNat ∧ 0 < (count k + 1).toNat := by
    cases k with
    | mk x y => cases x <;> cases y <;> decide +kernel
  cases Decidable.em ((count k).toNat < chunk.toNat) with
  | inl more =>
    simp only [ite_eq_left more] at firstRun
    simp only [schedule, ite_eq_left more, trace]
    refine ⟨nonempty.2, firstRun, out m d _ chunk 2 1, fullPiece mem k tableOk,
      [], ?_, rfl, exhausted m d _ chunk⟩
    simp only [List.append_nil, bytes]
  | inr yieldNow =>
    simp only [ite_eq_right yieldNow] at firstRun
    simp only [schedule, ite_eq_right yieldNow, trace]
    refine ⟨nonempty.1, firstRun, out m d _ chunk 1 1, headPiece mem k tableOk,
      [10], bytes, by decide +kernel, resumed m d _ chunk, out m d _ chunk 2 1,
      tailPiece _, [], rfl, rfl, exhausted m d _ chunk⟩

-- The host writes just the arena into prepare's returned memory. Invocations
-- reset the operand stack and frames, retaining globals, memory and page count.
def upload (s : State) (k : Key) := { s with mem := input s.mem k }

theorem stream (m : Module) (d : Func) (mem : Mem) (chunk : Word) (k : Key)
    (tableOk : holds mem 288 litTable) :
    Flight.WellFormed (arena k) ∧
    invoke (actual m d) 0 [.i32 32] (fresh mem) 58 = done (setup mem 3 cap) 65536 [] ∧
    invoke (actual m d) 1 [.i32 chunk] (upload (returned (setup mem 3 cap) 65536) k) 58 =
      done (state (input mem k) (normalized chunk) 0 0) 0 [] ∧
    trace (actual m d) (returned (state (input mem k) (normalized chunk) 0 0) 0)
      (schedule mem (normalized chunk) k) (Flight.encode (arena k)) := by
  simp only [binding]
  refine ⟨(canonical k).1, prepare m d mem, start m d mem k chunk,
    collect m d mem (normalized chunk) k tableOk (positive chunk)⟩

end Resume
