
-- A call may spend all the remaining wake credit, but can replenish
-- at most 2,000,000 internal steps. A pure step spends only internal fuel.
def waitFuel (h : Trace) (s : State) := (100000 - sinceWait h) * 2000001 + loopFuel s

theorem waitDrop {ls ep tm h s} (seen : Past ls ep tm h s) (ne : s.pc ≠ pcAt 144)
    {more t} (one : prefixRun ep 1 (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) s more t) :
    waitFuel (h ++ more) t < waitFuel h s := by
  have ⟨o,n,start,run'⟩ := seen
  have ⟨u,move⟩ := one
  cases move with
  | inl cpu =>
    have ⟨inner,nil,e⟩ := cpu
    cases e
    have drop := (trapBound_proof ep n _ _ o h s start.1.1.1 run').2.1 _ inner
    simp only [waitFuel,nil,List.append_nil]
    refine Nat.add_lt_add_left drop _
  | inr os =>
    have ⟨ev,rest,e,svc',nil,_⟩ := os
    cases e
    cases nil
    have loc := (wakeReached start run').1
    have ⟨lt,other⟩ := (wakeReady seen loc svc'.1 svc'.2.1).1 ne
    have cap : loopFuel t ≤ 2000000 := fuelLimit t _
    simp only [waitFuel,(sinceNext other h).1]
    omega

theorem waitTree {ls ep tm} :
    ∀ b h s, Past ls ep tm h s → waitFuel h s ≤ b →
      waitWithin ep b (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) s := by
  have base : ∀ h s, Past ls ep tm h s → s.pc = pcAt 144 → atWait ep s := by
    refine fun h s past pc ↦ ?_
    have ⟨o,n,start,run'⟩ := past
    have trap : atTrap s := by simp only [atTrap,pc]; decide +kernel
    refine ⟨trap,((immediateDuties_proof ls ep tm o n h s start run' trap).1 pc).1⟩
  refine Nat.rec ?_ ?_
  · refine fun h s seen bound ↦ ?_
    refine (Decidable.em (s.pc = pcAt 144)).elim (base h s seen) (fun ne ↦ ?_)
    have ⟨o,n,start,run'⟩ := seen
    have ⟨_,_,one,_⟩ := (loopProgress_proof ep n _ _ o h s start.1.1.1 run').2.2
    refine False.elim (Nat.not_lt_zero _ (Nat.lt_of_lt_of_le (waitDrop seen ne one) bound))
  · refine fun b ih h s seen bound ↦ ?_
    refine (Decidable.em (s.pc = pcAt 144)).elim (fun pc ↦ .inl (base h s seen pc)) (fun ne ↦ .inr ?_)
    have ⟨o,n,start,run'⟩ := seen
    have ⟨events,u,step',_⟩ := (loopProgress_proof ep n _ _ o h s start.1.1.1 run').2.2
    refine ⟨⟨events,u,step'⟩,fun more t one ↦ ?_⟩
    have drop := waitDrop seen ne one
    have next := extendRun ep n _ _ o h s run' more t one
    have tree := ih (h ++ more) t ⟨o,n+1,start,next⟩ (by omega)
    simp only [openAppend,watchTrace,List.foldl_append] at tree
    refine tree

theorem toWait {ls ep tm h s} (seen : Past ls ep tm h s) :
    waitWithin ep waitCeiling (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) s := by
  refine waitTree _ h s seen ?_
  have cap : loopFuel s ≤ 2000000 := fuelLimit s _
  simp only [waitFuel,waitCeiling]
  omega

theorem nextWaitBound_proof : nextWaitBound := by
  refine fun ls ep tm o n h s start run' ↦ ⟨toWait ⟨o,n,start,run'⟩,fun _ ev t os ↦ ?_⟩
  have next := extendRun ep n _ _ o h s run' [ev] t ⟨t,.inr ⟨ev,[],rfl,os,rfl,rfl⟩⟩
  have tree := toWait (ls := ls) (ep := ep) (tm := tm) (h := h ++ [ev]) (s := t) ⟨o,n+1,start,next⟩
  simp only [openAppend,watchTrace,List.foldl_append] at tree
  refine tree
