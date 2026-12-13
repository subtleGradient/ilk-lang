namespace Quote
open IlkLean.Wasm

-- The store log alone misses reads, and empty bulk operations have no
-- log entry. Inspect the operands at every reached PC, before the step.
abbrev Within (s : State) (a n : Nat) := a+n ≤ s.pages*65536

def Access (M : Module) (s : State) :=
  ∀ f rest fn, s.frames = f::rest → M.funcs[f.func]? = some fn →
  (∀ op off a xs, fn.body[f.pc]? = some (.load op off) → s.stack = .i32 a :: xs →
    Within s (a.toNat+off) (loadSize op)) ∧
  (∀ op off v a xs, fn.body[f.pc]? = some (.store op off) → s.stack = v :: .i32 a :: xs →
    Within s (a.toNat+off) (storeSize op)) ∧
  (∀ n src dst xs, fn.body[f.pc]? = some .memoryCopy → s.stack = .i32 n :: .i32 src :: .i32 dst :: xs →
    Within s src.toNat n.toNat ∧ Within s dst.toNat n.toNat) ∧
  (∀ n v dst xs, fn.body[f.pc]? = some .memoryFill → s.stack = .i32 n :: .i32 v :: .i32 dst :: xs →
    Within s dst.toNat n.toNat)

def Advances : Outcome → Prop
  | .next _ _ | .done _ _ => True
  | _ => False

theorem accessStep (M : Module) (s : State) (ok : Advances (step M s)) : Access M s := by
  refine fun f rest fn frame body => ?_
  refine ⟨?_,?_,?_,?_⟩
  · refine fun op off a xs inst stack => ?_
    cases h : inBounds s (a.toNat+off) (loadSize op) with
    | true => refine of_decide_eq_true h
    | false => simp only [step,frame,body,inst,stack,h,Bool.false_eq_true,ite_false,Advances] at ok
  · refine fun op off v a xs inst stack => ?_
    cases h : inBounds s (a.toNat+off) (storeSize op) with
    | true => refine of_decide_eq_true h
    | false =>
      cases val : storeNat op v <;> simp only [step,frame,body,inst,stack,val,h,Bool.false_eq_true,ite_false,Advances] at ok
  · refine fun n src dst xs inst stack => ?_
    cases h : inBounds s src.toNat n.toNat && inBounds s dst.toNat n.toNat with
    | true =>
      have pair := Bool.and_eq_true_iff.mp h
      refine ⟨of_decide_eq_true pair.1,of_decide_eq_true pair.2⟩
    | false => simp only [step,frame,body,inst,stack,h,Bool.false_eq_true,ite_false,Advances] at ok
  · refine fun n v dst xs inst stack => ?_
    cases h : inBounds s dst.toNat n.toNat with
    | true => refine of_decide_eq_true h
    | false => simp only [step,frame,body,inst,stack,h,Bool.false_eq_true,ite_false,Advances] at ok

-- State the bound on the very run that returned. Every proper prefix
-- includes its current pages and prior writes; the final step is included.
def AllAccess (M : Module) (g : Nat) (args : List Val) (s : State) (fuel : Nat) :=
  ∀ i, i < fuel → ∀ t log, invoke M g args s i = (.fuel t,log) → Access M t

theorem accessRun (M : Module) (fuel : Nat) (s t : State) (initial final : List Store) (vs : List Val)
    (ok : runGo M fuel s initial = (.done vs t,final)) :
    ∀ i, i < fuel → ∀ u log, runGo M i s initial = (.fuel u,log) → Access M u := by
  refine Nat.rec (motive := fun k => ∀ a l, runGo M k a l = (.done vs t,final) →
    ∀ i, i < k → ∀ u log, runGo M i a l = (.fuel u,log) → Access M u) ?_ ?_ fuel s initial ok
  · refine fun _ _ h => ?_; cases h
  · refine fun k ih a l h i lt u log pre => ?_
    cases eq : step M a with
    | trap why => simp only [runGo,eq] at h; cases h
    | invalid why => simp only [runGo,eq] at h; cases h
    | done ret state =>
      cases i with
      | zero => cases pre; refine accessStep M _ (by simp only [eq,Advances])
      | succ i => simp only [runGo,eq] at pre; cases pre
    | next state writes =>
      cases i with
      | zero => cases pre; refine accessStep M _ (by simp only [eq,Advances])
      | succ i =>
        simp only [runGo,eq] at h pre
        refine ih _ _ h i (by omega) u log pre

theorem accessInvoke {M : Module} {fuel g : Nat} {args vs : List Val} {s t : State} {log : List Store}
    (ok : invoke M g args s fuel = (.done vs t,log)) : AllAccess M g args s fuel := by
  simp only [AllAccess,invoke] at ok ⊢
  cases h : M.funcs[g]? with
  | none => simp only [h] at ok; cases ok
  | some fn => simp only [h] at ok; refine accessRun _ _ _ _ _ _ _ ok


def Effects (s : State) : Outcome → Prop
  | .next t log => s.pages ≤ t.pages ∧ t.pages ≤ 65536 ∧
      (∀ w, w ∈ log → Within s w.addr w.len) ∧
      ∀ i, (∀ w, w ∈ log → i < w.addr ∨ w.addr+w.len ≤ i) → t.mem i = s.mem i
  | .done _ t => t.pages = s.pages ∧ t.mem = s.mem
  | _ => True

theorem noWrite (s : State) (cap : s.pages ≤ 65536) (st : List Val) (fs : List Frame) (gs : List Val) :
    Effects s (.next ⟨st,fs,gs,s.mem,s.pages⟩ []) := by
  refine ⟨Nat.le_refl _,cap,?_,?_⟩
  · refine fun _ h => ?_; cases h
  · refine fun _ _ => ?_; refine rfl

theorem leaveSafe (s : State) (cap : s.pages ≤ 65536) (st : List Val) (f : Frame) (fs : List Frame) :
    Effects s (leave {s with stack := st} f fs) := by
  simp only [leave]; split
  · refine True.intro
  · cases fs with
    | nil => refine ⟨rfl,rfl⟩
    | cons x xs => refine noWrite s cap _ _ _

theorem oneWrite (s : State) (cap : s.pages ≤ 65536) (st : List Val) (fs : List Frame) (a n : Nat) (o : Mem)
    (ok : inBounds s a n = true) (same : ∀ i, i < a ∨ a+n ≤ i → o i = s.mem i) :
    Effects s (.next ⟨st,fs,s.globals,o,s.pages⟩ [⟨a,n⟩]) := by
  refine ⟨Nat.le_refl _,cap,?_,?_⟩
  · refine fun w hw => ?_; cases List.mem_singleton.mp hw; refine of_decide_eq_true ok
  · refine fun i outside => ?_; refine same i (outside _ (List.mem_singleton_self _))

theorem bulkWrite (s : State) (cap : s.pages ≤ 65536) (st : List Val) (fs : List Frame) (a n : Nat) (v : Nat → BitVec 8)
    (ok : inBounds s a n = true) : Effects s (.next ⟨st,fs,s.globals,
      (fun i => if a ≤ i ∧ i < a+n then v i else s.mem i),s.pages⟩ (if n = 0 then [] else [⟨a,n⟩])) := by
  split
  · refine ⟨Nat.le_refl _,cap,?_,?_⟩
    · refine fun _ h => ?_; cases h
    · refine fun i _ => ?_; simp only [ite_eq_right (by omega : ¬ (a ≤ i ∧ i < a+n))]
  · refine oneWrite s cap _ _ _ _ _ ok ?_
    refine fun i out => ?_; simp only [ite_eq_right (by omega : ¬ (a ≤ i ∧ i < a+n))]

theorem plainWrite (s : State) (cap : s.pages ≤ 65536) (st : List Val) (fs : List Frame) (a n x : Nat)
    (ok : inBounds s a n = true) : Effects s (.next ⟨st,fs,s.globals,writeBytes s.mem a n x,s.pages⟩ [⟨a,n⟩]) := by
  refine oneWrite s cap _ _ _ _ _ ok ?_
  refine fun i out => ?_; simp only [writeBytes,ite_eq_right (by omega : ¬ (a ≤ i ∧ i < a+n))]

theorem growSafe (s : State) (st : List Val) (fs : List Frame) (n : Nat) (bound : s.pages+n ≤ 65536) :
    Effects s (.next ⟨st,fs,s.globals,s.mem,s.pages+n⟩ []) := by
  refine ⟨Nat.le_add_right _ _,bound,?_,?_⟩
  · refine fun _ h => ?_; cases h
  · refine fun _ _ => ?_; refine rfl

theorem effectsStep (M : Module) (s : State) (limit : M.maxPages ≤ 65536) (cap : s.pages ≤ 65536) :
    Effects s (step M s) := by
  simp only [step]
  repeat first
    | refine True.intro
    | refine noWrite s cap _ _ _
    | refine leaveSafe s cap _ _ _
    | refine plainWrite s cap _ _ _ _ _ ‹_›
    | refine growSafe s _ _ _ (by omega)
    | refine bulkWrite s cap _ _ _ _ _ ‹_›
    | refine bulkWrite s cap _ _ _ _ _ (Bool.and_eq_true_iff.mp ‹_›).2
    | split


-- The frame holds even when a store wrote back the old value. The log
-- is used as a list of ranges, not inferred from a comparison of memories.
def Preserved (m o : Mem) (log : List Store) :=
  ∀ i, (∀ w, w ∈ log → i < w.addr ∨ w.addr+w.len ≤ i) → o i = m i

def Growth (s t : State) (log : List Store) := s.pages ≤ t.pages ∧ t.pages ≤ 65536 ∧
  (∀ w, w ∈ log → Within t w.addr w.len) ∧ Preserved s.mem t.mem log

theorem effectsRun (M : Module) (limit : M.maxPages ≤ 65536) (fuel : Nat) (s t : State)
    (prior final : List Store) (vs : List Val) (cap : s.pages ≤ 65536)
    (ok : runGo M fuel s prior = (.done vs t,final)) : ∃ log, final = prior++log ∧ Growth s t log := by
  refine Nat.rec (motive := fun k => ∀ a l, a.pages ≤ 65536 → runGo M k a l = (.done vs t,final) →
    ∃ log, final = l++log ∧ Growth a t log) ?_ ?_ fuel s prior cap ok
  · refine fun _ _ _ h => ?_; cases h
  · refine fun k ih a l maxSize h => ?_
    have eff := effectsStep M a limit maxSize
    cases eq : step M a with
    | invalid why => simp only [runGo,eq] at h; cases h
    | trap why => simp only [runGo,eq] at h; cases h
    | done vals u =>
      simp only [runGo,eq] at h; cases h
      simp only [eq,Effects] at eff
      refine ⟨[],(List.append_nil _).symm,Nat.le_of_eq eff.1.symm,by omega,?_,?_⟩
      · refine fun _ bad => ?_; cases bad
      · refine fun i _ => ?_; simp only [eff.2]
    | next u stores =>
      simp only [runGo,eq] at h
      simp only [eq,Effects] at eff
      have ⟨lo,hi,inside,same⟩ := eff
      have ⟨log,logEq,le,capEnd,bounds,keep⟩ := ih u _ hi h
      refine ⟨stores++log,Eq.trans logEq (List.append_assoc _ _ _),Nat.le_trans lo le,capEnd,?_,?_⟩
      · refine fun w hw => ?_; cases List.mem_append.mp hw with
        | inl early => refine Nat.le_trans (inside w early) (Nat.mul_le_mul_right _ (Nat.le_trans lo le))
        | inr late => refine bounds w late
      · refine fun i away => ?_; refine Eq.trans (keep i ?_) (same i ?_)
        · refine fun w hw => ?_; refine away w (List.mem_append.mpr (Or.inr hw))
        · refine fun w hw => ?_; refine away w (List.mem_append.mpr (Or.inl hw))

def Foot (M : Module) (g : Nat) (args : List Val) (s : State) (fuel : Nat) (t : State) (log : List Store) :=
  AllAccess M g args s fuel ∧ Growth s t log ∧
  ∀ i, i < fuel → ∀ u earlier, invoke M g args s i = (.fuel u,earlier) →
    s.pages ≤ u.pages ∧ u.pages ≤ 65536 ∧ Effects u (step M u)

theorem prefixSize (M : Module) (limit : M.maxPages ≤ 65536) (i : Nat) (s u : State) (l k : List Store)
    (cap : s.pages ≤ 65536) (path : runGo M i s l = (.fuel u,k)) : s.pages ≤ u.pages ∧ u.pages ≤ 65536 := by
  refine Nat.rec (motive := fun j => ∀ a log, a.pages ≤ 65536 → runGo M j a log = (.fuel u,k) →
    a.pages ≤ u.pages ∧ u.pages ≤ 65536) ?_ ?_ i s l cap path
  · refine fun a log hi h => ?_; cases h; refine ⟨Nat.le_refl _,hi⟩
  · refine fun j ih a log hi h => ?_
    cases eq : step M a with
    | next t ws =>
      have eff := effectsStep M a limit hi
      simp only [eq,Effects] at eff; simp only [runGo,eq] at h
      have post := ih t _ eff.2.1 h; refine ⟨Nat.le_trans eff.1 post.1,post.2⟩
    | done _ _ => simp only [runGo,eq] at h; cases h
    | trap _ => simp only [runGo,eq] at h; cases h
    | invalid _ => simp only [runGo,eq] at h; cases h

theorem invokeFoot {M : Module} {fuel g : Nat} {args vs : List Val} {s t : State} {log : List Store}
    (limit : M.maxPages ≤ 65536) (cap : s.pages ≤ 65536)
    (ok : invoke M g args s fuel = (.done vs t,log)) : Foot M g args s fuel t log := by
  refine ⟨accessInvoke ok,?_⟩
  simp only [invoke] at ok ⊢
  cases h : M.funcs[g]? with
  | none => simp only [h] at ok; cases ok
  | some fn =>
    simp only [h] at ok
    have ⟨ws,eq,post⟩ := effectsRun M limit _ (s := {s with stack := [], frames := [⟨g,0,args ++ fn.locals.map ValTy.zero,[],0,fn.results.length⟩]}) (ok := ok) (t := t) (prior := []) (final := log) (vs := vs) cap
    refine ⟨by simp only [eq,List.nil_append]; refine post,?_⟩
    refine fun i _ u prior path => ?_
    have size := prefixSize M limit i (s := {s with stack := [], frames := [⟨g,0,args ++ fn.locals.map ValTy.zero,[],0,fn.results.length⟩]}) (path := path) (u := u) (l := []) (k := prior) cap
    refine ⟨size.1,size.2,effectsStep M u limit size.2⟩

end Quote
