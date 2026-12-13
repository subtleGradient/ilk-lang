namespace Quote
open IlkLean.Wasm Lit Flat

open Next

-- Quantify over actual returns, not guessed piece lengths. The finite
-- observation depth counts future calls, not instructions or bytes.
def NextDuty (M : Module) (a : Row) (addr : Word) : Nat → Nat → State → Prop
  | 0, _, _ => True
  | k+1, low, s => ∀ f log t len ws, runGo M f s log = Resume.done t len ws →
      low ≤ len.toNat ∧ Suffix M a len.toNat s ∧
      (0 < len.toNat → NextDuty M a addr k 0 (entryState M 5 [] (Resume.returned t addr)))

def Flow (M : Module) (a : Row) (addr : Word) (low : Nat) (s : State) :=
  ∀ k, NextDuty M a addr k low s

theorem moreFuel (M : Module) (f n : Nat) (s t : State) (l ws : List Store) (vs : List Val)
    (done : runGo M f s l = (.done vs t,ws)) : runGo M (f+n) s l = (.done vs t,ws) := by
  refine Nat.rec (motive := fun k => ∀ v log, runGo M k v log = (.done vs t,ws) →
    runGo M (k+n) v log = (.done vs t,ws)) ?_ ?_ f s l done
  · refine fun _ _ h => ?_; cases h
  · refine fun k ih v log h => ?_
    simp only [Nat.succ_add]
    cases e : step M v with
    | next u writes => simp only [runGo,e] at h ⊢; refine ih _ _ h
    | done _ _ => simp only [runGo,e] at h ⊢; refine h
    | invalid _ => simp only [runGo,e] at h; cases h
    | trap _ => simp only [runGo,e] at h; cases h

theorem returnUnique {M : Module} {f n : Nat} {s t u : State} {l x y : List Store} {p q : Word}
    (one : runGo M f s l = Resume.done t p x) (two : runGo M n s l = Resume.done u q y) :
    p = q ∧ ∀ addr, Resume.returned t addr = Resume.returned u addr := by
  have a := moreFuel M f n _ _ _ _ _ one
  have b := moreFuel M n f _ _ _ _ _ two
  simp only [Nat.add_comm n f,a,Prod.mk.injEq,RunResult.done.injEq,List.cons.injEq,Val.i32.injEq] at b
  refine ⟨b.1.1.1,fun addr => ?_⟩
  have e := congrArg (fun v => Resume.returned v addr) b.1.2; refine e

-- Late binding: a segment need only fit the prefix it leaves in memory.
def Leg (M : Module) (a : Row) (low n : Nat) (s t : State) (log : List Store := []) :=
  Steps M n s t log ∧ ∀ len, low ≤ len → PermPrefix M a len n s

theorem flowBefore {M : Module} {a : Row} {addr : Word} {lo hi n : Nat} {s t : State} {log : List Store}
    (leg : Leg M a hi n s t log) (le : lo ≤ hi) (tail : Flow M a addr hi t) : Flow M a addr lo s := by
  refine fun k => ?_
  cases k with
  | zero => refine True.intro
  | succ k =>
    refine fun f l u len ws run => ?_
    have late := moreFuel M f n _ _ _ _ _ run
    have post := tail (k+1) f (l++log) u len ws (Eq.trans (leg.1 f l).symm late)
    refine ⟨Nat.le_trans le post.1,beforeRoute ⟨leg.1,leg.2 _ post.1⟩ post.2.1,post.2.2⟩

theorem flowClean {M : Module} {a : Row} {addr : Word} {lo n : Nat} {s t : State}
    (leg : Clean M n s t) (tail : Flow M a addr lo t) : Flow M a addr lo s :=
  flowBefore ⟨leg.1,fun len _ => leg.2 a len⟩ (Nat.le_refl _) tail

theorem flowReturn {M : Module} {a : Row} {addr : Word} {s t : State} {len : Word} {f : Nat} {low : Nat}
    (ret : ∀ log, ∃ ws, runGo M f s log = Resume.done t len ws) (enough : low ≤ len.toNat)
    (safe : Suffix M a len.toNat s)
    (restart : 0 < len.toNat → Flow M a addr 0 (entryState M 5 [] (Resume.returned t addr))) :
    Flow M a addr low s := by
  refine fun k => ?_
  cases k with
  | zero => refine True.intro
  | succ k =>
    refine fun n log u q ws run => ?_
    have ⟨_,h⟩ := ret log
    have ⟨e,same⟩ := returnUnique run h
    simp only [e,same]; refine ⟨enough,safe,?_⟩; refine fun nz => ?_; refine restart nz k

theorem fromEntry {M : Module} {g fuel : Nat} {args vs : List Val} {s t : State} {log : List Store}
    (run : invoke M g args s fuel = (.done vs t,log)) :
    runGo M fuel (entryState M g args s) [] = (.done vs t,log) := by
  simp only [entryState,invoke] at run ⊢
  cases e : M.funcs[g]? with
  | none => simp only [e] at run; cases run
  | some fn => simp only [e] at run; refine run

theorem weave (a : Row) (addr : Word) (n : Nat) (s : State) (bs : Row)
    (actual : SafeTrace checked addr n s bs) (path : NextDuty checked a addr (n+1) 0 (entryState checked 5 [] s)) :
    RegionTrace checked a addr n s bs := by
  refine Nat.rec (motive := fun k => ∀ u xs, SafeTrace checked addr k u xs →
    NextDuty checked a addr (k+1) 0 (entryState checked 5 [] u) → RegionTrace checked a addr k u xs) ?_ ?_ n s bs actual path
  · refine fun u xs h duty => ?_
    have ⟨empty,t,ret⟩ := h
    have ok := duty 17 [] t 0 [] (fromEntry ret.1)
    refine ⟨empty,enterSuffix ok.2.1,t,ret⟩
  · refine fun k ih u xs h duty => ?_
    have ⟨f,t,len,log,part,rest,next,nz,room,out,size,bytes,eq,tail⟩ := h
    have ok := duty f [] t len log (fromEntry next.1)
    refine ⟨f,t,len,log,part,rest,next,enterSuffix ok.2.1,nz,room,out,outSafe _ _ _ _ out.1,size,bytes,eq,
      ih _ _ tail (ok.2.2 nz)⟩


theorem flowTerminal (a : Row) (l : Layout) (m : Mem) :
    Flow nestedCode a (base l) 0 (entryState nestedCode 5 [] (Resume.returned (stopped l m) (base l))) := by
  refine flowReturn (f := 17) (t := stopped l m) (len := 0) ?_ (Nat.zero_le _) (exitSuffix (fuel := 17) rfl) ?_
  · refine fun log => ?_
    have last : runGo nestedCode 17 (entryState nestedCode 5 [] (Resume.returned (stopped l m) (base l))) log =
        Resume.done (stopped l m) (base l - base l) (pad log 16) := rfl
    simp only [BitVec.sub_self] at last
    refine ⟨_,last⟩
  · refine fun nz => ?_; cases nz

theorem scanLink (l : Layout) (a : Row) (m : Mem) (old id pos i : Word) (t : Tail) (pre : Row)
    (acc : Acc l m pos pre)
    (stay : Flow nestedCode a (base l) pre.length (scanCursor l m old id pos i t 9))
    (resume : Flow nestedCode a (base l) 0 (scanCursor l m i id (base l) i zeroes 9)) :
    Flow nestedCode a (base l) pre.length (scanCursor l m old id pos i t 80) :=
  let saved := textWorld l m i 0 id 0
  by
    have test : Clean nestedCode 5 (scanCursor l m old id pos i t 80)
        (scanCursor l m old id pos i t 85 [.i32 (boolI32 (decide ((pos-base l).toNat < (chunk l).toNat)))]) := by
      refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_; refine fun _ _ => ?_; refine rfl
    refine flowClean test ?_
    cases Decidable.em ((pos-base l).toNat < (chunk l).toNat) with
    | inl h =>
      simp only [decide_eq_true h]
      refine flowClean (cleanQuiet _ 2 _ _ (by refine fun _ _ => ?_; refine rfl) ?_) stay
      refine fun _ _ => ?_; refine rfl
    | inr h =>
      simp only [decide_eq_false h]
      have eq := acc.1
      refine flowReturn (f := 7) (t := saved) (len := pos-base l) ?_ ?_ (exitSuffix (fuel := 7) rfl) ?_
      · refine fun log => ?_; refine ⟨pad log 6,?_⟩; refine rfl
      · simp only [BitVec.toNat_sub]; omega
      · refine fun _ => ?_; refine flowClean (cleanQuiet _ 9 _ _ (by refine fun _ _ => ?_; refine rfl) ?_) resume
        refine fun _ _ => ?_; refine rfl

theorem modelLink (l : Layout) (a : Row) (m : Mem) (old sp pos i : Word) (t : Tail) (pre : Row)
    (acc : Acc l m pos pre)
    (stay : Flow nestedCode a (base l) pre.length (again l m old sp pos i t))
    (resume : Flow nestedCode a (base l) 0 (again l m i sp (base l) i zeroes)) :
    Flow nestedCode a (base l) pre.length (Flat.check l m old sp pos i t) := by
  have test : Clean nestedCode 5 (Flat.check l m old sp pos i t)
      (atPC (world l m old sp) pos i t 394 outer [.i32 (boolI32 (decide ((pos-base l).toNat < (chunk l).toNat)))]) := by
    refine cleanQuiet _ _ _ _ (by refine fun _ _ => ?_; refine rfl) ?_; refine fun _ _ => ?_; refine rfl
  refine flowClean test ?_
  cases Decidable.em ((pos-base l).toNat < (chunk l).toNat) with
  | inl h =>
    simp only [decide_eq_true h]
    refine flowClean (cleanQuiet _ 2 _ _ (by refine fun _ _ => ?_; refine rfl) ?_) stay
    refine fun _ _ => ?_; refine rfl
  | inr h =>
    simp only [decide_eq_false h]
    have eq := acc.1
    refine flowReturn (f := 7) (t := world l m i sp) (len := pos-base l) ?_ ?_ (exitSuffix (fuel := 7) rfl) ?_
    · refine fun log => ?_; refine ⟨pad log 6,?_⟩; refine rfl
    · simp only [BitVec.toNat_sub]; omega
    · refine fun _ => ?_; refine flowClean (cleanQuiet _ 13 _ _ (by refine fun _ _ => ?_; refine rfl) ?_) resume
      refine fun _ _ => ?_; refine rfl


theorem finishSpan (b p n k cap : Nat) (start : b+k = p) (size : n = p+1-b) (room : b+n ≤ cap) :
    k ≤ n ∧ p+1 ≤ cap ∧ b ≤ p ∧ p+1 ≤ b+n := by and_intros <;> omega

theorem finishFlow (l : Layout) (a : Row) (m : Mem) (saved pos : Word) (t : Tail) (pre : Row)
    (addr : (base l).toNat = alignedBase a) (acc : Acc l m pos pre)
    (fin : Finish nestedCode l m pos (again l m saved 0 pos (total l) t)) :
    Flow nestedCode a (base l) pre.length (again l m saved 0 pos (total l) t) := by
  have start := acc.1
  have bounds := finishSpan _ _ _ _ _ start fin.1 fin.2.2.1
  refine flowReturn (f := 20) (t := stopped l (Resume.newline m pos)) (len := pos+1-base l)
    (fun log => ⟨_,fin.2.2.2.1 log⟩) bounds.1 ?_ (fun _ => flowTerminal _ _ _)
  have test : Clean nestedCode 3 (again l m saved 0 pos (total l) t)
      (atPC (world l m saved 0) pos (total l) t 120 outer
        [.i32 (boolI32 (decide ((total l).toNat ≥ (total l).toNat)))]) := by
    refine cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_; refine fun _ _ => ?_; refine rfl
  simp only [decide_eq_true (Nat.le_refl (total l).toNat)] at test
  refine cleanBefore test ?_
  have store : Clean nestedCode 3 (atPC (world l m saved 0) pos (total l) t 120 outer [.i32 1])
      (atPC (world l m saved 0) pos (total l) t 405 [⟨413,0,0⟩] [.i32 10,.i32 pos]) := by
    refine cleanQuiet _ _ _ _ (fun _ _ => rfl) ?_; refine fun _ _ => ?_; refine rfl
  refine cleanBefore store ?_
  have safe : inBounds (world l m saved 0) pos.toNat 1 = true := decide_eq_true
    bounds.2.1
  have allowed : (frameBytes pos.toNat 1 || inside (alignedBase a) (alignedBase a+(pos+1-base l).toNat) pos.toNat 1) = true := by
    have span : alignedBase a ≤ pos.toNat ∧ pos.toNat+1 ≤ alignedBase a+(pos+1-base l).toNat := by
      simp only [← addr]; refine bounds.2.2
    simp only [inside,decide_eq_true span,Bool.or_true]
  have write : step nestedCode (atPC (world l m saved 0) pos (total l) t 405 [⟨413,0,0⟩] [.i32 10,.i32 pos]) =
      if inBounds (world l m saved 0) pos.toNat 1 then Outcome.next
        (atPC (world l (Resume.newline m pos) saved 0) pos (total l) t 406 [⟨413,0,0⟩]) [⟨pos.toNat,1⟩]
      else .trap "out of bounds store" := rfl
  refine beforeRoute ⟨single (Eq.trans write (ite_eq_left safe)),clearPrefix (n := 1) allowed⟩ (exitSuffix (fuel := 13) rfl)

end Quote
