namespace Quote
open IlkLean.Wasm Lit Flat

def alignedBase (a : Row) := (65536+a.length+79)/16*16

-- Half-open spans, in Nat even for an effective address above 2^32.
def inside (lo hi p n : Nat) : Bool := decide (lo ≤ p ∧ p+n ≤ hi)

def frameBytes (p n : Nat) := inside 11264 11776 p n && decide (p%8+n ≤ 6)

def readable (a : Row) (f : Frame) (p n : Nat) : Bool :=
  let endA := 65536+a.length
  let heap := 65536+Flight.heapBase a
  match f.func with
  | 1 => inside 65536 65548 p n
  | 5 => if f.pc == 290 then inside heap endA p n ||
      (n == 1 && p == endA && (match f.locals[4]? with | some (Val.i32 v) => v == 0 | _ => false))
    else frameBytes p n || inside 65552 heap p n
  | 6 => inside 288 347 p n || inside 11776 11808 p n
  | 7 => inside 256 272 p n
  | 8 => inside heap endA p n
  | 9 => if f.pc == 77 then inside 384 640 p n else inside heap endA p n || inside 256 272 p n
  | 10 => inside 0 200 p n
  | 13 => inside 1024 10896 p n || inside 11776 11808 p n
  | _ => false

-- len is checked against the actual return of this next, never the chunk
-- threshold or a page boundary. Scratch cannot borrow even a stack byte.
def writable (a : Row) (len : Nat) (f : Frame) (p n : Nat) : Bool :=
  let output := inside (alignedBase a) (alignedBase a+len) p n
  match f.func with
  | 5 => frameBytes p n || output
  | 6 | 7 | 9 | 13 => output
  | 10 => inside 11776 11808 p n
  | _ => false

def permitted (M : Module) (a : Row) (len : Nat) (s : State) : Bool :=
  match s.frames with
  | [] => false
  | f :: _ =>
    match M.funcs[f.func]? with
    | none => false
    | some fn =>
      match fn.body[f.pc]?, s.stack with
      | some (.load op off), .i32 p :: _ => readable a f (p.toNat+off) (loadSize op)
      | some (.store op off), _ :: .i32 p :: _ => writable a len f (p.toNat+off) (storeSize op)
      | some .memoryCopy, .i32 n :: .i32 src :: .i32 dst :: _ =>
          ((f.func == 5 && inside (65536+Flight.heapBase a) (65536+a.length) src.toNat n.toNat) ||
           (f.func == 6 && readable a f src.toNat n.toNat)) &&
          inside (alignedBase a) (alignedBase a+len) dst.toNat n.toNat
      | some .memoryFill, .i32 n :: _ :: .i32 dst :: _ => f.func == 13 && writable a len f dst.toNat n.toNat
      | some (.load ..), _ | some (.store ..), _ | some .memoryCopy, _ | some .memoryFill, _ | none, _ => false
      | _, _ => true

def Confined (M : Module) (a : Row) (len g : Nat) (args : List Val) (s : State) :=
  ∀ i t log, invoke M g args s i = (.fuel t,log) → permitted M a len t = true

-- Prefixes are relative to the actual starting state, with any incoming
-- store history. The output ceiling may be supplied by a later yield.
def PermPrefix (M : Module) (a : Row) (len n : Nat) (s : State) :=
  ∀ i, i < n → ∀ log u ws, runGo M i s log = (.fuel u,ws) → permitted M a len u = true

def Route (M : Module) (a : Row) (len n : Nat) (s t : State) (ws : List Store := []) :=
  Steps M n s t ws ∧ PermPrefix M a len n s

-- Fixed straight-line fragments reduce on symbolic states. No need to
-- evaluate the last instruction: Steps supplies its successor separately.
def clearPC (M : Module) (a : Row) (len : Nat) : Nat → State → Bool
  | 0, _ => true
  | 1, s => permitted M a len s
  | k+2, s => permitted M a len s && match step M s with
    | .next u _ => clearPC M a len (k+1) u
    | _ => false

theorem clearPrefix {M : Module} {a : Row} {len n : Nat} {s : State}
    (ok : clearPC M a len n s = true) : PermPrefix M a len n s := by
  refine Nat.rec (motive := fun k => ∀ v, clearPC M a len k v = true → PermPrefix M a len k v) ?_ ?_ n s ok
  · refine fun _ _ i bad => ?_; refine False.elim (Nat.not_lt_zero i bad)
  · refine fun k ih v h i lt log u ws pre => ?_
    cases k with
    | zero =>
      have z : i = 0 := by omega
      cases z; cases pre; refine h
    | succ k =>
      have pair := Bool.and_eq_true_iff.mp h
      cases i with
      | zero => cases pre; refine pair.1
      | succ i =>
        cases e : step M v with
        | next w writes =>
          have sub := pair.2
          simp only [e] at sub; simp only [runGo,e] at pre
          refine ih w sub i (by omega) _ u ws pre
        | done _ _ => simp only [runGo,e] at pre; cases pre
        | invalid _ => simp only [runGo,e] at pre; cases pre
        | trap _ => simp only [runGo,e] at pre; cases pre

theorem joinRoute {M : Module} {a : Row} {len n r : Nat} {s t u : State} {x y : List Store}
    (left : Route M a len n s t x) (right : Route M a len r t u y) :
    Route M a len (r+n) s u (x++y) := by
  refine ⟨chain left.1 right.1,fun i lt log v ws pre => ?_⟩
  cases Nat.lt_or_ge i n with
  | inl h => refine left.2 i h log v ws pre
  | inr h =>
    refine right.2 (i-n) (by omega) (log++x) v ws ?_
    refine Eq.trans (left.1 (i-n) log).symm ?_; simp only [Nat.sub_add_cancel h,pre]

-- A clean segment uses no input-specific or output-specific permissions.
def Clean (M : Module) (n : Nat) (s t : State) := Steps M n s t ∧ ∀ a len, PermPrefix M a len n s

theorem cleanChain {M : Module} {n r : Nat} {s t u : State}
    (x : Clean M n s t) (y : Clean M r t u) : Clean M (r+n) s u := by
  refine ⟨chain x.1 y.1,fun a len => ?_⟩
  refine (joinRoute (a := a) (len := len) ⟨x.1,x.2 a len⟩ ⟨y.1,y.2 a len⟩).2

theorem cleanQuiet (M : Module) (n : Nat) (s t : State)
    (ok : ∀ a len, clearPC M a len n s = true)
    (run : ∀ f log, runGo M (f+n) s log = runGo M f t (Next.pad log n)) : Clean M n s t :=
  ⟨quiet M n s t run,fun a len => clearPrefix (ok a len)⟩

theorem cleanOne {M : Module} {s t : State} (h : step M s = .next t [])
    (ok : ∀ a len, permitted M a len s = true) : Clean M 1 s t :=
  ⟨single h,fun a len => clearPrefix (n := 1) (ok a len)⟩

-- A node header is readable independently of the eventual output length.
def NodeRange (a : Row) (p : Nat) := 65552 ≤ p ∧ p+12 ≤ 65536+Flight.heapBase a

def NodePath (M : Module) (p n : Nat) (s t : State) :=
  Steps M n s t ∧ ∀ a len, NodeRange a p → PermPrefix M a len n s

theorem nodeJoin {M : Module} {p n r : Nat} {s t u : State}
    (x : NodePath M p n s t) (y : NodePath M p r t u) : NodePath M p (r+n) s u := by
  refine ⟨chain x.1 y.1,fun a len h => ?_⟩
  refine (joinRoute (a := a) (len := len) ⟨x.1,x.2 a len h⟩ ⟨y.1,y.2 a len h⟩).2

theorem nodeClean {M : Module} {p n : Nat} {s t : State} (x : Clean M n s t) : NodePath M p n s t :=
  ⟨x.1,fun a len _ => x.2 a len⟩

theorem nodeLoad {M : Module} {p : Nat} {s t : State} (off width : Nat)
    (span : off+width ≤ 12) (h : step M s = .next t [])
    (site : ∀ a len, permitted M a len s = (frameBytes (p+off) width || inside 65552 (65536+Flight.heapBase a) (p+off) width)) :
    NodePath M p 1 s t := by
  refine ⟨single h,fun a len range => ?_⟩
  refine clearPrefix (n := 1) ?_
  have ⟨lo,hi⟩ := range
  have yes : 65552 ≤ p+off ∧ p+off+width ≤ 65536+Flight.heapBase a := by and_intros <;> omega
  simp only [clearPC,site,inside,decide_eq_true yes,Bool.or_true]

def Suffix (M : Module) (a : Row) (len : Nat) (s : State) :=
  ∀ i log u ws, runGo M i s log = (.fuel u,ws) → permitted M a len u = true

theorem beforeRoute {M : Module} {a : Row} {len n : Nat} {s t : State} {x : List Store}
    (left : Route M a len n s t x) (tail : Suffix M a len t) : Suffix M a len s := by
  refine fun i log u ws pre => ?_
  cases Nat.lt_or_ge i n with
  | inl h => refine left.2 i h log u ws pre
  | inr h =>
    refine tail (i-n) (log++x) u ws ?_
    refine Eq.trans (left.1 (i-n) log).symm ?_; simp only [Nat.sub_add_cancel h,pre]

theorem cleanBefore {M : Module} {a : Row} {len n : Nat} {s t : State}
    (left : Clean M n s t) (tail : Suffix M a len t) : Suffix M a len s :=
  beforeRoute ⟨left.1,left.2 a len⟩ tail


-- The return itself is included, with no assumption on surplus fuel.
def exits (M : Module) (a : Row) (len : Nat) : Nat → State → Bool
  | 0, _ => false
  | k+1, s => permitted M a len s && match step M s with
    | .next u _ => exits M a len k u
    | .done _ _ => true
    | _ => false

theorem exitSuffix {M : Module} {a : Row} {len fuel : Nat} {s : State}
    (ok : exits M a len fuel s = true) : Suffix M a len s := by
  refine Nat.rec (motive := fun k => ∀ v, exits M a len k v = true → Suffix M a len v) ?_ ?_ fuel s ok
  · refine fun _ h => ?_; cases h
  · refine fun k ih v h i log u ws pre => ?_
    have pair := Bool.and_eq_true_iff.mp h
    cases i with
    | zero => cases pre; refine pair.1
    | succ i =>
      cases e : step M v with
      | next w writes =>
        have sub := pair.2
        simp only [e] at sub; simp only [runGo,e] at pre
        refine ih w sub i _ u ws pre
      | done _ _ => simp only [runGo,e] at pre; cases pre
      | invalid _ => simp only [runGo,e] at pre; cases pre
      | trap _ => simp only [runGo,e] at pre; cases pre

def entryState (M : Module) (g : Nat) (args : List Val) (s : State) :=
  match invoke M g args s 0 with
  | (.fuel t,_) => t
  | _ => s

theorem enterSuffix {M : Module} {g : Nat} {args : List Val} {s : State} {a : Row} {len : Nat}
    (h : Suffix M a len (entryState M g args s)) : Confined M a len g args s := by
  refine fun i t log pre => ?_
  simp only [entryState,invoke] at h pre
  cases e : M.funcs[g]? with
  | none => simp only [e] at pre; cases pre
  | some fn =>
    simp only [e,runGo] at h; simp only [e] at pre
    refine h i [] t log pre

-- A helper only needs the permission facts for the spans it uses. The
-- caller instantiates them at the actual arena and eventual piece length.
abbrev Scope := Row → Nat → Prop

def Input (src len : Word) : Scope := fun a _ =>
  65536+Flight.heapBase a ≤ src.toNat ∧ src.toNat+len.toNat ≤ 65536+a.length

def OutSpan (lo hi : Nat) : Scope := fun a n => alignedBase a ≤ lo ∧ hi ≤ alignedBase a+n

def Both (src len : Word) (lo hi : Nat) : Scope := fun a n => Input src len a n ∧ OutSpan lo hi a n

def Trip (M : Module) (Q : Scope) (k : Nat) (s t : State) (ws : List Store := []) :=
  Steps M k s t ws ∧ ∀ a n, Q a n → PermPrefix M a n k s

theorem reframe {M : Module} {P Q : Scope} {k : Nat} {s t : State} {ws : List Store}
    (x : Trip M P k s t ws) (sub : ∀ a n, Q a n → P a n) : Trip M Q k s t ws :=
  ⟨x.1,fun a n h => x.2 a n (sub a n h)⟩

theorem link {M : Module} {Q : Scope} {k r : Nat} {s t u : State} {x y : List Store}
    (l : Trip M Q k s t x) (rgt : Trip M Q r t u y) : Trip M Q (r+k) s u (x++y) := by
  refine ⟨chain l.1 rgt.1,fun a n h => ?_⟩
  refine (joinRoute (a := a) (len := n) ⟨l.1,l.2 a n h⟩ ⟨rgt.1,rgt.2 a n h⟩).2

theorem plain {M : Module} {Q : Scope} {k : Nat} {s t : State} (x : Clean M k s t) : Trip M Q k s t :=
  ⟨x.1,fun a n _ => x.2 a n⟩

theorem site {M : Module} {Q : Scope} {s t : State} {ws : List Store} (x : step M s = .next t ws)
    (ok : ∀ a n, Q a n → permitted M a n s = true) : Trip M Q 1 s t ws :=
  ⟨single x,fun a n h => clearPrefix (n := 1) (ok a n h)⟩

end Quote
