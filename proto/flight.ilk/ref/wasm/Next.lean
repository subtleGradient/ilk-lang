namespace Next
open IlkLean.Wasm Lit

def ensure : Func :=
  ⟨[.i32, .i64], [], [.i64, .i64], (decodeBody ensureBytes).getD []⟩

-- A positive equality witness avoids relying on an unchecked fast decoder.
-- Only the instructions of next are needed; unsupported pairs fail closed.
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
  | .load .i64 x, .load .i64 y => if h : x = y then some ⟨h ▸ rfl⟩ else none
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
  | .iBin .w64 .add, .iBin .w64 .add => some ⟨rfl⟩
  | .iBin .w64 .mul, .iBin .w64 .mul => some ⟨rfl⟩
  | .iRel .w32 .eq, .iRel .w32 .eq => some ⟨rfl⟩
  | .iRel .w32 .ne, .iRel .w32 .ne => some ⟨rfl⟩
  | .iRel .w32 .geU, .iRel .w32 .geU => some ⟨rfl⟩
  | .iRel .w32 .ltU, .iRel .w32 .ltU => some ⟨rfl⟩
  | .i64ExtendI32 false, .i64ExtendI32 false => some ⟨rfl⟩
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

end Next
