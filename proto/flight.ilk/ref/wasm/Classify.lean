namespace Quote
open IlkLean.Wasm Lit Next Flat

def counting (len : Word) := boolI32 (decide (len.toNat < 3072))
def blocks : List Label := [⟨12,0,0⟩,⟨95,0,0⟩]
def inner : List Label := ⟨31,0,0⟩ :: ⟨69,0,0⟩ :: blocks
def tails : List Label := [⟨96,0,0⟩,⟨147,0,0⟩]
def ts (s : State) (src len i c u count : Word) (v : Vec) (j : Word) (pc : Nat)
    (labels : List Label := []) (stack : List Val := []) : State :=
  { s with stack := stack, frames := ⟨8,pc,[.i32 src,.i32 len,.i32 i,.i32 c,.i32 u,.i32 count,
    .v128 v,.i32 j],labels,0,1⟩ :: s.frames }
def result (s : State) (b : Bool) := { s with stack := [.i32 (boolI32 b)] }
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

theorem heapSite {M : Module} {s t : State} (src len i : Word) (off width : Nat) (nonwrap : src.toNat+len.toNat ≤ 2^32) (positive : 0 < width)
    (x : step M s = .next t []) (endAt : i.toNat+off+width ≤ len.toNat)
    (op : ∀ a n, permitted M a n s = inside (65536+Flight.heapBase a) (65536+a.length) ((src+i).toNat+off) width) :
    Trip M (Input src len) 1 s t := by
  refine site x ?_
  refine fun a n span => ?_
  have ⟨lo,hi⟩ := span
  -- The caller also needs a non-wrapping slice; derive it from the
  -- classifier's own live-page bound, not the arena permission.
  have eq : (src+i).toNat = src.toNat+i.toNat := Nat.mod_eq_of_lt (by omega : src.toNat+i.toNat < 2^32)
  simp only [op,inside,eq,decide_eq_true_eq]; and_intros <;> omega

def Reach (src len : Word) (s t : State) := ∃ f, Trip classifier (Input src len) f s t
theorem via {src len : Word} {s t u : State} (a : Reach src len s t) (b : Reach src len t u) : Reach src len s u := by
  have ⟨f,p⟩ := a
  have ⟨g,q⟩ := b
  refine ⟨_,link p q⟩

def Slice (s : State) (src len i : Word) (a : Row) :=
  i.toNat + a.length = len.toNat ∧ len.toNat < 2^31 ∧
  src.toNat+len.toNat ≤ s.pages*65536 ∧ s.pages ≤ 65536 ∧ s.frames ≠ [] ∧
  holds s.mem (src.toNat+i.toNat) a ∧ Safe a

theorem shiftSlice (s : State) (src len i k : Word) (a : Row)
    (h : Slice s src len i a) (enough : k.toNat ≤ a.length) :
    Slice s src len (i+k) (a.drop k.toNat) := by
  have ⟨size,small,room,max,caller,read,safe⟩ := h
  have eq : (i+k).toNat = i.toNat+k.toNat := Nat.mod_eq_of_lt (by omega : i.toNat+k.toNat < 2^32)
  refine ⟨by simp only [eq,List.length_drop]; omega,small,room,max,caller,?_,dropSafe _ _ safe⟩
  refine fun j hj => ?_
  simp only [List.length_drop] at hj
  simp only [eq,Nat.add_assoc,Flight.byteAt,List.getD,List.getElem?_drop]
  have val := read (k.toNat+j) (by omega)
  simp only [Nat.add_assoc] at val
  refine val

theorem sliceLoad (s : State) (src len i : Word) (x : UInt8) (xs : Row)
    (h : Slice s src len i (x::xs)) :
    inBounds s (src+i).toNat 1 = true ∧ headWord s.mem (src+i) = byte x.toNat ∧
    (x.toNat = 237 → (i+1).toNat < len.toNat ∧ inBounds s ((src+i).toNat+1) 1 = true ∧
      byte (readBytes s.mem ((src+i).toNat+1) 1) = byte (Flight.byteAt xs 0)) := by
  have ⟨size,small,room,max,_,read,safe⟩ := h
  simp only [List.length_cons] at size
  have eq : (src+i).toNat = src.toNat+i.toNat :=
    Nat.mod_eq_of_lt (by omega : src.toNat+i.toNat < 2^32)
  have first : (s.mem (src.toNat+i.toNat)).toNat = x.toNat := read 0 (by simp)
  refine ⟨decide_eq_true (by omega : (src+i).toNat+1 ≤ s.pages*65536),?_,fun ed => ?_⟩
  · simp only [headWord,readBytes,Nat.mul_zero,Nat.add_zero,eq,first,byte]
  · have more : 0 < xs.length := by
      have e := safe.1 ed
      cases xs with
      | nil => cases e
      | cons y ys => refine Nat.succ_pos _
    have one : (1 : Word).toNat = 1 := rfl
    have second : (s.mem (src.toNat+i.toNat+1)).toNat = Flight.byteAt xs 0 :=
      read 1 (Nat.succ_lt_succ more)
    refine ⟨by simp only [BitVec.toNat_add,one]; omega,
      decide_eq_true (by omega : (src+i).toNat+1+1 ≤ s.pages*65536),?_⟩
    simp only [eq,readBytes,Nat.mul_zero,Nat.add_zero,second]

-- The inner ED loop and scalar tail use identical tests, 71 PCs apart.
def probe (s : State) (src len i u : Word) (v : Vec) (j : Word) (tail : Bool)
    (c : Word) (pc : Nat) (ls : List Label := []) (st : List Val := []) :=
  ts s src len (if tail then j else i) (if tail then c else 0) u (counting len) v
    (if tail then i else j) (if tail then pc+71 else pc) (ls ++ if tail then tails else inner) st
def probeStart (s : State) (src len i u : Word) (v : Vec) (j : Word) (tail : Bool) (c : Word) :=
  ts s src len (if tail then j else i) (if tail then c else 0) u (counting len) v
    (if tail then i else j) (if tail then 101 else 32) (if tail then tails else inner)

theorem probePath (s : State) (src len i u : Word) (v : Vec) (j : Word) (tail : Bool) (c : Word)
    (x : UInt8) (xs : Row) (h : Slice s src len j (x::xs)) :
    Reach src len (probeStart s src len i u v j tail c)
      (if good x xs then probe s src len i u v j tail (byte x.toNat) 57 else result s false) :=
  let q := fun pc ls st => probe s src len i u v j tail (byte x.toNat) pc ls st
  let l := [Label.mk (if tail then 128 else 57) 0 0]
  let m := Label.mk (if tail then 127 else 56) 0 0 :: l
  let pre := fun pc st => ts s src len (if tail then j else i) (if tail then c else 0)
    u (counting len) v (if tail then i else j) (if tail then pc+69 else pc)
    (if tail then tails else inner) st
  by
    have ⟨ok,val,look⟩ := sliceLoad s src len j x xs h
    have a : Trip classifier (Input src len) 3 (probeStart s src len i u v j tail c)
        (pre 35 [.i32 (src+j)]) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; cases tail <;> refine rfl) ?_)
      refine fun f log => ?_
      cases tail <;> refine rfl
    have b : step classifier (pre 35 [.i32 (src+j)]) =
        if inBounds s (src+j).toNat 1 then Outcome.next (pre 36 [.i32 (headWord s.mem (src+j))]) []
        else .trap "out of bounds load" := by cases tail <;> refine rfl
    simp only [ite_eq_left ok,val] at b
    have d : Trip classifier (Input src len) (if tail then 4 else 2) (pre 36 [.i32 (byte x.toNat)])
        (q 38 [] [.i32 (boolI32 (decide (byte x.toNat = 237)))]) := by
      cases tail <;> refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_) <;> refine fun f log => ?_ <;> refine rfl
    have test : ∀ k : Fin 256, decide (byte k.val = 237) = decide (k.val = 237) := by decide +kernel
    have e : decide (byte x.toNat = 237) = decide (x.toNat = 237) := test ⟨_,x.toBitVec.isLt⟩
    simp only [e] at d
    have size := h.1
    simp only [List.length_cons] at size
    have room := h.2.2.1
    have max := h.2.2.2.1
    have lim : src.toNat+len.toNat ≤ 2^32 := by omega
    have first := heapSite src len j 0 1 lim (by decide) b (by omega)
      (by refine fun _ _ => ?_; cases tail <;> refine rfl)
    have start := link (link a first) d
    cases Decidable.em (x.toNat = 237) with
    | inr ne =>
      simp only [decide_eq_false ne] at start
      have advance : Trip classifier (Input src len) 1 (q 38 [] [.i32 0]) (q 57 [] []) := by
        cases tail <;> refine plain (cleanOne rfl (by refine fun _ _ => ?_; refine rfl))
      simp only [good,ite_eq_right ne,ite_true]
      refine ⟨_,link start advance⟩
    | inl ed =>
      have ⟨more,fit,data⟩ := look ed
      simp only [decide_eq_true ed] at start
      have f : Trip classifier (Input src len) 6 (q 38 [] [.i32 1])
          (q 44 l [.i32 (boolI32 (decide ((j+1).toNat < len.toNat)))]) := by
        refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; cases tail <;> refine rfl) ?_)
        refine fun fuel log => ?_
        cases tail <;> refine rfl
      simp only [decide_eq_true more] at f
      have g : Trip classifier (Input src len) 4 (q 44 l [.i32 1]) (q 48 m [.i32 (src+j)]) := by
        refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; cases tail <;> refine rfl) ?_)
        refine fun fuel log => ?_
        cases tail <;> refine rfl
      have z : step classifier (q 48 m [.i32 (src+j)]) =
          if inBounds s ((src+j).toNat+1) 1 then Outcome.next
            (q 49 m [.i32 (byte (readBytes s.mem ((src+j).toNat+1) 1))]) []
          else .trap "out of bounds load" := by cases tail <;> refine rfl
      simp only [ite_eq_left fit,data] at z
      have r : Trip classifier (Input src len) 2 (q 49 m [.i32 (byte (Flight.byteAt xs 0))])
          (q 51 m [.i32 (boolI32 (decide ((byte (Flight.byteAt xs 0)).toNat ≥ 160)))]) := by
        refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; cases tail <;> refine rfl) ?_)
        refine fun fuel log => ?_
        cases tail <;> refine rfl
      have limit : Flight.byteAt xs 0 < 256 := (xs.getD 0 0).toBitVec.isLt
      have small : (byte (Flight.byteAt xs 0)).toNat = Flight.byteAt xs 0 :=
        Nat.mod_eq_of_lt (by omega : Flight.byteAt xs 0 < 2^32)
      simp only [small] at r
      have one : (1 : Word).toNat = 1 := rfl
      have next : (j+1).toNat = j.toNat+1 := by
        have small := h.2.1; simp only [BitVec.toNat_add,one]; omega
      have second := heapSite src len j 1 1 lim (by decide) z (by omega)
        (by refine fun _ _ => ?_; cases tail <;> refine rfl)
      have path := link (link (link start f) g) (link second r)
      cases Nat.lt_or_ge (Flight.byteAt xs 0) 160 with
      | inl low =>
        simp only [decide_eq_false (Nat.not_le_of_gt low)] at path
        have pass : Trip classifier (Input src len) 3 (q 51 m [.i32 0]) (q 57 [] []) := by
          refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; cases tail <;> refine rfl) ?_)
          refine fun fuel log => ?_
          cases tail <;> refine rfl
        simp only [good,ite_eq_left ed,decide_eq_true low,ite_true]
        refine ⟨_,link path pass⟩
      | inr high =>
        simp only [decide_eq_true high] at path
        have fail : Trip classifier (Input src len) 3 (q 51 m [.i32 1]) (result s false) := by
          have caller := h.2.2.2.2.1
          cases s with
          | mk st frames globals mem pages =>
            cases frames with
            | nil => refine False.elim (caller rfl)
            | cons fr fs =>
              refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; cases tail <;> refine rfl) ?_)
              refine fun fuel log => ?_
              cases tail <;> refine rfl
        simp only [good,ite_eq_left ed,decide_eq_false (Nat.not_lt_of_ge high),Bool.false_eq_true,ite_false]
        refine ⟨_,link path fail⟩

def answer (len u : Word) (a : Row) :=
  clean a && (decide (3072 ≤ len.toNat) || decide (1024 ≤ u.toNat + tally a))

def tailAt (s : State) (src len i u : Word) (v : Vec) (j c : Word) :=
  ts s src len i c u (counting len) v j 97 tails

theorem tailEnd (s : State) (src len i u : Word) (v : Vec) (j c : Word)
    (h : Slice s src len i []) :
    Reach src len (tailAt s src len i u v j c) (result s (answer len u [])) := by
  have a : Trip classifier (Input src len) 3 (tailAt s src len i u v j c)
      (ts s src len i c u (counting len) v j 100 tails [.i32 (boolI32 (decide (i.toNat ≥ len.toNat)))]) := by
    refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
    refine fun f log => ?_
    refine rfl
  have eq : i.toNat = len.toNat := h.1
  simp only [eq,decide_eq_true (Nat.le_refl _)] at a
  have b : Trip classifier (Input src len) 7 (ts s src len i c u (counting len) v j 100 tails [.i32 1])
      (ts s src len i c u (counting len) v j 153 []
        [.i32 (boolI32 (decide (counting len = 0)) ||| boolI32 (decide (u.toNat ≥ 1024)))]) := by
    refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
    refine fun f log => ?_
    refine rfl
  have e : (boolI32 (decide (counting len = 0)) ||| boolI32 (decide (u.toNat ≥ 1024))) =
      boolI32 (answer len u []) := by
    cases Nat.lt_or_ge len.toNat 3072 with
    | inl lt =>
      simp only [counting,decide_eq_true lt,answer,clean,tally,Nat.add_zero,
        decide_eq_false (Nat.not_le_of_gt lt),Bool.true_and,Bool.false_or]
      have zero : ∀ b, (boolI32 (decide (boolI32 true = 0)) ||| boolI32 b) = boolI32 b := by decide +kernel
      refine zero _
    | inr ge =>
      simp only [counting,decide_eq_false (Nat.not_lt_of_ge ge),answer,clean,tally,Nat.add_zero,
        decide_eq_true ge,Bool.true_and,Bool.true_or]
      cases decide (1024 ≤ u.toNat) <;> refine rfl
  simp only [e] at b
  have d : Trip classifier (Input src len) 1 (ts s src len i c u (counting len) v j 153 []
      [.i32 (boolI32 (answer len u []))]) (result s (answer len u [])) := by
    have caller := h.2.2.2.2.1
    cases s with
    | mk st fs g m p =>
      cases fs with
      | nil => refine False.elim (caller rfl)
      | cons fr rest => refine plain (cleanOne rfl (by refine fun _ _ => ?_; refine rfl))
  refine ⟨_,link (link a b) d⟩

def bump (c : Word) := boolI32 (decide (c &&& 192 ≠ 128)) + boolI32 (decide (c.toNat ≥ 240))

theorem tailRun (s : State) (src len i u : Word) (v : Vec) (j c : Word) (a : Row)
    (h : Slice s src len i a) (fit : u.toNat+tally a < 2^32) :
    Reach src len (tailAt s src len i u v j c) (result s (answer len u a)) := by
  refine List.rec (motive := fun b : Row => ∀ p n d : Word, Slice s src len p b → n.toNat+tally b < 2^32 →
    Reach src len (tailAt s src len p n v j d) (result s (answer len n b)))
    (fun p n d ok _ => tailEnd s src len p n v j d ok) ?_ a i u c h fit
  refine fun x xs ih p n d ok bound => ?_
  have size := ok.1
  simp only [List.length_cons] at size
  have guardStep : Trip classifier (Input src len) 3 (tailAt s src len p n v j d)
      (ts s src len p d n (counting len) v j 100 tails [.i32 (boolI32 (decide (p.toNat ≥ len.toNat)))]) := by
    refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
    refine fun f log => ?_
    refine rfl
  simp only [decide_eq_false (by omega : ¬ p.toNat ≥ len.toNat)] at guardStep
  have advance : Trip classifier (Input src len) 1 (ts s src len p d n (counting len) v j 100 tails [.i32 0])
      (probeStart s src len j n v p true d) := plain (cleanOne rfl (by refine fun _ _ => ?_; refine rfl))
  have path := via ⟨_,link guardStep advance⟩ (probePath s src len j n v p true d x xs ok)
  cases test : good x xs with
  | false =>
    simp only [test,Bool.false_eq_true,ite_false] at path
    simp only [answer,clean,test,Bool.false_and]
    refine path
  | true =>
    simp only [test,ite_true] at path
    have step : Trip classifier (Input src len) 18 (probe s src len j n v p true (byte x.toNat) 57)
        (tailAt s src len (p+1) (n+bump (byte x.toNat)) v j (byte x.toNat)) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    have law : ∀ k : Fin 256, (bump (byte k.val)).toNat = weight k.val := by decide +kernel
    have inc : (bump (byte x.toNat)).toNat = weight x.toNat := law ⟨_,x.toBitVec.isLt⟩
    simp only [tally] at bound
    have sum : (n+bump (byte x.toNat)).toNat = n.toNat + weight x.toNat := by
      simp only [BitVec.toNat_add,inc]
      omega
    have next := ih (p+1) (n+bump (byte x.toNat)) (byte x.toNat)
      (shiftSlice s src len p 1 (x::xs) ok (Nat.succ_le_succ (Nat.zero_le _))) (by omega)
    have eq : answer len n (x::xs) = answer len (n+bump (byte x.toNat)) xs := by
      simp only [answer,clean,test,Bool.true_and,tally,sum,Nat.add_assoc]
      refine rfl
    simp only [eq]
    refine via path (via ⟨_,step⟩ next)

def checkedBlock (s : State) (src len i u : Word) (v : Vec) (j : Word) :=
  ts s src len i 0 u (counting len) v j 69 blocks

def Checked (s start : State) (src len i u : Word) (v : Vec) (a : Row) (n : Nat) :=
  (clean a = false ∧ Reach src len start (result s false)) ∨
  (clean a = clean (a.drop n) ∧ ∃ j, Reach src len start (checkedBlock s src len i u v j))

theorem inspectRun (s : State) (src len i u : Word) (v : Vec) (j : Word) (a : Row) (k : Nat)
    (h : Slice s src len j a) (size : k+1 ≤ a.length)
    (limit : j.toNat+(k+1) = (i+16).toNat) :
    Checked s (probeStart s src len i u v j false 0) src len i u v a (k+1) := by
  have all : ∀ n, ∀ b : Row, ∀ p : Word, Slice s src len p b → n+1 ≤ b.length →
      p.toNat+(n+1) = (i+16).toNat →
      Checked s (probeStart s src len i u v p false 0) src len i u v b (n+1) := by
    have step : ∀ n, (0 < n → ∀ b : Row, ∀ p : Word, Slice s src len p b → n ≤ b.length →
        p.toNat+n = (i+16).toNat →
        Checked s (probeStart s src len i u v p false 0) src len i u v b n) →
        ∀ b : Row, ∀ p : Word, Slice s src len p b → n+1 ≤ b.length →
        p.toNat+(n+1) = (i+16).toNat →
        Checked s (probeStart s src len i u v p false 0) src len i u v b (n+1) := by
      refine fun n ih b p ok enough pos => ?_
      cases b with
      | nil => cases enough
      | cons x xs =>
        have path := probePath s src len i u v p false 0 x xs ok
        cases test : good x xs with
        | false =>
          simp only [test,Bool.false_eq_true,ite_false] at path
          refine Or.inl ⟨by simp only [clean,test,Bool.false_and],path⟩
        | true =>
          simp only [test,ite_true] at path
          have next : Trip classifier (Input src len) 9 (probe s src len i u v p false (byte x.toNat) 57)
              (ts s src len i 0 u (counting len) v (p+1) 66 inner
                [.i32 (boolI32 (decide ((p+1).toNat < (i+16).toNat)))]) := by
            refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
            refine fun f log => ?_
            refine rfl
          have one : (1 : Word).toNat = 1 := rfl
          have fin := (i+16).isLt
          have add : (p+1).toNat = p.toNat+1 := by simp only [BitVec.toNat_add,one]; omega
          cases n with
          | zero =>
            simp only [decide_eq_false (by omega : ¬ (p+1).toNat < (i+16).toNat)] at next
            have last : Trip classifier (Input src len) 3 (ts s src len i 0 u (counting len) v (p+1) 66 inner [.i32 0])
                (checkedBlock s src len i u v (p+1)) := by
              refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
              refine fun f log => ?_
              refine rfl
            refine Or.inr ⟨?_,_,via path ⟨_,link next last⟩⟩
            simp only [clean,test,Bool.true_and,List.drop_succ_cons,List.drop_zero]
          | succ n =>
            simp only [decide_eq_true (by omega : (p+1).toNat < (i+16).toNat)] at next
            have again : Trip classifier (Input src len) 2 (ts s src len i 0 u (counting len) v (p+1) 66 inner [.i32 1])
                (probeStart s src len i u v (p+1) false 0) := by
              refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
              refine fun f log => ?_
              refine rfl
            have pre := via path ⟨_,link next again⟩
            have rest := ih (Nat.succ_pos _) xs (p+1)
              (shiftSlice _ _ _ _ 1 (x::xs) ok (Nat.succ_le_succ (Nat.zero_le _)))
              (Nat.le_of_succ_le_succ enough) (by omega)
            simp only [Checked,clean,test,Bool.true_and,List.drop_succ_cons]
            cases rest with
            | inl bad => refine Or.inl ⟨bad.1,via pre bad.2⟩
            | inr pass =>
              have ⟨eq,r,out⟩ := pass
              refine Or.inr ⟨eq,r,via pre out⟩
    refine Nat.rec (motive := fun n => ∀ b : Row, ∀ p : Word, Slice s src len p b → n+1 ≤ b.length →
      p.toNat+(n+1) = (i+16).toNat →
      Checked s (probeStart s src len i u v p false 0) src len i u v b (n+1)) (step 0 ?_)
      ?_
    · refine fun lt => ?_
      cases lt
    · refine fun n ih => ?_
      refine step (n+1) ?_
      refine fun _ => ?_
      refine ih
  refine all k a j h size limit

theorem noED (a : Row) (k : Nat) (size : k ≤ a.length)
    (none : ∀ j, j < k → Flight.byteAt a j ≠ 237) : clean a = clean (a.drop k) := by
  refine Nat.rec (motive := fun n => ∀ b : Row, n ≤ b.length →
    (∀ j, j < n → Flight.byteAt b j ≠ 237) → clean b = clean (b.drop n))
    (fun _ _ _ => rfl) ?_ k a size none
  refine fun n ih b enough clear => ?_
  cases b with
  | nil => cases enough
  | cons x xs =>
    have ne : x.toNat ≠ 237 := clear 0 (Nat.succ_pos _)
    simp only [clean,good,ite_eq_right ne,Bool.true_and,List.drop_succ_cons]
    refine ih xs (Nat.le_of_succ_le_succ enough) ?_
    refine fun j hj => ?_
    refine clear (j+1) (Nat.succ_lt_succ hj)

def blockAt (s : State) (src len i u : Word) (v : Vec) (j : Word) :=
  ts s src len i 0 u (counting len) v j 13 blocks

theorem blockTest (s : State) (src len i u : Word) (v : Vec) (j : Word)
    (a : Row) (h : Slice s src len i a) (many : 16 ≤ a.length) :
    let w := blockWord s (src+i)
    Checked s (blockAt s src len i u v j) src len i u w a 16 ∧
    (increment w).toNat ≤ 32 ∧ tally a = (increment w).toNat + tally (a.drop 16) :=
  let w := blockWord s (src+i)
  let q := fun vec pc st => ts s src len i 0 u (counting len) vec j pc blocks st
  by
    have ⟨size,small,room,max,_,read,_⟩ := h
    have addr : (src+i).toNat = src.toNat+i.toNat :=
      Nat.mod_eq_of_lt (by omega : src.toNat+i.toNat < 2^32)
    have sixteen : (16 : Word).toNat = 16 := rfl
    have add : (i+16).toNat = i.toNat+16 := by simp only [BitVec.toNat_add,sixteen]; omega
    have bytes : ∀ k, k < 16 → lane w k = Flight.byteAt a k := by
      refine fun k hk => ?_
      have eq := loaded s (src+i) k hk
      simp only [addr,read k (by omega)] at eq
      refine eq
    refine ⟨?_,vectorTally w a many bytes⟩
    have test : Trip classifier (Input src len) 5 (blockAt s src len i u v j)
        (q v 18 [.i32 (boolI32 (decide ((i+16).toNat > len.toNat)))]) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_false (by omega : ¬ (i+16).toNat > len.toNat)] at test
    have get : Trip classifier (Input src len) 4 (q v 18 [.i32 0]) (q v 22 [.i32 (src+i)]) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    have load : step classifier (q v 22 [.i32 (src+i)]) =
        if inBounds s (src+i).toNat 16 then Outcome.next (q v 23 [.v128 w]) []
        else .trap "out of bounds load" := rfl
    have fit : inBounds s (src+i).toNat 16 = true :=
      decide_eq_true (by omega : (src+i).toNat+16 ≤ s.pages*65536)
    simp only [ite_eq_left fit] at load
    have checkED : Trip classifier (Input src len) 5 (q v 23 [.v128 w])
        (q w 28 [.i32 (boolI32 (decide (vrel .eq w eds ≠ 0)))]) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    have vec := heapSite src len i 0 16 (by omega) (by decide) load (by omega)
      (by refine fun _ _ => ?_; refine rfl)
    have path := link (link test get) (link vec checkED)
    cases Decidable.em (vrel .eq w eds = 0) with
    | inl zero =>
      have no : ¬ vrel .eq w eds ≠ 0 := by
        refine fun ne => ?_
        refine ne zero
      simp only [decide_eq_false no] at path
      have pass : Trip classifier (Input src len) 1 (q w 28 [.i32 0]) (checkedBlock s src len i u w j) := plain (cleanOne rfl (by refine fun _ _ => ?_; refine rfl))
      refine Or.inr ⟨noED a 16 many ?_,j,_,link path pass⟩
      refine fun k hk eq => ?_
      have bit := compareBit .eq w eds k hk
      have ed : lane eds k = 237 := (constants ⟨k,hk⟩).2.2.2
      simp only [zero,bytes k hk,eq,ed] at bit
      have low : topBit 0 k = false := Nat.testBit_lt_two_pow (Nat.two_pow_pos _)
      simp only [low] at bit
      cases bit
    | inr nz =>
      simp only [decide_eq_true nz] at path
      have enter : Trip classifier (Input src len) 4 (q w 28 [.i32 1]) (probeStart s src len i u w i false 0) := by
        refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
        refine fun f log => ?_
        refine rfl
      have pre : Reach src len (blockAt s src len i u v j) (probeStart s src len i u w i false 0) :=
        ⟨_,link path enter⟩
      cases inspectRun s src len i u w i a 15 h many add.symm with
      | inl bad => refine Or.inl ⟨bad.1,via pre bad.2⟩
      | inr ok =>
        have ⟨eq,r,out⟩ := ok
        refine Or.inr ⟨eq,r,via pre out⟩

theorem blockUpdate (s : State) (src len i u : Word) (v : Vec) (j : Word) (a : Row)
    (same : clean a = clean (a.drop 16)) (sum : tally a = (increment v).toNat + tally (a.drop 16))
    (fit : u.toNat+tally a < 2^32) :
    ∃ n : Word, Reach src len (checkedBlock s src len i u v j) (blockAt s src len (i+16) n v j) ∧
      n.toNat+tally (a.drop 16) < 2^32 ∧ answer len u a = answer len n (a.drop 16) := by
  cases Nat.lt_or_ge len.toNat 3072 with
  | inl count =>
    have path : Trip classifier (Input src len) 25 (checkedBlock s src len i u v j)
        (blockAt s src len (i+16) (u+increment v) v j) := by
      simp only [checkedBlock,blockAt,counting,decide_eq_true count]
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    have add : (u+increment v).toNat = u.toNat+(increment v).toNat :=
      Nat.mod_eq_of_lt (by omega : u.toNat+(increment v).toNat < 2^32)
    refine ⟨_,⟨_,path⟩,by omega,?_⟩
    simp only [answer,same,sum,add,Nat.add_assoc]
  | inr skip =>
    have path : Trip classifier (Input src len) 8 (checkedBlock s src len i u v j)
        (blockAt s src len (i+16) u v j) := by
      simp only [checkedBlock,blockAt,counting,decide_eq_false (Nat.not_lt_of_ge skip)]
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    refine ⟨_,⟨_,path⟩,by omega,?_⟩
    simp only [answer,same,decide_eq_true skip,Bool.true_or]

theorem classifyLoop (s : State) (src len i u : Word) (v : Vec) (j : Word) (a : Row)
    (h : Slice s src len i a) (fit : u.toNat+tally a < 2^32) :
    Reach src len (blockAt s src len i u v j) (result s (answer len u a)) := by
  refine Nat.rec (motive := fun n => ∀ b : Row, ∀ p r : Word, ∀ vec k, b.length < n →
    Slice s src len p b → r.toNat+tally b < 2^32 →
    Reach src len (blockAt s src len p r vec k) (result s (answer len r b)))
    (fun _ _ _ _ _ lt => False.elim (Nat.not_lt_zero _ lt)) ?_ (a.length+1) a i u v j (Nat.lt_succ_self _) h fit
  refine fun n ih b p r vec k lt ok bound => ?_
  cases Nat.lt_or_ge b.length 16 with
  | inl few =>
    have ⟨size,small,_⟩ := ok
    have sixteen : (16 : Word).toNat = 16 := rfl
    have gt : (p+16).toNat > len.toNat := by simp only [BitVec.toNat_add,sixteen]; omega
    have test : Trip classifier (Input src len) 5 (blockAt s src len p r vec k)
        (ts s src len p 0 r (counting len) vec k 18 blocks
          [.i32 (boolI32 (decide ((p+16).toNat > len.toNat)))]) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    simp only [decide_eq_true gt] at test
    have go : Trip classifier (Input src len) 3 (ts s src len p 0 r (counting len) vec k 18 blocks [.i32 1])
        (tailAt s src len p r vec k 0) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    refine via ⟨_,link test go⟩ (tailRun s src len p r vec k 0 b ok bound)
  | inr many =>
    have ⟨path,_,sum⟩ := blockTest s src len p r vec k b ok many
    cases path with
    | inl bad =>
      simp only [answer,bad.1,Bool.false_and]
      refine bad.2
    | inr pass =>
      have ⟨same,q,pre⟩ := pass
      have ⟨z,post,room,eq⟩ := blockUpdate s src len p r _ q b same sum bound
      simp only [eq]
      refine via pre (via post (ih (b.drop 16) (p+16) z _ q (by simp only [List.length_drop]; omega)
        (shiftSlice s src len p 16 b ok many) room))

def textEntry (s : State) (src len : Word) := ts s src len 0 0 0 0 0 0 0

theorem classify (s : State) (src len : Word) (a : Row) (valid : Flight.wtf8Ok a = true)
    (caller : s.frames ≠ []) (size : len.toNat = a.length) (small : len.toNat < 2^31)
    (room : src.toNat+len.toNat ≤ s.pages*65536) (max : s.pages ≤ 65536)
    (read : holds s.mem src.toNat a) :
    ∃ f, Trip encoder (Input src len) f (textEntry s src len) (result s (Flight.isTextRow a)) := by
  simp only [textBinding]
  have ⟨units,well,lower⟩ := textLaw a valid
  have upper := unitsBound a valid
  have test : Trip classifier (Input src len) 3 (textEntry s src len)
      (ts s src len 0 0 0 0 0 0 3 [] [.i32 (boolI32 (decide (len.toNat < 1024)))]) := by
    refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
    refine fun f log => ?_
    refine rfl
  cases Nat.lt_or_ge len.toNat 1024 with
  | inl short =>
    have skip : Flight.isTextRow a = false := by
      have e : decide (1024 ≤ Flight.units a) = false :=
        decide_eq_false (by omega : ¬ 1024 ≤ Flight.units a)
      have z := congr (congrArg Bool.and e) (Eq.refl (Flight.wellFormed a))
      refine z
    simp only [decide_eq_true short] at test
    have ret : Trip classifier (Input src len) 3 (ts s src len 0 0 0 0 0 0 3 [] [.i32 1]) (result s false) := by
      cases s with
      | mk st fs g m p =>
        cases fs with
        | nil => refine False.elim (caller rfl)
        | cons fr rest =>
          refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
          refine fun f log => ?_
          refine rfl
    simp only [skip]
    refine ⟨_,link test ret⟩
  | inr long =>
    simp only [decide_eq_false (Nat.not_lt_of_ge long)] at test
    have enter : Trip classifier (Input src len) 7 (ts s src len 0 0 0 0 0 0 3 [] [.i32 0])
        (blockAt s src len 0 0 0 0) := by
      refine plain (cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_)
      refine fun f log => ?_
      refine rfl
    have zero : (0 : Word).toNat = 0 := rfl
    have h : Slice s src len 0 a :=
      ⟨by omega,small,room,max,caller,read,(lawBytes a valid).1⟩
    have law : answer len 0 a = Flight.isTextRow a := by
      have eq : Flight.isTextRow a = (decide (1024 ≤ Flight.units a) && Flight.wellFormed a) := rfl
      simp only [answer,eq,zero,Nat.zero_add,units,well]
      cases Nat.lt_or_ge len.toNat 3072 with
      | inl few =>
        simp only [decide_eq_false (Nat.not_le_of_gt few),Bool.false_or]
        refine Bool.and_comm _ _
      | inr many =>
        have large : 1024 ≤ Flight.units a := by omega
        simp only [decide_eq_true many,decide_eq_true large,Bool.true_or,Bool.and_true,Bool.true_and]
    have run := classifyLoop s src len 0 0 0 0 a h (by omega)
    simp only [law] at run
    refine via ⟨_,link test enter⟩ run

-- Both passes carry the number of text nodes already visited in global 6.
def textWorld (l : Layout) (mem : Mem) (saved pass id sp : Word) : State :=
  ⟨[],[],[.i32 (arenaSize l),.i32 65552,.i32 (total l),.i32 (65552 + 16 * total l),
    .i32 saved,.i32 pass,.i32 id,.i32 sp,.i32 (base l),.i32 (cap l),.i32 (chunk l)],mem,l.1⟩

theorem selectString (l : Layout) (mem : Mem) (saved id pos i p len : Word) (t : Tail) :
    let s := textWorld l mem saved 1 id 0
    Steps encoder 13 (atPC s pos i (stringLocals p 4 len t) 154)
      (atPC s pos i (stringLocals p 4 len t) 253 (arms.drop 6)) := by
  simp only [textBinding]
  refine quiet _ _ _ _ ?_
  refine fun f log => ?_
  refine rfl

theorem classifyValue (l : Layout) (mem : Mem) (saved id sp pos i p len : Word) (t : Tail)
    (bs : Row) (valid : Flight.wtf8Ok bs = true) (input : holds mem (source l mem p).toNat bs)
    (size : len.toNat = bs.length)
    (node : p.toNat+8+4 ≤ l.1*65536)
    (small : len.toNat < 2^31) (room : (source l mem p).toNat+len.toNat ≤ l.1*65536) (max : l.1 ≤ 65536) :
    let s := textWorld l mem saved 1 id sp
    ∃ fuel, Steps encoder fuel (atPC s pos i (stringLocals p 4 len t) 253 (arms.drop 6))
      (result (atPC s pos i (p,4,len,source l mem p,t.2.2.2.2) 261 (arms.drop 6)) (Flight.isTextRow bs)) :=
  let s := textWorld l mem saved 1 id sp
  let src := source l mem p
  let before := stringLocals p 4 len t
  let after : Tail := (p,4,len,src,t.2.2.2.2)
  let labels := arms.drop 6
  let M := classifier
  let caller := atPC s pos i after 261 labels
  by
    have a : Steps M 2 (atPC s pos i before 253 labels)
        (atPC s pos i before 255 labels [.i32 p,.i32 (65552 + 16 * total l)]) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have b : step M (atPC s pos i before 255 labels [.i32 p,.i32 (65552 + 16 * total l)]) =
        if inBounds s (p.toNat+8) 4 then Outcome.next (atPC s pos i before 256 labels
          [.i32 (BitVec.ofNat 32 (readBytes mem (p.toNat+8) 4)),.i32 (65552 + 16 * total l)]) []
        else .trap "out of bounds load" := rfl
    have c : Steps M 5 (atPC s pos i before 256 labels
          [.i32 (BitVec.ofNat 32 (readBytes mem (p.toNat+8) 4)),.i32 (65552 + 16 * total l)])
        (textEntry caller src len) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have ⟨_,test⟩ := classify caller src len bs valid (List.cons_ne_nil _ _) size small room max input
    have nb : inBounds s (p.toNat+8) 4 = true := decide_eq_true node
    simp only [textBinding] at test ⊢
    refine ⟨_,chain (chain (chain a (single (Eq.trans b (ite_eq_left nb)))) c) test.1⟩

-- The empty string also executes the load at 290. Require an accessible byte,
-- but no particular value there: the length guard masks it out.
theorem dispatchAt (l : Layout) (mem : Mem) (saved sp pos i p len : Word) (t : Tail)
    (bs : Row) (valid : Flight.wtf8Ok bs = true) (input : holds mem (source l mem p).toNat bs)
    (size : len.toNat = bs.length) (inlineRow : Flight.isTextRow bs = false)
    (node : p.toNat+8+4 ≤ l.1*65536)
    (head : (source l mem p).toNat+1 ≤ l.1*65536)
    (small : len.toNat < 2^31) (room : (source l mem p).toNat+len.toNat ≤ l.1*65536) (max : l.1 ≤ 65536) :
    let s := world l mem saved sp
    ∃ fuel, Steps encoder fuel (atPC s pos i (stringLocals p 4 len t) 253 (arms.drop 6))
      (activeQuote s pos i p len (source l mem p) t) :=
  let s := world l mem saved sp
  let src := source l mem p
  let after : Tail := (p,4,len,src,t.2.2.2.2)
  let labels := arms.drop 6
  let branch := (⟨297,0,0⟩ : Label) :: labels
  let M := classifier
  let caller := atPC s pos i after 261 labels
  let args := [Val.i32 (boolI32 (irel .ne len 0)),.i32 len,.i32 src,.i32 pos]
  by
    have ⟨_,test⟩ := classifyValue l mem saved (modelId l) sp pos i p len t bs valid input size node small room max
    simp only [textBinding,inlineRow] at test
    have d : Steps M 8 (result caller false)
        (atPC s pos i after 290 branch (.i32 src :: args)) := by
      refine quiet _ _ _ _ ?_
      refine fun f log => ?_
      refine rfl
    have e : step M (atPC s pos i after 290 branch (.i32 src :: args)) =
        if inBounds s src.toNat 1 then Outcome.next
          (atPC s pos i after 291 branch (.i32 (headWord mem src) :: args)) []
        else .trap "out of bounds load" := rfl
    have f : Steps M 4 (atPC s pos i after 291 branch (.i32 (headWord mem src) :: args))
        (activeQuote s pos i p len src t) := by
      refine quiet _ _ _ _ ?_
      refine fun fuel log => ?_
      refine rfl
    have hb : inBounds s src.toNat 1 = true := decide_eq_true head
    simp only [textBinding]
    refine ⟨_,chain test
      (chain (chain d (single (Eq.trans e (ite_eq_left hb)))) f)⟩

theorem dispatch (l : Layout) (mem : Mem) (saved pos i p len : Word) (t : Tail)
    (bs : Row) (valid : Flight.wtf8Ok bs = true) (input : holds mem (source l mem p).toNat bs)
    (size : len.toNat = bs.length) (inlineRow : Flight.isTextRow bs = false)
    (node : p.toNat+8+4 ≤ l.1*65536)
    (head : (source l mem p).toNat+1 ≤ l.1*65536)
    (small : len.toNat < 2^31) (room : (source l mem p).toNat+len.toNat ≤ l.1*65536) (max : l.1 ≤ 65536) :
    let s := world l mem saved 0
    ∃ fuel, Steps encoder fuel (atPC s pos i (stringLocals p 4 len t) 154)
      (activeQuote s pos i p len (source l mem p) t) := by
    have ⟨_,test⟩ := dispatchAt l mem saved 0 pos i p len t bs valid input size inlineRow node head small room max
    refine ⟨_,chain (selectString l mem saved (modelId l) pos i p len t) test⟩

def layoutAfter (l : Layout) (goal : Nat) : Layout :=
  if goal ≤ (cap l).toNat then l else
  (nextPages l goal,total l,base l,cached (nextPages l goal),chunk l,arenaSize l,modelId l)

theorem enterQuote (l : Layout) (mem : Mem) (saved pos i p len : Word) (t : Tail)
    (bs : Row) (valid : Flight.wtf8Ok bs = true) (input : holds mem (source l mem p).toNat bs)
    (size : len.toNat = bs.length) (inlineRow : Flight.isTextRow bs = false)
    (node : p.toNat+8+4 ≤ l.1*65536)
    (before : (source l mem p).toNat+len.toNat ≤ pos.toNat)
    (max : l.1 ≤ 65536) (cache : (cap l).toNat ≤ l.1*65536)
    (fits : pos.toNat + len.toNat*6 + 120 ≤ 2^32) :
    let goal := pos.toNat + len.toNat*6 + 120
    let v := layoutAfter l goal
    (∃ fuel, Steps encoder fuel
      (atPC (world l mem saved 0) pos i (stringLocals p 4 len t) 137)
      (activeQuote (world v mem saved 0) pos i p len (source l mem p) t)) ∧
    goal ≤ v.1*65536 ∧ l.1 ≤ v.1 ∧ v.1 ≤ 65536 :=
  let goal := pos.toNat + len.toNat*6 + 120
  let v := layoutAfter l goal
  by
    have h := stringReserve rest unused (world l mem saved 0) pos (cap l) 0 i p 4 len t
      (Or.inl rfl) max cache fits
    have eq : ensured (world l mem saved 0) 0 (cap l) goal = world v mem saved 0 ∧
        source v mem p = source l mem p := by
      cases Decidable.em (goal ≤ (cap l).toNat) with
      | inl hit =>
        simp only [v,ensured,layoutAfter,ite_eq_left hit]
        refine ⟨rfl,True.intro⟩
      | inr miss =>
        simp only [v,ensured,layoutAfter,ite_eq_right miss]
        refine ⟨rfl,rfl⟩
    have mono : l.1 ≤ v.1 := Nat.le_trans h.2.2.1 (Nat.le_of_eq (congrArg State.pages eq.1))
    have a := h.1
    have b := h.2.1
    have c := h.2.2.2.1
    have post : ensured (world l mem saved 0) 0 (cap l) (pos.toNat + len.toNat*6 + 120) =
        world v mem saved 0 := eq.1
    simp only [post] at a b c
    have bigger := Nat.mul_le_mul_right 65536 mono
    have room : pos.toNat + len.toNat*6 + 120 ≤ v.1*65536 := b
    have head : (source l mem p).toNat+1 ≤ v.1*65536 :=
      Nat.le_trans (by omega : (source l mem p).toNat+1 ≤ pos.toNat+len.toNat*6+120) room
    have ⟨_,d⟩ := dispatch v mem saved pos i p len t bs valid
      (by simp only [eq.2]; refine input) size inlineRow (Nat.le_trans node bigger)
      (by simp only [eq.2]; refine head) (by omega) (by simp only [eq.2]; omega) c
    simp only [eq.2] at d
    refine ⟨⟨_,chain a d⟩,b,mono,c⟩

theorem inlineLaw (a : Row) (id : Nat) (tag : Flight.tagOf a 0 = 4)
    (skip : Flight.isTextRow (Flight.strOf a 0) = false) :
    let bs := Flight.strOf a 0
    Flight.scalar a 0 id = (Flight.quote (if bs.head? == some 36 then 36::bs else bs),id) := by
  simp only [Flight.scalar,tag,skip]
  cases (Flight.strOf a 0).head? == some 36 <;> refine rfl

def suspended (s : State) (pos i p len src : Word) (t : Tail) : State :=
  { s with frames := [frame 295 pos 4 (.i32 i) (.i32 p) (.i32 len) (.i32 src)
    (.i32 t.2.2.2.2.1) (.i32 t.2.2.2.2.2) (⟨297,0,0⟩ :: arms.drop 6)] }

-- From the fetched root through the actual return to next at PC 295.
theorem inlineWtf (l : Layout) (mem : Mem) (saved pos i p len : Word) (t : Tail) (a : Row)
    (tag : Flight.tagOf a 0 = 4) (valid : Flight.wtf8Ok (Flight.strOf a 0) = true)
    (input : holds mem (source l mem p).toNat (Flight.strOf a 0))
    (size : len.toNat = (Flight.strOf a 0).length) (inlineRow : Flight.isTextRow (Flight.strOf a 0) = false)
    (node : p.toNat+8+4 ≤ l.1*65536) (before : (source l mem p).toNat+len.toNat ≤ pos.toNat)
    (max : l.1 ≤ 65536) (cache : (cap l).toNat ≤ l.1*65536)
    (table : tables mem) (base : 512 ≤ pos.toNat) (fits : pos.toNat+len.toNat*6+120 ≤ 2^32) :
    let v := layoutAfter l (pos.toNat+len.toNat*6+120)
    Quoted (suspended (world v mem saved 0) pos i p len (source l mem p) t)
      pos (Flight.scalar a 0 0).1 (atPC (world l mem saved 0) pos i (stringLocals p 4 len t) 137) :=
  let v := layoutAfter l (pos.toNat+len.toNat*6+120)
  let s := world v mem saved 0
  let src := source l mem p
  let u := suspended s pos i p len src t
  let bs := Flight.strOf a 0
  by
    have ⟨⟨_,enter⟩,space,_,bound⟩ := enterQuote l mem saved pos i p len t bs valid input size inlineRow
      node before max cache fits
    have active : activeQuote s pos i p len src t =
        entry u pos src len (dollarWord (bs.head? == some 36)) 0 := by
      have test : extra len (headWord s.mem src) = dollarWord (bs.head? == some 36) :=
        dollarTest mem src len bs input size
      simp only [activeQuote,test]
      refine rfl
    have call := quoteWtf u pos src len bs (bs.head? == some 36) (List.cons_ne_nil _ _)
      table base input size valid before (Nat.le_trans (Nat.le_succ _) space) bound
    have ⟨fuel,log,out,q,path,span,keep,covers⟩ := call
    have law := inlineLaw a 0 tag inlineRow
    have composed := chain enter (active.symm ▸ path : Steps encoder fuel (activeQuote s pos i p len src t)
      { u with mem := out,stack := [.i32 q] } log)
    simp only [law]
    refine ⟨_,log,out,q,composed,span,keep,covers⟩

end Quote
