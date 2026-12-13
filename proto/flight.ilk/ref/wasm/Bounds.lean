namespace Decimal
open IlkLean.Wasm Lit Flat

def ordinary (c : Bits) (q : Word) := boolI32 (irel .ne c 0x10000000000000) ||| boolI32 (irel .eq q (-1074))
def scaled (s : State) (p : Word) (b c : Bits) (q : Word) (pc : Nat) (st : List Val)
    (left : Bits := 0) (k h t : Word := 0) (a d : Bits := 0) (ls : List Label := []) : State :=
  { s with stack := st,frames := ⟨13,pc,[.i32 p,.i64 b,.i64 (mag b),.i64 c,.i32 q,.i32 k,.i32 h,.i32 t,
    .i64 a,.i64 d,.i64 (c <<< 2),.i64 left,.i64 0,.i64 0,.i64 0,.i64 0,.i64 (c &&& 1),
    .i32 0,.i32 0,.i32 0,.i32 0,.i32 0,.f64 (mag b)],ls,0,1⟩ :: s.frames }

def leftWord (c : Bits) (narrow : Bool) := (c <<< 2) - (if narrow then 1 else 2)

theorem chooseK (s : State) (p : Word) (b c : Bits) (q : Word) (narrow : Bool)
    (test : (ordinary c q = 0) ↔ narrow = true) :
    Steps code (if narrow then 31 else 29) (point s p b 115 [] c q)
      (scaled s p b c q 159 [] (leftWord c narrow) (scaleK q narrow)) :=
  let atIf := scaled s p b c q 130 [.i32 (ordinary c q)]
  let arm := fun i => scaled s p b c q i [] 0 0 0 0 0 0 [⟨159,0,0⟩]
  by
    have init : Steps code 15 (point s p b 115 [] c q) atIf := by
      refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    have branch : step code atIf = if ordinary c q ≠ 0 then Outcome.next (arm 131) [] else Outcome.next (arm 144) [] := rfl
    cases narrow with
    | true =>
      have jump := single (Eq.trans branch (ite_eq_right (not_not_intro (test.mpr rfl))))
      refine chain (chain init jump) (Flat.quiet _ 15 _ _ ?_); refine fun f log => ?_; refine rfl
    | false =>
      have nz : ordinary c q ≠ 0 := by refine fun eq => ?_; cases test.mp eq
      have jump := single (Eq.trans branch (ite_eq_left nz))
      refine chain (chain init jump) (Flat.quiet _ 13 _ _ ?_); refine fun f log => ?_; refine rfl

theorem scaleAddress (s : State) (p : Word) (b c : Bits) (q k : Word) (left : Bits) :
    Steps code 23 (scaled s p b c q 159 [] left k)
      (scaled s p b c q 182 [.i32 (addrG k)] left k (scaleH q k) (addrG k)) := by
  refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl

theorem loadPair (s : State) (p : Word) (b c : Bits) (q k h t : Word) (left : Bits)
    (room : t.toNat+16 ≤ s.pages*65536) :
    Steps code 5 (scaled s p b c q 182 [.i32 t] left k h t)
      (scaled s p b c q 187 [] left k h t (wide (readBytes s.mem (t.toNat+0) 8)) (wide (readBytes s.mem (t.toNat+8) 8))) :=
  let r := fun i st a => scaled s p b c q i st left k h t a
  let a := wide (readBytes s.mem (t.toNat+0) 8)
  let d := wide (readBytes s.mem (t.toNat+8) 8)
  by
    have one : step code (r 182 [.i32 t] 0) = if inBounds s (t.toNat+0) 8 then
        Outcome.next (r 183 [.i64 a] 0) [] else .trap "out of bounds load" := rfl
    have two : step code (r 185 [.i32 t] a) = if inBounds s (t.toNat+8) 8 then
        Outcome.next (r 186 [.i64 d] a) [] else .trap "out of bounds load" := rfl
    have ok : inBounds s (t.toNat+0) 8 = true := decide_eq_true (by omega)
    have ok' : inBounds s (t.toNat+8) 8 = true := decide_eq_true room
    have jump : Steps code 2 (r 183 [.i64 a] 0) (r 185 [.i32 t] a) := by
      refine Flat.quiet _ _ _ _ ?_; refine fun f log => ?_; refine rfl
    refine chain (chain (chain (single (Eq.trans one (ite_eq_left ok))) jump)
      (single (Eq.trans two (ite_eq_left ok')))) (single rfl)

theorem loadScale (s : State) (p : Word) (b c : Bits) (q k : Word) (left : Bits)
    (room : (addrG k).toNat+16 ≤ s.pages*65536) :
    Steps code 28 (scaled s p b c q 159 [] left k)
      (scaled s p b c q 187 [] left k (scaleH q k) (addrG k) (g1 s.mem k) (g0 s.mem k)) := by
  have x := loadPair s p b c q k (scaleH q k) (addrG k) left room
  simp only [Nat.add_zero] at x
  refine chain (scaleAddress s p b c q k left) x

def shifted (x : Bits) (h : Word) := x <<< ((h.setWidth 64).toNat%64)
def batch (p : Word) (b c : Bits) (q k h : Word) (left a d : Bits) (pc : Nat)
    (v l r x : Bits := 0) : Frame :=
  ⟨13,pc,[.i32 p,.i64 b,.i64 (mag b),.i64 c,.i32 q,.i32 k,.i32 h,.i32 (addrG k),
    .i64 a,.i64 d,.i64 (c <<< 2),.i64 left,.i64 v,.i64 l,.i64 r,.i64 x,.i64 (c &&& 1),
    .i32 0,.i32 0,.i32 0,.i32 0,.i32 0,.f64 (mag b)],[],0,1⟩

theorem products (s : State) (p : Word) (b c : Bits) (q k h : Word) (left a d : Bits) :
    let v := rounded a d (shifted (c <<< 2) h)
    let l := rounded a d (shifted left h)
    let r := rounded a d (shifted ((c <<< 2)+2) h)
    Steps code (5+(130+(10+(130+(8+(130+7)))))) (scaled s p b c q 187 [] left k h (addrG k) a d)
      { s with frames := batch p b c q k h left a d 217 v l r (v >>> 2) :: s.frames,stack := [] } :=
  let v := rounded a d (shifted (c <<< 2) h)
  let l := rounded a d (shifted left h)
  let r := rounded a d (shifted ((c <<< 2)+2) h)
  let one := ropRun s (batch p b c q k h left a d 194) a d (shifted (c <<< 2) h)
  let two := ropRun s (batch p b c q k h left a d 202 v) a d (shifted left h)
  let three := ropRun s (batch p b c q k h left a d 212 v l) a d (shifted ((c <<< 2)+2) h)
  by
    refine chain (chain (chain (chain (chain (chain (Flat.quiet _ 7 _ _ ?_) one)
      (Flat.quiet _ 8 _ _ ?_)) two) (Flat.quiet _ 10 _ _ ?_)) three) (Flat.quiet _ 5 _ _ ?_) <;>
      refine fun f log => ?_ <;> refine rfl
-- Rounding to odd preserves comparison with every even grid point,
-- including the midpoint used by nearest-even selection.
theorem setOdd (x : Nat) : x ||| 1 = 2*(x/2)+1 := by
  have lo : (x ||| 1)%2 = 1 := Nat.or_mod_two_eq_one.mpr (Or.inr rfl)
  have hi : (x ||| 1) >>> 1 = x >>> 1 := by
    simp only [Nat.shiftRight_or_distrib,show (1 : Nat) >>> 1 = 0 from rfl,Nat.or_zero]
  simp only [Nat.shiftRight_eq_div_pow] at hi
  omega

theorem oddCompare (p t : Nat) : compare (odd p) (2*t) = compare (p/2^64) (2^63*(2*t)) := by
  have eq : p/2^127 = p/2^64/2^63 := by omega
  cases Decidable.em (p/2^64%2^63 = 0) with
  | inl h =>
    simp only [odd,ite_eq_left h,Nat.or_zero,eq]
    cases Nat.lt_trichotomy (p/2^64/2^63) (2*t) with
    | inl lt => refine Eq.trans (Nat.compare_eq_lt.mpr lt) (Nat.compare_eq_lt.mpr (by omega)).symm
    | inr rest => cases rest with
      | inl same => refine Eq.trans (Nat.compare_eq_eq.mpr same) (Nat.compare_eq_eq.mpr (by omega)).symm
      | inr gt => refine Eq.trans (Nat.compare_eq_gt.mpr gt) (Nat.compare_eq_gt.mpr (by omega)).symm
  | inr h =>
    simp only [odd,ite_eq_right h,setOdd,eq]
    cases Nat.lt_or_ge (p/2^64/2^63) (2*t) with
    | inl lt => refine Eq.trans (Nat.compare_eq_lt.mpr (by omega)) (Nat.compare_eq_lt.mpr (by omega)).symm
    | inr ge => refine Eq.trans (Nat.compare_eq_gt.mpr (by omega)) (Nat.compare_eq_gt.mpr (by omega)).symm
def asymmetric (m : Nat) (e : Int) := decide (m = 2^52 ∧ e > -1074)

theorem branchLaw (m : Nat) (e : Int) (small : m < 2^53) (low : -1074 ≤ e) (high : e ≤ 971) :
    ordinary (wide m) (BitVec.ofInt 32 e) = 0 ↔ asymmetric m e = true := by
  have a : wide m = 0x10000000000000 ↔ m = 2^52 := by
    refine ⟨fun h => ?_,fun h => ?_⟩
    · have eq := congrArg BitVec.toNat h
      simp only [wide,BitVec.toNat_ofNat,show (0x10000000000000 : Bits).toNat = 2^52 from rfl] at eq; omega
    · cases h; refine rfl
  have b : BitVec.ofInt 32 e = -1074 ↔ e = -1074 := by
    refine ⟨fun h => ?_,fun h => ?_⟩
    · have eq := congrArg BitVec.toNat h
      simp only [BitVec.toNat_ofInt,show (-1074 : Word).toNat = 4294966222 from rfl] at eq; omega
    · cases h; refine rfl
  have nz : (1 : Word) ≠ 0 := by decide
  simp only [ordinary,irel,ne_eq,a,b,asymmetric,decide_eq_true_eq,boolI32]
  cases Decidable.em (m = 2^52) with
  | inl h =>
    cases Decidable.em (e = -1074) with
    | inl j => simp [h,j]
    | inr j => simp [h,j,show e > -1074 from by omega]
  | inr h => cases Decidable.em (e = -1074) with
    | inl j => simp [h,j]
    | inr j => simp [h,j]

theorem scaleRange (e : Int) (n : Bool) (lo : -1074 ≤ e) (hi : e ≤ 971) : validScale mem e n = true := by
  have h := scales ⟨(e+1074).toNat,by omega⟩ n
  refine Eq.mp (congrArg (fun x => validScale mem x n = true) (by omega : ((e+1074).toNat : Int)-1074 = e)) h

def Powers (m : Mem) := ∀ k : Word, -324 ≤ k.toInt → k.toInt ≤ 292 →
  g1 m k = g1 mem k ∧ g0 m k = g0 mem k

theorem throughProducts (s : State) (p : Word) (b : Bits) (m : Nat) (e : Int)
    (small : m < 2^53) (lo : -1074 ≤ e) (hi : e ≤ 971) (page : 1 ≤ s.pages) (table : Powers s.mem) :
    let n := asymmetric m e
    let c := wide m
    let q := BitVec.ofInt 32 e
    let k := scaleK q n
    let h := scaleH q k
    let a := g1 mem k
    let d := g0 mem k
    let left := leftWord c n
    let v := rounded a d (shifted (c <<< 2) h)
    let l := rounded a d (shifted left h)
    let r := rounded a d (shifted ((c <<< 2)+2) h)
    Steps code (420+(28+(if n then 31 else 29))) (point s p b 115 [] c q)
      { s with frames := batch p b c q k h left a d 217 v l r (v >>> 2) :: s.frames,stack := [] } :=
  let n := asymmetric m e
  let q := BitVec.ofInt 32 e
  let k := scaleK q n
  by
    have good := of_decide_eq_true (scaleRange e n lo hi)
    have kl : -324 ≤ k.toInt := good.1
    have kh : k.toInt ≤ 292 := good.2.1
    have addr : (addrG k).toNat = 1024+16*(k.toInt+324).toNat := good.2.2.2.2.2.2.1
    have load := loadScale s p b (wide m) q k (leftWord (wide m) n) (by omega)
    have pair := table k kl kh
    simp only [pair.1,pair.2] at load
    refine chain (chain (chooseK s p b _ _ n (branchLaw m e small lo hi)) load) (products s p b (wide m) q k (scaleH q k) (leftWord (wide m) n) (g1 mem k) (g0 mem k))
-- u is 4*m or one of its rounding endpoints. The exact target is u*n/d.
theorem errorBound (u n d g h : Nat) (pos : 0 < u) (lo : n*2^127 < g*2^h*d)
    (hi : g*2^h*d ≤ n*2^127+2^h*d) :
    u*n*2^127 < g*(u*2^h)*d ∧ g*(u*2^h)*d ≤ u*n*2^127+u*2^h*d := by
  have l := Nat.mul_lt_mul_of_pos_left lo pos
  have r := Nat.mul_le_mul_left u hi
  simp only [Nat.mul_add,Nat.mul_assoc,Nat.mul_left_comm g u] at l r ⊢
  refine ⟨l,r⟩

theorem shiftLaw (x : Bits) (h : Word) (small : x.toNat < 2^56) (lo : 1 ≤ h.toNat) (hi : h.toNat ≤ 5) :
    (shifted x h).toNat = x.toNat*2^h.toNat ∧ (shifted x h).toNat%2 = 0 ∧ (shifted x h).toNat < 2^61 := by
  have cap := Nat.mul_lt_mul_of_lt_of_le small (Nat.pow_le_pow_right (by decide : 0 < 2) hi) (Nat.pow_pos (by decide))
  have even : 2 ∣ x.toNat*2^h.toNat := Nat.dvd_mul_left_of_dvd (Nat.pow_dvd_pow 2 lo) _
  simp only [shifted,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,BitVec.toNat_setWidth,
    Nat.mod_eq_of_lt (by omega : h.toNat < 2^64),Nat.mod_eq_of_lt (by omega : h.toNat < 64),
    Nat.mod_eq_of_lt (by omega : x.toNat*2^h.toNat < 2^64)]
  refine ⟨True.intro,Nat.mod_eq_zero_of_dvd even,cap⟩
-- A nonzero gap of at least one retained unit suffices. At equality the
-- upward error is strictly less than a unit, so ties remain ties.
def Separated (x y d : Nat) := x = y ∨ x+d ≤ y ∨ y+d ≤ x

theorem cancelRight {a b c : Nat} (h : a*c < b*c) : a < b := by
  cases Nat.lt_or_ge a b with
  | inl lt => refine lt
  | inr ge => refine False.elim (Nat.not_lt_of_ge (Nat.mul_le_mul_right c ge) h)

theorem grid (p t x d err : Nat) (pos : 0 < d) (cap : err < 2^64)
    (lo : x*2^127 < p*d) (hi : p*d ≤ x*2^127+err*d)
    (gap : Separated (x*2^127) (2*t*d*2^127) (2^64*d)) :
    compare (odd p) (2*t) = compare x (2*t*d) := by
  have strict := Nat.mul_lt_mul_of_pos_right cap pos
  have unit := Nat.mul_pos (by decide : 0 < 2^64) pos
  have same : 2*t*d*2^127 = (2*t*2^127)*d := by simp only [Nat.mul_assoc,Nat.mul_comm d (2^127)]
  refine Eq.trans (oddCompare p t) ?_
  cases gap with
  | inl tie =>
    have lower : 2*t*2^127 < p := cancelRight (by omega : 2*t*2^127*d < p*d)
    have upper : p < 2*t*2^127+2^64 := cancelRight (by simp only [Nat.add_mul]; omega : p*d < (2*t*2^127+2^64)*d)
    refine Eq.trans (Nat.compare_eq_eq.mpr (by omega)) (Nat.compare_eq_eq.mpr (by omega)).symm
  | inr apart => cases apart with
    | inl below =>
      have upper : p < 2*t*2^127 := cancelRight (by omega : p*d < 2*t*2^127*d)
      refine Eq.trans (Nat.compare_eq_lt.mpr (by omega)) (Nat.compare_eq_lt.mpr (by omega)).symm
    | inr above =>
      have lower : 2*t*2^127+2^64 < p := cancelRight (by simp only [Nat.add_mul]; omega : (2*t*2^127+2^64)*d < p*d)
      refine Eq.trans (Nat.compare_eq_gt.mpr (by omega)) (Nat.compare_eq_gt.mpr (by omega)).symm
-- Euclidean descent. A near hit u*n ≈ y*d also gives u*(n%d) ≈
-- (y-u*(n/d))*d, with a smaller bound on the new coefficient.
def safe : Nat → Nat → Nat → Nat → Nat → Bool
  | 0, _, _, _, _ => false
  | f+1, n, d, bound, gap =>
    let r := n%d
    let next := (bound*r+gap-1)/d
    decide (gap ≤ d) && (r == 0 || (decide (gap ≤ r) && (next == 0 || safe f d r next gap)))

theorem separated (f n d bound gap : Nat) (ok : safe f n d bound gap = true) (pos : 0 < gap)
    (u y : Nat) (cap : u ≤ bound) : Separated (u*n) (y*d) gap := by
  refine Nat.rec (motive := fun i => ∀ n d bound, safe i n d bound gap = true → ∀ u y, u ≤ bound →
    Separated (u*n) (y*d) gap) ?_ ?_ f n d bound ok u y cap
  · refine fun _ _ _ bad => ?_; cases bad
  refine fun i ih a b m test x z small => ?_
  have h := Bool.and_eq_true_iff.mp test
  have big : gap ≤ b := of_decide_eq_true h.1
  have eq : x*a = x*(a%b)+x*(a/b)*b := by
    have t := congrArg (fun j => x*j) (Nat.mod_add_div a b)
    simp only [Nat.mul_add,Nat.mul_comm b (a/b),Nat.mul_assoc] at t ⊢; refine t.symm
  cases Nat.lt_or_ge z (x*(a/b)) with
  | inl lt =>
    have diff := Nat.mul_le_mul_right b lt
    simp only [Nat.succ_mul] at diff
    refine Or.inr (Or.inr (by omega))
  | inr ge =>
    have ⟨w,weq⟩ : ∃ w, w = z-x*(a/b) := ⟨_,rfl⟩
    have sub : z*b = w*b+x*(a/b)*b := by simp only [← Nat.add_mul,weq,Nat.sub_add_cancel ge]
    have reduce : Separated (x*(a%b)) (w*b) gap → Separated (x*a) (z*b) gap := by
      refine fun hyp => ?_; simp only [Separated] at hyp ⊢; omega
    refine reduce ?_
    cases Bool.or_eq_true_iff.mp h.2 with
    | inl zero =>
      have z0 : a%b = 0 := eq_of_beq zero
      simp only [z0,Nat.mul_zero]
      cases Nat.eq_zero_or_pos w with
      | inl wz => simp only [wz,Nat.zero_mul]; refine Or.inl rfl
      | inr wp => have wb := Nat.mul_le_mul_right b wp; refine Or.inr (Or.inl (by omega))
    | inr more =>
      have pair := Bool.and_eq_true_iff.mp more
      have r : gap ≤ a%b := of_decide_eq_true pair.1
      cases Nat.eq_zero_or_pos w with
      | inl wz =>
        simp only [wz,Nat.zero_mul]
        cases Nat.eq_zero_or_pos x with
        | inl xz => simp only [xz,Nat.zero_mul]; refine Or.inl rfl
        | inr xp => have v := Nat.mul_le_mul_right (a%b) xp; refine Or.inr (Or.inr (by omega))
      | inr wp =>
        cases Nat.lt_or_ge (x*(a%b)+gap) (w*b) with
        | inl far => refine Or.inr (Or.inl (Nat.le_of_lt far))
        | inr near =>
          cases Nat.eq_or_lt_of_le near with
          | inl edge => refine Or.inr (Or.inl (Nat.le_of_eq edge.symm))
          | inr lt =>
            have up := Nat.mul_le_mul_right (a%b) small
            have lim : w ≤ (m*(a%b)+gap-1)/b := (Nat.le_div_iff_mul_le (by omega : 0 < b)).mpr (by omega)
            cases Bool.or_eq_true_iff.mp pair.2 with
            | inl nil => have no := eq_of_beq nil; refine False.elim (by omega)
            | inr recOK =>
              have step := ih b (a%b) _ recOK w x lim
              simp only [Separated] at step ⊢; omega
def clearance (x d gap : Nat) := decide (x%d = 0 ∨ (gap ≤ x%d ∧ x%d+gap ≤ d))

def certificate (e : Int) (narrow : Bool) :=
  let k := (scaleK (BitVec.ofInt 32 e) narrow).toInt
  let n := numerator e k
  let d := denominator e k
  let gap := 2^64*d
  let unit := 2*d*2^127
  if narrow then
    clearance ((2^54-1)*n*2^127) unit gap && clearance (2^54*n*2^127) unit gap &&
      clearance ((2^54+2)*n*2^127) unit gap
  else safe 96 (2*n*2^127) unit (2^54-1) gap

theorem certificates : ∀ j : Fin 2046, ∀ b : Bool, certificate (j.val-1074 : Int) b = true := by decide +kernel
end Decimal
