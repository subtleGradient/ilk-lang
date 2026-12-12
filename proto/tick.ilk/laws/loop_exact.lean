
-- The wait needs the real watch list. At all other sites the transitions
-- hold for arbitrary kernel watch lists (Hop), just as in the earlier audits.
theorem wakeMove {ls ep tm tr s} (seen : Past ls ep tm tr s)
    (loc : Located (wakeInv ls ep tm tr) s) (watch : watchOK ls ep tm tr)
    (more t) (one : prefixRun ep 1 (openAfter (ls ++ [ep,tm]) tr) (watchTrace ep (tm :: ls) tr) s more t) :
    Located (wakeInv ls ep tm (tr ++ more)) t := by
  have ⟨i,range,pc,v⟩ := loc
  have cp := recover seen pc range.2
  have ⟨z,move⟩ := one
  refine (Decidable.em (i = 144)).elim (fun wait ↦ ?_) (fun ne ↦ ?_)
  · cases wait
    simp only [wake144] at v
    cases move with
    | inl inner =>
      have trap : atTrap s := by simp only [atTrap,pc]; decide +kernel
      cases inner.1 with
      | inl cpu =>
        have ⟨_,st⟩ := cpu
        simp only [IlkLean.A64.step,show fetch loopEnv s.pc = some 0xd4000001 from trap] at st
        cases st
      | inr ext =>
        have ⟨_,hv,b⟩ := ext
        have e := Option.some.inj (hv.symm.trans trap)
        cases e
        cases b
    | inr os =>
      have ⟨ev,tail,e,svc',nil,r⟩ := os
      cases e
      cases nil
      cases r
      have ⟨o,n,start,run'⟩ := seen
      have c := ((immediateDuties_proof ls ep tm o n tr s start run' svc'.1).1 pc).1
      have ⟨_,arena,_,lit,water,trail⟩ := cp.2.1
      have shape := classifyTrap s trail water arena lit svc'.1
      simp only [c,osShape] at shape
      refine ⟨145,by decide +kernel,?_,Eq.mpr (wake145 _ _ _ _ _) (receiveWake v watch svc' c shape.1)⟩
      refine (congrArg State.pc svc'.2.2.2).trans ?_
      simp only [resume,pc_set,pc]; refine rfl
  · have ⟨cpu,os⟩ := visits137to324 i range.1 range.2 ne _ _ _ _ _ pc cp v
    cases move with
    | inl a =>
      have ⟨inner,e,r⟩ := a
      cases e
      cases r
      simp only [List.append_nil]
      refine cpu _ inner
    | inr a =>
      have ⟨ev,tail,e,svc',nil,r⟩ := a
      cases e
      cases nil
      cases r
      refine os _ _ _ _ svc'

def wakePrefix (ls : List Nat) (ep tm : Nat) (h : Trace) (s : State) : Prop :=
  Located (wakeInv ls ep tm h) s ∧ watchOK ls ep tm h ∧ wakes ls ep tm [] h = true

theorem wakeReached {ls ep tm o n tr t} (start : traceStart ls ep tm o)
    (run' : prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) o tr t) : wakePrefix ls ep tm tr t := by
  have init : wakePrefix ls ep tm [] o := by
    refine ⟨⟨137,by decide +kernel,start.1.1.1.1,?_⟩,?_,rfl⟩
    · simp only [wake137]; refine ⟨rfl,Nat.zero_le _⟩
    · refine fun f mem ↦ (List.mem_cons.mp mem).elim Or.inl (fun h ↦ .inr (.inl h))
  have step' : ∀ h s, Past ls ep tm h s → wakePrefix ls ep tm h s →
      ∀ more u, prefixRun ep 1 (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) s more u →
        wakePrefix ls ep tm (h ++ more) u := by
    refine fun h s seen prev more u one ↦ ⟨wakeMove seen prev.1 prev.2.1 more u one,?_⟩
    have ⟨z,move⟩ := one
    cases move with
    | inl cpu =>
      have ⟨_,nil,_⟩ := cpu
      simp only [nil,List.append_nil]; refine prev.2
    | inr os =>
      have ⟨ev,tail,e,svc',nil,_⟩ := os
      cases e
      cases nil
      have ok := (wakeReady seen prev.1 svc'.1 svc'.2.1).2
      refine ⟨watchStep prev.2.1 ((reduceCall seen svc'.1 ev svc'.2.1).trans ok),?_⟩
      simp only [wakeSnoc,List.nil_append,prev.2.2,ok,Bool.true_and]
  refine inductPast start step' n 0 [] o tr t ⟨rfl,rfl⟩ init run'

theorem exactLoop_proof : exactLoop := by
  refine fun ls ep tm o n tr t start run' ↦ ?_
  have ⟨kernel,wire,reduction⟩ := traceReduction_proof ls ep tm o n tr t start run'
  refine ⟨kernel,reduction.trans (wakeReached start run').2.2,wire,
    (atBook ls ep tm n _ o tr t start.2.1 start.1.1 run').2⟩
