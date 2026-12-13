namespace Quote
open IlkLean.Wasm Flat Lit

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

def inspectGo (M : Module) (a : Row) (len : Nat) : Nat → State → Option State
  | 0, _ => none
  | k+1, s => if permitted M a len s then
      match step M s with
      | .next t _ => inspectGo M a len k t
      | .done _ t => some t
      | _ => none
    else none

def inspect (M : Module) (a : Row) (len fuel g : Nat) (args : List Val) (s : State) :=
  match invoke M g args s 0 with
  | (.fuel t,_) => inspectGo M a len fuel t
  | _ => none

def Confined (M : Module) (a : Row) (len g : Nat) (args : List Val) (s : State) :=
  ∀ i t log, invoke M g args s i = (.fuel t,log) → permitted M a len t = true

theorem inspectSound (M : Module) (a : Row) (len fuel : Nat) (s t : State)
    (ok : inspectGo M a len fuel s = some t) :
    ∀ i log, (∀ u ws, runGo M i s log = (.fuel u,ws) → permitted M a len u = true) ∧
      ∀ vs u ws, runGo M i s log = (.done vs u,ws) → t = u := by
  refine Nat.rec (motive := fun k => ∀ v, inspectGo M a len k v = some t →
    ∀ i log, (∀ u ws, runGo M i v log = (.fuel u,ws) → permitted M a len u = true) ∧
      ∀ vs u ws, runGo M i v log = (.done vs u,ws) → t = u) ?_ ?_ fuel s ok
  · refine fun v h => ?_; cases h
  · refine fun k ih v h i log => ?_
    cases p : permitted M a len v with
    | false => simp only [inspectGo,p,Bool.false_eq_true,ite_false] at h; cases h
    | true =>
      cases i with
      | zero =>
        refine ⟨fun _ _ eq => ?_,fun _ _ _ eq => ?_⟩
        · cases eq; refine p
        · cases eq
      | succ j =>
        cases e : step M v with
        | next w writes =>
          simp only [inspectGo,p,ite_true,e] at h
          simp only [runGo,e]; refine ih w h j _
        | done vals w =>
          simp only [inspectGo,p,ite_true,e] at h; cases h
          simp only [runGo,e]; refine ⟨fun _ _ eq => ?_,fun _ _ _ eq => ?_⟩
          · cases eq
          · cases eq; refine rfl
        | trap _ => simp only [inspectGo,p,ite_true,e] at h; cases h
        | invalid _ => simp only [inspectGo,p,ite_true,e] at h; cases h

theorem inspectCall {M : Module} {a : Row} {len fuel g i : Nat} {args vs : List Val} {s t u : State} {ws : List Store}
    (ok : inspect M a len fuel g args s = some t) (ret : invoke M g args s i = (.done vs u,ws)) :
    Confined M a len g args s ∧ t = u := by
  simp only [inspect,Confined,invoke] at ok ret ⊢
  cases e : M.funcs[g]? with
  | none => simp only [e] at ret; cases ret
  | some fn =>
    simp only [e,runGo] at ok
    simp only [e] at ret
    have path := inspectSound _ _ _ _ _ _ ok
    refine ⟨fun j v log h => ?_,(path i []).2 _ _ _ ret⟩
    refine (path j []).1 v log h

-- A certificate supplies only return lengths and a fuel ceiling; the
-- machine supplies every address, branch, page count and resumed state.
def resultIs (s : State) (n : Nat) := match s.stack with
  | [.i32 x] => x.toNat == n
  | _ => false

def inspectTrace (M : Module) (a : Row) (fuel : Nat) : List Nat → State → Bool
  | [], s => match inspect M a 0 17 5 [] s with
    | some t => resultIs t 0
    | none => false
  | n::ns, s => match inspect M a n fuel 5 [] s with
    | none => false
    | some t => decide (0 < n) && resultIs t n &&
      match inspect M a 0 2 2 [] t with
      | none => false
      | some v => resultIs v (alignedBase a) && inspectTrace M a fuel ns v

def inspectStream (M : Module) (a : Row) (arg : Word) (fuel : Nat) (lens : List Nat) :=
  match inspect M a 0 58 0 [.i32 (byte a.length)] (Resume.fresh Decimal.mem) with
  | none => false
  | some ready => resultIs ready 65536 &&
    match inspect M a 0 58 1 [.i32 arg] {ready with mem := writeArena ready.mem a} with
    | none => false
    | some started => resultIs started 0 && inspectTrace M a fuel lens started

def RegionTrace (M : Module) (a : Row) (addr : Word) : Nat → State → Row → Prop
  | 0, s, bs => bs = [] ∧ Confined M a 0 5 [] s ∧ ∃ t, Export M 5 [] s 17 t 0 []
  | n+1, s, bs => ∃ fuel t len log part rest,
      Export M 5 [] s fuel t len log ∧ Confined M a len.toNat 5 [] s ∧ 0 < len.toNat ∧
      Within t addr.toNat len.toNat ∧
      Export M 2 [] (Resume.returned t len) 2 t addr [] ∧ Confined M a 0 2 [] (Resume.returned t len) ∧
      len.toNat = List.length part ∧ holds t.mem addr.toNat part ∧
      bs = part ++ rest ∧ RegionTrace M a addr n (Resume.returned t addr) rest

theorem traceRegions (M : Module) (a : Row) (addr : Word) (n fuel : Nat) (s : State) (bs : Row) (lens : List Nat)
    (trace : SafeTrace M addr n s bs) (ok : inspectTrace M a fuel lens s = true) : RegionTrace M a addr n s bs := by
  refine Nat.rec (motive := fun k => ∀ u xs ns, SafeTrace M addr k u xs → inspectTrace M a fuel ns u = true →
    RegionTrace M a addr k u xs) ?_ ?_ n s bs lens trace ok
  · refine fun u xs ns h test => ?_
    have ⟨empty,t,ret⟩ := h
    cases ns with
    | nil =>
      cases z : inspect M a 0 17 5 [] u with
      | none => simp only [inspectTrace,z] at test; cases test
      | some v => refine ⟨empty,(inspectCall z ret.1).1,t,ret⟩
    | cons j js =>
      cases z : inspect M a j fuel 5 [] u with
      | none => simp only [inspectTrace,z] at test; cases test
      | some v =>
        have ⟨_,eq⟩ := inspectCall z ret.1
        simp only [inspectTrace,z,eq,Bool.and_eq_true_iff,resultIs,Resume.returned,beq_iff_eq,decide_eq_true_eq] at test
        have a0 : (0 : Word).toNat = 0 := rfl
        have bad := test.1; have z0 := Eq.trans bad.2.symm a0; cases z0; cases bad.1
  · refine fun k ih u xs ns h test => ?_
    have ⟨f,t,len,log,part,rest,next,nz,room,out,size,bytes,eq,tail⟩ := h
    cases ns with
    | nil =>
      cases z : inspect M a 0 17 5 [] u with
      | none => simp only [inspectTrace,z] at test; cases test
      | some v =>
        have ⟨_,e⟩ := inspectCall z next.1
        simp only [inspectTrace,z,e,resultIs,Resume.returned,beq_iff_eq] at test; refine False.elim (Nat.ne_of_gt nz test)
    | cons j js =>
      cases z : inspect M a j fuel 5 [] u with
      | none => simp only [inspectTrace,z] at test; cases test
      | some v =>
        have ⟨safe,e⟩ := inspectCall z next.1
        cases r : inspect M a 0 2 2 [] (Resume.returned t len) with
        | none => simp only [inspectTrace,z,e,r,Bool.and_eq_true_iff] at test; cases test.2
        | some w =>
          have ⟨read,ew⟩ := inspectCall r out.1
          simp only [inspectTrace,z,e,r,ew,Bool.and_eq_true_iff] at test
          have ⟨⟨_,same⟩,_,later⟩ := test
          simp only [resultIs,Resume.returned,beq_iff_eq] at same; cases same
          refine ⟨f,t,len,log,part,rest,next,safe,nz,room,out,read,size,bytes,eq,ih _ _ _ tail later⟩


def Regional (M : Module) (arg : Word) (a : Row) :=
  let size := byte a.length
  let ready := prepared Decimal.mem size
  let uploaded := {Resume.returned ready 65536 with mem := writeArena ready.mem a}
  let l := heapLayout a arg (Flight.nodeCount a)
  let started := passZero l (writeArena Decimal.mem a)
  Whole M arg a ∧ Confined M a 0 0 [.i32 size] (Resume.fresh Decimal.mem) ∧
  Confined M a 0 1 [.i32 arg] uploaded ∧
  ∃ n, RegionTrace M a (base l) (n+1) (Resume.returned started 0) (Flight.encode a)

theorem regionStream (M : Module) (a : Row) (arg : Word) (fuel : Nat) (lens : List Nat)
    (whole : Whole M arg a) (test : inspectStream M a arg fuel lens = true) : Regional M arg a := by
  have ⟨pre,_,start,_,n,trace⟩ := whole
  cases z : inspect M a 0 58 0 [.i32 (byte a.length)] (Resume.fresh Decimal.mem) with
  | none => simp only [inspectStream,z] at test; cases test
  | some t =>
    have ⟨prep,e⟩ := inspectCall z pre.1
    cases r : inspect M a 0 58 1 [.i32 arg] {t with mem := writeArena t.mem a} with
    | none => simp only [inspectStream,z,r,Bool.and_eq_true_iff] at test; cases test.2
    | some v =>
      simp only [inspectStream,z,r,Bool.and_eq_true_iff] at test
      cases e
      have ⟨init,ev⟩ := inspectCall r start.1
      cases ev
      refine ⟨whole,prep,init,n,traceRegions _ _ _ _ _ _ _ _ trace test.2.2⟩

def intArena : Row := [70,76,84,49,1,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,69,64]
theorem scratchStream : inspectStream checked intArena 64 1000 [5] = true := by decide +kernel


def emptyArena : Row := [70,76,84,49,1,0,0,0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
theorem eagerStream : inspectStream checked emptyArena 0 800 [4,1] = true := by decide +kernel

def mixedArena : Row := [70,76,84,49,3,0,0,0,16,0,0,0,0,0,0,0,
  5,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,
  4,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,
  3,0,0,0,0,0,0,0,0,0,0,0,0,0,248,63,
  65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,34]
theorem mixedRegions : inspectStream checked mixedArena 1 1800 [22,5,1] = true := by decide +kernel


theorem regionalEncoder (arg : Word) (a : Row) (mx n : Nat) (ok : Flight.WellFormed a)
    (nodes : Nodes a) (keys : KeyWidths a mx) (count : Flight.nodeCount a = n+1) (small : n+1 < 2^27)
    (fit : alignedBase a+65552 ≤ 2^32)
    (width : ∀ j, j < Flight.nodeCount a → Flight.tagOf a j = 4 → Flight.fieldA a j ≤ mx)
    (budget : alignedBase a+(Flight.encode a).length+6*mx+120 ≤ 2^32)
    (fuel : Nat) (lens : List Nat) (test : inspectStream checked a arg fuel lens = true) : Regional checked arg a :=
  regionStream _ _ _ _ _ (wholeEncoder arg a mx n ok nodes keys count small fit width budget) test

theorem integerRegions : Regional checked 64 intArena := by
  refine regionalEncoder _ _ 0 0 (by refine rfl) ?_ ?_ rfl (by decide) (by decide +kernel) ?_
    (by decide +kernel) _ _ scratchStream
  · refine fun j lt => ?_; have n : Flight.nodeCount intArena = 1 := rfl
    have z : j = 0 := by omega
    cases z; refine Or.inr (Or.inl rfl)
  · refine fun j lt key => ?_; have n : Flight.nodeCount intArena = 1 := rfl
    have z : j = 0 := by omega
    cases z; cases key
  · refine fun j lt str => ?_; have n : Flight.nodeCount intArena = 1 := rfl
    have z : j = 0 := by omega
    cases z; cases str

theorem lookupRegion (a : Row) (s : State) (dst src stop : Word) (t : Flat.Tail) (v : Vec) (c len : Nat) (small : c < 256) :
    permitted checked a len (loopState s dst src stop t v 77 loopLabels [.i32 (byte c)]) = true := by
  have val : (byte c).toNat = c := Nat.mod_eq_of_lt (by omega : c < 2^32)
  have eq : permitted scan a len (loopState s dst src stop t v 77 loopLabels [.i32 (byte c)]) =
      inside 384 640 ((byte c).toNat+384) 1 := rfl
  simp only [moduleBinding,scanBinding,eq,inside,val,decide_eq_true_eq]; and_intros <;> omega


theorem emptyRegions : Regional checked 0 emptyArena := by
  refine regionalEncoder _ _ 0 0 (by refine rfl) ?_ ?_ rfl (by decide) (by decide +kernel) ?_
    (by decide +kernel) _ _ eagerStream
  · refine fun j lt => ?_; have n : Flight.nodeCount emptyArena = 1 := rfl
    have z : j = 0 := by omega
    cases z; refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl,Nat.le_refl _,rfl⟩)))
  · refine fun j lt key => ?_; have n : Flight.nodeCount emptyArena = 1 := rfl
    have z : j = 0 := by omega
    cases z; cases key
  · refine fun j lt _ => ?_; have n : Flight.nodeCount emptyArena = 1 := rfl
    have z : j = 0 := by omega
    cases z; refine Nat.le_refl _

theorem resumedRegions : Regional checked 1 mixedArena := by
  have n : Flight.nodeCount mixedArena = 3 := rfl
  have index : ∀ j, j < Flight.nodeCount mixedArena → j = 0 ∨ j = 1 ∨ j = 2 := by
    refine fun j h => ?_; omega
  refine regionalEncoder _ _ 16 2 (by refine rfl) ?_ ?_ n (by decide) (by decide +kernel) ?_
    (by decide +kernel) _ _ mixedRegions
  · refine fun j lt => ?_
    cases index j lt with
    | inl z => cases z; refine Or.inr (Or.inr (Or.inl ⟨Or.inl rfl,by decide +kernel⟩))
    | inr other => cases other with
      | inl z => cases z; refine Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl,Nat.le_refl _,rfl⟩)))
      | inr z => cases z; refine Or.inr (Or.inl rfl)
  · refine fun j lt key => ?_
    cases index j lt with
    | inl z => cases z; cases key
    | inr other => cases other with
      | inl z => cases z; cases key
      | inr z => cases z; cases key
  · refine fun j lt str => ?_
    cases index j lt with
    | inl z => cases z; cases str
    | inr other => cases other with
      | inl z => cases z; refine Nat.le_refl _
      | inr z => cases z; cases str


-- All 64 live frames directly below digit scratch. 2 prefix bytes,
-- 64 pairs of brackets, two digits and the final newline.
def deepArena : Row := [70,76,84,49,65,0,0,0,0,0,0,0,0,0,0,0] ++
  (List.replicate 64 [5,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0]).flatten ++ intArena.drop 16
theorem deepRegions : inspectStream checked deepArena 1 30000 [132,1] = true := by decide +kernel

end Quote
