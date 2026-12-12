
theorem stayDropped (n : Nat) : ∀ xs : Bytes, feed (16,5,n) xs = (16,5,n)
  | [] => rfl
  | _ :: xs => stayDropped n xs

theorem lateDrop (a : Nat × Nat × Nat) (v : verdict a = serve) (b : UInt8) (bs : Bytes) :
    verdict (feed a (b :: bs)) = drop := by
  have ⟨k,h,n⟩ := a
  have fields : h = 4 ∧ k = 16 := by
    simp only [verdict,drop,serve,notFound,pending] at v
    split at v <;> first | omega | (split at v <;> split at v <;> refine ⟨by omega,by omega⟩)
  simp only [fields.1,fields.2]
  refine Eq.trans (congrArg verdict (stayDropped n bs)) rfl

theorem readEscape {ls ep tm tr s t ev fs ws}
    (seen : Past ls ep tm tr s) (pc : s.pc = pcAt 171) (os : svc fs ws s ev t) :
    let f := (t.getX 28#5).toNat
    mustClose 43000 ls ep tm (tr ++ [ev]) f ≠ true →
      (t.getX 0#5 + 11#64).setWidth 32 = 0#32 ∨
      (((t.getX 13#5).setWidth 32).toNat ≠ 2 ∧ 0 < ((t.getX 0#5).setWidth 32).toInt) := by
  have ⟨o,n,start,run'⟩ := seen
  have ⟨call,_,live,_⟩ := (clientDuties_proof ls ep tm o n tr s start run').2.1 pc
  have ⟨_,_,_,book',hist,_⟩ := recover seen pc (by omega)
  simp only [book171] at book'
  have obs := hist _ (book'.1.2.2.1 _ book'.2.2.2)
  simp only [claim171] at obs
  have ⟨valid',mode⟩ := obs live
  have c := os.2.1.trans call
  have k := os.2.2.1
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have old : ev.acceptedAs (s.getX 28#5).toNat = false := by simp only [Step.acceptedAs,c]
  have next := snocStory live ev old
  have still : isConn (tr ++ [ev]) (s.getX 28#5).toNat = true := by
    simp only [snocConn,old,live,Step.closes,c]; refine rfl
  simp only [svcRegs os 28#5 (by decide +kernel),svcRegs os 13#5 (by decide +kernel),mode True.intro,x0]
  refine fun escape ↦ ?_
  have safe : hungUp (tr ++ [ev]) (s.getX 28#5).toNat ≠ true := by
    refine fun yes ↦ escape ?_
    simp only [mustClose,still,yes,Bool.true_or,Bool.and_true]
  have no : verdictOf (tr ++ [ev]) (s.getX 28#5).toNat ≠ drop := by
    refine fun yes ↦ escape ?_
    simp only [mustClose,still,yes,selfNat,Bool.or_true,Bool.true_or,Bool.and_true]
  have end' := congrArg (fun a : History => a.2.1) next
  have feed' := congrArg (fun a : History => a.1) next
  simp only [story,evolve,ended,received,c,selfNat,Bool.true_and,↓reduceIte] at end' feed'
  cases r : ev.ret with
  | bytes bs =>
    simp only [kernelReply,call,r,kernelStep] at k
    refine .inr ?_
    simp only [r,selfNat,Bool.true_and,↓reduceIte] at end' feed'
    have le := of_decide_eq_true k.1
    simp only [RB] at le
    have pos := toInt_cases32 ((resultX ev.ret).setWidth 32)
    simp only [r,resultX,BitVec.toNat_setWidth,BitVec.toNat_ofNat] at pos
    have nz : bs ≠ [] := by
      refine fun h ↦ safe (end'.trans ?_)
      simp only [h,List.isEmpty_nil,Bool.or_true]
    refine ⟨fun two ↦ no ?_,?_⟩
    · have yes := (validPage valid' live).mp two
      simp only [served,Bool.and_eq_true,beq_iff_eq] at yes
      refine Eq.trans (congrArg verdict feed') ?_
      cases bs with
      | nil => refine False.elim (nz rfl)
      | cons b more => refine lateDrop _ yes.1.1.1.2 b more
    · have positive : 0 < bs.length := by
        cases bs with
        | nil => refine False.elim (nz rfl)
        | cons _ xs => refine Nat.zero_lt_succ _
      simp only [resultX]
      omega
  | err e =>
    refine .inl ?_
    simp only [r,selfNat,Bool.true_and] at end'
    have eq : e = eagain := by
      refine Decidable.byContradiction fun ne ↦ safe (end'.trans ?_)
      have bad : (e != eagain) = true := bne_iff_ne.mpr ne
      simp only [bad,Bool.or_true]
    cases eq
    refine rfl
  | _ => simp only [kernelReply,call,r,kernelStep] at k; cases k.1

theorem sendEscape {ls ep tm tr s t ev fs ws f b}
    (os : svc fs ws s ev t) (call : request s = .sendto f b)
    (live : isConn tr f = true) (len : b.length = (s.getX 2#5).toNat) :
    mustClose 43000 ls ep tm (tr ++ [ev]) f ≠ true → t.getX 0#5 = t.getX 2#5 ∧ verdictOf tr f ≠ notFound := by
  have c := os.2.1.trans call
  have ⟨eq,sends,_⟩ := sentFacts live c
  have still : isConn (tr ++ [ev]) f = true := by
    simp only [snocConn,live,Step.closes,Step.acceptedAs,c]; refine rfl
  have same : verdictOf (tr ++ [ev]) f = verdictOf tr f := by
    simp only [verdictOf,got,eq,(snocIO f ev _).1,received,c,List.append_nil]
  refine fun no ↦ ⟨?_,fun yes ↦ no ?_⟩
  · have full : allWhole (tr ++ [ev]) f = true := by
      cases h : allWhole (tr ++ [ev]) f with
      | false =>
        refine False.elim (no ?_)
        simp only [mustClose,still,h,Bool.not_false,Bool.or_true,Bool.true_or,Bool.and_true]
      | true => refine rfl
    have all : (sendsTo f (connSteps (tr ++ [ev]) f)).all whole = true := full
    simp only [sends,List.all_append,Bool.and_eq_true,List.all_cons,wholeEq] at all
    have x : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State ↦ u.getX 0#5) os.2.2.2).trans rfl
    simp only [x,all.2.1,resultX,len,BitVec.ofNat_toNat,BitVec.setWidth_eq,svcRegs os 2#5 (by decide +kernel)]
  · have nonempty : (sendsTo f (connSteps tr f) ++ [(b,ev.ret)]).isEmpty = false := by
      cases sendsTo f (connSteps tr f) <;> refine rfl
    simp only [mustClose,still,same,yes,sends,nonempty,selfNat,
      Bool.and_false,Bool.not_false,Bool.and_true,Bool.or_true,Bool.true_or]

theorem dropReason {ls ep tm tr f} (live : isConn tr f = true) (no : verdictOf tr f ≠ pending)
    (miss : verdictOf tr f ≠ serve) (bad : verdictOf tr f ≠ notFound) :
    mustClose 43000 ls ep tm tr f = true := by
  have v : verdictOf tr f = drop := by
    have bound : verdictOf tr f ≤ 3 := by
      simp only [verdictOf,classify,verdict,drop,serve,notFound,pending]
      split <;> first | omega | (split <;> split <;> omega)
    simp only [pending,serve,notFound] at no miss bad
    simp only [drop]; omega
  simp only [mustClose,live,v,selfNat,Bool.or_true,Bool.true_or,Bool.and_true]

theorem ageReason {ls ep tm tr s} (cp : CheckpointAt ls ep tm tr 304 s) :
    mustClose 43000 ls ep tm tr (s.getX 16#5).toNat ≠ true →
      ((s.getX 14#5).setWidth 32).toNat < 5 := by
  have ⟨_,_,_,old,hist,members⟩ := cp
  simp only [book304] at old
  have mem := old.2.2.1
  have live := (members _).mp mem
  have obs := hist _ (old.1.2.2.1 _ mem)
  simp only [claim304] at obs
  have ⟨_,v,one,num⟩ := (obs live).2 True.intro
  have ⟨_,pending',_,age'⟩ := validWaiting v one
  refine fun no ↦ Nat.lt_of_not_ge fun ge ↦ no ?_
  have expired : A ≤ age tr (s.getX 16#5).toNat := by
    simp only [BitVec.toNat_setWidth] at ge
    simp only [A]; omega
  simp only [mustClose,live,pending',selfNat,decide_eq_true expired,Bool.and_true,Bool.or_true]

theorem positiveNotLE {x : BitVec 32} (pos : 0 < x.toInt) :
    ¬ conditionHolds 13#4 (addWithCarry x 0xffffffff#32 true).2 = true := by
  have le : ∀ flags : Flags, conditionHolds 13#4 flags = true →
      conditionHolds 11#4 flags = true ∨ conditionHolds 0#4 flags = true := by
    refine fun ⟨n,z,c,v⟩ ↦ ?_
    cases n <;> cases z <;> cases c <;> cases v <;> decide +kernel
  refine fun h ↦ (le _ h).elim (fun lt ↦ ?_) (fun eq ↦ ?_)
  · simp only [cmpw0_lt] at lt; omega
  · have z := Eq.mp (testEQ x 0#32) eq
    have e := BitVec.eq_of_toNat_eq z
    cases e
    refine (show ¬ 0 < (0#32).toInt from by decide +kernel) pos

theorem sentEscapeAt {ls ep tm tr s t ev fs ws f}
    (os : svc fs ws s ev t) (tag : (s.getX 8).toNat = 206)
    (shape : osShape (s.getX 1).toNat (request s))
    (fd : (s.getX 0).toNat = f) (live : isConn tr f = true) :
    mustClose 43000 ls ep tm (tr ++ [ev]) f ≠ true → t.getX 0#5 = t.getX 2#5 ∧ verdictOf tr f ≠ notFound := by
  have call : request s = .sendto f (payload s (s.getX 1).toNat (s.getX 2).toNat) := by
    simp only [request,tag] at shape
    simp only [request,tag,fd]
    split at shape <;> first | refine False.elim shape | (simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte])
  refine sendEscape os call live ?_
  simp only [payload,List.length_map,List.length_range]; refine rfl
