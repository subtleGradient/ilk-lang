namespace Next
open IlkLean.Wasm Lit

def ensure : Func :=
  ⟨[.i32, .i64], [], [.i64, .i64], (decodeBody ensureBytes).getD []⟩

-- A positive equality witness avoids relying on an unchecked fast decoder.
-- Only instructions of the checked paths are needed; unsupported pairs fail closed.
def same : (x y : Instr) → Option (PLift (x = y))
  | .block .empty x, .block .empty y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .loop .empty, .loop .empty => some ⟨rfl⟩
  | .if_ .empty x u, .if_ .empty y v =>
    if h : x = y then if k : u = v then some ⟨h ▸ k ▸ rfl⟩ else none else none
  | .else_ x, .else_ y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .end_, .end_ => some ⟨rfl⟩
  | .br x, .br y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .brIf x, .brIf y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .brTable x u, .brTable y v =>
    if h : x = y then if k : u = v then some ⟨h ▸ k ▸ rfl⟩ else none else none
  | .ret, .ret => some ⟨rfl⟩
  | .call x, .call y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .select, .select => some ⟨rfl⟩
  | .localGet x, .localGet y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .localSet x, .localSet y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .globalGet x, .globalGet y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .globalSet x, .globalSet y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .load .i32 x, .load .i32 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .load .i32_8u x, .load .i32_8u y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .load .i32_16u x, .load .i32_16u y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .load .i64 x, .load .i64 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .load .v128 x, .load .v128 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .store .v128 x, .store .v128 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .v128Const x, .v128Const y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .vRel .eq, .vRel .eq => some ⟨rfl⟩
  | .vRel .ltU, .vRel .ltU => some ⟨rfl⟩
  | .vRel .ltS, .vRel .ltS => some ⟨rfl⟩
  | .vRel .geU, .vRel .geU => some ⟨rfl⟩
  | .vAnyTrue, .vAnyTrue => some ⟨rfl⟩
  | .iUn .w32 .popcnt, .iUn .w32 .popcnt => some ⟨rfl⟩
  | .iRel .w32 .gtU, .iRel .w32 .gtU => some ⟨rfl⟩
  | .vOr, .vOr => some ⟨rfl⟩
  | .vBitmask, .vBitmask => some ⟨rfl⟩
  | .iUn .w32 .clz, .iUn .w32 .clz => some ⟨rfl⟩
  | .iUn .w32 .ctz, .iUn .w32 .ctz => some ⟨rfl⟩
  | .store .i32 x, .store .i32 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .store .i32_8 x, .store .i32_8 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .store .i32_16 x, .store .i32_16 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .memoryCopy, .memoryCopy => some ⟨rfl⟩
  | .i32Const x, .i32Const y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .i64Const x, .i64Const y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | .iEqz .w32, .iEqz .w32 => some ⟨rfl⟩
  | .iBin .w32 .add, .iBin .w32 .add => some ⟨rfl⟩
  | .iBin .w32 .sub, .iBin .w32 .sub => some ⟨rfl⟩
  | .iBin .w32 .and, .iBin .w32 .and => some ⟨rfl⟩
  | .iBin .w32 .or, .iBin .w32 .or => some ⟨rfl⟩
  | .iBin .w32 .shl, .iBin .w32 .shl => some ⟨rfl⟩
  | .iBin .w32 .shrU, .iBin .w32 .shrU => some ⟨rfl⟩
  | .iBin .w64 .add, .iBin .w64 .add => some ⟨rfl⟩
  | .iBin .w64 .mul, .iBin .w64 .mul => some ⟨rfl⟩
  | .iRel .w32 .eq, .iRel .w32 .eq => some ⟨rfl⟩
  | .iRel .w32 .ne, .iRel .w32 .ne => some ⟨rfl⟩
  | .iRel .w64 .ne, .iRel .w64 .ne => some ⟨rfl⟩
  | .iRel .w32 .geU, .iRel .w32 .geU => some ⟨rfl⟩
  | .iRel .w32 .geS, .iRel .w32 .geS => some ⟨rfl⟩
  | .iRel .w32 .ltU, .iRel .w32 .ltU => some ⟨rfl⟩
  | .i64ExtendI32 false, .i64ExtendI32 false => some ⟨rfl⟩
  | .iBin .w64 .sub, .iBin .w64 .sub => some ⟨rfl⟩
  | .iBin .w64 .and, .iBin .w64 .and => some ⟨rfl⟩
  | .iBin .w64 .or, .iBin .w64 .or => some ⟨rfl⟩
  | .iBin .w64 .shl, .iBin .w64 .shl => some ⟨rfl⟩
  | .iBin .w64 .shrS, .iBin .w64 .shrS => some ⟨rfl⟩
  | .iBin .w64 .shrU, .iBin .w64 .shrU => some ⟨rfl⟩
  | .iBin .w64 .divU, .iBin .w64 .divU => some ⟨rfl⟩
  | .iBin .w32 .mul, .iBin .w32 .mul => some ⟨rfl⟩
  | .iRel .w32 .leS, .iRel .w32 .leS => some ⟨rfl⟩
  | .iRel .w32 .gtS, .iRel .w32 .gtS => some ⟨rfl⟩
  | .iRel .w32 .ltS, .iRel .w32 .ltS => some ⟨rfl⟩
  | .iRel .w64 .leU, .iRel .w64 .leU => some ⟨rfl⟩
  | .iRel .w64 .ltS, .iRel .w64 .ltS => some ⟨rfl⟩
  | .iRel .w64 .geU, .iRel .w64 .geU => some ⟨rfl⟩
  | .iEqz .w64, .iEqz .w64 => some ⟨rfl⟩
  | .i64ExtendI32 true, .i64ExtendI32 true => some ⟨rfl⟩
  | .i32WrapI64, .i32WrapI64 => some ⟨rfl⟩
  | .i64TruncF64U, .i64TruncF64U => some ⟨rfl⟩
  | .f64ReinterpretI64, .f64ReinterpretI64 => some ⟨rfl⟩
  | .f64Eq, .f64Eq => some ⟨rfl⟩
  | .f64Lt, .f64Lt => some ⟨rfl⟩
  | .f64Trunc, .f64Trunc => some ⟨rfl⟩
  | .memoryFill, .memoryFill => some ⟨rfl⟩
  | .f64Const x, .f64Const y => if h : x = y then some ⟨h ▸ rfl⟩ else none
  | _, _ => none

def sameBody : (xs ys : List Instr) → Option (PLift (xs = ys))
  | [], [] => some ⟨rfl⟩
  | x :: xs, y :: ys => (same x y).bind fun h =>
    (sameBody xs ys).map fun k => ⟨congr (congrArg List.cons h.down) k.down⟩
  | _, _ => none

def checked := sameBody ((decodeBody nextBytes).getD []) fastBody

theorem equal : (decodeBody nextBytes).getD [] = fastBody :=
  (checked.get (by decide +kernel)).down

def nextFn : Func :=
  ⟨[], [.i32], List.replicate 8 .i32, fastBody⟩

def program (m : Module) (a b c d : Func) :=
  install { m with maxPages := 65536 } a b c d ensure nextFn

def decoded (m : Module) (a b c d : Func) :=
  install { m with maxPages := 65536 } a b c d ensure
    ⟨[], [.i32], List.replicate 8 .i32, (decodeBody nextBytes).getD []⟩

theorem binding (m : Module) (a b c d : Func) : decoded m a b c d = program m a b c d := by
  simp only [decoded, equal, program, nextFn]

def outer : List Label := [⟨116,0,0⟩, ⟨403,0,0⟩, ⟨413,0,0⟩]

def frame (pc : Nat) (pos tag : Word) (i p u v w z : Val) (ls : List Label) : Frame :=
  ⟨5, pc, [.i32 pos, i, p, .i32 tag, u, v, w, z], ls, 0, 1⟩

def arms : List Label :=
  [⟨207,0,0⟩, ⟨214,0,0⟩, ⟨221,0,0⟩, ⟨228,0,0⟩, ⟨235,0,0⟩,
   ⟨253,0,0⟩, ⟨299,0,0⟩, ⟨348,0,0⟩] ++ outer

def clean (s : State) : State := { s with stack := [], frames := [] }

def pad (log : List Store) : Nat → List Store
  | 0 => log
  | n + 1 => pad log n ++ []

theorem unpad (log : List Store) (n : Nat) : pad log n = log :=
  Nat.rec (motive := fun k => pad log k = log) rfl
    (fun k h => Eq.trans (List.append_nil (pad log k)) h) n

def pick (k : Bool × Bool) : Word × Word × Word × Nat :=
  match k with
  | (false,false) => (0,288,4,0)
  | (false,true) => (1,296,5,1)
  | (true,false) => (2,292,4,2)
  | (true,true) => (7,301,12,3)

def caller (k : Bool × Bool) (pos : Word) (i p u v w z : Val) :=
  frame (204 + 7 * (pick k).2.2.2) pos (pick k).1 i p u v w z (arms.drop (pick k).2.2.2)

theorem enter (m : Module) (a b c d : Func) (s : State) (pos : Word)
    (i p u v w z : Val) (k : Bool × Bool) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 15)
      { clean s with frames := [frame 188 pos (pick k).1 i p u v w z outer] } log =
    runGo (program m a b c d) fuel
      (active (clean s) (caller k pos i p u v w z) pos (pick k).2.1 (pick k).2.2.1 0)
      (pad log 15) := by
  cases k with
  | mk x y => cases x <;> cases y <;> refine rfl

def joined (s : State) (pos : Word) (i p u v w z : Val) (k : Bool × Bool) : State :=
  { clean s with
    frames := [frame 348 (pos + (pick k).2.2.1) (pick k).1 i p u v w z outer]
    mem := moved s.mem pos (pick k).2.1 (pick k).2.2.1 }

theorem joinPath (m : Module) (a b c d : Func) (s : State) (pos : Word)
    (i p u v w z : Val) (k : Bool × Bool) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 2)
      (resume (clean s) (caller k pos i p u v w z) pos (pick k).2.1 (pick k).2.2.1) log =
    runGo (program m a b c d) fuel (joined s pos i p u v w z k) (pad log 2) := by
  cases k with
  | mk x y => cases x <;> cases y <;> refine rfl

theorem ranges (k : Bool × Bool) :
    (pick k).2.1.toNat + (pick k).2.2.1.toNat ≤ 347 ∧ (pick k).2.2.1.toNat ≤ 12 := by
  cases k with
  | mk x y => cases x <;> cases y <;> decide +kernel

theorem literal (m : Module) (a b c d : Func) (s : State) (pos : Word)
    (i p u v w z : Val) (k : Bool × Bool) (fuel : Nat) (log : List Store)
    (lo : 65536 ≤ pos.toNat) (room : pos.toNat + 104 ≤ s.pages * 65536)
    (limit : s.pages ≤ 65536) :
    runGo (program m a b c d) (fuel + 25)
      { clean s with frames := [frame 188 pos (pick k).1 i p u v w z outer] } log =
    runGo (program m a b c d) fuel (joined s pos i p u v w z k)
      (log ++ writes pos (pick k).2.2.1) ∧
    (pos + (pick k).2.2.1).toNat = pos.toNat + (pick k).2.2.1.toNat ∧
    ∀ x, x < pos.toNat → (joined s pos i p u v w z k).mem x = s.mem x := by
  have ⟨src,n⟩ := ranges k
  have ok : fits (clean s) pos (pick k).2.1 (pick k).2.2.1 = true := by
    refine Bool.and_eq_true_iff.mpr ⟨decide_eq_true ?_, decide_eq_true ?_⟩
    · refine Nat.le_trans src (Nat.le_trans (by omega : 347 ≤ pos.toNat + 104) room)
    · refine Nat.le_trans (Nat.add_le_add_left (Nat.le_trans n (by decide : 12 ≤ 104)) _) room
  refine ⟨?_, ?_, fun x hx => ?_⟩
  · refine Eq.trans (enter m a b c d s pos i p u v w z k (fuel + 10) log) ?_
    refine Eq.trans (Lit.internal { m with maxPages := 65536 } a b c d ensure nextFn
      (clean s) (caller k pos i p u v w z) pos _ _ (fuel + 2) (pad log 15) ok) ?_
    refine Eq.trans (joinPath m a b c d s pos i p u v w z k fuel
      (pad log 15 ++ writes pos (pick k).2.2.1)) ?_
    simp only [unpad]
  · simp only [BitVec.toNat_add]
    refine Nat.mod_eq_of_lt (by omega)
  · have outside : ¬ (pos.toNat ≤ x ∧ x < pos.toNat + (pick k).2.2.1.toNat) := by omega
    simp only [joined, moved, ite_eq_right outside]

-- Root case: sp = 0. Keep all unrelated globals and locals symbolic.
abbrev Wide := BitVec 64

def env (s : State) (cap : Word) (depth : Word := 0) : State :=
  { clean s with globals := [s.globals[0]?.getD (.i32 0), s.globals[1]?.getD (.i32 0),
    s.globals[2]?.getD (.i32 0), s.globals[3]?.getD (.i32 0), s.globals[4]?.getD (.i32 0),
    s.globals[5]?.getD (.i32 0), s.globals[6]?.getD (.i32 0), .i32 depth,
    s.globals[8]?.getD (.i32 0), .i32 cap, s.globals[10]?.getD (.i32 0)] }

def target (pos : Word) : Wide := pos.setWidth 64 + 104 + 16
def capacity (pages : Nat) : Wide := (BitVec.ofNat 32 pages).setWidth 64 <<< 16
def cached (pages : Nat) : Word := (BitVec.ofNat 32 pages <<< 16) - 16
def delta (pos : Word) (pages : Nat) : Word :=
  ((target pos - capacity pages + 65535) >>> 16).setWidth 32

def checking (s : State) (fr : Frame) (pos : Word) (pc : Nat) (haveBytes : Wide)
    (stack : List Val) (ls : List Label) : State :=
  { s with
    frames := [⟨4,pc,[.i32 pos,.i64 104,.i64 (target pos),.i64 haveBytes],ls,0,0⟩, fr]
    stack := stack }

def testCap (pos cap : Word) := boolI32 (irel .leU (target pos) (cap.setWidth 64))
def testSize (pos : Word) (pages : Nat) := boolI32 (irel .gtU (target pos) (capacity pages))

theorem reserve (m : Module) (a b c d : Func) (s : State) (pos cap : Word)
    (i p v w z : Val) (u : Word) (k : Bool × Bool) (fuel : Nat) (log : List Store) (depth : Word := 0) :
    runGo (program m a b c d) (fuel + 28)
      { env s cap depth with frames := [frame 137 pos (pick k).1 i p (.i32 u) v w z outer] } log =
    runGo (program m a b c d) fuel (checking (env s cap depth)
      (frame 154 pos (pick k).1 i p (.i32 u) v w z outer) pos 11 0 [.i32 (testCap pos cap)] [])
      (pad log 28) := by
  cases k with
  | mk x y => cases x <;> cases y <;> refine rfl

theorem measure (m : Module) (a b c d : Func) (s : State) (pos cap : Word)
    (fr : Frame) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 9)
      (checking (env s cap) fr pos 11 0 [.i32 0] []) log =
    runGo (program m a b c d) fuel (checking (env s cap) fr pos 22
      (capacity s.pages) [.i32 (testSize pos s.pages)] []) (pad log 9) := rfl

theorem targetNat (pos : Word) : (target pos).toNat = pos.toNat + 120 := by
  have x : (104 : Wide).toNat = 104 := rfl
  have y : (16 : Wide).toNat = 16 := rfl
  simp only [target, BitVec.toNat_add, BitVec.toNat_setWidth, x, y]
  omega

theorem capacityNat (pages : Nat) (max : pages ≤ 65536) :
    (capacity pages).toNat = pages * 65536 := by
  simp only [capacity, BitVec.toNat_setWidth, BitVec.toNat_ofNat,
    BitVec.toNat_shiftLeft, Nat.shiftLeft_eq]
  omega

theorem growthSize (pos : Word) (pages : Nat) (max : pages ≤ 65536)
    (here : pos.toNat ≤ pages * 65536) (space : pos.toNat + 120 ≤ 2^32)
    (grow : pages * 65536 < pos.toNat + 120) :
    delta pos pages = 1 ∧ pages + 1 ≤ 65536 := by
  refine ⟨BitVec.eq_of_toNat_eq ?_, by omega⟩
  have x : (65535 : Wide).toNat = 65535 := rfl
  have y : (1 : Word).toNat = 1 := rfl
  simp only [delta, BitVec.toNat_setWidth, BitVec.toNat_add, BitVec.toNat_sub,
    BitVec.toNat_ushiftRight, Nat.shiftRight_eq_div_pow, x, y, targetNat, capacityNat pages max]
  omega

def growing (s : State) (fr : Frame) (pos : Word) (pc : Nat) (v : Word) :=
  checking s fr pos pc (capacity s.pages) [.i32 v] [⟨38,0,0⟩]

-- Isolate the rounding bias before reducing the shift and wrap. A wrong
-- constant then fails here without normalizing a symbolic page request.
theorem rounding (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (args : List Val) (deficit : Wide) :
    step (program m a b c d)
      { s with frames := [⟨4,26,args,[⟨38,0,0⟩],0,0⟩,fr], stack := [.i64 deficit] } =
      .next { s with frames := [⟨4,27,args,[⟨38,0,0⟩],0,0⟩,fr], stack := [.i64 65535,.i64 deficit] } [] := by
  refine rfl

theorem request (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (pos : Word) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 9)
      (checking s fr pos 22 (capacity s.pages) [.i32 1] []) log =
    runGo (program m a b c d) fuel (growing s fr pos 31 (delta pos s.pages)) (pad log 9) := rfl

def grown (s : State) (fr : Frame) (pos : Word) (pc : Nat) (v : Word) :=
  checking { s with pages := s.pages + 1 } fr pos pc (capacity s.pages) [.i32 v] [⟨38,0,0⟩]

theorem growStep (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (pos : Word) (ok : s.pages + 1 ≤ 65536) :
    step (program m a b c d) (growing s fr pos 31 1) =
      .next (grown s fr pos 32 (BitVec.ofNat 32 s.pages)) [] := by
  have h : step (program m a b c d) (growing s fr pos 31 1) =
      if s.pages + 1 ≤ 65536 then Outcome.next (grown s fr pos 32 (BitVec.ofNat 32 s.pages)) []
      else Outcome.next (growing s fr pos 32 (BitVec.ofInt 32 (-1))) [] := rfl
  refine Eq.trans h (ite_eq_left ok)

theorem sign (pages : Nat) (max : pages ≤ 65536) :
    boolI32 (irel .ltS (BitVec.ofNat 32 pages) 0) = 0 := by
  have h : ¬ ((BitVec.ofNat 32 pages).toInt < (0 : Word).toInt) := by
    have zero : (0 : Word).toInt = 0 := rfl
    have small : 2 * (BitVec.ofNat 32 pages).toNat < 2^32 := by
      simp only [BitVec.toNat_ofNat]
      omega
    simp only [zero, BitVec.toInt_eq_toNat_of_lt small]
    omega
  simp only [boolI32, irel, decide_eq_false h, Bool.false_eq_true, ite_false]

def refreshed (s : State) (pages : Nat) := env { s with pages := pages } (cached pages)

theorem advance (m : Module) (s t : State) (fuel : Nat) (log : List Store)
    (h : step m s = .next t []) :
    runGo m (fuel + 1) s log = runGo m fuel t log := by
  simp only [runGo, h, List.append_nil]

theorem growReturn (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (pos cap : Word) (fuel : Nat) (log : List Store) (ok : s.pages + 1 ≤ 65536) :
    runGo (program m a b c d) (fuel + 12) (growing (env s cap) fr pos 31 1) log =
    runGo (program m a b c d) fuel
      { refreshed s (s.pages + 1) with frames := [fr] } log := by
  have one : runGo (program m a b c d) (fuel + 12) (growing (env s cap) fr pos 31 1) log =
      runGo (program m a b c d) (fuel + 11)
        (grown (env s cap) fr pos 32 (BitVec.ofNat 32 s.pages)) log := by
    refine advance _ _ _ (fuel + 11) log (growStep m a b c d (env s cap) fr pos ok)
  have two : runGo (program m a b c d) (fuel + 11)
      (grown (env s cap) fr pos 32 (BitVec.ofNat 32 s.pages)) log =
      runGo (program m a b c d) (fuel + 9)
        (grown (env s cap) fr pos 34 (boolI32 (irel .ltS (BitVec.ofNat 32 s.pages) 0)))
        (pad log 2) := rfl
  have last : runGo (program m a b c d) (fuel + 9) (grown (env s cap) fr pos 34 0) log =
      runGo (program m a b c d) fuel
        { refreshed s (s.pages + 1) with frames := [fr] } (pad log 9) := rfl
  simp only [one, two, sign s.pages (by omega), unpad, last]

theorem slow (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (pos cap : Word) (fuel : Nat) (log : List Store) (max : s.pages ≤ 65536)
    (here : pos.toNat ≤ s.pages * 65536) (space : pos.toNat + 120 ≤ 2^32)
    (grow : s.pages * 65536 < pos.toNat + 120) :
    runGo (program m a b c d) (fuel + 21)
      (checking (env s cap) fr pos 22 (capacity s.pages) [.i32 1] []) log =
    runGo (program m a b c d) fuel
      { refreshed s (s.pages + 1) with frames := [fr] } log := by
  have ⟨size,ok⟩ := growthSize pos s.pages max here space grow
  refine Eq.trans (request m a b c d (env s cap) fr pos (fuel + 12) log) ?_
  have size' : delta pos (env s cap).pages = 1 := size
  simp only [size', unpad, growReturn m a b c d s fr pos cap fuel log ok]

theorem refresh (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (pos cap : Word) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 8)
      (checking (env s cap) fr pos 22 (capacity s.pages) [.i32 0] []) log =
    runGo (program m a b c d) fuel
      { refreshed s s.pages with frames := [fr] } (pad log 8) := rfl

theorem fast (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (pos cap : Word) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 2)
      (checking (env s cap) fr pos 11 0 [.i32 1] []) log =
    runGo (program m a b c d) fuel
      { env s cap with frames := [fr] } (pad log 2) := rfl

-- Cost from ensure's first if (PC 11) through return to next (PC 154).
def cost (s : State) (pos cap : Word) : Nat :=
  if pos.toNat + 120 ≤ cap.toNat then 2
  else if pos.toNat + 120 ≤ s.pages * 65536 then 17 else 30

def ready (s : State) (pos cap : Word) : State :=
  if pos.toNat + 120 ≤ cap.toNat then env s cap
  else if pos.toNat + 120 ≤ s.pages * 65536 then refreshed s s.pages
  else refreshed s (s.pages + 1)

theorem plan (m : Module) (a b c d : Func) (s : State) (fr : Frame)
    (pos cap : Word) (fuel : Nat) (log : List Store) (max : s.pages ≤ 65536)
    (valid : cap.toNat ≤ s.pages * 65536) (here : pos.toNat ≤ s.pages * 65536)
    (space : pos.toNat + 120 ≤ 2^32) :
    runGo (program m a b c d) (fuel + cost s pos cap)
      (checking (env s cap) fr pos 11 0 [.i32 (testCap pos cap)] []) log =
    runGo (program m a b c d) fuel { ready s pos cap with frames := [fr] } log ∧
    pos.toNat + 120 ≤ (ready s pos cap).pages * 65536 ∧
    (ready s pos cap).pages ≤ 65536 ∧ (ready s pos cap).mem = s.mem := by
  have capNat : (cap.setWidth 64).toNat = cap.toNat := by
    simp only [BitVec.toNat_setWidth]
    omega
  have ct : testCap pos cap = boolI32 (decide (pos.toNat + 120 ≤ cap.toNat)) := by
    simp only [testCap, irel, targetNat, capNat]
  have st : testSize pos s.pages = boolI32 (decide (pos.toNat + 120 > s.pages * 65536)) := by
    simp only [testSize, irel, targetNat, capacityNat s.pages max]
  cases (by omega : pos.toNat + 120 ≤ cap.toNat ∨ cap.toNat < pos.toNat + 120) with
  | inl hit =>
    simp only [cost, ready, ite_eq_left hit, ct, decide_eq_true hit]
    refine ⟨Eq.trans (fast m a b c d s fr pos cap fuel log) ?_, Nat.le_trans hit valid, max, rfl⟩
    simp only [unpad]
  | inr miss =>
    have h := Nat.not_le_of_gt miss
    simp only [cost, ready, ite_eq_right h, ct, decide_eq_false h]
    cases (by omega : pos.toNat + 120 ≤ s.pages * 65536 ∨ s.pages * 65536 < pos.toNat + 120) with
    | inl enough =>
      simp only [ite_eq_left enough]
      refine ⟨Eq.trans (measure m a b c d s pos cap fr (fuel + 8) log) ?_, enough, max, rfl⟩
      simp only [st, decide_eq_false (Nat.not_lt_of_ge enough), unpad]
      refine Eq.trans (refresh m a b c d s fr pos cap fuel log) ?_
      simp only [unpad]
    | inr grow =>
      simp only [ite_eq_right (Nat.not_le_of_gt grow)]
      have room : pos.toNat + 120 ≤ (s.pages + 1) * 65536 := by omega
      refine ⟨Eq.trans (measure m a b c d s pos cap fr (fuel + 21) log) ?_,
        room, (growthSize pos s.pages max here space grow).2, rfl⟩
      simp only [st, decide_eq_true grow, unpad]
      refine slow m a b c d s fr pos cap fuel log max here space grow

theorem noComma (m : Module) (a b c d : Func) (s : State) (pos cap : Word)
    (i p u v w z : Val) (tag : Word) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 2)
      { ready s pos cap with frames := [frame 154 pos tag i p u v w z outer] } log =
    runGo (program m a b c d) fuel
      { clean (ready s pos cap) with frames := [frame 188 pos tag i p u v w z outer] } (pad log 2) := by
  cases Decidable.em (pos.toNat + 120 ≤ cap.toNat) with
  | inl hit => simp only [ready, ite_eq_left hit] <;> refine rfl
  | inr miss =>
    cases Decidable.em (pos.toNat + 120 ≤ s.pages * 65536) with
    | inl h => simp only [ready, ite_eq_right miss, ite_eq_left h] <;> refine rfl
    | inr h => simp only [ready, ite_eq_right miss, ite_eq_right h] <;> refine rfl

theorem rootLiteral (m : Module) (a b c d : Func) (s : State) (pos cap : Word)
    (i p v w z : Val) (u : Word) (k : Bool × Bool) (fuel : Nat) (log : List Store)
    (max : s.pages ≤ 65536) (valid : cap.toNat ≤ s.pages * 65536)
    (lo : 65536 ≤ pos.toNat) (here : pos.toNat ≤ s.pages * 65536)
    (space : pos.toNat + 120 ≤ 2^32) :
    runGo (program m a b c d) (fuel + 27 + cost s pos cap + 28)
      { env s cap with frames := [frame 137 pos (pick k).1 i p (.i32 u) v w z outer] } log =
    runGo (program m a b c d) fuel (joined (ready s pos cap) pos i p (.i32 u) v w z k)
      (log ++ writes pos (pick k).2.2.1) ∧
    (pos + (pick k).2.2.1).toNat = pos.toNat + (pick k).2.2.1.toNat ∧
    (joined (ready s pos cap) pos i p (.i32 u) v w z k).mem =
      moved s.mem pos (pick k).2.1 (pick k).2.2.1 := by
  have ⟨planned,room,limit,mem⟩ := plan m a b c d s
    (frame 154 pos (pick k).1 i p (.i32 u) v w z outer) pos cap (fuel + 27) log max valid here space
  have ⟨path,nowrap,_⟩ := literal m a b c d (ready s pos cap) pos i p (.i32 u) v w z
    k fuel log lo (by omega) limit
  refine ⟨?_, nowrap, congrArg (fun r => moved r pos (pick k).2.1 (pick k).2.2.1) mem⟩
  refine Eq.trans (reserve m a b c d s pos cap i p v w z u k (fuel + 27 + cost s pos cap) log) ?_
  simp only [unpad, planned]
  refine Eq.trans (noComma m a b c d s pos cap i p (.i32 u) v w z (pick k).1 (fuel + 25) log) ?_
  simp only [unpad, path]

def bytesFor (k : Bool × Bool) := token (UInt8.ofNat (pick k).1.toNat)

theorem slice (k : Bool × Bool) :
    (pick k).2.2.1.toNat = (bytesFor k).length ∧
    ∀ j : Fin (bytesFor k).length,
      288 ≤ (pick k).2.1.toNat ∧ (pick k).2.1.toNat + j.val < 347 ∧
      Flight.byteAt litTable ((pick k).2.1.toNat + j.val - 288) =
        Flight.byteAt (bytesFor k) j.val := by
  cases k with
  | mk x y => cases x <;> cases y <;> decide +kernel

theorem indexBounds (src j : Nat) (start : 288 ≤ src) (stop : src + j < 347) :
    src + j - 288 < 59 ∧ 288 + (src + j - 288) = src + j := by
  have eq := Nat.add_sub_of_le (Nat.le_trans start (Nat.le_add_right src j))
  have lt : 288 + (src + j - 288) < 288 + 59 :=
    Eq.mp (congrArg (fun x => x < 347) eq.symm) stop
  refine ⟨Nat.lt_of_add_lt_add_left lt, eq⟩

theorem output (mem : Mem) (pos : Word) (k : Bool × Bool)
    (tableOk : holds mem 288 litTable) (lo : 65536 ≤ pos.toNat) :
    holds (moved mem pos (pick k).2.1 (pick k).2.2.1) pos.toNat (bytesFor k) ∧
    holds (moved mem pos (pick k).2.1 (pick k).2.2.1) 288 litTable := by
  have len : litTable.length = 59 := rfl
  have ⟨size,values⟩ := slice k
  refine ⟨fun j hj => ?_, fun j hj => ?_⟩
  · have ⟨start,stop,value⟩ := values ⟨j,hj⟩
    have ⟨lt,addr⟩ := indexBounds _ j start stop
    have small : j < (pick k).2.2.1.toNat := size.symm ▸ hj
    have inside : pos.toNat ≤ pos.toNat + j ∧ pos.toNat + j < pos.toNat + (pick k).2.2.1.toNat :=
      ⟨Nat.le_add_right _ _, Nat.add_lt_add_left small _⟩
    simp only [moved, ite_eq_left inside, Nat.add_sub_cancel_left]
    have h := tableOk _ lt
    simp only [addr] at h
    refine Eq.trans h value
  · have outside : ¬ (pos.toNat ≤ 288 + j ∧ 288 + j < pos.toNat + (pick k).2.2.1.toNat) := by omega
    simp only [moved, ite_eq_right outside]
    refine tableOk j hj

theorem scalar (arena : IlkLean.Linux.Bytes) (index id : Nat) (k : Bool × Bool)
    (tag : Flight.tagOf arena index = (pick k).1.toNat) :
    Flight.scalar arena index id = (bytesFor k, id) := by
  simp only [Flight.scalar, tag]
  cases k with
  | mk x y => cases x <;> cases y <;> refine rfl

-- No container remains to close at depth zero. Carry the exact machine state
-- into the chunk test, including globals, page count and accumulated stores.
theorem closeRoot (m : Module) (a b c d : Func) (s : State) (pos cap : Word)
    (i p u v w z : Val) (k : Bool × Bool) (fuel : Nat) (log : List Store) :
    runGo (program m a b c d) (fuel + 5) (joined (ready s pos cap) pos i p u v w z k) log =
    runGo (program m a b c d) fuel
      { joined (ready s pos cap) pos i p u v w z k with
        frames := [frame 389 (pos + (pick k).2.2.1) (pick k).1 i p u v w z outer] }
      (pad log 5) := by
  cases Decidable.em (pos.toNat + 120 ≤ cap.toNat) with
  | inl hit => simp only [ready, ite_eq_left hit] <;> refine rfl
  | inr miss =>
    cases Decidable.em (pos.toNat + 120 ≤ s.pages * 65536) with
    | inl h => simp only [ready, ite_eq_right miss, ite_eq_left h] <;> refine rfl
    | inr h => simp only [ready, ite_eq_right miss, ite_eq_right h] <;> refine rfl

-- One-node pass 1, with the root still to consume. The global cursor can
-- lag the local cursor until next yields. Both loads precede the reservation.
def root (mem : Mem) (pages : Nat) (alen heap cursor tid out chunk : Word) : State :=
  ⟨[], [], [.i32 alen, .i32 65552, .i32 1, .i32 heap, .i32 cursor, .i32 1,
    .i32 tid, .i32 0, .i32 out, .i32 0, .i32 chunk], mem, pages⟩

def readAt (s : State) (pos cap : Word) (v w z : Val) (pc : Nat)
    (tag : Word) (u : Val) (stack : List Val) :=
  { env s cap with
    stack := stack
    frames := [frame pc pos tag (.i32 1) (.i32 65552) u v w z outer] }

def loadedTag (mem : Mem) := BitVec.ofNat 32 (readBytes mem 65552 1)
def loadedA (mem : Mem) := BitVec.ofNat 32 (readBytes mem 65556 4)

theorem loadTag (m : Module) (a b c d : Func) (s : State) (pos cap tag : Word)
    (u v w z : Val) (minPages : 2 ≤ s.pages) :
    step (program m a b c d) (readAt s pos cap v w z 132 tag u [.i32 65552]) =
    .next (readAt s pos cap v w z 133 tag u [.i32 (loadedTag s.mem)]) [] := by
  have h : step (program m a b c d) (readAt s pos cap v w z 132 tag u [.i32 65552]) =
      if inBounds s 65552 1 then
        Outcome.next (readAt s pos cap v w z 133 tag u [.i32 (loadedTag s.mem)]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds s 65552 1 = true := decide_eq_true (by omega : 65552 + 1 ≤ s.pages * 65536)
  refine Eq.trans h (ite_eq_left ok)

theorem loadA (m : Module) (a b c d : Func) (s : State) (pos cap tag : Word)
    (u v w z : Val) (minPages : 2 ≤ s.pages) :
    step (program m a b c d) (readAt s pos cap v w z 135 tag u [.i32 65552]) =
    .next (readAt s pos cap v w z 136 tag u [.i32 (loadedA s.mem)]) [] := by
  have h : step (program m a b c d) (readAt s pos cap v w z 135 tag u [.i32 65552]) =
      if inBounds s 65556 4 then
        Outcome.next (readAt s pos cap v w z 136 tag u [.i32 (loadedA s.mem)]) []
      else .trap "out of bounds load" := rfl
  have ok : inBounds s 65556 4 = true := decide_eq_true (by omega : 65556 + 4 ≤ s.pages * 65536)
  refine Eq.trans h (ite_eq_left ok)

theorem fetch (m : Module) (a b c d : Func) (mem : Mem) (pages : Nat)
    (alen heap cursor tid out chunk pos cap tag : Word) (p u v w z : Val)
    (fuel : Nat) (log : List Store) (minPages : 2 ≤ pages) :
    let s := root mem pages alen heap cursor tid out chunk
    runGo (program m a b c d) (fuel + 20)
      { env s cap with frames := [frame 117 pos tag (.i32 0) p u v w z outer] } log =
    runGo (program m a b c d) fuel
      (readAt s pos cap v w z 137 (loadedTag mem) (.i32 (loadedA mem)) []) log := by
  have firstPart : ∀ s : State, s = root mem pages alen heap cursor tid out chunk →
      runGo (program m a b c d) (fuel + 20)
        { env s cap with frames := [frame 117 pos tag (.i32 0) p u v w z outer] } log =
      runGo (program m a b c d) (fuel + 5) (readAt s pos cap v w z 132 tag u [.i32 65552])
        (pad log 15) := by
    refine fun s h => ?_
    cases h
    refine rfl
  have middle : ∀ s : State, runGo (program m a b c d) (fuel + 4)
      (readAt s pos cap v w z 133 tag u [.i32 (loadedTag s.mem)]) log =
      runGo (program m a b c d) (fuel + 2)
        (readAt s pos cap v w z 135 (loadedTag s.mem) u [.i32 65552]) (pad log 2) :=
    fun _ => rfl
  refine Eq.trans (firstPart _ rfl) ?_
  simp only [unpad]
  refine Eq.trans (advance _ _ _ (fuel + 4) log (loadTag m a b c d
    (root mem pages alen heap cursor tid out chunk) pos cap tag u v w z minPages)) ?_
  refine Eq.trans (middle _) ?_
  simp only [unpad]
  refine Eq.trans (advance _ _ _ (fuel + 1) log (loadA m a b c d
    (root mem pages alen heap cursor tid out chunk) pos cap (loadedTag mem) u v w z minPages)) ?_
  refine advance _ _ _ fuel log rfl

theorem arenaTag (mem : Mem) (arena : IlkLean.Linux.Bytes) (k : Bool × Bool)
    (input : holds mem 65536 arena) (len : 32 ≤ arena.length)
    (tag : Flight.tagOf arena 0 = (pick k).1.toNat) :
    loadedTag mem = (pick k).1 := by
  have h : (mem 65552).toNat = (pick k).1.toNat :=
    Eq.trans (input 16 (by omega)) tag
  have read : loadedTag mem = BitVec.ofNat 32 (mem 65552).toNat := rfl
  simp only [read, h, BitVec.ofNat_toNat, BitVec.setWidth_eq]

def chunkTest (s : State) (pos cap : Word) (v w z : Val) (k : Bool × Bool) :=
  { joined (ready s pos cap) pos (.i32 1) (.i32 65552) (.i32 (loadedA s.mem)) v w z k with
    frames := [frame 389 (pos + (pick k).2.2.1) (pick k).1 (.i32 1) (.i32 65552)
      (.i32 (loadedA s.mem)) v w z outer] }

theorem traverseRoot (m : Module) (a b c d : Func) (mem : Mem) (pages : Nat)
    (alen heap cursor tid out chunk pos cap oldTag : Word) (p u v w z : Val)
    (fuel : Nat) (log : List Store) (arena : IlkLean.Linux.Bytes) (k : Bool × Bool)
    (input : holds mem 65536 arena) (len : 32 ≤ arena.length)
    (tag : Flight.tagOf arena 0 = (pick k).1.toNat) (tableOk : holds mem 288 litTable)
    (minPages : 2 ≤ pages) (max : pages ≤ 65536) (valid : cap.toNat ≤ pages * 65536)
    (afterArena : 65536 + arena.length ≤ pos.toNat) (here : pos.toNat ≤ pages * 65536)
    (space : pos.toNat + 120 ≤ 2^32) :
    let s := root mem pages alen heap cursor tid out chunk
    let t := chunkTest s pos cap v w z k
    runGo (decoded m a b c d) (fuel + 32 + cost s pos cap + 48)
      { env s cap with frames := [frame 117 pos oldTag (.i32 0) p u v w z outer] } log =
    runGo (decoded m a b c d) fuel t (log ++ writes pos (pick k).2.2.1) ∧
    (pos + (pick k).2.2.1).toNat = pos.toNat + (Flight.scalar arena 0 0).1.length ∧
    holds t.mem pos.toNat (Flight.scalar arena 0 0).1 ∧
    holds t.mem 288 litTable ∧ holds t.mem 65536 arena := by
  have lo : 65536 ≤ pos.toNat := by omega
  have ⟨path,nowrap,copy⟩ := rootLiteral m a b c d (root mem pages alen heap cursor tid out chunk)
    pos cap (.i32 1) (.i32 65552) v w z (loadedA mem) k (fuel + 5) log max valid lo here space
  have written : (chunkTest (root mem pages alen heap cursor tid out chunk) pos cap v w z k).mem =
      moved mem pos (pick k).2.1 (pick k).2.2.1 := copy
  have ⟨result,keep⟩ := output mem pos k tableOk lo
  refine ⟨?_, ?_, ?_⟩
  · simp only [binding]
    refine Eq.trans (fetch m a b c d mem pages alen heap cursor tid out chunk pos cap oldTag p u v w z
      (fuel + 32 + cost (root mem pages alen heap cursor tid out chunk) pos cap + 28) log minPages) ?_
    simp only [arenaTag mem arena k input len tag]
    refine Eq.trans path ?_
    refine Eq.trans (closeRoot m a b c d (root mem pages alen heap cursor tid out chunk)
      pos cap (.i32 1) (.i32 65552) (.i32 (loadedA mem)) v w z k fuel (log ++ writes pos (pick k).2.2.1)) ?_
    simp only [unpad]
    refine rfl
  · simp only [scalar arena 0 0 k tag, nowrap, (slice k).1]
  · simp only [written, scalar arena 0 0 k tag]
    refine ⟨result, keep, fun j hj => ?_⟩
    have outside : ¬ (pos.toNat ≤ 65536 + j ∧ 65536 + j < pos.toNat + (pick k).2.2.1.toNat) := by omega
    simp only [moved, ite_eq_right outside]
    refine input j hj

end Next
