-- Pass 1 of a flat array. Layout = pages, total node count, output base,
-- cached limit, normalized chunk, arena size and model-row ID. Locals after pos and i are all i32.
namespace Flat
open IlkLean.Wasm Lit Next
abbrev Key := Resume.Key
abbrev Layout := Nat × Word × Word × Word × Word × Word × Word
def total (l : Layout) := l.2.1
def base (l : Layout) := l.2.2.1
def cap (l : Layout) := l.2.2.2.1
def chunk (l : Layout) := l.2.2.2.2.1
def arenaSize (l : Layout) := l.2.2.2.2.2.1
def modelId (l : Layout) := l.2.2.2.2.2.2
abbrev Tail := Word × Word × Word × Word × Word × Word
def zeroes : Tail := (0,0,0,0,0,0)
def locals (t : Tail) : List Val :=
  [.i32 t.1,.i32 t.2.1,.i32 t.2.2.1,.i32 t.2.2.2.1,.i32 t.2.2.2.2.1,.i32 t.2.2.2.2.2]

def world (l : Layout) (mem : Mem) (saved sp : Word) : State :=
  ⟨[],[],[.i32 (arenaSize l),.i32 65552,.i32 (total l),.i32 (65552 + 16 * total l),
    .i32 saved,.i32 1,.i32 (modelId l),.i32 sp,.i32 (base l),.i32 (cap l),.i32 (chunk l)],mem,l.1⟩

def atPC (s : State) (pos i : Word) (t : Tail) (pc : Nat) (ls : List Label := outer)
    (st : List Val := []) : State :=
  { s with frames := [⟨5,pc,.i32 pos :: .i32 i :: locals t,ls,0,1⟩], stack := st }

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
    (base l).toNat + (pos - base l).toNat ≤ l.1 * 65536 ∧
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
    (positive : 0 < (chunk l).toNat) (high : pos.toNat ≤ l.1 * 65536) :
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
    refine ⟨True.intro, diff, by omega, by omega, ?_, restart m d l mem sp pos i⟩
    refine fun log => ?_
    refine Eq.trans (test 7 log) ?_
    simp only [diff, decide_eq_false h, unpad]
    refine Eq.trans (save m d l mem saved sp pos i t log) ?_
    simp only [unpad]

def closing : List Label := [⟨349,0,0⟩,⟨389,0,0⟩] ++ outer
def top (t : Tail) : Tail := (t.1,t.2.1,t.2.2.1,t.2.2.2.1,11264,t.2.2.2.2.2)
def left (t : Tail) (r : Word) : Tail := (t.1,t.2.1,t.2.2.1,t.2.2.2.1,11264,r)
def decMem (mem : Mem) (r : Word) := writeBytes mem 11264 4 r.toNat

-- The top is addressed by the live global depth, not by the node cursor.
def slot (sp : Word) : Word := 11256 + (sp <<< 3)
def onTop (sp : Word) (t : Tail) : Tail := (t.1,t.2.1,t.2.2.1,t.2.2.2.1,slot sp,t.2.2.2.2.2)
def withRem (sp : Word) (t : Tail) (r : Word) : Tail := (t.1,t.2.1,t.2.2.1,t.2.2.2.1,slot sp,r)
def setCount (mem : Mem) (sp r : Word) := writeBytes mem (slot sp).toNat 4 r.toNat
def markItem (mem : Mem) (pos sp : Word) (fst : Bool) :=
  if fst then writeBytes mem ((slot sp).toNat+5) 1 0 else writeBytes mem pos.toNat 1 44
def itemLog (pos sp : Word) (fst : Bool) : List Store :=
  [⟨if fst then (slot sp).toNat+5 else pos.toNat,1⟩]

theorem subtractAt (m : Module) (d : Func) (s : State) (sp pos i r : Word) (t : Tail) :
    Steps (Resume.code m d) 5 (atPC s pos i (onTop sp t) 361 closing [.i32 r])
      (atPC s pos i (withRem sp t (r - 1)) 366 closing [.i32 (r - 1),.i32 (slot sp)]) := by
  refine quiet _ _ _ _ ?_
  refine fun f log => ?_
  refine rfl

theorem decrementAt (m : Module) (d : Func) (l : Layout) (mem : Mem)
    (saved sp pos i r : Word) (t : Tail) (pages : (slot sp).toNat+6 ≤ l.1*65536)
    (nz : sp ≠ 0) (counter : readBytes mem (slot sp).toNat 4 = r.toNat) :
    Steps (Resume.code m d) 17 (atPC (world l mem saved sp) pos i t 350 closing)
      (atPC (world l (setCount mem sp (r - 1)) saved sp) pos i (withRem sp t (r - 1)) 367 closing)
      [⟨(slot sp).toNat,4⟩] := by
  have room : inBounds (world l mem saved sp) (slot sp).toNat 4 = true :=
    decide_eq_true (by omega : (slot sp).toNat + 4 ≤ l.1 * 65536)
  have test : Steps (Resume.code m d) 2 (atPC (world l mem saved sp) pos i t 350 closing)
      (atPC (world l mem saved sp) pos i t 352 closing [.i32 (boolI32 (decide (sp = 0)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [decide_eq_false nz] at test
  have a : Steps (Resume.code m d) 8 (atPC (world l mem saved sp) pos i t 352 closing [.i32 0])
      (atPC (world l mem saved sp) pos i (onTop sp t) 360 closing [.i32 (slot sp)]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have load : step (Resume.code m d) (atPC (world l mem saved sp) pos i (onTop sp t) 360 closing [.i32 (slot sp)]) =
      if inBounds (world l mem saved sp) (slot sp).toNat 4 then
        Outcome.next (atPC (world l mem saved sp) pos i (onTop sp t) 361 closing
          [.i32 (BitVec.ofNat 32 (readBytes mem (slot sp).toNat 4))]) []
      else .trap "out of bounds load" := rfl
  have b : Steps (Resume.code m d) 1 (atPC (world l mem saved sp) pos i (onTop sp t) 360 closing [.i32 (slot sp)])
      (atPC (world l mem saved sp) pos i (onTop sp t) 361 closing [.i32 r]) := by
    refine single ?_
    simp only [load, room, ite_true, counter, BitVec.ofNat_toNat, BitVec.setWidth_eq]
  have store : step (Resume.code m d)
      (atPC (world l mem saved sp) pos i (withRem sp t (r - 1)) 366 closing [.i32 (r - 1),.i32 (slot sp)]) =
      if inBounds (world l mem saved sp) (slot sp).toNat 4 then
        Outcome.next (atPC (world l (setCount mem sp (r - 1)) saved sp) pos i (withRem sp t (r - 1)) 367 closing)
          [⟨(slot sp).toNat,4⟩] else .trap "out of bounds store" := rfl
  refine chain (chain (chain (chain test a) b) (subtractAt m d _ sp pos i r t)) (single (Eq.trans store (ite_eq_left room)))

theorem decrement (m : Module) (d : Func) (l : Layout) (mem : Mem)
    (saved pos i r : Word) (t : Tail) (pages : 2 ≤ l.1)
    (counter : readBytes mem 11264 4 = r.toNat) :
    Steps (Resume.code m d) 19 (atPC (world l mem saved 1) pos i t 348)
      (atPC (world l (decMem mem (r - 1)) saved 1) pos i (left t (r - 1)) 367 closing)
      [⟨11264,4⟩] := by
  have enter : Steps (Resume.code m d) 2 (atPC (world l mem saved 1) pos i t 348)
      (atPC (world l mem saved 1) pos i t 350 closing) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain enter (decrementAt m d l mem saved 1 pos i r t (by omega : 11264+6 ≤ l.1*65536) (by decide) counter)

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

theorem fetchPath (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (sp kind : Word) (more : i.toNat < (total l).toNat)
    (space : (ptr i).toNat + 8 ≤ l.1 * 65536) (value : tag mem i = kind) :
    Quote.NodePath (Resume.code m d) (ptr i).toNat 20 (again l mem saved sp pos i t)
      (atPC (world l mem saved sp) pos (i+1) (ptr i,kind,field mem i,t.2.2.2) 137) := by
  have cmp : ∀ s : State, Quote.NodePath (Resume.code m d) (ptr i).toNat 1
      (atPC s pos i t 120 outer [.i32 0]) (atPC s pos i t 121) := by
    refine fun s => ?_
    refine Quote.nodeClean (Quote.cleanOne rfl (by refine fun _ _ => ?_; refine rfl))
  have enter : Quote.NodePath (Resume.code m d) (ptr i).toNat 3 (again l mem saved sp pos i t)
      (atPC (world l mem saved sp) pos i t 120 outer [.i32 0]) := by
    have h : Quote.NodePath (Resume.code m d) (ptr i).toNat 3 (again l mem saved sp pos i t)
        (atPC (world l mem saved sp) pos i t 120 outer
          [.i32 (boolI32 (decide (i.toNat ≥ (total l).toNat)))]) := by
      refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_false (Nat.not_le_of_gt more)] at h
    refine h
  have addr : ∀ s : State, s = world l mem saved sp →
      Quote.NodePath (Resume.code m d) (ptr i).toNat 11 (atPC s pos i t 121) (reading s pos i t 132 [.i32 (ptr i)]) := by
    refine fun s h => ?_
    cases h
    refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
    refine fun f log => ?_
    refine rfl
  have load : step (Resume.code m d) (reading (world l mem saved sp) pos i t 132 [.i32 (ptr i)]) =
      if inBounds (world l mem saved sp) (ptr i).toNat 1 then
        Outcome.next (reading (world l mem saved sp) pos i t 133 [.i32 (tag mem i)]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds (world l mem saved sp) (ptr i).toNat 1 = true :=
    decide_eq_true (by omega : (ptr i).toNat + 1 ≤ l.1 * 65536)
  have firstLoad := Eq.trans load (ite_eq_left ok)
  simp only [value] at firstLoad
  have mid : ∀ s : State, Quote.NodePath (Resume.code m d) (ptr i).toNat 2 (reading s pos i t 133 [.i32 kind])
      (reading s pos i (t.1,kind,t.2.2) 135 [.i32 (ptr i)]) := by
    refine fun s => ?_
    refine Quote.nodeClean (Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
    refine fun f log => ?_
    refine rfl
  have loadA : step (Resume.code m d)
      (reading (world l mem saved sp) pos i (t.1,kind,t.2.2) 135 [.i32 (ptr i)]) =
      if inBounds (world l mem saved sp) ((ptr i).toNat + 4) 4 then
        Outcome.next (reading (world l mem saved sp) pos i (t.1,kind,t.2.2) 136 [.i32 (field mem i)]) []
      else .trap "out of bounds load" := rfl
  have fitsA : inBounds (world l mem saved sp) ((ptr i).toNat + 4) 4 = true := decide_eq_true space
  refine Quote.nodeJoin (Quote.nodeJoin (Quote.nodeJoin enter (cmp _)) (addr _ rfl))
    (Quote.nodeJoin
      (Quote.nodeJoin (Quote.nodeLoad 0 1 (by decide) firstLoad (by refine fun _ _ => ?_; refine rfl)) (mid _))
      (Quote.nodeJoin
        (Quote.nodeLoad 4 4 (by decide) (Eq.trans loadA (ite_eq_left fitsA)) (by refine fun _ _ => ?_; refine rfl))
        (Quote.nodeClean (Quote.cleanOne rfl (by refine fun _ _ => ?_; refine rfl)))))

theorem fetch (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (sp kind : Word) (more : i.toNat < (total l).toNat)
    (space : (ptr i).toNat + 8 ≤ l.1 * 65536) (value : tag mem i = kind) :
    Steps (Resume.code m d) 20 (again l mem saved sp pos i t)
      (atPC (world l mem saved sp) pos (i+1) (ptr i,kind,field mem i,t.2.2.2) 137) :=
  (fetchPath m d l mem saved pos i t sp kind more space value).1

-- ensure uses i64 until the page delta is narrowed for memory.grow.
def wanted (pos : Word) (need : Wide) : Wide := pos.setWidth 64 + need + 16
def pageCount (endByte : Nat) := (endByte + 65535) / 65536
def extra (endByte : Wide) (pages : Nat) : Word :=
  ((endByte - capacity pages + 65535) >>> 16).setWidth 32

theorem wantedNat (pos : Word) (need : Wide) (fits : pos.toNat + need.toNat + 16 ≤ 2^32) :
    (wanted pos need).toNat = pos.toNat + need.toNat + 16 := by
  have x : (16 : Wide).toNat = 16 := rfl
  simp only [wanted,BitVec.toNat_add,BitVec.toNat_setWidth,x]
  omega

theorem rounded (n : Nat) (fits : n ≤ 2^32) :
    n ≤ pageCount n * 65536 ∧ pageCount n * 65536 < n + 65536 ∧ pageCount n ≤ 65536 := by
  simp only [pageCount]
  and_intros <;> omega

theorem extraNat (goal : Wide) (pages : Nat) (fits : goal.toNat ≤ 2^32)
    (grow : pages * 65536 < goal.toNat) :
    pages + (extra goal pages).toNat = pageCount goal.toNat := by
  have x : (65535 : Wide).toNat = 65535 := rfl
  simp only [extra,BitVec.toNat_setWidth,BitVec.toNat_add,BitVec.toNat_sub,
    BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow,x,capacityNat pages (by omega),pageCount]
  omega

-- At 65536 pages the i32 shift deliberately wraps to zero before subtracting 16.
theorem cachedNat (pages : Nat) (positive : 0 < pages) (max : pages ≤ 65536) :
    (cached pages).toNat + 16 = pages * 65536 := by
  have x : (16 : Word).toNat = 16 := rfl
  simp only [cached,BitVec.toNat_sub,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,BitVec.toNat_ofNat,x]
  omega

def ensuring (s : State) (fr : Frame) (pos : Word) (need : Wide)
    (pc : Nat) (haveBytes : Wide) (st : List Val) (ls : List Label := []) : State :=
  { s with
    frames := [⟨4,pc,[.i32 pos,.i64 need,.i64 (wanted pos need),.i64 haveBytes],ls,0,0⟩,fr]
    stack := st }

def resized (s : State) (sp : Word) (pages : Nat) :=
  env { s with pages := pages } (cached pages) sp

theorem growMany (m : Module) (d : Func) (s : State) (fr : Frame) (pos limit sp : Word)
    (need : Wide) (fits : (wanted pos need).toNat ≤ 2^32)
    (grow : s.pages * 65536 < (wanted pos need).toNat) :
    Quote.Clean (Resume.code m d) 21
      (ensuring (env s limit sp) fr pos need 22 (capacity s.pages) [.i32 1])
      { resized s sp (pageCount (wanted pos need).toNat) with frames := [fr] } := by
  have deltaEq := extraNat (wanted pos need) s.pages fits grow
  have max := (rounded _ fits).2.2
  have before : Quote.Clean (Resume.code m d) 4
      (ensuring (env s limit sp) fr pos need 22 (capacity s.pages) [.i32 1])
      (ensuring (env s limit sp) fr pos need 26 (capacity s.pages)
        [.i64 (wanted pos need - capacity s.pages)] [⟨38,0,0⟩]) := by
    refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
    refine fun f log => ?_
    refine rfl
  have bias := Quote.cleanOne (rounding m Resume.prep Resume.beginFn Resume.address d (env s limit sp) fr
    [.i32 pos,.i64 need,.i64 (wanted pos need),.i64 (capacity s.pages)] (wanted pos need - capacity s.pages)) (by refine fun _ _ => ?_; refine rfl)
  have after : Quote.Clean (Resume.code m d) 4
      (ensuring (env s limit sp) fr pos need 27 (capacity s.pages)
        [.i64 65535,.i64 (wanted pos need - capacity s.pages)] [⟨38,0,0⟩])
      (ensuring (env s limit sp) fr pos need 31 (capacity s.pages)
        [.i32 (extra (wanted pos need) s.pages)] [⟨38,0,0⟩]) := by
    refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
    refine fun f log => ?_
    refine rfl
  have b : step (Resume.code m d) (ensuring (env s limit sp) fr pos need 31 (capacity s.pages)
        [.i32 (extra (wanted pos need) s.pages)] [⟨38,0,0⟩]) =
      if s.pages + (extra (wanted pos need) s.pages).toNat ≤ 65536 then Outcome.next
        (ensuring { env s limit sp with pages := s.pages + (extra (wanted pos need) s.pages).toNat }
          fr pos need 32 (capacity s.pages) [.i32 (BitVec.ofNat 32 s.pages)] [⟨38,0,0⟩]) []
      else Outcome.next (ensuring (env s limit sp) fr pos need 32 (capacity s.pages)
        [.i32 (BitVec.ofInt 32 (-1))] [⟨38,0,0⟩]) [] := rfl
  simp only [deltaEq,ite_eq_left max] at b
  have c : ∀ p, Quote.Clean (Resume.code m d) 2
      (ensuring { env s limit sp with pages := p } fr pos need 32 (capacity s.pages)
        [.i32 (BitVec.ofNat 32 s.pages)] [⟨38,0,0⟩])
      (ensuring { env s limit sp with pages := p } fr pos need 34 (capacity s.pages)
        [.i32 (boolI32 (irel .ltS (BitVec.ofNat 32 s.pages) 0))] [⟨38,0,0⟩]) := by
    refine fun p => ?_
    refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
    refine fun f log => ?_
    refine rfl
  simp only [sign s.pages (by omega)] at c
  have e : ∀ p, Quote.Clean (Resume.code m d) 9
      (ensuring { env s limit sp with pages := p } fr pos need 34 (capacity s.pages)
        [.i32 0] [⟨38,0,0⟩])
      { resized s sp p with frames := [fr] } := by
    refine fun p => ?_
    refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
    refine fun f log => ?_
    refine rfl
  refine Quote.cleanChain (Quote.cleanChain (Quote.cleanChain (Quote.cleanChain before bias) after) (Quote.cleanOne b (by refine fun _ _ => ?_; refine rfl))) (Quote.cleanChain (c _) (e _))

def ensureCost (pages : Nat) (limit : Word) (goal : Nat) :=
  if goal ≤ limit.toNat then 2 else if goal ≤ pages*65536 then 17 else 30
def ensured (s : State) (sp limit : Word) (goal : Nat) :=
  if goal ≤ limit.toNat then env s limit sp
  else resized s sp (if goal ≤ s.pages*65536 then s.pages else pageCount goal)

theorem ensureRoute (m : Module) (d : Func) (s : State) (fr : Frame) (pos limit sp : Word)
    (need : Wide) (max : s.pages ≤ 65536) (valid : limit.toNat ≤ s.pages*65536)
    (fits : pos.toNat + need.toNat + 16 ≤ 2^32) :
    let goal := pos.toNat + need.toNat + 16
    let post := ensured s sp limit goal
    Quote.Clean (Resume.code m d) (ensureCost s.pages limit goal)
      (ensuring (env s limit sp) fr pos need 11 0
        [.i32 (boolI32 (irel .leU (wanted pos need) (limit.setWidth 64)))])
      { post with frames := [fr] } ∧
    goal ≤ post.pages*65536 ∧ s.pages ≤ post.pages ∧ post.pages ≤ 65536 ∧ post.mem = s.mem := by
  have value := wantedNat pos need fits
  have wide : (limit.setWidth 64).toNat = limit.toNat := by
    simp only [BitVec.toNat_setWidth]
    omega
  have test : irel .leU (wanted pos need) (limit.setWidth 64) =
      decide (pos.toNat + need.toNat + 16 ≤ limit.toNat) := by simp only [irel,value,wide]
  cases (by omega : pos.toNat + need.toNat + 16 ≤ limit.toNat ∨ limit.toNat < pos.toNat + need.toNat + 16) with
  | inl hit =>
    simp only [ensureCost,ensured,ite_eq_left hit,test,decide_eq_true hit]
    refine ⟨Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_,Nat.le_trans hit valid,Nat.le_refl _,max,rfl⟩
    refine fun f log => ?_
    refine rfl
  | inr miss =>
    have no := Nat.not_le_of_gt miss
    simp only [ensureCost,ensured,ite_eq_right no,test,decide_eq_false no]
    have measureSize : Quote.Clean (Resume.code m d) 9
        (ensuring (env s limit sp) fr pos need 11 0 [.i32 0])
        (ensuring (env s limit sp) fr pos need 22 (capacity s.pages)
          [.i32 (boolI32 (irel .gtU (wanted pos need) (capacity s.pages)))]) := by
      refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun f log => ?_
      refine rfl
    simp only [irel,value,capacityNat s.pages max] at measureSize
    cases (by omega : pos.toNat + need.toNat + 16 ≤ s.pages*65536 ∨ s.pages*65536 < pos.toNat + need.toNat + 16) with
    | inl enough =>
      simp only [decide_eq_false (Nat.not_lt_of_ge enough)] at measureSize
      simp only [ite_eq_left enough]
      refine ⟨Quote.cleanChain measureSize (Quote.cleanQuiet _ 8 _ _ (by refine fun _ _ => ?_; refine rfl) ?_),enough,Nat.le_refl _,max,rfl⟩
      refine fun f log => ?_
      refine rfl
    | inr grow =>
      simp only [decide_eq_true grow] at measureSize
      simp only [ite_eq_right (Nat.not_le_of_gt grow)]
      have h := growMany m d s fr pos limit sp need (by omega) (by omega)
      simp only [value] at h
      have ⟨bound,_,limitOk⟩ := rounded _ fits
      have monotone : s.pages ≤ pageCount (pos.toNat + need.toNat + 16) := by omega
      refine ⟨Quote.cleanChain measureSize h,bound,monotone,limitOk,rfl⟩

theorem ensurePlan (m : Module) (d : Func) (s : State) (fr : Frame) (pos limit sp : Word)
    (need : Wide) (max : s.pages ≤ 65536) (valid : limit.toNat ≤ s.pages*65536)
    (fits : pos.toNat + need.toNat + 16 ≤ 2^32) :
    let goal := pos.toNat + need.toNat + 16
    let post := ensured s sp limit goal
    Steps (Resume.code m d) (ensureCost s.pages limit goal)
      (ensuring (env s limit sp) fr pos need 11 0
        [.i32 (boolI32 (irel .leU (wanted pos need) (limit.setWidth 64)))])
      { post with frames := [fr] } ∧
    goal ≤ post.pages*65536 ∧ s.pages ≤ post.pages ∧ post.pages ≤ 65536 ∧ post.mem = s.mem := by
  have ⟨path,facts⟩ := ensureRoute m d s fr pos limit sp need max valid fits
  refine ⟨path.1,facts⟩

def stringNeed (len : Word) : Wide := len.setWidth 64 * 6 + 104

theorem stringBudget (pos len : Word) :
    pos.toNat + (stringNeed len).toNat + 16 = pos.toNat + len.toNat*6 + 120 := by
  have a : (6 : Wide).toNat = 6 := rfl
  have b : (104 : Wide).toNat = 104 := rfl
  have eq : (len.setWidth 64 * 6 + 104).toNat = len.toNat*6 + 104 := by
    simp only [BitVec.toNat_add,BitVec.toNat_mul,BitVec.toNat_setWidth,a,b]
    omega
  simp only [stringNeed,eq]
  omega

-- Both string and key tags select six times the unsigned byte length.
-- Stop at PC 154: no assumptions about quoting or text-row classification.
def stringLocals (p tagWord len : Word) (t : Tail) : Tail := (p,tagWord,len,t.2.2.2)

theorem stringRoute (m : Module) (d : Func) (s : State)
    (pos limit sp i p tagWord len : Word) (t : Tail)
    (kind : tagWord = 4 ∨ tagWord = 8)
    (max : s.pages ≤ 65536) (valid : limit.toNat ≤ s.pages*65536)
    (fits : pos.toNat + len.toNat*6 + 120 ≤ 2^32) :
    let goal := pos.toNat + len.toNat*6 + 120
    let post := ensured s sp limit goal
    let localState := stringLocals p tagWord len t
    Quote.Clean (Resume.actual m d) (ensureCost s.pages limit goal + 28)
      (atPC (env s limit sp) pos i localState 137)
      (atPC post pos i localState 154) ∧
    goal ≤ post.pages*65536 ∧ s.pages ≤ post.pages ∧ post.pages ≤ 65536 ∧ post.mem = s.mem := by
  have a : Quote.Clean (Resume.code m d) 28
      (atPC (env s limit sp) pos i (stringLocals p tagWord len t) 137)
      (ensuring (env s limit sp)
        ⟨5,154,.i32 pos :: .i32 i :: locals (stringLocals p tagWord len t),outer,0,1⟩
        pos (stringNeed len) 11 0
        [.i32 (boolI32 (irel .leU (wanted pos (stringNeed len)) (limit.setWidth 64)))]) := by
    have sel : Quote.Clean (Resume.code m d) 13
        (atPC (env s limit sp) pos i (stringLocals p tagWord len t) 137)
        (atPC (env s limit sp) pos i (stringLocals p tagWord len t) 150 outer
          [.i32 (boolI32 (irel .eq tagWord 4) ||| boolI32 (irel .eq tagWord 8)),
           .i64 0,.i64 (len.setWidth 64 * 6),.i32 pos]) := by
      refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun f log => ?_
      refine rfl
    have yes : (boolI32 (irel .eq tagWord 4) ||| boolI32 (irel .eq tagWord 8)) = 1 := by
      cases kind with
      | inl h => cases h <;> decide +kernel
      | inr h => cases h <;> decide +kernel
    simp only [yes] at sel
    refine Quote.cleanChain sel (Quote.cleanQuiet _ 15 _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
    refine fun f log => ?_
    refine rfl
  have budget := stringBudget pos len
  have h := ensureRoute m d s
    ⟨5,154,.i32 pos :: .i32 i :: locals (stringLocals p tagWord len t),outer,0,1⟩
    pos limit sp (stringNeed len) max valid (by omega)
  simp only [budget] at h
  simp only [Resume.binding]
  have stack : (ensured s sp limit (pos.toNat + len.toNat*6 + 120)).stack = [] := by
    cases Decidable.em (pos.toNat + len.toNat*6 + 120 ≤ limit.toNat) with
    | inl hit => simp only [ensured,ite_eq_left hit]; refine rfl
    | inr miss => simp only [ensured,ite_eq_right miss]; refine rfl
  have path := Quote.cleanChain a h.1
  simp only [stack] at path
  refine ⟨path,h.2⟩

theorem stringReserve (m : Module) (d : Func) (s : State)
    (pos limit sp i p tagWord len : Word) (t : Tail)
    (kind : tagWord = 4 ∨ tagWord = 8)
    (max : s.pages ≤ 65536) (valid : limit.toNat ≤ s.pages*65536)
    (fits : pos.toNat + len.toNat*6 + 120 ≤ 2^32) :
    let goal := pos.toNat + len.toNat*6 + 120
    let post := ensured s sp limit goal
    let localState := stringLocals p tagWord len t
    Steps (Resume.actual m d) (ensureCost s.pages limit goal + 28)
      (atPC (env s limit sp) pos i localState 137)
      (atPC post pos i localState 154) ∧
    goal ≤ post.pages*65536 ∧ s.pages ≤ post.pages ∧ post.pages ≤ 65536 ∧ post.mem = s.mem := by
  have ⟨route,facts⟩ := stringRoute m d s pos limit sp i p tagWord len t kind max valid fits
  refine ⟨route.1,facts⟩

def item (p : Word) (k : Key) (u : Word) (t : Tail) : Tail :=
  (p,(pick k).1,u,t.2.2.2)

def nextPages (l : Layout) (goal : Nat) :=
  if goal ≤ l.1*65536 then l.1 else pageCount goal

-- Keep all non-capacity fields definitionally unchanged across a reservation.
def resizeTo (l : Layout) (goal : Nat) : Layout :=
  let pages := nextPages l goal
  (pages,total l,base l,if goal ≤ (cap l).toNat then cap l else cached pages,
    chunk l,arenaSize l,modelId l)

def updated (l : Layout) (pos : Word) := resizeTo l (pos.toNat+120)

def reserveCost (l : Layout) (pos : Word) := ensureCost l.1 (cap l) (pos.toNat+120) + 28

theorem updateWorld (l : Layout) (mem : Mem) (saved pos : Word) (valid : (cap l).toNat ≤ l.1*65536) :
    ensured (world l mem saved 1) 1 (cap l) (pos.toNat+120) = world (updated l pos) mem saved 1 := by
  have pages : (world l mem saved 1).pages = l.1 := rfl
  cases Decidable.em (pos.toNat+120 ≤ (cap l).toNat) with
  | inl hit =>
    simp only [ensured,updated,resizeTo,nextPages,ite_eq_left hit,ite_eq_left (Nat.le_trans hit valid)]
    refine rfl
  | inr miss =>
    simp only [ensured,updated,resizeTo,nextPages,ite_eq_right miss,pages]
    refine rfl

theorem reserve (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i p u : Word)
    (t : Tail) (k : Key) (limit : l.1 ≤ 65536) (valid : (cap l).toNat ≤ l.1*65536)
    (fits : pos.toNat+120 ≤ 2^32) :
    Steps (Resume.code m d) (reserveCost l pos)
      (atPC (world l mem saved 1) pos i (item p k u t) 137)
      (atPC (world (updated l pos) mem saved 1) pos i (item p k u t) 154) := by
  have h : Steps (Resume.code m d) 28
      (atPC (world l mem saved 1) pos i (item p k u t) 137)
      (checking (world l mem saved 1) ⟨5,154,.i32 pos :: .i32 i :: locals (item p k u t),outer,0,1⟩
        pos 11 0 [.i32 (testCap pos (cap l))] []) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine Next.reserve m Resume.prep Resume.beginFn Resume.address d (world l mem saved 1)
      pos (cap l) (.i32 i) (.i32 p) (.i32 t.2.2.2.1) (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2)
      u k f log 1
  have ret := (ensurePlan m d (world l mem saved 1)
    ⟨5,154,.i32 pos :: .i32 i :: locals (item p k u t),outer,0,1⟩ pos (cap l) 1 104 limit valid fits).1
  have goal : pos.toNat + (104 : Wide).toNat + 16 = pos.toNat+120 := rfl
  simp only [goal,updateWorld l mem saved pos valid] at ret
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

def SlotOK (sp : Word) :=
  Quote.frameBytes ((slot sp).toNat+4) 1 = true ∧ Quote.frameBytes ((slot sp).toNat+5) 1 = true

theorem inspectAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i p u tagWord : Word)
    (t : Tail) (slotOk : SlotOK sp) (nz : sp ≠ 0) (k : Nat) (pages : (slot sp).toNat+6 ≤ l.1*65536)
    (kind : readBytes mem ((slot sp).toNat+4) 1 = k) :
    Quote.Clean (Resume.code m d) 13 (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 154)
      (atPC (world l mem saved sp) pos i (onTop sp (stringLocals p tagWord u t)) 167 depthIf
        [.i32 (BitVec.ofNat 32 k),.i32 (boolI32 (decide (tagWord = 8)))]) := by
  have a : ∀ s : State, s = world l mem saved sp →
      Quote.Clean (Resume.code m d) 12 (atPC s pos i (stringLocals p tagWord u t) 154)
        (atPC s pos i (onTop sp (stringLocals p tagWord u t)) 166 depthIf [.i32 (slot sp),.i32 (boolI32 (decide (tagWord = 8)))]) := by
    refine fun s h => ?_
    cases h
    have enter : Quote.Clean (Resume.code m d) 1
        (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 154)
        (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 155 outer [.i32 sp]) := Quote.cleanOne rfl (by refine fun _ _ => ?_; refine rfl)
    have branch : step (Resume.code m d)
        (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 155 outer [.i32 sp]) =
        if sp ≠ 0 then Outcome.next (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 156 depthIf) []
        else Outcome.next (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 188) [] := rfl
    have path : Quote.Clean (Resume.code m d) 10 (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 156 depthIf)
        (atPC (world l mem saved sp) pos i (onTop sp (stringLocals p tagWord u t)) 166 depthIf
          [.i32 (slot sp),.i32 (boolI32 (decide (tagWord = 8)))]) := by
      refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun _ _ => ?_
      refine rfl
    refine Quote.cleanChain (Quote.cleanChain enter (Quote.cleanOne (Eq.trans branch (ite_eq_left nz)) (by refine fun _ _ => ?_; refine rfl))) path
  have b : ∀ r : Tail, step (Resume.code m d)
      (atPC (world l mem saved sp) pos i r 166 depthIf [.i32 (slot sp),.i32 (boolI32 (decide (tagWord = 8)))]) =
      if inBounds (world l mem saved sp) ((slot sp).toNat+4) 1 then Outcome.next
        (atPC (world l mem saved sp) pos i r 167 depthIf
          [.i32 (BitVec.ofNat 32 (readBytes mem ((slot sp).toNat+4) 1)),.i32 (boolI32 (decide (tagWord = 8)))]) []
      else .trap "out of bounds load" := fun _ => rfl
  have ok : inBounds (world l mem saved sp) ((slot sp).toNat+4) 1 = true :=
    decide_eq_true (by omega : ((slot sp).toNat+4) + 1 ≤ l.1 * 65536)
  have h := Eq.trans (b (onTop sp (stringLocals p tagWord u t))) (ite_eq_left ok)
  simp only [kind] at h
  refine Quote.cleanChain (a _ rfl) (Quote.cleanOne h ?_)
  refine fun arena n => ?_
  refine Bool.or_eq_true_iff.mpr (Or.inl slotOk.1)

theorem skipAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i p u tagWord : Word)
    (t : Tail) (slotOk : SlotOK sp) (nz : sp ≠ 0) (no : tagWord ≠ 8) (pages : (slot sp).toNat+6 ≤ l.1*65536)
    (kind : readBytes mem ((slot sp).toNat+4) 1 = 6) :
    Quote.Clean (Resume.code m d) 18 (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 154)
      (atPC (world l mem saved sp) pos i (onTop sp (stringLocals p tagWord u t)) 188) := by
  have a := inspectAt m d l mem saved sp pos i p u tagWord t slotOk nz 6 pages kind
  simp only [decide_eq_false no] at a
  refine Quote.cleanChain a ?_
  refine Quote.cleanQuiet _ 5 _ _ (by refine fun _ _ => ?_; refine rfl) ?_
  refine fun f log => ?_; refine rfl

theorem chooseAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i p u tagWord : Word)
    (t : Tail) (slotOk : SlotOK sp) (nz : sp ≠ 0) (k : Nat)
    (test : k = 5 ∨ (k = 6 ∧ tagWord = 8)) (fst : Bool) (pages : (slot sp).toNat+6 ≤ l.1*65536)
    (kind : readBytes mem ((slot sp).toNat+4) 1 = k) (firstByte : readBytes mem ((slot sp).toNat+5) 1 = flag fst) :
    Quote.Clean (Resume.code m d) 19 (atPC (world l mem saved sp) pos i (stringLocals p tagWord u t) 154)
      (atPC (world l mem saved sp) pos i (onTop sp (stringLocals p tagWord u t)) 173 sepIf [.i32 (BitVec.ofNat 32 (flag fst))]) := by
  have a := inspectAt m d l mem saved sp pos i p u tagWord t slotOk nz k pages kind
  have c : ∀ r : Tail, ∀ s : State, Quote.Clean (Resume.code m d) 5
      (atPC s pos i (onTop sp r) 167 depthIf [.i32 (BitVec.ofNat 32 k),.i32 (boolI32 (decide (tagWord = 8)))])
      (atPC s pos i (onTop sp r) 172 sepIf [.i32 (slot sp)]) := by
    refine fun r s => ?_
    refine Quote.cleanQuiet _ _ _ _ ?_ ?_ <;> refine fun _ _ => ?_ <;> cases test with
    | inl arr => cases arr; cases decide (tagWord = 8) <;> refine rfl
    | inr obj => simp only [obj.1,decide_eq_true obj.2]; refine rfl
  have e : ∀ r : Tail, step (Resume.code m d) (atPC (world l mem saved sp) pos i r 172 sepIf [.i32 (slot sp)]) =
      if inBounds (world l mem saved sp) ((slot sp).toNat+5) 1 then Outcome.next
        (atPC (world l mem saved sp) pos i r 173 sepIf [.i32 (BitVec.ofNat 32 (readBytes mem ((slot sp).toNat+5) 1))]) []
      else .trap "out of bounds load" := fun _ => rfl
  have yes : inBounds (world l mem saved sp) ((slot sp).toNat+5) 1 = true :=
    decide_eq_true (by omega : ((slot sp).toNat+5) + 1 ≤ l.1 * 65536)
  have j := Eq.trans (e (onTop sp (stringLocals p tagWord u t))) (ite_eq_left yes)
  simp only [firstByte] at j
  refine Quote.cleanChain a (Quote.cleanChain (c (stringLocals p tagWord u t) _) (Quote.cleanOne j ?_))
  refine fun arena n => ?_
  refine Bool.or_eq_true_iff.mpr (Or.inl slotOk.2)

theorem chooseSep (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i p u tagWord : Word)
    (t : Tail) (fst : Bool) (pages : 2 ≤ l.1)
    (kind : readBytes mem 11268 1 = 5) (firstByte : readBytes mem 11269 1 = flag fst) :
    Steps (Resume.code m d) 19 (atPC (world l mem saved 1) pos i (stringLocals p tagWord u t) 154)
      (atPC (world l mem saved 1) pos i (top (stringLocals p tagWord u t)) 173 sepIf [.i32 (BitVec.ofNat 32 (flag fst))]) := by
  refine (chooseAt m d l mem saved 1 pos i p u tagWord t ⟨rfl,rfl⟩ (by decide) 5 (Or.inl rfl) fst
    (by omega : 11264+6 ≤ l.1*65536) kind firstByte).1

def sepCost (fst : Bool) : Nat := if fst then 7 else 11
theorem separateAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i : Word)
    (t : Tail) (fst : Bool) (slotOk : SlotOK sp) (pages : (slot sp).toNat+6 ≤ l.1*65536) (space : pos.toNat + 1 ≤ l.1 * 65536) :
    Quote.Trip (Resume.code m d) (Quote.OutSpan pos.toNat (pos.toNat+(if fst then 0 else 1))) (sepCost fst)
      (atPC (world l mem saved sp) pos i (onTop sp t) 173 sepIf [.i32 (BitVec.ofNat 32 (flag fst))])
      (atPC (world l (markItem mem pos sp fst) saved sp) (dest pos fst) i (onTop sp t) 188) (itemLog pos sp fst) := by
  cases fst with
  | true =>
    have a : Quote.Clean (Resume.code m d) 3 (atPC (world l mem saved sp) pos i (onTop sp t) 173 sepIf [.i32 1])
        (atPC (world l mem saved sp) pos i (onTop sp t) 176 firstIf [.i32 0,.i32 (slot sp)]) := by
      refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun _ _ => ?_ <;> refine rfl
    have b : step (Resume.code m d) (atPC (world l mem saved sp) pos i (onTop sp t) 176 firstIf [.i32 0,.i32 (slot sp)]) =
        if inBounds (world l mem saved sp) ((slot sp).toNat+5) 1 then Outcome.next
          (atPC (world l (markItem mem pos sp true) saved sp) pos i (onTop sp t) 177 firstIf) (itemLog pos sp true)
        else .trap "out of bounds store" := rfl
    have c : ∀ s : State, Quote.Clean (Resume.code m d) 3 (atPC s pos i (onTop sp t) 177 firstIf)
        (atPC s pos i (onTop sp t) 188) := by
      refine fun s => ?_
      refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun _ _ => ?_ <;> refine rfl
    have ok : inBounds (world l mem saved sp) ((slot sp).toNat+5) 1 = true :=
      decide_eq_true (by omega : ((slot sp).toNat+5) + 1 ≤ l.1 * 65536)
    refine Quote.link (Quote.link (Quote.plain a) (Quote.site (Eq.trans b (ite_eq_left ok)) ?_)) (Quote.plain (c _))
    refine fun arena n range => ?_
    refine Bool.or_eq_true_iff.mpr (Or.inl slotOk.2)
  | false =>
    have a : Quote.Clean (Resume.code m d) 3 (atPC (world l mem saved sp) pos i (onTop sp t) 173 sepIf [.i32 0])
        (atPC (world l mem saved sp) pos i (onTop sp t) 180 firstIf [.i32 44,.i32 pos]) := by
      refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun _ _ => ?_ <;> refine rfl
    have b : step (Resume.code m d) (atPC (world l mem saved sp) pos i (onTop sp t) 180 firstIf [.i32 44,.i32 pos]) =
        if inBounds (world l mem saved sp) pos.toNat 1 then Outcome.next
          (atPC (world l (markItem mem pos sp false) saved sp) pos i (onTop sp t) 181 firstIf) (itemLog pos sp false)
        else .trap "out of bounds store" := rfl
    have c : ∀ s : State, Quote.Clean (Resume.code m d) 7 (atPC s pos i (onTop sp t) 181 firstIf)
        (atPC s (pos + 1) i (onTop sp t) 188) := by
      refine fun s => ?_
      refine Quote.cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_
      refine fun _ _ => ?_ <;> refine rfl
    have ok : inBounds (world l mem saved sp) pos.toNat 1 = true := decide_eq_true space
    refine Quote.link (Quote.link (Quote.plain a) (Quote.site (Eq.trans b (ite_eq_left ok)) ?_)) (Quote.plain (c _))
    refine fun arena n range => ?_
    refine Bool.or_eq_true_iff.mpr (Or.inr (decide_eq_true range))

theorem separator (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (fst : Bool) (pages : 2 ≤ l.1) (space : pos.toNat + 1 ≤ l.1 * 65536) :
    Steps (Resume.code m d) (sepCost fst)
      (atPC (world l mem saved 1) pos i (top t) 173 sepIf [.i32 (BitVec.ofNat 32 (flag fst))])
      (atPC (world l (punct mem pos fst) saved 1) (dest pos fst) i (top t) 188) (sepLog pos fst) := by
  refine (separateAt m d l mem saved 1 pos i t fst ⟨rfl,rfl⟩ (by omega : 11264+6 ≤ l.1*65536) space).1

def depth (r : Word) : Word := if r = 0 then 0 else 1
def endPos (pos r : Word) := if r = 0 then pos + 1 else pos
def closeMem (mem : Mem) (pos r : Word) := if r = 0 then writeBytes mem pos.toNat 1 93 else mem
def closeLog (pos r : Word) : List Store := if r = 0 then [⟨pos.toNat,1⟩] else []
def closeCost (r : Word) : Nat := if r = 0 then 24 else 2

def Container (k : Nat) := k = 5 ∨ k = 6
def opener (k : Nat) : UInt8 := if k == Flight.tArray then 91 else 123
def emptyWord (k : Nat) := if k == Flight.tArray then 23899 else 32123

theorem popAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i : Word)
    (t : Tail) (pages : (slot sp).toNat+6 ≤ l.1*65536) (space : pos.toNat + 1 ≤ l.1 * 65536)
    (k : Nat) (box : Container k) (kind : readBytes mem ((slot sp).toNat+4) 1 = k) :
    Steps (Resume.code m d) 21 (atPC (world l mem saved sp) pos i (withRem sp t 0) 367 closing)
      (atPC (world l (writeBytes mem pos.toNat 1 (Flight.closer k).toNat) saved (sp-1)) (pos+1) i (withRem sp t 0) 350 closing) [⟨pos.toNat,1⟩] := by
  have a : ∀ s : State, Steps (Resume.code m d) 6 (atPC s pos i (withRem sp t 0) 367 closing)
      (atPC s pos i (withRem sp t 0) 373 closing [.i32 (slot sp),.i32 125,.i32 93,.i32 pos]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have b : step (Resume.code m d) (atPC (world l mem saved sp) pos i (withRem sp t 0) 373 closing
      [.i32 (slot sp),.i32 125,.i32 93,.i32 pos]) =
      if inBounds (world l mem saved sp) ((slot sp).toNat+4) 1 then Outcome.next
        (atPC (world l mem saved sp) pos i (withRem sp t 0) 374 closing
          [.i32 (BitVec.ofNat 32 (readBytes mem ((slot sp).toNat+4) 1)),.i32 125,.i32 93,.i32 pos]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds (world l mem saved sp) ((slot sp).toNat+4) 1 = true :=
    decide_eq_true (by omega : ((slot sp).toNat+4) + 1 ≤ l.1 * 65536)
  have h := Eq.trans b (ite_eq_left ok)
  simp only [kind] at h
  have c : ∀ s : State, Steps (Resume.code m d) 3
      (atPC s pos i (withRem sp t 0) 374 closing [.i32 (BitVec.ofNat 32 k),.i32 125,.i32 93,.i32 pos])
      (atPC s pos i (withRem sp t 0) 377 closing [.i32 (BitVec.ofNat 32 (Flight.closer k).toNat),.i32 pos]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    cases box with
    | inl h => cases h; refine rfl
    | inr h => cases h; refine rfl
  have store : step (Resume.code m d) (atPC (world l mem saved sp) pos i (withRem sp t 0) 377 closing
    [.i32 (BitVec.ofNat 32 (Flight.closer k).toNat),.i32 pos]) =
      if inBounds (world l mem saved sp) pos.toNat 1 then Outcome.next
        (atPC (world l (writeBytes mem pos.toNat 1 (Flight.closer k).toNat) saved sp) pos i (withRem sp t 0) 378 closing)
          [⟨pos.toNat,1⟩] else .trap "out of bounds store" := by
    cases box with
    | inl h => cases h; refine rfl
    | inr h => cases h; refine rfl
  have fit : inBounds (world l mem saved sp) pos.toNat 1 = true := decide_eq_true space
  have e : ∀ x : Mem, Steps (Resume.code m d) 10 (atPC (world l x saved sp) pos i (withRem sp t 0) 378 closing)
      (atPC (world l x saved (sp-1)) (pos+1) i (withRem sp t 0) 350 closing) := by
    refine fun x => ?_
    have start : Steps (Resume.code m d) 5 (atPC (world l x saved sp) pos i (withRem sp t 0) 378 closing)
        (atPC (world l x saved sp) (pos+1) i (withRem sp t 0) 383 closing [.i32 sp]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have one : step (Resume.code m d) (atPC (world l x saved sp) (pos+1) i (withRem sp t 0) 383 closing [.i32 sp]) =
        Outcome.next (atPC (world l x saved sp) (pos+1) i (withRem sp t 0) 384 closing [.i32 1,.i32 sp]) [] := by
      refine rfl
    refine chain (chain start (single one)) ?_
    refine quiet _ 4 _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain (chain (chain (a _) (single h)) (c _)) (chain (single (Eq.trans store (ite_eq_left fit))) (e _))

theorem bracket (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (pages : 2 ≤ l.1) (space : pos.toNat + 1 ≤ l.1 * 65536)
    (kind : readBytes mem 11268 1 = 5) :
    Steps (Resume.code m d) 24 (atPC (world l mem saved 1) pos i (left t 0) 367 closing)
      (check l (writeBytes mem pos.toNat 1 93) saved 0 (pos+1) i (left t 0)) [⟨pos.toNat,1⟩] := by
  have step := popAt m d l mem saved 1 pos i t (by omega : 11264+6 ≤ l.1*65536) space 5 (Or.inl rfl) kind
  refine chain step ?_
  refine quiet _ 3 _ _ ?_
  refine fun f log => ?_
  refine rfl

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

theorem emitReady (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (k : Key) (fst : Bool) (pages : 2 ≤ l.1) (limit : l.1 ≤ 65536)
    (lo : 65536 ≤ pos.toNat) (fits : pos.toNat+120 ≤ 2^32)
    (room : pos.toNat + 120 ≤ l.1*65536)
    (kind : readBytes mem 11268 1 = 5)
    (firstByte : readBytes mem 11269 1 = flag fst) :
    Steps (Resume.code m d) (25 + (sepCost fst + 19))
      (atPC (world l mem saved 1) pos (i+1) (fetched mem i t k) 154)
      (atPC (world l (emitMem mem pos fst k) saved 1) (nextPos pos fst k) (i+1)
        (top (fetched mem i t k)) 348) (emitLog pos fst k) := by
  have c := chooseSep m d l mem saved pos (i+1) (ptr i) (field mem i) (pick k).1 t fst pages kind firstByte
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
  refine chain (chain c e) lit

-- Invariant at a pass-1 loop head. Conservatively budget a comma, the
-- longest token and a bracket per child, plus one whole reservation.
def Domain (l : Layout) : Prop :=
  2 ≤ l.1 ∧ l.1 ≤ 65536 ∧ (total l).toNat < 2^27 ∧
  65552 + 16 * (total l).toNat ≤ (base l).toNat ∧
  (cap l).toNat ≤ l.1 * 65536 ∧ 0 < (chunk l).toNat

theorem resizeBounds (l : Layout) (goal : Nat) (dom : Domain l) (fit : goal ≤ 2^32) :
    let v := resizeTo l goal
    Domain v ∧ goal ≤ v.1*65536 ∧ l.1 ≤ v.1 ∧
      ((cap l).toNat+16 = l.1*65536 → (cap v).toNat+16 = v.1*65536) := by
  have ⟨lo,max,small,start,cache,positive⟩ := dom
  have ⟨lower,_,upper⟩ := rounded goal fit
  have h : l.1 ≤ nextPages l goal ∧ nextPages l goal ≤ 65536 ∧ goal ≤ nextPages l goal*65536 := by
    cases Decidable.em (goal ≤ l.1*65536) with
    | inl yes => simp only [nextPages,ite_eq_left yes]; refine ⟨Nat.le_refl _,max,yes⟩
    | inr no => simp only [nextPages,ite_eq_right no]; refine ⟨by omega,upper,lower⟩
  have c := cachedNat (nextPages l goal) (by omega) h.2.1
  cases Decidable.em (goal ≤ (cap l).toNat) with
  | inl hit =>
    simp only [resizeTo,nextPages,ite_eq_left hit,ite_eq_left (Nat.le_trans hit cache)]
    refine ⟨dom,Nat.le_trans hit cache,Nat.le_refl _,by refine fun e => ?_; refine e⟩
  | inr miss =>
    simp only [resizeTo,ite_eq_right miss]
    refine ⟨⟨Nat.le_trans lo h.1,h.2.1,small,start,Nat.le_trans (Nat.le_add_right _ _) (Nat.le_of_eq c),positive⟩,
      h.2.2,h.1,by refine fun _ => ?_; refine c⟩

theorem updateBounds (l : Layout) (pos : Word) (domain : Domain l) (fits : pos.toNat+120 ≤ 2^32) :
    Domain (updated l pos) ∧ pos.toNat+120 ≤ (updated l pos).1*65536 ∧ l.1 ≤ (updated l pos).1 := by
  have ⟨post,room,mono,_⟩ := resizeBounds l (pos.toNat+120) domain fits
  refine ⟨post,room,mono⟩

def Room (l : Layout) (pos : Word) (n : Nat) :=
  (base l).toNat ≤ pos.toNat ∧ pos.toNat + 14 * n + 120 ≤ 2^32

def Stable (l : Layout) (old new : Mem) : Prop :=
  ∀ x, x < (base l).toNat → (x < 11264 ∨ 11270 ≤ x) → new x = old x

def Children (mem : Mem) : Word → List Key → Prop
  | _, [] => True
  | i, k :: ks => tag mem i = (pick k).1 ∧ Children mem (i+1) ks

def Stack (mem : Mem) (fst : Bool) (n : Nat) :=
  readBytes mem 11264 4 = n ∧ readBytes mem 11268 1 = 5 ∧ readBytes mem 11269 1 = flag fst

def remain (n : Nat) := BitVec.ofNat 32 (n+1) - 1
def resultMem (mem : Mem) (pos : Word) (fst : Bool) (k : Key) (r : Word) :=
  closeMem (decMem (emitMem mem pos fst k) r) (nextPos pos fst k) r
def resultPos (pos : Word) (fst : Bool) (k : Key) (r : Word) :=
  endPos (nextPos pos fst k) r

theorem index (l : Layout) (i : Word) (domain : Domain l) (more : i.toNat < (total l).toNat) :
    (ptr i).toNat = 65552 + 16 * i.toNat ∧ (ptr i).toNat + 8 ≤ (base l).toNat ∧
    (i+1).toNat = i.toNat + 1 := by
  have ⟨_,_,small,gap,_⟩ := domain
  have nodes : (65552 : Word).toNat = 65552 := rfl
  have one : (1 : Word).toNat = 1 := rfl
  simp only [ptr, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, nodes, one]
  and_intros <;> omega

theorem positions (l : Layout) (pos : Word) (fst : Bool) (k : Key) (r : Word) (n : Nat)
    (room : Room l pos (n+1)) :
    pos.toNat ≤ (dest pos fst).toNat ∧
    (nextPos pos fst k).toNat = (dest pos fst).toNat + (pick k).2.2.1.toNat ∧
    (nextPos pos fst k).toNat + 1 ≤ pos.toNat + 14 ∧ Room l (resultPos pos fst k r) n := by
  have ⟨lo,hi⟩ := room
  have len := (ranges k).2
  have one : (1 : Word).toNat = 1 := rfl
  have a : pos.toNat ≤ (dest pos fst).toNat ∧ (dest pos fst).toNat ≤ pos.toNat + 1 := by
    cases fst <;> simp only [dest, Bool.false_eq_true, ite_false, ite_true, BitVec.toNat_add, one]
      <;> and_intros <;> omega
  have b : (nextPos pos fst k).toNat = (dest pos fst).toNat + (pick k).2.2.1.toNat := by
    simp only [nextPos, BitVec.toNat_add]
    refine Nat.mod_eq_of_lt (by omega)
  refine ⟨a.1,b,by omega,?_⟩
  cases Decidable.em (r = 0) with
  | inl z =>
    simp only [Room, resultPos, endPos, ite_eq_left z, BitVec.toNat_add, one]
    and_intros <;> omega
  | inr nz =>
    simp only [Room, resultPos, endPos, ite_eq_right nz]
    and_intros <;> omega

theorem counterKept (mem : Mem) (pos : Word) (fst : Bool) (k : Key) (lo : 65536 ≤ pos.toNat)
    (dst : pos.toNat ≤ (dest pos fst).toNat) (x : Nat) (hx : x < 11269) :
    emitMem mem pos fst k x = mem x := by
  have out : ¬ ((dest pos fst).toNat ≤ x ∧ x < (dest pos fst).toNat + (pick k).2.2.1.toNat) := by omega
  have a : ¬ (11269 ≤ x ∧ x < 11269 + 1) := by omega
  have b : ¬ (pos.toNat ≤ x ∧ x < pos.toNat + 1) := by omega
  simp only [emitMem, moved, ite_eq_right out]
  cases fst <;> simp only [punct, Bool.false_eq_true, ite_false, ite_true, writeBytes,
    ite_eq_right a, ite_eq_right b]

theorem counterBefore (mem : Mem) (pos : Word) (fst : Bool) (k : Key) (lo : 65536 ≤ pos.toNat)
    (dst : pos.toNat ≤ (dest pos fst).toNat) :
    readBytes (emitMem mem pos fst k) 11264 4 = readBytes mem 11264 4 := by
  have h := counterKept mem pos fst k lo dst
  simp only [readBytes, Nat.reduceAdd, h 11264 (by decide), h 11265 (by decide),
    h 11266 (by decide), h 11267 (by decide)]

theorem kindAfter (mem : Mem) (pos : Word) (fst : Bool) (k : Key) (r : Word)
    (lo : 65536 ≤ pos.toNat) (dst : pos.toNat ≤ (dest pos fst).toNat)
    (kind : readBytes mem 11268 1 = 5) :
    readBytes (decMem (emitMem mem pos fst k) r) 11268 1 = 5 := by
  have h : decMem (emitMem mem pos fst k) r 11268 = mem 11268 := by
    have outside : ¬ (11264 ≤ 11268 ∧ 11268 < 11264 + 4) := by decide +kernel
    simp only [decMem, writeBytes, ite_eq_right outside, counterKept mem pos fst k lo dst 11268 (by decide)]
  simp only [readBytes, h] at kind ⊢
  refine kind

theorem stable (l : Layout) (mem : Mem) (pos : Word) (fst : Bool) (k : Key) (r : Word)
    (lo : (base l).toNat ≤ pos.toNat) (dst : pos.toNat ≤ (dest pos fst).toNat)
    (finish : (dest pos fst).toNat ≤ (nextPos pos fst k).toNat) :
    Stable l mem (resultMem mem pos fst k r) := by
  refine fun x hx keep => ?_
  have a : ¬ (11269 ≤ x ∧ x < 11269 + 1) := by cases keep <;> omega
  have b : ¬ (pos.toNat ≤ x ∧ x < pos.toNat + 1) := by
    refine fun h => ?_
    refine Nat.not_le_of_gt (Nat.lt_of_lt_of_le hx lo) h.1
  have lt := Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le hx lo) dst
  have c : ¬ ((dest pos fst).toNat ≤ x ∧ x < (dest pos fst).toNat + (pick k).2.2.1.toNat) := by
    refine fun h => ?_
    refine Nat.not_le_of_gt lt h.1
  have e : ¬ (11264 ≤ x ∧ x < 11264 + 4) := by cases keep <;> omega
  have g : ¬ ((nextPos pos fst k).toNat ≤ x ∧ x < (nextPos pos fst k).toNat + 1) := by
    refine fun h => ?_
    refine Nat.not_le_of_gt (Nat.lt_of_lt_of_le lt finish) h.1
  cases Decidable.em (r = 0) with
  | inl z =>
    simp only [resultMem, closeMem, ite_eq_left z, decMem, writeBytes, ite_eq_right g,
      ite_eq_right e, emitMem, moved, ite_eq_right c]
    cases fst <;> simp only [punct, Bool.false_eq_true, ite_false, ite_true, writeBytes, ite_eq_right a, ite_eq_right b]
  | inr nz =>
    simp only [resultMem, closeMem, ite_eq_right nz, decMem, writeBytes, ite_eq_right e,
      emitMem, moved, ite_eq_right c]
    cases fst <;> simp only [punct, Bool.false_eq_true, ite_false, ite_true, writeBytes, ite_eq_right a, ite_eq_right b]

theorem remainNat (n : Nat) (small : n + 1 < 2^27) :
    (BitVec.ofNat 32 (n+1)).toNat = n+1 ∧ (remain n).toNat = n := by
  have one : (1 : Word).toNat = 1 := rfl
  simp only [remain, BitVec.toNat_sub, BitVec.toNat_ofNat, one]
  and_intros <;> omega

theorem stackNext (mem : Mem) (pos : Word) (fst : Bool) (k : Key) (n : Nat)
    (lo : 65536 ≤ pos.toNat) (dst : pos.toNat ≤ (dest pos fst).toNat)
    (stack : Stack mem fst (n+1)) (small : n + 1 < 2^27) (nonempty : 0 < n) :
    Stack (resultMem mem pos fst k (remain n)) false n := by
  have rn := (remainNat n small).2
  have nz : remain n ≠ 0 := by
    refine fun eq => ?_
    have z : (remain n).toNat = 0 := congrArg BitVec.toNat eq
    refine Nat.not_lt_of_ge (Nat.le_of_eq (Eq.trans rn.symm z)) nonempty
  have bit : readBytes (decMem (emitMem mem pos fst k) (remain n)) 11269 1 = 0 := by
    have a : ¬ (11264 ≤ 11269 ∧ 11269 < 11264 + 4) := by decide +kernel
    have b : ¬ ((dest pos fst).toNat ≤ 11269 ∧ 11269 < (dest pos fst).toNat + (pick k).2.2.1.toNat) := by omega
    have c : ¬ (pos.toNat ≤ 11269 ∧ 11269 < pos.toNat + 1) := by omega
    have clear : readBytes (punct mem pos fst) 11269 1 = 0 := by
      cases fst with
      | true => refine rfl
      | false =>
        have h := stack.2.2
        simp only [readBytes] at h
        simp only [readBytes, punct, Bool.false_eq_true, ite_false, writeBytes, ite_eq_right c]
        refine h
    simp only [readBytes] at clear
    simp only [readBytes, decMem, writeBytes, ite_eq_right a, emitMem, moved, ite_eq_right b]
    refine clear
  simp only [resultMem, closeMem, ite_eq_right nz]
  refine ⟨Eq.trans (counterRead _ _) rn,kindAfter mem pos fst k _ lo dst stack.2.1,bit⟩

theorem keepChildren (l : Layout) (old new : Mem) (domain : Domain l) (same : Stable l old new)
    (ks : List Key) (i : Word) (count : i.toNat + ks.length = (total l).toNat)
    (src : Children old i ks) : Children new i ks := by
  refine List.rec (motive := fun xs => ∀ j : Word,
    j.toNat + xs.length = (total l).toNat → Children old j xs → Children new j xs)
    (fun _ _ _ => True.intro) ?_ ks i count src
  refine fun k xs ih j len h => ?_
  simp only [List.length_cons] at len
  have ⟨addr,endBound,inc⟩ := index l j domain (by omega)
  have eq := same (ptr j).toNat (by omega) (.inr (by omega))
  have ht : tag new j = tag old j := by simp only [tag, readBytes, eq]
  simp only [Children] at h ⊢
  refine ⟨Eq.trans ht h.1,ih (j+1) (by omega) h.2⟩

theorem keepTable (l : Layout) (old new : Mem) (domain : Domain l) (same : Stable l old new)
    (tableOk : holds old 288 litTable) : holds new 288 litTable := by
  refine fun j hj => ?_
  have len : litTable.length = 59 := rfl
  have gap := domain.2.2.2.1
  have h := same (288+j) (by omega) (.inl (by omega))
  simp only [h]
  refine tableOk j hj

def cost (l : Layout) (pos : Word) (fst : Bool) (r : Word) :=
  closeCost r + (19 + ((25 + (sepCost fst + 19)) + (reserveCost l pos + 20)))
def logFor (pos : Word) (fst : Bool) (k : Key) (r : Word) :=
  (emitLog pos fst k ++ [⟨11264,4⟩]) ++ closeLog (nextPos pos fst k) r
def tailFor (mem : Mem) (i : Word) (t : Tail) (k : Key) (r : Word) :=
  left (top (fetched mem i t k)) r

theorem child (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos i : Word)
    (t : Tail) (k : Key) (fst : Bool) (n : Nat) (domain : Domain l)
    (room : Room l pos (n+1)) (here : pos.toNat+1 ≤ l.1*65536) (count : i.toNat + (n+1) = (total l).toNat)
    (value : tag mem i = (pick k).1) (stack : Stack mem fst (n+1)) :
    Steps (Resume.code m d) (cost l pos fst (remain n)) (again l mem saved 1 pos i t)
      (check (updated l pos) (resultMem mem pos fst k (remain n)) saved (depth (remain n))
        (resultPos pos fst k (remain n)) (i+1) (tailFor mem i t k (remain n)))
      (logFor pos fst k (remain n)) := by
  have ⟨pages,limit,small,gap,valid,_⟩ := domain
  have ⟨start,capacity⟩ := room
  have more : i.toNat < (total l).toNat := by omega
  have ⟨_,bound,_⟩ := index l i domain more
  have ⟨dst,_,finish,_⟩ := positions l pos fst k (remain n) n room
  have lo : 65536 ≤ pos.toNat := by omega
  have fits : pos.toNat+120 ≤ 2^32 := by omega
  have ⟨post,space,_⟩ := updateBounds l pos domain fits
  have load := fetch m d l mem saved pos i t 1 (pick k).1 more (by omega) value
  have res := reserve m d l mem saved pos (i+1) (ptr i) (field mem i) t k limit valid fits
  have ready := emitReady m d (updated l pos) mem saved pos i t k fst post.1 post.2.1 lo fits
    space stack.2.1 stack.2.2
  have a := chain (chain load res) ready
  have counter := Eq.trans (counterBefore mem pos fst k lo dst)
    (Eq.trans stack.1 (remainNat n (by omega)).1.symm)
  have b := decrement m d (updated l pos) (emitMem mem pos fst k) saved (nextPos pos fst k) (i+1)
    (BitVec.ofNat 32 (n+1)) (top (fetched mem i t k)) post.1 counter
  have c := close m d (updated l pos) (decMem (emitMem mem pos fst k) (remain n)) saved
    (nextPos pos fst k) (i+1) (remain n) (top (fetched mem i t k)) post.1 (by omega)
    (kindAfter mem pos fst k (remain n) lo dst stack.2.1)
  refine chain (chain a b) c

def level : List Key → Word
  | [] => 0
  | _ :: _ => 1

theorem depthNext (ks : List Key) (small : ks.length + 1 < 2^27) :
    depth (remain ks.length) = level ks := by
  have h := (remainNat ks.length small).2
  cases ks with
  | nil => refine rfl
  | cons k xs =>
    have nz : remain (k :: xs).length ≠ 0 := by
      refine fun eq => ?_
      have z : (remain (k :: xs).length).toNat = 0 := congrArg BitVec.toNat eq
      refine Nat.succ_ne_zero _ (Eq.trans h.symm z)
    simp only [depth, ite_eq_right nz, level]

-- A local output certificate, before any fresh invocation reuses the buffer.
-- Preserve the accumulated prefix as well as the table and unread arena.
def Output (l : Layout) (old new : Mem) (pos : Word) (fst : Bool) (k : Key) (r : Word) :=
  (∀ x, (base l).toNat ≤ x → x < pos.toNat → new x = old x) ∧
  (dest pos fst).toNat = pos.toNat + (if fst then 0 else 1) ∧
  (fst = false → (new pos.toNat).toNat = 44) ∧
  holds new (dest pos fst).toNat (bytesFor k) ∧
  (nextPos pos fst k).toNat = (dest pos fst).toNat + (bytesFor k).length ∧
  (r = 0 → (new (nextPos pos fst k).toNat).toNat = 93) ∧
  (resultPos pos fst k r).toNat = (nextPos pos fst k).toNat + (if r = 0 then 1 else 0)

theorem beforeEnd (mem : Mem) (pos : Word) (fst : Bool) (k : Key) (r : Word)
    (x : Nat) (lo : 65536 ≤ x) (lt : x < (nextPos pos fst k).toNat) :
    resultMem mem pos fst k r x = emitMem mem pos fst k x := by
  have a : ¬ (11264 ≤ x ∧ x < 11264 + 4) := by omega
  have b : ¬ ((nextPos pos fst k).toNat ≤ x ∧ x < (nextPos pos fst k).toNat + 1) := by omega
  cases Decidable.em (r = 0) with
  | inl z => simp only [resultMem, closeMem, ite_eq_left z, decMem, writeBytes, ite_eq_right a, ite_eq_right b]
  | inr nz => simp only [resultMem, closeMem, ite_eq_right nz, decMem, writeBytes, ite_eq_right a]

theorem outputBytes (l : Layout) (mem : Mem) (pos : Word) (fst : Bool) (k : Key)
    (r : Word) (n : Nat) (domain : Domain l) (room : Room l pos (n+1))
    (tableOk : holds mem 288 litTable) : Output l mem (resultMem mem pos fst k r) pos fst k r := by
  have ⟨dst,endEq,high,_⟩ := positions l pos fst k r n room
  have gap := domain.2.2.2.1
  have ⟨start,capacity⟩ := room
  have lo : 65536 ≤ pos.toNat := by omega
  have one : (1 : Word).toNat = 1 := rfl
  have len : (nextPos pos fst k).toNat = (dest pos fst).toNat + (bytesFor k).length :=
    Eq.trans endEq (congrArg (Nat.add (dest pos fst).toNat) (slice k).1)
  have offset : (dest pos fst).toNat = pos.toNat + (if fst then 0 else 1) := by
    cases fst with
    | true => refine rfl
    | false =>
      simp only [dest, Bool.false_eq_true, ite_false, BitVec.toNat_add, one]
      refine Nat.mod_eq_of_lt (by omega)
  have table : holds (punct mem pos fst) 288 litTable := by
    refine fun j hj => ?_
    have size : litTable.length = 59 := rfl
    have a : ¬ (11269 ≤ 288+j ∧ 288+j < 11269 + 1) := by omega
    have b : ¬ (pos.toNat ≤ 288+j ∧ 288+j < pos.toNat + 1) := by omega
    cases fst <;> simp only [punct, Bool.false_eq_true, ite_true, ite_false, writeBytes,
      ite_eq_right a, ite_eq_right b] <;> refine tableOk j hj
  have copied := (Next.output (punct mem pos fst) (dest pos fst) k table
    (Nat.le_trans lo dst)).1
  have before : ∀ x, 65536 ≤ x → x < (dest pos fst).toNat →
      resultMem mem pos fst k r x = punct mem pos fst x := by
    refine fun x low lt => ?_
    refine Eq.trans (beforeEnd mem pos fst k r x low (by omega)) ?_
    have outside : ¬ ((dest pos fst).toNat ≤ x ∧ x < (dest pos fst).toNat + (pick k).2.2.1.toNat) := by omega
    simp only [emitMem, moved, ite_eq_right outside]
  refine ⟨?_,offset,?_,?_,len,?_,?_⟩
  · refine fun x low lt => ?_
    refine Eq.trans (before x (by omega) (by omega)) ?_
    have a : ¬ (11269 ≤ x ∧ x < 11269 + 1) := by omega
    have b : ¬ (pos.toNat ≤ x ∧ x < pos.toNat + 1) := by omega
    cases fst <;> simp only [punct, Bool.false_eq_true, ite_true, ite_false, writeBytes, ite_eq_right a, ite_eq_right b]
  · refine fun eq => ?_
    cases eq
    have h := before pos.toNat lo (by simp only [offset, Bool.false_eq_true, ite_false]; omega)
    have inside : pos.toNat ≤ pos.toNat ∧ pos.toNat < pos.toNat + 1 := ⟨Nat.le_refl _, Nat.lt_succ_self _⟩
    simp only [h, punct, Bool.false_eq_true, ite_false, writeBytes, ite_eq_left inside, Nat.sub_self]
    refine rfl
  · refine fun j hj => ?_
    have h := beforeEnd mem pos fst k r ((dest pos fst).toNat+j) (by omega) (by omega)
    refine Eq.trans (congrArg BitVec.toNat h) (copied j hj)
  · refine fun eq => ?_
    have inside : (nextPos pos fst k).toNat ≤ (nextPos pos fst k).toNat ∧
        (nextPos pos fst k).toNat < (nextPos pos fst k).toNat + 1 := ⟨Nat.le_refl _, Nat.lt_succ_self _⟩
    simp only [resultMem, closeMem, ite_eq_left eq, writeBytes, ite_eq_left inside, Nat.sub_self]
    refine rfl
  · cases Decidable.em (r = 0) with
    | inl z =>
      simp only [resultPos, endPos, ite_eq_left z, BitVec.toNat_add, one]
      refine Nat.mod_eq_of_lt (by omega)
    | inr nz => simp only [resultPos, endPos, ite_eq_right nz, Nat.add_zero]

def stopped (l : Layout) (mem : Mem) : State :=
  { world l mem (total l) 0 with globals := [.i32 (arenaSize l),.i32 65552,.i32 (total l),
    .i32 (65552 + 16 * total l),.i32 (total l),.i32 2,.i32 (modelId l),.i32 0,
    .i32 (base l),.i32 (cap l),.i32 (chunk l)] }

def Finish (M : Module) (l : Layout) (mem : Mem) (pos : Word) (s : State) :=
  let n := pos + 1 - base l
  let final := stopped l (Resume.newline mem pos)
  n.toNat = pos.toNat + 1 - (base l).toNat ∧ 0 < n.toNat ∧
  (base l).toNat + n.toNat ≤ l.1 * 65536 ∧
  (∀ log, runGo M 20 s log = Resume.done final n (log ++ [⟨pos.toNat,1⟩])) ∧
  invoke M 5 [] (Resume.returned final n) 17 = Resume.done final 0 []

theorem finish (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos : Word)
    (t : Tail) (domain : Domain l) (room : (base l).toNat ≤ pos.toNat ∧ pos.toNat+2 ≤ 2^32)
    (here : pos.toNat+1 ≤ l.1*65536) :
    Finish (Resume.code m d) l mem pos (again l mem saved 0 pos (total l) t) := by
  have ⟨lo,high⟩ := room
  have valid := domain.2.2.2.2.1
  have one : (1 : Word).toNat = 1 := rfl
  have size : (pos + 1 - base l).toNat = pos.toNat + 1 - (base l).toNat := by
    simp only [BitVec.toNat_sub, BitVec.toNat_add, one]
    omega
  have a : Steps (Resume.code m d) 3 (again l mem saved 0 pos (total l) t)
      (atPC (world l mem saved 0) pos (total l) t 120 outer
        [.i32 (boolI32 (decide ((total l).toNat ≥ (total l).toNat)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  simp only [decide_eq_true (Nat.le_refl (total l).toNat)] at a
  have b : ∀ s : State, Steps (Resume.code m d) 3 (atPC s pos (total l) t 120 outer [.i32 1])
      (atPC s pos (total l) t 405 [⟨413,0,0⟩] [.i32 10,.i32 pos]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have c : step (Resume.code m d) (atPC (world l mem saved 0) pos (total l) t 405 [⟨413,0,0⟩] [.i32 10,.i32 pos]) =
      if inBounds (world l mem saved 0) pos.toNat 1 then Outcome.next
        (atPC (world l (Resume.newline mem pos) saved 0) pos (total l) t 406 [⟨413,0,0⟩]) [⟨pos.toNat,1⟩]
      else .trap "out of bounds store" := rfl
  have ok : inBounds (world l mem saved 0) pos.toNat 1 = true :=
    decide_eq_true (by omega : pos.toNat + 1 ≤ l.1 * 65536)
  have h := chain (chain a (b _)) (single (Eq.trans c (ite_eq_left ok)))
  have e : ∀ x log, runGo (Resume.code m d) 13
      (atPC (world l x saved 0) pos (total l) t 406 [⟨413,0,0⟩]) log =
      Resume.done (stopped l x) (pos+1-base l) (pad log 12) := fun _ _ => rfl
  refine ⟨size,by omega,by omega,?_,?_⟩
  · refine fun log => ?_
    refine Eq.trans (h 13 log) ?_
    simp only [e,unpad,List.nil_append]
  · have last : ∀ x n, invoke (Resume.code m d) 5 [] (Resume.returned (stopped l x) n) 17 =
        Resume.done (stopped l x) (base l - base l) [] := fun _ _ => rfl
    simp only [last, BitVec.sub_self]
    refine rfl

-- Independent of how the concrete executions are proved. Each link requires
-- actual execution from its predecessor, not just the existence of a matching
-- state somewhere in memory. A fresh invocation is permitted only after yield.
def Walk (M : Module) : Layout → List Key → Bool → Word → State → Prop
  | l, [], _, i, s => i = total l ∧ ∃ mem saved pos t,
      s = again l mem saved 0 pos i t ∧ Finish M l mem pos s
  | l, k :: ks, fst, i, s =>
    ∃ mem saved pos t,
      s = again l mem saved 1 pos i t ∧
      let r := remain ks.length
      let out := resultMem mem pos fst k r
      let p := resultPos pos fst k r
      let u := tailFor mem i t k r
      Steps M (cost l pos fst r) s (check (updated l pos) out saved (depth r) p (i+1) u) (logFor pos fst k r) ∧
      Stable l mem out ∧
      Output l mem out pos fst k r ∧
      ∃ nextState, boundary M (updated l pos) out saved (depth r) p (i+1) u nextState ∧
        Walk M (updated l pos) ks false (i+1) nextState

def Induction (M : Module) (l : Layout) (ks : List Key) : Prop :=
  ∀ (mem : Mem) (saved pos i : Word) (t : Tail) (fst : Bool),
    Room l pos ks.length → pos.toNat+1 ≤ l.1*65536 → i.toNat + ks.length = (total l).toNat →
    Children mem i ks → holds mem 288 litTable →
    (0 < ks.length → Stack mem fst ks.length) →
    Walk M l ks fst i (again l mem saved (level ks) pos i t)

theorem continueAt (M : Module) (l : Layout) (ks : List Key) (ih : Induction M l ks)
    (mem : Mem) (saved pos i : Word) (t : Tail) (s : State)
    (room : Room l pos ks.length) (here : pos.toNat+1 ≤ l.1*65536) (count : i.toNat + ks.length = (total l).toNat)
    (tags : Children mem i ks) (tableOk : holds mem 288 litTable)
    (stack : 0 < ks.length → Stack mem false ks.length)
    (link : boundary M l mem saved (level ks) pos i t s) :
    Walk M l ks false i s := by
  cases Decidable.em (pos.toNat - (base l).toNat < (chunk l).toNat) with
  | inl more =>
    simp only [boundary, ite_eq_left more] at link
    refine link.1.symm ▸ ih mem saved pos i t false room here count tags tableOk stack
  | inr yieldNow =>
    simp only [boundary, ite_eq_right yieldNow] at link
    have fresh : Room l (base l) ks.length := by
      have ⟨low,high⟩ := room
      refine ⟨Nat.le_refl _, by omega⟩
    refine link.1.symm ▸ ih mem i (base l) i zeroes false fresh (Nat.le_trans (Nat.add_le_add_right room.1 1) here) count tags tableOk stack

theorem inductStep (m : Module) (d : Func) (l : Layout) (domain : Domain l)
    (k : Key) (ks : List Key) (ih : ∀ v, Domain v → Induction (Resume.code m d) v ks) :
    Induction (Resume.code m d) l (k :: ks) := by
  refine fun mem saved pos i t fst room here count tags tableOk active => ?_
  have ⟨_,_,bound,gap,_,positive⟩ := domain
  have ⟨value,rest⟩ := tags
  have stack := active (Nat.succ_pos _)
  have a := child m d l mem saved pos i t k fst ks.length domain room here count value stack
  simp only [List.length_cons] at count
  have small : ks.length + 1 < 2^27 := by omega
  have inc := (index l i domain (by omega)).2.2
  have nextCount : (i+1).toNat + ks.length = (total l).toNat := by omega
  have ⟨dst,finish,_,space⟩ := positions l pos fst k (remain ks.length) ks.length room
  have endBound : (dest pos fst).toNat ≤ (nextPos pos fst k).toNat := by omega
  have same := stable l mem pos fst k (remain ks.length) room.1 dst endBound
  have budget := room.2
  have ⟨post,high,_⟩ := updateBounds l pos domain (by omega)
  have hereNext : (resultPos pos fst k (remain ks.length)).toNat+1 ≤ (updated l pos).1*65536 := by
    have len := (ranges k).2
    have one : (1 : Word).toNat = 1 := rfl
    have stop := (positions l pos fst k (remain ks.length) ks.length room).2.2.1
    cases Decidable.em (remain ks.length = 0) with
    | inl z => simp only [resultPos,endPos,ite_eq_left z,BitVec.toNat_add,one]; omega
    | inr nz => simp only [resultPos,endPos,ite_eq_right nz]; omega
  have ⟨s,link⟩ := cut m d (updated l pos) (resultMem mem pos fst k (remain ks.length)) saved
    (depth (remain ks.length)) (resultPos pos fst k (remain ks.length)) (i+1)
    (tailFor mem i t k (remain ks.length)) space.1 positive (by omega)
  have lo : 65536 ≤ pos.toNat := Nat.le_trans (by omega : 65536 ≤ (base l).toNat) room.1
  have carry := stackNext mem pos fst k ks.length lo dst stack small
  have remaining := keepChildren l mem _ domain same ks (i+1) nextCount rest
  have table := keepTable l mem _ domain same tableOk
  refine ⟨mem,saved,pos,t,rfl,a,same,outputBytes l mem pos fst k _ ks.length domain room tableOk,s,link,?_⟩
  simp only [depthNext ks small] at link
  refine continueAt _ (updated l pos) ks (ih _ post) _ saved _ (i+1) _ s space hereNext nextCount remaining table carry link

theorem traverse (m : Module) (d : Func) (l : Layout) (domain : Domain l) (ks : List Key) :
    Induction (Resume.actual m d) l ks := by
  simp only [Resume.binding]
  refine List.rec (motive := fun xs => ∀ v, Domain v → Induction (Resume.code m d) v xs)
    ?_ (fun k xs ih v dom => inductStep m d v dom k xs ih) ks l domain
  refine fun v dom mem saved pos i t fst room here count _ _ _ => ?_
  have eq : i = total v := BitVec.eq_of_toNat_eq count
  refine ⟨eq,mem,saved,pos,t,rfl,?_⟩
  simp only [eq]
  have high := room.2
  refine finish m d v mem saved pos t dom ⟨room.1,by omega⟩ here

-- Nonempty root: br $node bypasses the chunk test after '['.
def arrayLocals (r : Word) : Tail := (65552,5,r,0,0,0)
def valueLabel : List Label := ⟨348,0,0⟩ :: outer
def opening (l : Layout) (mem : Mem) (pos r : Word) :=
  atPC (world l mem 0 0) pos 1 (arrayLocals r) 188
def pushed (mem : Mem) (pos r : Word) :=
  writeBytes (decMem (writeBytes mem pos.toNat 1 91) r) 11268 2 261
def pushLog (pos : Word) : List Store := [⟨pos.toNat,1⟩,⟨11264,4⟩,⟨11268,2⟩]

def arrayAt (r : Word) (t : Tail) : Tail := (65552,5,r,t.2.2.2)
def openingAt (l : Layout) (mem : Mem) (saved pos r : Word) (t : Tail) :=
  atPC (world l mem saved 0) pos 1 (arrayAt r t) 188

def pushedAt (mem : Mem) (pos sp r : Word) (k : Nat) :=
  writeBytes (setCount (writeBytes mem pos.toNat 1 (opener k).toNat) sp r) ((slot sp).toNat+4) 2 (k+256)
def pushStores (pos sp : Word) : List Store :=
  [⟨pos.toNat,1⟩,⟨(slot sp).toNat,4⟩,⟨(slot sp).toNat+4,2⟩]

theorem writeOpener (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i p r : Word) (t : Tail)
    (k : Nat) (box : Container k) (space : pos.toNat + 1 ≤ l.1 * 65536) (nz : r ≠ 0) :
    Steps (Resume.code m d) 22 (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) r t) 188)
      (atPC (world l (writeBytes mem pos.toNat 1 (opener k).toNat) saved sp) pos i
        (stringLocals p (BitVec.ofNat 32 k) r t) 324 valueLabel) [⟨pos.toNat,1⟩] := by
  have a : Steps (Resume.code m d) 13 (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) r t) 188)
      (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) r t) 301 valueLabel [.i32 (boolI32 (decide (r = 0)))]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    cases box with
    | inl h => cases h; refine rfl
    | inr h => cases h; refine rfl
  simp only [decide_eq_false nz] at a
  have b : ∀ s : State, Steps (Resume.code m d) 8 (atPC s pos i (stringLocals p (BitVec.ofNat 32 k) r t) 301 valueLabel [.i32 0])
      (atPC s pos i (stringLocals p (BitVec.ofNat 32 k) r t) 323 valueLabel [.i32 (BitVec.ofNat 32 (opener k).toNat),.i32 pos]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    cases box with
    | inl h => cases h; refine rfl
    | inr h => cases h; refine rfl
  have c : step (Resume.code m d) (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) r t) 323 valueLabel
    [.i32 (BitVec.ofNat 32 (opener k).toNat),.i32 pos]) =
      if inBounds (world l mem saved sp) pos.toNat 1 then Outcome.next
        (atPC (world l (writeBytes mem pos.toNat 1 (opener k).toNat) saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) r t) 324 valueLabel)
          [⟨pos.toNat,1⟩] else .trap "out of bounds store" := by
    cases box with
    | inl h => cases h; refine rfl
    | inr h => cases h; refine rfl
  have ok : inBounds (world l mem saved sp) pos.toNat 1 = true := decide_eq_true space
  refine chain (chain a (b _)) (single (Eq.trans c (ite_eq_left ok)))

theorem pushAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i p r : Word) (t : Tail)
    (k : Nat) (box : Container k) (pages : (slot (sp+1)).toNat+6 ≤ l.1*65536) (space : pos.toNat + 1 ≤ l.1 * 65536) (nz : r ≠ 0) :
    Steps (Resume.code m d) 46 (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) r t) 188)
      (again l (pushedAt mem pos (sp+1) r k) saved (sp+1) (pos+1) i
        (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t))) (pushStores pos (sp+1)) := by
  have start := writeOpener m d l mem saved sp pos i p r t k box space nz
  have e : ∀ x : Mem, Steps (Resume.code m d) 16 (atPC (world l x saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) r t) 324 valueLabel)
      (atPC (world l x saved (sp+1)) (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 340 valueLabel
        [.i32 r,.i32 (slot (sp+1))]) := by
    refine fun x => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have num : ∀ x : Mem, Steps (Resume.code m d) 1
      (atPC (world l x saved (sp+1)) (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 340 valueLabel
        [.i32 r,.i32 (slot (sp+1))])
      (atPC (world l (setCount x (sp+1) r) saved (sp+1)) (pos+1) i
        (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 341 valueLabel) [⟨(slot (sp+1)).toNat,4⟩] := by
    refine fun x => ?_
    have h : step (Resume.code m d)
        (atPC (world l x saved (sp+1)) (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 340 valueLabel
          [.i32 r,.i32 (slot (sp+1))]) =
        if inBounds (world l x saved (sp+1)) (slot (sp+1)).toNat 4 then Outcome.next
          (atPC (world l (setCount x (sp+1) r) saved (sp+1)) (pos+1) i
            (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 341 valueLabel) [⟨(slot (sp+1)).toNat,4⟩]
        else .trap "out of bounds store" := rfl
    have fit : inBounds (world l x saved (sp+1)) (slot (sp+1)).toNat 4 = true
      := decide_eq_true (by omega : (slot (sp+1)).toNat+4 ≤ l.1 * 65536)
    refine single (Eq.trans h (ite_eq_left fit))
  have g : ∀ s : State, Steps (Resume.code m d) 4 (atPC s (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 341 valueLabel)
      (atPC s (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 345 valueLabel
        [.i32 (BitVec.ofNat 32 k ||| 256),.i32 (slot (sp+1))]) := by
    refine fun s => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  have packed : (BitVec.ofNat 32 k ||| 256 : Word) = BitVec.ofNat 32 (k+256) := by
    cases box with
    | inl h => cases h; decide +kernel
    | inr h => cases h; decide +kernel
  simp only [packed] at g
  have mark : ∀ x : Mem, Steps (Resume.code m d) 1
      (atPC (world l x saved (sp+1)) (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 345 valueLabel
        [.i32 (BitVec.ofNat 32 (k+256)),.i32 (slot (sp+1))])
      (atPC (world l (writeBytes x ((slot (sp+1)).toNat+4) 2 (k+256)) saved (sp+1)) (pos+1) i
        (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 346 valueLabel)
        [⟨((slot (sp+1)).toNat+4),2⟩] := by
    refine fun x => ?_
    have h : step (Resume.code m d)
        (atPC (world l x saved (sp+1)) (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 345 valueLabel
          [.i32 (BitVec.ofNat 32 (k+256)),.i32 (slot (sp+1))]) =
        if inBounds (world l x saved (sp+1)) ((slot (sp+1)).toNat+4) 2 then Outcome.next
          (atPC (world l (writeBytes x ((slot (sp+1)).toNat+4) 2 (k+256)) saved (sp+1)) (pos+1) i
            (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 346 valueLabel)
            [⟨((slot (sp+1)).toNat+4),2⟩] else .trap "out of bounds store" := by
      cases box with
      | inl h => cases h; refine rfl
      | inr h => cases h; refine rfl
    have fit : inBounds (world l x saved (sp+1)) ((slot (sp+1)).toNat+4) 2 = true
      := decide_eq_true (by omega : ((slot (sp+1)).toNat+4)+2 ≤ l.1 * 65536)
    refine single (Eq.trans h (ite_eq_left fit))
  have jump : ∀ x : Mem, Steps (Resume.code m d) 2
      (atPC (world l x saved (sp+1)) (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t)) 346 valueLabel)
      (again l x saved (sp+1) (pos+1) i (onTop (sp+1) (stringLocals p (BitVec.ofNat 32 k) r t))) := by
    refine fun x => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain (chain start (e _))
    (chain (chain (num _) (g _)) (chain (mark _) (jump _)))

theorem openArrayAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved pos r : Word) (t : Tail)
    (pages : 2 ≤ l.1) (space : pos.toNat + 1 ≤ l.1 * 65536) (nz : r ≠ 0) :
    Steps (Resume.code m d) 46 (openingAt l mem saved pos r t)
      (again l (pushed mem pos r) saved 1 (pos+1) 1 (top (arrayAt r t))) (pushLog pos) := by
  refine pushAt m d l mem saved 0 pos 1 65552 r t 5 (Or.inl rfl) (by omega : 11264+6 ≤ l.1*65536) space nz

theorem openArray (m : Module) (d : Func) (l : Layout) (mem : Mem) (pos r : Word)
    (pages : 2 ≤ l.1) (space : pos.toNat + 1 ≤ l.1 * 65536) (nz : r ≠ 0) :
    Steps (Resume.code m d) 46 (opening l mem pos r)
      (again l (pushed mem pos r) 0 1 (pos+1) 1 (top (arrayLocals r))) (pushLog pos) :=
  openArrayAt m d l mem 0 pos r zeroes pages space nz

theorem pushStack (mem : Mem) (pos r : Word) :
    Stack (pushed mem pos r) true r.toNat := by
  have keep : ∀ x, x < 11268 → pushed mem pos r x = decMem (writeBytes mem pos.toNat 1 91) r x := by
    refine fun x lt => ?_
    have h : ¬ (11268 ≤ x ∧ x < 11268 + 2) := by omega
    simp only [pushed, writeBytes, ite_eq_right h]
  refine ⟨?_,rfl,rfl⟩
  refine Eq.trans ?_ (counterRead (writeBytes mem pos.toNat 1 91) r)
  simp only [readBytes, Nat.reduceAdd, keep 11264 (by decide), keep 11265 (by decide),
    keep 11266 (by decide), keep 11267 (by decide)]

theorem pushStable (l : Layout) (mem : Mem) (pos r : Word) (lo : (base l).toNat ≤ pos.toNat) :
    Stable l mem (pushed mem pos r) := by
  refine fun x hx keep => ?_
  have a : ¬ (11268 ≤ x ∧ x < 11268 + 2) := by cases keep <;> omega
  have b : ¬ (11264 ≤ x ∧ x < 11264 + 4) := by cases keep <;> omega
  have c : ¬ (pos.toNat ≤ x ∧ x < pos.toNat + 1) := by cases keep <;> omega
  simp only [pushed, decMem, writeBytes, ite_eq_right a, ite_eq_right b, ite_eq_right c]

theorem nonempty (m : Module) (d : Func) (l : Layout) (mem : Mem) (pos r : Word) (ks : List Key)
    (domain : Domain l) (size : r.toNat = ks.length) (nz : r ≠ 0)
    (count : 1 + ks.length = (total l).toNat) (lo : (base l).toNat ≤ pos.toNat)
    (room : pos.toNat + 1 + 14 * ks.length + 120 ≤ 2^32) (here : pos.toNat+2 ≤ (cap l).toNat)
    (src : Children mem 1 ks) (tableOk : holds mem 288 litTable) :
    let s := again l (pushed mem pos r) 0 1 (pos+1) 1 (top (arrayLocals r))
    Steps (Resume.actual m d) 46 (opening l mem pos r) s (pushLog pos) ∧
    (pushed mem pos r pos.toNat).toNat = 91 ∧
    Walk (Resume.actual m d) l ks true 1 s := by
  have ⟨pages,_,_,gap,valid,_⟩ := domain
  have one : (1 : Word).toNat = 1 := rfl
  have len : (1 : Word).toNat + ks.length = (total l).toNat := count
  have space : Room l (pos+1) ks.length := by
    simp only [Room, BitVec.toNat_add, one]
    and_intros <;> omega
  have same := pushStable l mem pos r lo
  have carried := keepChildren l mem _ domain same ks 1 len src
  have table := keepTable l mem _ domain same tableOk
  have stack : Stack (pushed mem pos r) true ks.length := size ▸ pushStack mem pos r
  have levelOne : level ks = 1 := by
    cases ks with
    | nil => refine False.elim (nz (BitVec.eq_of_toNat_eq size))
    | cons _ _ => refine rfl
  refine ⟨?_,?_,?_⟩
  · simp only [Resume.binding]
    refine openArray m d l mem pos r pages (by omega) nz
  · have a : ¬ (11268 ≤ pos.toNat ∧ pos.toNat < 11268 + 2) := by omega
    have b : ¬ (11264 ≤ pos.toNat ∧ pos.toNat < 11264 + 4) := by omega
    have c : pos.toNat ≤ pos.toNat ∧ pos.toNat < pos.toNat + 1 := ⟨Nat.le_refl _,Nat.lt_succ_self _⟩
    simp only [pushed, decMem, writeBytes, ite_eq_right a, ite_eq_right b, ite_eq_left c, Nat.sub_self]
    refine rfl
  · have walk := traverse m d l domain ks (pushed mem pos r) 0 (pos+1) 1 (top (arrayLocals r))
      true space (by simp only [BitVec.toNat_add,one]; omega) len carried table (fun _ => stack)
    simp only [levelOne] at walk
    refine walk

-- Empty arrays use one little-endian store, then the ordinary chunk test.
def pairMem (mem : Mem) (pos : Word) := writeBytes mem pos.toNat 2 23899

theorem pairAt (m : Module) (d : Func) (l : Layout) (mem : Mem) (saved sp pos i p : Word) (t : Tail)
    (k : Nat) (box : Container k) (space : pos.toNat + 2 ≤ l.1 * 65536) :
    Steps (Resume.code m d) 27 (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) 0 t) 188)
      (atPC (world l (writeBytes mem pos.toNat 2 (emptyWord k)) saved sp) (pos+2) i
        (stringLocals p (BitVec.ofNat 32 k) 0 t) 348) [⟨pos.toNat,2⟩] := by
  have a : Steps (Resume.code m d) 21 (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) 0 t) 188)
      (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) 0 t) 309 (⟨316,0,0⟩ :: valueLabel)
        [.i32 (BitVec.ofNat 32 (emptyWord k)),.i32 pos]) := by
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    cases box with
    | inl h => cases h; refine rfl
    | inr h => cases h; refine rfl
  have b : step (Resume.code m d)
      (atPC (world l mem saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) 0 t) 309 (⟨316,0,0⟩ :: valueLabel)
        [.i32 (BitVec.ofNat 32 (emptyWord k)),.i32 pos]) =
      if inBounds (world l mem saved sp) pos.toNat 2 then Outcome.next
        (atPC (world l (writeBytes mem pos.toNat 2 (emptyWord k)) saved sp) pos i
          (stringLocals p (BitVec.ofNat 32 k) 0 t) 310 (⟨316,0,0⟩ :: valueLabel))
        [⟨pos.toNat,2⟩] else .trap "out of bounds store" := by
    cases box with
    | inl h => cases h; refine rfl
    | inr h => cases h; refine rfl
  have ok : inBounds (world l mem saved sp) pos.toNat 2 = true := decide_eq_true space
  have c : ∀ x : Mem, Steps (Resume.code m d) 5
      (atPC (world l x saved sp) pos i (stringLocals p (BitVec.ofNat 32 k) 0 t) 310 (⟨316,0,0⟩ :: valueLabel))
      (atPC (world l x saved sp) (pos+2) i (stringLocals p (BitVec.ofNat 32 k) 0 t) 348) := by
    refine fun x => ?_
    refine quiet _ _ _ _ ?_
    refine fun f log => ?_
    refine rfl
  refine chain (chain a (single (Eq.trans b (ite_eq_left ok)))) (c _)

theorem pair (m : Module) (d : Func) (l : Layout) (mem : Mem) (pos : Word)
    (space : pos.toNat + 2 ≤ l.1 * 65536) :
    Steps (Resume.code m d) 32 (opening l mem pos 0)
      (check l (pairMem mem pos) 0 0 (pos+2) 1 (arrayLocals 0)) [⟨pos.toNat,2⟩] := by
  have path := pairAt m d l mem 0 0 pos 1 65552 zeroes 5 (Or.inl rfl) space
  refine chain path ?_
  refine quiet _ 5 _ _ ?_
  refine fun f log => ?_
  refine rfl

theorem empty (m : Module) (d : Func) (l : Layout) (mem : Mem) (pos : Word)
    (domain : Domain l) (count : total l = 1) (lo : (base l).toNat ≤ pos.toNat)
    (room : pos.toNat + 2 + 120 ≤ (cap l).toNat) (tableOk : holds mem 288 litTable) :
    Steps (Resume.actual m d) 32 (opening l mem pos 0)
      (check l (pairMem mem pos) 0 0 (pos+2) 1 (arrayLocals 0)) [⟨pos.toNat,2⟩] ∧
    (pairMem mem pos pos.toNat).toNat = 91 ∧ (pairMem mem pos (pos.toNat+1)).toNat = 93 ∧
    ∃ s, boundary (Resume.actual m d) l (pairMem mem pos) 0 0 (pos+2) 1 (arrayLocals 0) s ∧
      Walk (Resume.actual m d) l [] false 1 s := by
  have ⟨_,_,_,gap,valid,positive⟩ := domain
  have two : (2 : Word).toNat = 2 := rfl
  have space : Room l (pos+2) 0 := by
    simp only [Room,BitVec.toNat_add,two]
    and_intros <;> omega
  have table : holds (pairMem mem pos) 288 litTable := by
    refine fun j hj => ?_
    have len : litTable.length = 59 := rfl
    have outside : ¬ (pos.toNat ≤ 288+j ∧ 288+j < pos.toNat+2) := by omega
    simp only [pairMem,writeBytes,ite_eq_right outside]
    refine tableOk j hj
  have ih := traverse m d l domain []
  simp only [Resume.binding] at ih ⊢
  have hi : (pos+2).toNat+1 ≤ l.1*65536 := by
    simp only [BitVec.toNat_add,two]
    omega
  have ⟨s,link⟩ := cut m d l (pairMem mem pos) 0 0 (pos+2) 1 (arrayLocals 0) space.1 positive (by omega)
  refine ⟨pair m d l mem pos (by omega),?_,?_,s,link,?_⟩
  · have inside : pos.toNat ≤ pos.toNat ∧ pos.toNat < pos.toNat+2 := by and_intros <;> omega
    simp only [pairMem,writeBytes,ite_eq_left inside,Nat.sub_self]
    refine rfl
  · have inside : pos.toNat ≤ pos.toNat+1 ∧ pos.toNat+1 < pos.toNat+2 := by and_intros <;> omega
    have diff : pos.toNat+1-pos.toNat = 1 := by omega
    simp only [pairMem,writeBytes,ite_eq_left inside,diff]
    refine rfl
  · refine continueAt _ l [] ih _ 0 (pos+2) 1 (arrayLocals 0) s space hi
      (congrArg BitVec.toNat count.symm) True.intro table (fun h => False.elim (Nat.lt_irrefl 0 h)) link

end Flat
