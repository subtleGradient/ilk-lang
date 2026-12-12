
theorem firstAllowed {ls ep tm tr f} (yes : owesFirst 43000 ls ep tm tr f = true) :
    (owesFirst 43000 ls ep tm tr f && firstBytes (verdictOf tr f) == firstBytes (verdictOf tr f)) = true := by
  simp only [yes,selfBytes,Bool.and_true]

theorem reduceCall {ls ep tm tr s} (seen : Past ls ep tm tr s) (trap : atTrap s)
    (ev : IlkLean.Linux.Step) (call : ev.call = request s) :
    allowed 43000 exact ls ep tm tr ev = wakeCheck ls ep tm tr ev := by
  have ⟨o,n,start,run'⟩ := seen
  have ⟨wait,timer,tick,fresh,urgent⟩ := immediateDuties_proof ls ep tm o n tr s start run' trap
  have priority : s.pc = pcAt 280 ∨ s.pc = pcAt 252 ∨ s.pc = pcAt 268 →
      allowed 43000 exact ls ep tm tr ev = true := by
    refine fun p ↦ ?_
    have eq : ev = ⟨request s,ev.ret⟩ := by cases ev; cases call; refine rfl
    refine Eq.trans (congrArg (allowed 43000 exact ls ep tm tr) eq) (urgent p _)
  cases clock : ticking tm tr with
  | true =>
    simp only [wakeCheck,clock,Bool.true_or,↓reduceIte]
    refine priority (.inl (tick.mp clock))
  | false =>
    cases accepted' : justAccepted tr with
    | some f =>
      have hit : (justAccepted tr).isSome = true := by simp only [accepted']; refine rfl
      simp only [wakeCheck,clock,hit,Bool.false_or,↓reduceIte]
      refine priority (.inr (fresh.mp hit))
    | none =>
      have ordinary : s.pc = pcAt 280 ∨ s.pc = pcAt 252 ∨ s.pc = pcAt 268 → False := by
        refine fun p ↦ p.elim (fun c ↦ ?_) (fun a ↦ ?_)
        · cases clock.symm.trans (tick.mpr c)
        · have h := fresh.mpr a
          simp only [accepted'] at h; cases h
      have sites := (checkedFetch trap).1.1
      simp only [trailCheck,Bool.and_eq_true] at sites
      have atSite := sites.2
      have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
      simp only [test,Bool.not_true,Bool.false_or,trapBlocks,List.any_cons,List.any_nil,
        Bool.or_false,Bool.or_eq_true,beq_iff_eq] at atSite
      have duties := clientDuties_proof ls ep tm o n tr s start run'
      have closes := closeDuties_proof ls ep tm o n tr s start run'
      simp only [allowed,wakeCheck,clock,accepted',Option.isSome_none,Bool.false_or,Bool.false_eq_true,↓reduceIte,call]
      refine congrArg (fun y ↦ decide (sinceWait tr < wakeMax ls.length) && y) ?_
      refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
      · have ⟨c,free⟩ := wait pc
        simp only [c,selfNat,free,Bool.not_false,Bool.true_and]
      refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
      · have ⟨c,ne,live,safe⟩ := duties.2.1 pc
        simp only [c,neqBool ne,Bool.false_eq_true,↓reduceIte,selfNat,live,safe,Bool.not_false,Bool.and_true]
      refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
      · have ⟨due,c⟩ := duties.2.2 (.inl pc)
        simp only [c,firstAllowed due,Bool.true_or]
      refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
      · have ⟨due,c⟩ := duties.2.2 (.inr pc)
        simp only [c,firstAllowed due,Bool.true_or]
      refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
      · have ⟨c,why⟩ := closes (.inl pc)
        simp only [c,why]
      refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
      · have ⟨_,ctx,_,old,_⟩ := recover seen pc (by omega)
        have ⟨_,arena,_,lit,water,trail⟩ := ctx
        simp only [book235] at old
        have nr : (s.getX 8).toNat = 242 := old.2.2
        have shape := classifyTrap s trail water arena lit trap
        simp only [request,nr] at shape
        simp only [request,nr]
        split at shape <;> first | refine False.elim shape | (simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte])
      refine atSite.elim (fun pc ↦ False.elim (ordinary (.inr (.inl pc)))) (fun atSite ↦ ?_)
      refine atSite.elim (fun pc ↦ False.elim (ordinary (.inr (.inr pc)))) (fun atSite ↦ ?_)
      refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)
      · have ⟨c,paid'⟩ := timer pc
        have noneDue : (clients ls ep tm tr).any (owesChunk tr) = false := by
          refine List.any_eq_false.mpr fun f _ ↦ ?_
          simp only [paid' f]; refine fun h ↦ by cases h
        simp only [c,selfNat,↓reduceIte,noneDue,Bool.not_false,Bool.and_true]
      refine atSite.elim (fun pc ↦ False.elim (ordinary (.inl pc))) (fun atSite ↦ ?_)
      refine atSite.elim (fun pc ↦ ?_) (fun pc ↦ ?_)
      · have ⟨_,c,due,ok⟩ := (exactScan_proof ls ep tm o n tr s start run').1 pc
        simp only [c,due,ok,Bool.and_true,Bool.or_true]
      · have ⟨c,why⟩ := closes (.inr pc)
        simp only [c,why]

theorem followsSnoc (ls ep tm) (ev : IlkLean.Linux.Step) : ∀ tr h,
    follows 43000 exact ls ep tm h (tr ++ [ev]) =
      (follows 43000 exact ls ep tm h tr && allowed 43000 exact ls ep tm (h ++ tr) ev)
  | [], h => by simp only [follows,List.nil_append,List.append_nil,Bool.true_and,Bool.and_true]
  | e :: tr, h => by
    simp only [List.cons_append,follows,followsSnoc ls ep tm ev tr,List.append_assoc,List.nil_append,Bool.and_assoc]

theorem wakeSnoc (ls ep tm) (ev : IlkLean.Linux.Step) : ∀ tr h,
    wakes ls ep tm h (tr ++ [ev]) = (wakes ls ep tm h tr && wakeCheck ls ep tm (h ++ tr) ev)
  | [], h => by simp only [wakes,List.nil_append,List.append_nil,Bool.true_and,Bool.and_true]
  | e :: tr, h => by
    simp only [List.cons_append,wakes,wakeSnoc ls ep tm ev tr,List.append_assoc,List.nil_append,Bool.and_assoc]

theorem traceReduction_proof : traceReduction := by
  refine fun ls ep tm s n tr t start run' ↦ ?_
  have wires := generationWire_proof ls ep tm s n tr t start run'
  refine ⟨wires.1,wires.2,?_⟩
  refine inductPast (P := fun h _ => follows 43000 exact ls ep tm [] h = wakes ls ep tm [] h)
    start ?_ n 0 [] s tr t ⟨rfl,rfl⟩ rfl run'
  refine fun h u seen prev more v one ↦ ?_
  have ⟨z,move⟩ := one
  cases move with
  | inl cpu =>
    have ⟨_,nil,_⟩ := cpu
    simp only [nil,List.append_nil,prev]
  | inr os =>
    have ⟨ev,tail,e,svc',nil,_⟩ := os
    simp only [e,nil,followsSnoc,wakeSnoc,List.nil_append,prev,reduceCall seen svc'.1 ev svc'.2.1]
