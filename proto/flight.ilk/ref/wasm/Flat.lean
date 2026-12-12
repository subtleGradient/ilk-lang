-- Pass 1 of a flat array. Layout = pages, total node count, output base,
-- cached limit and normalized chunk. Locals after pos and i are all i32.
namespace Flat
open IlkLean.Wasm Lit Next
abbrev Key := Resume.Key
abbrev Layout := Nat × Word × Word × Word × Word
def total (l : Layout) := l.2.1
def base (l : Layout) := l.2.2.1
def cap (l : Layout) := l.2.2.2.1
def chunk (l : Layout) := l.2.2.2.2
abbrev Tail := Word × Word × Word × Word × Word × Word
def zeroes : Tail := (0,0,0,0,0,0)
def locals (t : Tail) : List Val :=
  [.i32 t.1,.i32 t.2.1,.i32 t.2.2.1,.i32 t.2.2.2.1,.i32 t.2.2.2.2.1,.i32 t.2.2.2.2.2]

def world (l : Layout) (mem : Mem) (saved sp : Word) : State :=
  ⟨[],[],[.i32 (16 + 16 * total l),.i32 65552,.i32 (total l),.i32 (65552 + 16 * total l),
    .i32 saved,.i32 1,.i32 0,.i32 sp,.i32 (base l),.i32 (cap l),.i32 (chunk l)],mem,l.1⟩

def atPC (s : State) (pos i : Word) (t : Tail) (pc : Nat) (ls : List Label := outer)
    (st : List Val := []) : State :=
  { s with frames := [⟨5,pc,.i32 pos :: .i32 i :: locals t,ls,0,1⟩], stack := st }

-- A segment is valid with any remaining fuel and prior store history.
def Steps (M : Module) (n : Nat) (s t : State) (writes : List Store := []) : Prop :=
  ∀ f log, runGo M (f + n) s log = runGo M f t (log ++ writes)

theorem quiet (M : Module) (n : Nat) (s t : State)
    (h : ∀ f log, runGo M (f + n) s log = runGo M f t (pad log n)) : Steps M n s t := by
  refine fun f log => ?_
  simp only [h, unpad, List.append_nil]

theorem chain {M : Module} {n r : Nat} {s t u : State} {a b : List Store}
    (x : Steps M n s t a) (y : Steps M r t u b) : Steps M (r + n) s u (a ++ b) := by
  refine fun f log => ?_
  simp only [← Nat.add_assoc]
  refine Eq.trans (x (f+r) log) (Eq.trans (y f (log ++ a)) ?_)
  simp only [List.append_assoc]

theorem single {M : Module} {s t : State} {a : List Store}
    (h : step M s = .next t a) : Steps M 1 s t a := by
  refine fun f log => ?_
  simp only [runGo, h]

-- The very same cursor is used at PC 117 whether or not testing the chunk
-- limit just returned to the host. A fresh invocation resets pos and locals.
def again (l : Layout) (mem : Mem) (saved sp pos i : Word) (t : Tail) :=
  atPC (world l mem saved sp) pos i t 117

def check (l : Layout) (mem : Mem) (saved sp pos i : Word) (t : Tail) :=
  atPC (world l mem saved sp) pos i t 389

def yielded (l : Layout) (mem : Mem) (sp pos i : Word) :=
  Resume.returned (world l mem i sp) (pos - base l)

def boundary (M : Module) (l : Layout) (mem : Mem) (saved sp pos i : Word) (t : Tail)
    (nextState : State) : Prop :=
  if pos.toNat - (base l).toNat < (chunk l).toNat then
    nextState = again l mem saved sp pos i t ∧
    Steps M 7 (check l mem saved sp pos i t) nextState
  else
    nextState = again l mem i sp (base l) i zeroes ∧
    (pos - base l).toNat = pos.toNat - (base l).toNat ∧
    0 < (pos - base l).toNat ∧
    (∀ log, runGo M 12 (check l mem saved sp pos i t) log =
      (.done [.i32 (pos - base l)] (yielded l mem sp pos i), log)) ∧
    (∀ f, invoke M 5 [] (yielded l mem sp pos i) (f + 13) = runGo M f nextState [])

theorem save (m : Module) (d : Func) (l : Layout) (mem : Mem)
    (saved sp pos i : Word) (t : Tail) (log : List Store) :
    runGo (Resume.code m d) 7 (atPC (world l mem saved sp) pos i t 394 outer [.i32 0]) log =
    (.done [.i32 (pos - base l)] (yielded l mem sp pos i), pad log 6) := rfl

theorem restart (m : Module) (d : Func) (l : Layout) (mem : Mem) (sp pos i : Word) (f : Nat) :
    invoke (Resume.code m d) 5 [] (yielded l mem sp pos i) (f + 13) =
    runGo (Resume.code m d) f (again l mem i sp (base l) i zeroes) [] := rfl

theorem cut (m : Module) (d : Func) (l : Layout) (mem : Mem)
    (saved sp pos i : Word) (t : Tail) (lo : (base l).toNat ≤ pos.toNat)
    (positive : 0 < (chunk l).toNat) :
    ∃ s, boundary (Resume.code m d) l mem saved sp pos i t s := by
  have diff : (pos - base l).toNat = pos.toNat - (base l).toNat := by
    simp only [BitVec.toNat_sub]
    omega
  have test : ∀ f log, runGo (Resume.code m d) (f + 5) (check l mem saved sp pos i t) log =
      runGo (Resume.code m d) f (atPC (world l mem saved sp) pos i t 394 outer
        [.i32 (boolI32 (decide ((pos - base l).toNat < (chunk l).toNat)))]) (pad log 5) :=
    fun _ _ => rfl
  cases Decidable.em (pos.toNat - (base l).toNat < (chunk l).toNat) with
  | inl h =>
    refine ⟨again l mem saved sp pos i t, ?_⟩
    simp only [boundary, ite_eq_left h]
    refine ⟨True.intro, quiet _ _ _ _ ?_⟩
    refine fun f log => ?_
    refine Eq.trans (test (f + 2) log) ?_
    simp only [diff, decide_eq_true h]
    refine rfl
  | inr h =>
    refine ⟨again l mem i sp (base l) i zeroes, ?_⟩
    simp only [boundary, ite_eq_right h]
    refine ⟨True.intro, diff, by omega, ?_, restart m d l mem sp pos i⟩
    refine fun log => ?_
    refine Eq.trans (test 7 log) ?_
    simp only [diff, decide_eq_false h, unpad]
    refine Eq.trans (save m d l mem saved sp pos i t log) ?_
    simp only [unpad]

def closing : List Label := [⟨349,0,0⟩,⟨389,0,0⟩] ++ outer
def top (t : Tail) : Tail := (t.1,t.2.1,t.2.2.1,t.2.2.2.1,11264,t.2.2.2.2.2)
def left (t : Tail) (r : Word) : Tail := (t.1,t.2.1,t.2.2.1,t.2.2.2.1,11264,r)
def decMem (mem : Mem) (r : Word) := writeBytes mem 11264 4 r.toNat

theorem subtract (m : Module) (d : Func) (s : State) (pos i r : Word) (t : Tail) :
    Steps (Resume.code m d) 5 (atPC s pos i (top t) 361 closing [.i32 r])
      (atPC s pos i (left t (r - 1)) 366 closing [.i32 (r - 1),.i32 11264]) := by
  refine quiet _ _ _ _ ?_
  refine fun f log => ?_
  refine rfl

theorem decrement (m : Module) (d : Func) (l : Layout) (mem : Mem)
    (saved pos i r : Word) (t : Tail) (pages : 2 ≤ l.1)
    (counter : readBytes mem 11264 4 = r.toNat) :
    Steps (Resume.code m d) 19 (atPC (world l mem saved 1) pos i t 348)
      (atPC (world l (decMem mem (r - 1)) saved 1) pos i (left t (r - 1)) 367 closing)
      [⟨11264,4⟩] := by
  have room : inBounds (world l mem saved 1) 11264 4 = true :=
    decide_eq_true (by omega : 11264 + 4 ≤ l.1 * 65536)
  have a : Steps (Resume.code m d) 12 (atPC (world l mem saved 1) pos i t 348)
      (atPC (world l mem saved 1) pos i (top t) 360 closing [.i32 11264]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have load : step (Resume.code m d) (atPC (world l mem saved 1) pos i (top t) 360 closing [.i32 11264]) =
      if inBounds (world l mem saved 1) 11264 4 then
        Outcome.next (atPC (world l mem saved 1) pos i (top t) 361 closing
          [.i32 (BitVec.ofNat 32 (readBytes mem 11264 4))]) []
      else .trap "out of bounds load" := rfl
  have b : Steps (Resume.code m d) 1 (atPC (world l mem saved 1) pos i (top t) 360 closing [.i32 11264])
      (atPC (world l mem saved 1) pos i (top t) 361 closing [.i32 r]) := by
    refine single ?_
    simp only [load, room, ite_true, counter, BitVec.ofNat_toNat, BitVec.setWidth_eq]
  have store : step (Resume.code m d)
      (atPC (world l mem saved 1) pos i (left t (r - 1)) 366 closing [.i32 (r - 1),.i32 11264]) =
      if inBounds (world l mem saved 1) 11264 4 then
        Outcome.next (atPC (world l (decMem mem (r - 1)) saved 1) pos i (left t (r - 1)) 367 closing)
          [⟨11264,4⟩] else .trap "out of bounds store" := rfl
  refine chain (chain (chain a b) (subtract m d _ pos i r t)) (single (Eq.trans store (ite_eq_left room)))

theorem counterRead (mem : Mem) (r : Word) :
    readBytes (decMem mem r) 11264 4 = r.toNat := by
  have a : 11264 ≤ 11264 ∧ 11264 < 11268 := by decide +kernel
  have b : 11264 ≤ 11265 ∧ 11265 < 11268 := by decide +kernel
  have c : 11264 ≤ 11266 ∧ 11266 < 11268 := by decide +kernel
  have d : 11264 ≤ 11267 ∧ 11267 < 11268 := by decide +kernel
  simp only [decMem, readBytes, writeBytes, Nat.reduceAdd, Nat.reduceSub, Nat.reduceMul,
    Nat.reducePow, ite_eq_left a, ite_eq_left b, ite_eq_left c, ite_eq_left d, BitVec.toNat_ofNat]
  omega

def ptr (i : Word) := (65552 : Word) + (i <<< 4)
def field (mem : Mem) (i : Word) := BitVec.ofNat 32 (readBytes mem ((ptr i).toNat + 4) 4)
def tag (mem : Mem) (i : Word) := BitVec.ofNat 32 (readBytes mem (ptr i).toNat 1)
def fetched (mem : Mem) (i : Word) (t : Tail) (k : Key) : Tail :=
  (ptr i,(pick k).1,field mem i,t.2.2.2.1,t.2.2.2.2.1,t.2.2.2.2.2)
def reading (s : State) (pos i : Word) (t : Tail) (pc : Nat) (st : List Val) :=
  atPC s pos (i+1) (ptr i,t.2) pc outer st

theorem fetch (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (k : Key) (more : i.toNat < (total l).toNat)
    (space : (ptr i).toNat + 8 ≤ l.1 * 65536) (value : tag mem i = (pick k).1) :
    Steps (Resume.code m d) 20 (again l mem saved 1 pos i t)
      (atPC (world l mem saved 1) pos (i+1) (fetched mem i t k) 137) := by
  have cmp : ∀ s : State, Steps (Resume.code m d) 1
      (atPC s pos i t 120 outer [.i32 0]) (atPC s pos i t 121) := by
    refine fun s => ?_
    refine single rfl
  have enter : Steps (Resume.code m d) 3 (again l mem saved 1 pos i t)
      (atPC (world l mem saved 1) pos i t 120 outer [.i32 0]) := by
    have h : Steps (Resume.code m d) 3 (again l mem saved 1 pos i t)
        (atPC (world l mem saved 1) pos i t 120 outer
          [.i32 (boolI32 (decide (i.toNat ≥ (total l).toNat)))]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_false (Nat.not_le_of_gt more)] at h
    refine h
  have addr : ∀ s : State, s = world l mem saved 1 →
      Steps (Resume.code m d) 11 (atPC s pos i t 121) (reading s pos i t 132 [.i32 (ptr i)]) := by
    refine fun s h => ?_
    cases h
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have load : step (Resume.code m d) (reading (world l mem saved 1) pos i t 132 [.i32 (ptr i)]) =
      if inBounds (world l mem saved 1) (ptr i).toNat 1 then
        Outcome.next (reading (world l mem saved 1) pos i t 133 [.i32 (tag mem i)]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds (world l mem saved 1) (ptr i).toNat 1 = true :=
    decide_eq_true (by omega : (ptr i).toNat + 1 ≤ l.1 * 65536)
  have firstLoad := Eq.trans load (ite_eq_left ok)
  simp only [value] at firstLoad
  have mid : ∀ s : State, Steps (Resume.code m d) 2 (reading s pos i t 133 [.i32 (pick k).1])
      (reading s pos i (t.1,(pick k).1,t.2.2) 135 [.i32 (ptr i)]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have loadA : step (Resume.code m d)
      (reading (world l mem saved 1) pos i (t.1,(pick k).1,t.2.2) 135 [.i32 (ptr i)]) =
      if inBounds (world l mem saved 1) ((ptr i).toNat + 4) 4 then
        Outcome.next (reading (world l mem saved 1) pos i (t.1,(pick k).1,t.2.2) 136 [.i32 (field mem i)]) []
      else .trap "out of bounds load" := rfl
  have fitsA : inBounds (world l mem saved 1) ((ptr i).toNat + 4) 4 = true := decide_eq_true space
  refine chain (chain (chain enter (cmp _)) (addr _ rfl))
    (chain (chain (single firstLoad) (mid _)) (chain (single (Eq.trans loadA (ite_eq_left fitsA))) (single rfl)))

def item (p : Word) (k : Key) (u : Word) (t : Tail) : Tail :=
  (p,(pick k).1,u,t.2.2.2)

theorem reserve (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i p u : Word)
    (t : Tail) (k : Key) (room : pos.toNat + 120 ≤ (cap l).toNat) :
    Steps (Resume.code m d) 30
      (atPC (world l mem saved 1) pos i (item p k u t) 137)
      (atPC (world l mem saved 1) pos i (item p k u t) 154) := by
  have h : Steps (Resume.code m d) 28
      (atPC (world l mem saved 1) pos i (item p k u t) 137)
      (checking (world l mem saved 1) ⟨5,154,.i32 pos :: .i32 i :: locals (item p k u t),outer,0,1⟩
        pos 11 0 [.i32 (testCap pos (cap l))] []) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine Next.reserve m Resume.prep Resume.beginFn Resume.address d (world l mem saved 1)
      pos (cap l) (.i32 i) (.i32 p) (.i32 t.2.2.2.1) (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2)
      u k f log 1
  have wide : ((cap l).setWidth 64).toNat = (cap l).toNat := by
    simp only [BitVec.toNat_setWidth]
    omega
  have hit : testCap pos (cap l) = 1 := by
    simp only [testCap, irel, targetNat, wide, decide_eq_true room]
    refine rfl
  simp only [hit] at h
  have ret : Steps (Resume.code m d) 2
      (checking (world l mem saved 1) ⟨5,154,.i32 pos :: .i32 i :: locals (item p k u t),outer,0,1⟩
        pos 11 0 [.i32 1] [])
      (atPC (world l mem saved 1) pos i (item p k u t) 154) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain h ret

def depthIf : List Label := ⟨188,0,0⟩ :: outer
def sepIf : List Label := ⟨187,0,0⟩ :: depthIf
def firstIf : List Label := ⟨186,0,0⟩ :: sepIf
def flag (fst : Bool) : Nat := if fst then 1 else 0
def dest (pos : Word) (fst : Bool) := if fst then pos else pos + 1
def punct (mem : Mem) (pos : Word) (fst : Bool) :=
  if fst then writeBytes mem 11269 1 0 else writeBytes mem pos.toNat 1 44
def sepLog (pos : Word) (fst : Bool) : List Store :=
  [⟨if fst then 11269 else pos.toNat,1⟩]

theorem chooseSep (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i p u : Word)
    (t : Tail) (k : Key) (fst : Bool) (pages : 2 ≤ l.1)
    (kind : readBytes mem 11268 1 = 5) (firstByte : readBytes mem 11269 1 = flag fst) :
    Steps (Resume.code m d) 19 (atPC (world l mem saved 1) pos i (item p k u t) 154)
      (atPC (world l mem saved 1) pos i (top (item p k u t)) 173 sepIf [.i32 (BitVec.ofNat 32 (flag fst))]) := by
  have a : ∀ s : State, s = world l mem saved 1 →
      Steps (Resume.code m d) 12 (atPC s pos i (item p k u t) 154)
        (atPC s pos i (top (item p k u t)) 166 depthIf [.i32 11264,.i32 0]) := by
    refine fun s h => ?_
    cases h
    cases k with
    | mk x y =>
      cases x <;> cases y <;> refine quiet _ _ _ _ ?_ <;> refine fun _ _ => ?_ <;> refine rfl
  have b : ∀ r : Tail, step (Resume.code m d)
      (atPC (world l mem saved 1) pos i r 166 depthIf [.i32 11264,.i32 0]) =
      if inBounds (world l mem saved 1) 11268 1 then Outcome.next
        (atPC (world l mem saved 1) pos i r 167 depthIf [.i32 (BitVec.ofNat 32 (readBytes mem 11268 1)),.i32 0]) []
      else .trap "out of bounds load" := fun _ => rfl
  have c : ∀ r : Tail, ∀ s : State, Steps (Resume.code m d) 5
      (atPC s pos i (top r) 167 depthIf [.i32 5,.i32 0])
      (atPC s pos i (top r) 172 sepIf [.i32 11264]) := by
    refine fun r s => ?_
    refine quiet _ _ _ _ ?_
    refine fun _ _ => ?_ <;> refine rfl
  have e : ∀ r : Tail, step (Resume.code m d) (atPC (world l mem saved 1) pos i r 172 sepIf [.i32 11264]) =
      if inBounds (world l mem saved 1) 11269 1 then Outcome.next
        (atPC (world l mem saved 1) pos i r 173 sepIf [.i32 (BitVec.ofNat 32 (readBytes mem 11269 1))]) []
      else .trap "out of bounds load" := fun _ => rfl
  have ok : inBounds (world l mem saved 1) 11268 1 = true :=
    decide_eq_true (by omega : 11268 + 1 ≤ l.1 * 65536)
  have yes : inBounds (world l mem saved 1) 11269 1 = true :=
    decide_eq_true (by omega : 11269 + 1 ≤ l.1 * 65536)
  have h := Eq.trans (b (top (item p k u t))) (ite_eq_left ok)
  have j := Eq.trans (e (top (item p k u t))) (ite_eq_left yes)
  simp only [kind] at h
  simp only [firstByte] at j
  refine chain (chain (a _ rfl) (single h)) (chain (c (item p k u t) _) (single j))

def sepCost (fst : Bool) : Nat := if fst then 7 else 11
theorem separator (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (fst : Bool) (pages : 2 ≤ l.1) (space : pos.toNat + 1 ≤ l.1 * 65536) :
    Steps (Resume.code m d) (sepCost fst)
      (atPC (world l mem saved 1) pos i (top t) 173 sepIf [.i32 (BitVec.ofNat 32 (flag fst))])
      (atPC (world l (punct mem pos fst) saved 1) (dest pos fst) i (top t) 188) (sepLog pos fst) := by
  cases fst with
  | true =>
    have a : Steps (Resume.code m d) 3 (atPC (world l mem saved 1) pos i (top t) 173 sepIf [.i32 1])
        (atPC (world l mem saved 1) pos i (top t) 176 firstIf [.i32 0,.i32 11264]) := by
      refine quiet _ _ _ _ ?_
      refine fun _ _ => ?_ <;> refine rfl
    have b : step (Resume.code m d) (atPC (world l mem saved 1) pos i (top t) 176 firstIf [.i32 0,.i32 11264]) =
        if inBounds (world l mem saved 1) 11269 1 then Outcome.next
          (atPC (world l (punct mem pos true) saved 1) pos i (top t) 177 firstIf) (sepLog pos true)
        else .trap "out of bounds store" := rfl
    have c : ∀ s : State, Steps (Resume.code m d) 3 (atPC s pos i (top t) 177 firstIf)
        (atPC s pos i (top t) 188) := by
      refine fun s => ?_
      refine quiet _ _ _ _ ?_
      refine fun _ _ => ?_ <;> refine rfl
    have ok : inBounds (world l mem saved 1) 11269 1 = true :=
      decide_eq_true (by omega : 11269 + 1 ≤ l.1 * 65536)
    refine chain (chain a (single (Eq.trans b (ite_eq_left ok)))) (c _)
  | false =>
    have a : Steps (Resume.code m d) 3 (atPC (world l mem saved 1) pos i (top t) 173 sepIf [.i32 0])
        (atPC (world l mem saved 1) pos i (top t) 180 firstIf [.i32 44,.i32 pos]) := by
      refine quiet _ _ _ _ ?_
      refine fun _ _ => ?_ <;> refine rfl
    have b : step (Resume.code m d) (atPC (world l mem saved 1) pos i (top t) 180 firstIf [.i32 44,.i32 pos]) =
        if inBounds (world l mem saved 1) pos.toNat 1 then Outcome.next
          (atPC (world l (punct mem pos false) saved 1) pos i (top t) 181 firstIf) (sepLog pos false)
        else .trap "out of bounds store" := rfl
    have c : ∀ s : State, Steps (Resume.code m d) 7 (atPC s pos i (top t) 181 firstIf)
        (atPC s (pos + 1) i (top t) 188) := by
      refine fun s => ?_
      refine quiet _ _ _ _ ?_
      refine fun _ _ => ?_ <;> refine rfl
    have ok : inBounds (world l mem saved 1) pos.toNat 1 = true := decide_eq_true space
    refine chain (chain a (single (Eq.trans b (ite_eq_left ok)))) (c _)

def depth (r : Word) : Word := if r = 0 then 0 else 1
def endPos (pos r : Word) := if r = 0 then pos + 1 else pos
def closeMem (mem : Mem) (pos r : Word) := if r = 0 then writeBytes mem pos.toNat 1 93 else mem
def closeLog (pos r : Word) : List Store := if r = 0 then [⟨pos.toNat,1⟩] else []
def closeCost (r : Word) : Nat := if r = 0 then 24 else 2

theorem bracket (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (pages : 2 ≤ l.1) (space : pos.toNat + 1 ≤ l.1 * 65536)
    (kind : readBytes mem 11268 1 = 5) :
    Steps (Resume.code m d) 24 (atPC (world l mem saved 1) pos i (left t 0) 367 closing)
      (check l (writeBytes mem pos.toNat 1 93) saved 0 (pos+1) i (left t 0)) [⟨pos.toNat,1⟩] := by
  have a : ∀ s : State, Steps (Resume.code m d) 6 (atPC s pos i (left t 0) 367 closing)
      (atPC s pos i (left t 0) 373 closing [.i32 11264,.i32 125,.i32 93,.i32 pos]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have b : step (Resume.code m d) (atPC (world l mem saved 1) pos i (left t 0) 373 closing
      [.i32 11264,.i32 125,.i32 93,.i32 pos]) =
      if inBounds (world l mem saved 1) 11268 1 then Outcome.next
        (atPC (world l mem saved 1) pos i (left t 0) 374 closing
          [.i32 (BitVec.ofNat 32 (readBytes mem 11268 1)),.i32 125,.i32 93,.i32 pos]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds (world l mem saved 1) 11268 1 = true :=
    decide_eq_true (by omega : 11268 + 1 ≤ l.1 * 65536)
  have h := Eq.trans b (ite_eq_left ok)
  simp only [kind] at h
  have c : ∀ s : State, Steps (Resume.code m d) 3
      (atPC s pos i (left t 0) 374 closing [.i32 5,.i32 125,.i32 93,.i32 pos])
      (atPC s pos i (left t 0) 377 closing [.i32 93,.i32 pos]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have store : step (Resume.code m d) (atPC (world l mem saved 1) pos i (left t 0) 377 closing [.i32 93,.i32 pos]) =
      if inBounds (world l mem saved 1) pos.toNat 1 then Outcome.next
        (atPC (world l (writeBytes mem pos.toNat 1 93) saved 1) pos i (left t 0) 378 closing)
          [⟨pos.toNat,1⟩] else .trap "out of bounds store" := rfl
  have fit : inBounds (world l mem saved 1) pos.toNat 1 = true := decide_eq_true space
  have e : ∀ x : Mem, Steps (Resume.code m d) 13 (atPC (world l x saved 1) pos i (left t 0) 378 closing)
      (check l x saved 0 (pos+1) i (left t 0)) := by
    refine fun x => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain (chain (chain (a _) (single h)) (c _)) (chain (single (Eq.trans store (ite_eq_left fit))) (e _))

theorem close (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i r : Word)
    (t : Tail) (pages : 2 ≤ l.1) (space : pos.toNat + 1 ≤ l.1 * 65536)
    (kind : readBytes mem 11268 1 = 5) :
    Steps (Resume.code m d) (closeCost r) (atPC (world l mem saved 1) pos i (left t r) 367 closing)
      (check l (closeMem mem pos r) saved (depth r) (endPos pos r) i (left t r)) (closeLog pos r) := by
  cases Decidable.em (r = 0) with
  | inl z =>
    cases z
    refine bracket m d l mem saved pos i t pages space kind
  | inr nz =>
    have a : ∀ s : State, Steps (Resume.code m d) 1 (atPC s pos i (left t r) 367 closing)
        (atPC s pos i (left t r) 368 closing [.i32 r]) := by
      refine fun s => ?_
      refine single rfl
    have b : ∀ s : State, step (Resume.code m d) (atPC s pos i (left t r) 368 closing [.i32 r]) =
        if r = 0 then Outcome.next (atPC s pos i (left t r) 369 closing) []
        else Outcome.next (atPC s pos i (left t r) 389) [] := by
      refine fun s => ?_
      refine rfl
    simp only [depth, endPos, closeMem, closeLog, closeCost, ite_eq_right nz]
    refine chain (a _) (single (Eq.trans (b _) (ite_eq_right nz)))

def emitMem (mem : Mem) (pos : Word) (fst : Bool) (k : Key) :=
  moved (punct mem pos fst) (dest pos fst) (pick k).2.1 (pick k).2.2.1
def nextPos (pos : Word) (fst : Bool) (k : Key) := dest pos fst + (pick k).2.2.1
def emitLog (pos : Word) (fst : Bool) (k : Key) :=
  sepLog pos fst ++ writes (dest pos fst) (pick k).2.2.1

theorem emit (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (k : Key) (fst : Bool) (pages : 2 ≤ l.1) (limit : l.1 ≤ 65536)
    (valid : (cap l).toNat ≤ l.1 * 65536) (lo : 65536 ≤ pos.toNat)
    (room : pos.toNat + 120 ≤ (cap l).toNat)
    (more : i.toNat < (total l).toNat) (space : (ptr i).toNat + 8 ≤ l.1 * 65536)
    (value : tag mem i = (pick k).1) (kind : readBytes mem 11268 1 = 5)
    (firstByte : readBytes mem 11269 1 = flag fst) :
    Steps (Resume.code m d) (25 + (sepCost fst + 69)) (again l mem saved 1 pos i t)
      (atPC (world l (emitMem mem pos fst k) saved 1) (nextPos pos fst k) (i+1)
        (top (fetched mem i t k)) 348) (emitLog pos fst k) := by
  have a := fetch m d l mem saved pos i t k more space value
  have b := reserve m d l mem saved pos (i+1) (ptr i) (field mem i) t k room
  have c := chooseSep m d l mem saved pos (i+1) (ptr i) (field mem i) t k fst pages kind firstByte
  have e := separator m d l mem saved pos (i+1) (fetched mem i t k) fst pages (by omega)
  have dst : 65536 ≤ (dest pos fst).toNat ∧ (dest pos fst).toNat + 104 ≤ l.1 * 65536 := by
    have one : (1 : Word).toNat = 1 := rfl
    cases fst <;> simp only [dest, Bool.false_eq_true, ite_false, ite_true, BitVec.toNat_add, one]
      <;> and_intros <;> omega
  have lit : Steps (Resume.code m d) 25
      (atPC (world l (punct mem pos fst) saved 1) (dest pos fst) (i+1) (top (fetched mem i t k)) 188)
      (atPC (world l (emitMem mem pos fst k) saved 1) (nextPos pos fst k) (i+1)
        (top (fetched mem i t k)) 348) (writes (dest pos fst) (pick k).2.2.1) := by
    refine fun f log => ?_
    refine (Next.literal m Resume.prep Resume.beginFn Resume.address d
      (world l (punct mem pos fst) saved 1) (dest pos fst) (.i32 (i+1)) (.i32 (ptr i))
      (.i32 (field mem i)) (.i32 t.2.2.2.1) (.i32 11264) (.i32 t.2.2.2.2.2)
      k f log dst.1 dst.2 limit).1
  refine chain (chain (chain (chain a b) c) e) lit

end Flat
