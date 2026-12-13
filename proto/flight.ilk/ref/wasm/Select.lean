namespace Decimal
open IlkLean.Wasm Lit Flat

def tenFactor : Bits := 0xcccccccccccccccd
def tens (x : Bits) := (limbs x tenFactor >>> 3) * 10

theorem tenDiv (a : Nat) (bound : a < 2^64) : a*14757395258967641293 / (2^64*2^3) = a/10 :=
  Nat.div_eq_of_lt_le (by omega) (by omega)

theorem tenWord (x y : Bits) (n : Nat) (k : y.toNat = n) (eq : x.toNat*n / (2^64*2^3) = x.toNat/10) :
    ((limbs x y >>> 3)*10).toNat = x.toNat/10*10 := by
  have ten : (10 : Bits).toNat = 10 := rfl
  have bound := x.isLt
  simp only [BitVec.toNat_mul,BitVec.toNat_ushiftRight,Nat.shiftRight_eq_div_pow,mulExact,k,ten,
    Nat.div_div_eq_div_mul,eq,Nat.mod_eq_of_lt (by omega : x.toNat/10*10 < 2^64)]

theorem tensNat (x : Bits) : (tens x).toNat = x.toNat/10*10 := tenWord x tenFactor _ rfl (tenDiv _ x.isLt)

def upTest (l o x : Bits) := irel .leU (l+o) (x <<< 2)
def downTest (r o y : Bits) := irel .leU ((y <<< 2)+o) r
def delta (v x : Bits) := v - (((x <<< 1)+1) <<< 1)
def stay (v x : Bits) :=
  boolI32 (irel .ltS (delta v x) 0) ||| (boolI32 (decide (delta v x = 0)) &&& boolI32 (decide (x &&& 1 = 0)))

def choose (x y : Bits) (u w : Bool) (fallback : Bits) := if u = w then fallback else if u then x else y
def units (v l r o x : Bits) := choose x (x+1) (upTest l o x) (downTest r o (x+1))
  (if stay v x = 0 then x+1 else x)
def pick (v l r o x : Bits) :=
  let z := tens x
  if x.toNat ≥ 10 then choose z (z+10) (upTest l o z) (downTest r o (z+10)) (units v l r o x)
  else units v l r o x

-- Preserve the formatter prefix; only the temporary registers change.
def sel (f : Frame) (pc : Nat) (ls : List Label) (cb left v l r x o : Bits) (u w : Word) : Frame :=
  ⟨13,pc,[f.locals.getD 0 (.i32 0),f.locals.getD 1 (.i32 0),f.locals.getD 2 (.i32 0),f.locals.getD 3 (.i32 0),f.locals.getD 4 (.i32 0),
    f.locals.getD 5 (.i32 0),f.locals.getD 6 (.i32 0),f.locals.getD 7 (.i32 0),f.locals.getD 8 (.i32 0),f.locals.getD 9 (.i32 0)] ++ [.i64 cb,.i64 left,.i64 v,.i64 l,.i64 r,.i64 x,.i64 o,.i32 u,.i32 w] ++
    f.locals.drop 19,ls,0,1⟩

def outerSel : List Label := [⟨322,0,0⟩]
def coarseSel := (⟨262,0,0⟩ : Label) :: outerSel

theorem tieMask (s : State) (f : Frame) (x : Bits) :
    let fr := { f with func := 13,pc := 309 }
    step code { s with frames := fr::s.frames,stack := .i64 x::s.stack } =
      Outcome.next { s with frames := { fr with pc := 310 }::s.frames,stack := .i64 1::.i64 x::s.stack } [] := by
  refine rfl

def scene (s : State) (f : Frame) (pc : Nat) (ls : List Label) (cb left v l r x o : Bits)
    (u w : Word) (stack : List Val := []) :=
  { s with stack := stack,frames := sel f pc ls cb left v l r x o u w :: s.frames }

def Selected (s : State) (f : Frame) (v l r o y : Bits) (start : State) :=
  ∃ fuel cb left u w, Steps code fuel start (scene s f 322 [] cb left v l r y o u w)

theorem beforePick {s start mid : State} {f : Frame} {v l r o y : Bits} {fuel : Nat}
    (a : Steps code fuel start mid) (b : Selected s f v l r o y mid) : Selected s f v l r o y start := by
  have ⟨n,cb,left,u,w,h⟩ := b
  refine ⟨_,cb,left,u,w,chain a h⟩

theorem tieRun (s : State) (f : Frame) (cb left v l r x o : Bits) (u w : Word) :
    Selected s f v l r o (if stay v x = 0 then x+1 else x) (scene s f 293 outerSel cb left v l r x o u w) := by
  have init : Steps code 21 (scene s f 293 outerSel cb left v l r x o u w)
      (scene s f 314 outerSel cb (delta v x) v l r x o u w [.i32 (stay v x)]) := by
    refine Flat.quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
  refine beforePick init ?_
  cases Decidable.em (stay v x = 0) with
  | inl zero =>
    simp only [zero,ite_true]
    refine ⟨8,cb,delta v x,u,w,Flat.quiet _ _ _ _ ?_⟩; refine fun fuel log => ?_; refine rfl
  | inr nz =>
    have stepZ : step code (scene s f 314 outerSel cb (delta v x) v l r x o u w [.i32 (stay v x)]) =
        Outcome.next (scene s f 315 outerSel cb (delta v x) v l r x o u w [.i32 (boolI32 (decide (stay v x = 0)))]) [] := rfl
    refine beforePick (single stepZ) ?_
    simp only [decide_eq_false nz,ite_eq_right nz]
    refine ⟨2,cb,delta v x,u,w,Flat.quiet _ _ _ _ ?_⟩; refine fun fuel log => ?_; refine rfl

theorem unitBranch (s : State) (f : Frame) (cb left v l r x o : Bits) (u w : Bool) :
    Selected s f v l r o (choose x (x+1) u w (if stay v x = 0 then x+1 else x))
      (scene s f 280 outerSel cb left v l r x o (boolI32 u) (boolI32 w)) := by
  cases u <;> cases w
  · refine beforePick (Flat.quiet _ 4 _ _ ?_) (tieRun s f cb left v l r x o 0 0); refine fun fuel log => ?_; refine rfl
  · refine ⟨12,cb,left,0,1,Flat.quiet _ _ _ _ ?_⟩; refine fun fuel log => ?_; refine rfl
  · refine ⟨12,cb,left,1,0,Flat.quiet _ _ _ _ ?_⟩; refine fun fuel log => ?_; refine rfl
  · refine beforePick (Flat.quiet _ 4 _ _ ?_) (tieRun s f cb left v l r x o 1 1); refine fun fuel log => ?_; refine rfl

theorem unitRun (s : State) (f : Frame) (cb left v l r x o : Bits) (u w : Word) :
    Selected s f v l r o (units v l r o x) (scene s f 262 outerSel cb left v l r x o u w) := by
  refine beforePick (Flat.quiet _ 18 _ _ ?_)
    (unitBranch s f cb left v l r x o (upTest l o x) (downTest r o (x+1)))
  refine fun fuel log => ?_; refine rfl

theorem coarseBranch (s : State) (f : Frame) (z left v l r x o : Bits) (u w : Bool) :
    Selected s f v l r o (choose z (z+10) u w (units v l r o x))
      (scene s f 248 coarseSel z left v l r x o (boolI32 u) (boolI32 w)) := by
  cases u <;> cases w
  · refine beforePick (Flat.quiet _ 5 _ _ ?_) (unitRun s f z left v l r x o 0 0); refine fun fuel log => ?_; refine rfl
  · refine ⟨12,z,left,0,1,Flat.quiet _ _ _ _ ?_⟩; refine fun fuel log => ?_; refine rfl
  · refine ⟨12,z,left,1,0,Flat.quiet _ _ _ _ ?_⟩; refine fun fuel log => ?_; refine rfl
  · refine beforePick (Flat.quiet _ 5 _ _ ?_) (unitRun s f z left v l r x o 1 1); refine fun fuel log => ?_; refine rfl

theorem coarseRun (s : State) (f : Frame) (cb left v l r x o : Bits) :
    let z := tens x
    Selected s f v l r o (choose z (z+10) (upTest l o z) (downTest r o (z+10)) (units v l r o x))
      (scene s f 222 coarseSel cb left v l r x o 0 0) := by
  have mul := mulRun s (sel f 225 coarseSel cb left v l r x o 0 0) x tenFactor none
  refine beforePick (chain (Flat.quiet _ 3 _ _ ?_) mul) (beforePick (Flat.quiet _ 23 _ _ ?_)
    (coarseBranch s f (tens x) left v l r x o (upTest l o (tens x)) (downTest r o (tens x+10)))) <;>
    refine fun fuel log => ?_ <;> refine rfl

theorem selectRun (s : State) (p : Word) (b c : Bits) (q k h : Word) (left a d v l r x : Bits) :
    let f := batch p b c q k h left a d 217 v l r x
    Selected s f v l r (c &&& 1) (pick v l r (c &&& 1) x) { s with frames := f :: s.frames,stack := [] } :=
  let f := batch p b c q k h left a d 217 v l r x
  let o := c &&& 1
  by
    have init : Steps code 4 { s with frames := f :: s.frames,stack := [] }
        (scene s f 221 outerSel (c <<< 2) left v l r x o 0 0 [.i32 (boolI32 (decide (x.toNat ≥ 10)))]) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun fuel log => ?_; refine rfl
    refine beforePick init ?_
    cases Decidable.em (x.toNat ≥ 10) with
    | inl yes =>
      simp only [pick,ite_eq_left yes,decide_eq_true yes]
      refine beforePick (single ?_) (coarseRun s f (c <<< 2) left v l r x o); refine rfl
    | inr no =>
      simp only [pick,ite_eq_right no,decide_eq_false no]
      refine beforePick (single ?_) (unitRun s f (c <<< 2) left v l r x o 0 0); refine rfl

def parity (m : Nat) := m%2

theorem bitParity (x : Bits) : (x &&& 1).toNat = x.toNat%2 := mask _ _ 1 rfl (by decide)

theorem midSign (v x : Bits) (fl : x.toNat = v.toNat/4) :
    (delta v x).toInt = (v.toNat : Int) - (4*x.toNat+2 : Nat) := by
  have bound := v.isLt
  have one : (1 : Bits).toNat = 1 := rfl
  simp only [BitVec.toInt,delta,BitVec.toNat_sub,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,BitVec.toNat_add,one]
  split <;> omega

theorem midRule (v x : Nat) (d : Int) (s : d = (v : Int) - (4*x+2 : Nat)) :
    (¬ d < 0) ∧ (d ≠ 0 ∨ x%2 ≠ 0) ↔ 4*x+2 < v ∨ (4*x+2 = v ∧ (x+1)%2 = 0) := by
  refine ⟨?_,?_⟩
  · refine fun h => ?_
    cases h.2 with
    | inl ne => refine Or.inl (by omega)
    | inr odd => cases Nat.lt_or_ge (4*x+2) v with
      | inl lt => refine Or.inl lt
      | inr ge => refine Or.inr ⟨by omega,by omega⟩
  · refine fun h => ?_
    cases h with
    | inl lt => refine ⟨by omega,Or.inl (by omega)⟩
    | inr eq => refine ⟨by omega,Or.inr (by omega)⟩

theorem stayLaw (v x : Bits) (fl : x.toNat = v.toNat/4) :
    stay v x = 0 ↔ 4*x.toNat+2 < v.toNat ∨ (4*x.toNat+2 = v.toNat ∧ (x.toNat+1)%2 = 0) := by
  have s := midSign v x fl
  have z : (0 : Bits).toInt = 0 := rfl
  have a : delta v x = 0 ↔ (delta v x).toInt = 0 := by
    refine ⟨fun h => ?_,fun h => ?_⟩
    · simp only [h,z]
    · refine BitVec.eq_of_toInt_eq (Eq.trans h z.symm)
  have b : x &&& 1 = 0 ↔ x.toNat%2 = 0 := by
    simp only [← bitParity]; refine ⟨fun h => h ▸ rfl,fun h => BitVec.eq_of_toNat_eq h⟩
  have logic : ∀ u w t, boolI32 u ||| (boolI32 w &&& boolI32 t) = 0 ↔ u = false ∧ (w = false ∨ t = false) := by decide +kernel
  simp only [stay,logic,irel,decide_eq_false_iff_not,a,b,z]
  refine midRule _ _ _ s

end Decimal
