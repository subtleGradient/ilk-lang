
-- A completed response remains a prefix after close. For a still extensible
-- stream remember the suffix it covers, including at most one unsent clock.
abbrev Times := List (Nat × Nat)

def started : Writes → Prop
  | [] => False
  | (b,_) :: _ => b = Tick.head

def caughtUp (tr : Trace) (f : Nat) : Prop :=
  ∀ h sec a, lastClock tr = some (h,sec,a) → served h f = true → offered f a = true

def coverage (ls : List Nat) (ep tm : Nat) (tr : Trace) (f : Nat) (ts : Times) : Prop :=
  ∃ pre, (pre ++ ts = ticksOf ls ep tm [] tr ∧ caughtUp tr f) ∨
    ∃ h sec a, lastClock tr = some (h,sec,a) ∧ served h f = true ∧ offered f a = false ∧
      pre ++ ts ++ [(sec,tickCount ls ep tm h)] = ticksOf ls ep tm [] tr

def stream (ls : List Nat) (ep tm : Nat) (tr : Trace) (f : Nat) : Prop :=
  Wire ls ep tm tr f ∧
    (isConn tr f = true → started (sendsTo f (connSteps tr f)) →
      allWhole tr f = true → wireVerdict tr f = serve ∧
        ∃ ts, delivered (sendsTo f (connSteps tr f)) = expected serve ts ∧ coverage ls ep tm tr f ts)

theorem emptyStream {ls ep tm tr f} (nil : sendsTo f (connSteps tr f) = []) : stream ls ep tm tr f := by
  refine ⟨⟨[],⟨[],_,rfl⟩,?_⟩,fun _ h ↦ ?_⟩
  · simp only [nil,delivered]; refine ⟨_,rfl⟩
  · simp only [nil,started] at h

theorem sendFreeze (f : Nat) (ev : IlkLean.Linux.Step) : ∀ a : Trace,
    beforeFirstSend f (a ++ [ev]) = beforeFirstSend f a ++
      (if (sendsTo f a).isEmpty then beforeFirstSend f [ev] else [])
  | [] => rfl
  | e :: a => by
    cases c : e.call with
    | sendto g b =>
      simp only [List.cons_append,beforeFirstSend,sendsTo,c,sendFreeze f ev a]
      refine (Decidable.em (g = f)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)
      · simp only [hit,selfNat,↓reduceIte,List.isEmpty_cons,Bool.false_eq_true]; refine rfl
      · simp only [miss,neqBool miss,Bool.false_eq_true,↓reduceIte,List.cons_append]
    | _ => simp only [List.cons_append,beforeFirstSend,sendsTo,c,sendFreeze f ev a]

theorem noFirst (f : Nat) : ∀ a : Trace, sendsTo f a = [] → beforeFirstSend f a = a
  | [] => fun _ ↦ rfl
  | e :: a => by
    refine fun nil ↦ ?_
    cases c : e.call with
    | sendto g b =>
      simp only [sendsTo,c] at nil
      refine (Decidable.em (g = f)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)
      · simp only [hit,selfNat,↓reduceIte] at nil; cases nil
      · simp only [neqBool miss,Bool.false_eq_true,↓reduceIte] at nil
        simp only [beforeFirstSend,c,miss,↓reduceIte,noFirst f a nil]
    | _ =>
      simp only [sendsTo,c] at nil
      simp only [beforeFirstSend,c,noFirst f a nil]

theorem snocTicks (ls : List Nat) (ep tm : Nat) (ev : IlkLean.Linux.Step) :
    ∀ tr h : Trace, ticksOf ls ep tm h (tr ++ [ev]) =
      ticksOf ls ep tm h tr ++ ticksOf ls ep tm (h ++ tr) [ev]
  | [], h => by simp only [List.append_nil,List.nil_append,ticksOf]
  | e :: tr, h => by
    simp only [List.cons_append,ticksOf,snocTicks ls ep tm ev tr,List.append_assoc,List.nil_append]

theorem noTick {ev : IlkLean.Linux.Step} (ne : ev.call ≠ .clockGettime) (ls ep tm tr) :
    ticksOf ls ep tm [] (tr ++ [ev]) = ticksOf ls ep tm [] tr := by
  simp only [snocTicks,ticksOf]
  cases c : ev.call <;> first | refine List.append_nil _ | refine False.elim (ne c)

theorem stillCurrent {tr f ev} (done : caughtUp tr f) (ne : ev.call ≠ .clockGettime) :
    caughtUp (tr ++ [ev]) f := by
  refine fun h sec a e yes ↦ ?_
  simp only [sinceClock ev ne] at e
  cases c : lastClock tr with
  | none => simp only [c,Option.map] at e; cases e
  | some x =>
    have ⟨b,t,l⟩ := x
    simp only [c,Option.map,Option.some.injEq,Prod.mk.injEq] at e
    have ⟨r,s,u⟩ := e
    cases r
    cases s
    cases u
    have seen := done _ _ _ c yes
    simp only [offered] at seen
    simp only [offered,List.any_append,seen,Bool.true_or]

theorem silentCoverage {ls ep tm tr f ts ev} (prev : coverage ls ep tm tr f ts)
    (silent : sent f ev = []) (clock : ∀ sec, ev = ⟨.clockGettime,.time sec⟩ →
      paid tr ∧ served tr f = true) (shape : ev.call = .clockGettime → ∃ sec, ev.ret = .time sec) :
    coverage ls ep tm (tr ++ [ev]) f ts := by
  have ⟨pre,prev'⟩ := prev
  refine ⟨pre,?_⟩
  cases c : ev.call with
  | clockGettime =>
    have ⟨sec,r⟩ := shape c
    have eq : ev = ⟨.clockGettime,.time sec⟩ := by cases ev; cases c; cases r; refine rfl
    have ⟨paid',yes⟩ := clock sec eq
    cases prev' with
    | inl done =>
      refine .inr ⟨tr,sec,[],?_,yes,rfl,?_⟩
      · simp only [eq,appendClock]
      · simp only [eq,snocTicks,List.nil_append,ticksOf,done.1]; refine rfl
    | inr debt =>
      have ⟨h,t,a,last,old,unpaid,_⟩ := debt
      cases (paid' _ _ _ last f old).symm.trans unpaid
  | _ =>
    have ne : ev.call ≠ .clockGettime := fun e ↦ by cases c.symm.trans e
    simp only [noTick ne]
    cases prev' with
    | inl done => refine .inl ⟨done.1,stillCurrent done.2 ne⟩
    | inr debt =>
      have ⟨h,t,a,last,old,unpaid,ticks⟩ := debt
      refine .inr ⟨h,t,a ++ [ev],?_,old,?_,ticks⟩
      · simp only [sinceClock ev ne,last,Option.map]
      · have eq : sendsTo f [ev] = [] := by
          have update := (snocIO f ev []).2
          simp only [List.nil_append,silent] at update
          refine update
        simp only [offered] at unpaid
        simp only [offered,List.any_append,unpaid,List.any_cons,List.any_nil,eq]; refine rfl

theorem silentStream {ls ep tm tr f ev} (prev : stream ls ep tm tr f)
    (silent : sent f ev = []) (clock : ∀ sec, ev = ⟨.clockGettime,.time sec⟩ →
      isConn tr f = true → started (sendsTo f (connSteps tr f)) → paid tr ∧ served tr f = true)
    (shape : ev.call = .clockGettime → ∃ sec, ev.ret = .time sec) :
    stream ls ep tm (tr ++ [ev]) f := by
  cases fresh : ev.acceptedAs f with
  | true =>
    refine emptyStream ?_
    simp only [connSteps,snocHistory,fresh,↓reduceIte]; refine rfl
  | false =>
    cases a : afterAccept f tr with
    | none =>
      refine emptyStream ?_
      simp only [connSteps,snocHistory,fresh,a,Bool.false_eq_true,↓reduceIte]; refine rfl
    | some xs =>
      have eq : connSteps (tr ++ [ev]) f = connSteps tr f ++ [ev] := by
        simp only [connSteps,snocHistory,fresh,a,Bool.false_eq_true,↓reduceIte]; refine rfl
      have sends : sendsTo f (connSteps (tr ++ [ev]) f) = sendsTo f (connSteps tr f) := by
        simp only [eq,(snocIO f ev _).2,silent,List.append_nil]
      cases w : sendsTo f (connSteps tr f) with
      | nil => refine emptyStream (sends.trans w)
      | cons p ps =>
        have freeze : wireVerdict (tr ++ [ev]) f = wireVerdict tr f := by
          simp only [wireVerdict,eq,sendFreeze,w,List.isEmpty_cons,Bool.false_eq_true,↓reduceIte,List.append_nil]
        have ⟨ts,⟨l,r,infix'⟩,bytes⟩ := prev.1
        refine ⟨⟨ts,⟨l,r ++ ticksOf ls ep tm tr [ev],?_⟩,?_⟩,fun live start' full ↦ ?_⟩
        · simp only [snocTicks,List.nil_append,← infix',List.append_assoc]
        · simp only [freeze,sends]; refine bytes
        · have old := (oldLive live fresh).1
          simp only [allWhole,sends] at start' full
          have ⟨v,u,data,cov⟩ := prev.2 old start' full
          simp only [freeze,sends]
          refine ⟨v,u,data,silentCoverage cov silent (fun t e ↦ clock t e old start') shape⟩

theorem appendedBytes (b : Bytes) (r : Ret) : ∀ ws : Writes,
    delivered (ws ++ [(b,r)]) = delivered ws ++ delivered [(b,r)]
  | [] => rfl
  | (p,q) :: ws => by
    cases q <;> simp only [List.cons_append,delivered,appendedBytes b r ws,List.append_assoc]

theorem payloadPrefix (b : Bytes) (r : Ret) : List.IsPrefix (delivered [(b,r)]) b := by
  cases r with
  | ok n => refine ⟨b.drop n,by simp only [delivered,List.append_nil,List.take_append_drop]⟩
  | _ => refine ⟨b,rfl⟩

theorem sentFacts {tr f ev b} (live : isConn tr f = true) (call : ev.call = .sendto f b) :
    connSteps (tr ++ [ev]) f = connSteps tr f ++ [ev] ∧
    sendsTo f (connSteps (tr ++ [ev]) f) = sendsTo f (connSteps tr f) ++ [(b,ev.ret)] ∧
    (allWhole (tr ++ [ev]) f = true → delivered [(b,ev.ret)] = b) ∧ caughtUp (tr ++ [ev]) f := by
  have eq : connSteps (tr ++ [ev]) f = connSteps tr f ++ [ev] := by
    cases a : afterAccept f tr with
    | none => simp only [isConn,a] at live; cases live
    | some xs =>
      simp only [connSteps,snocHistory,a,Step.acceptedAs,call,Bool.false_eq_true,↓reduceIte]; refine rfl
  have sends : sendsTo f (connSteps (tr ++ [ev]) f) = sendsTo f (connSteps tr f) ++ [(b,ev.ret)] := by
    simp only [eq,(snocIO f ev _).2,sent,call,selfNat,↓reduceIte]
  refine ⟨eq,sends,fun full ↦ ?_,fun h t a last _ ↦ ?_⟩
  · have ok : (sendsTo f (connSteps (tr ++ [ev]) f)).all whole = true := full
    simp only [sends,List.all_append,Bool.and_eq_true,List.all_cons,wholeEq] at ok
    simp only [ok.2.1,delivered,List.take_length,List.append_nil]
  · have ne : ev.call ≠ .clockGettime := fun e ↦ by cases call.symm.trans e
    simp only [sinceClock ev ne] at last
    cases c : lastClock tr with
    | none => simp only [c,Option.map] at last; cases last
    | some x =>
      simp only [c,Option.map,Option.some.injEq,Prod.mk.injEq] at last
      simp only [← last.2.2,offered,List.any_append,List.any_cons,List.any_nil,sendsTo,call,selfNat,
        ↓reduceIte,List.isEmpty_cons,Bool.not_false,Bool.true_or,Bool.or_true]

theorem firstStream {ls ep tm tr f ev} (due : owesFirst 43000 ls ep tm tr f = true)
    (call : ev.call = .sendto f (firstBytes (verdictOf tr f))) : stream ls ep tm (tr ++ [ev]) f := by
  simp only [owesFirst,Bool.and_eq_true,Bool.or_eq_true,beq_iff_eq,List.isEmpty_iff] at due
  have ⟨⟨⟨live,_⟩,empty⟩,v⟩ := due
  have ⟨eq,sends,whole',paid'⟩ := sentFacts live call
  have freeze : wireVerdict (tr ++ [ev]) f = verdictOf tr f := by
    simp only [wireVerdict,eq,sendFreeze,empty,noFirst f _ empty,List.isEmpty_nil,↓reduceIte,
      beforeFirstSend,call,List.append_nil]
    refine rfl
  simp only [empty,List.nil_append] at sends
  refine ⟨⟨[],⟨[],_,rfl⟩,?_⟩,fun _ began full ↦ ?_⟩
  · simp only [freeze,sends]
    cases v with
    | inl yes =>
      simp only [yes,expected,List.map_nil,List.flatten_nil,List.append_nil,↓reduceIte]
      refine payloadPrefix _ _
    | inr yes =>
      simp only [yes,expected,firstBytes,show notFound ≠ serve from by decide +kernel,↓reduceIte]
      refine payloadPrefix _ _
  · have yes : verdictOf tr f = serve := by
      cases v with
      | inl h => refine h
      | inr h =>
        simp only [sends,h,started] at began
        have bad : firstBytes notFound ≠ Tick.head := by decide +kernel
        refine False.elim (bad began)
    refine ⟨freeze.trans yes,[],?_,⟨ticksOf ls ep tm [] (tr ++ [ev]),.inl ⟨List.append_nil _,paid'⟩⟩⟩
    simp only [sends,whole' full]
    simp only [yes,firstBytes,expected,List.map_nil,List.flatten_nil,List.append_nil,↓reduceIte]

theorem chunkStream {ls ep tm tr f ev b} (prev : stream ls ep tm tr f) (due : owesChunk tr f = true)
    (ok : tickChunkOk exact ls ep tm tr b = true) (call : ev.call = .sendto f b) :
    stream ls ep tm (tr ++ [ev]) f := by
  cases last : lastClock tr with
  | none => simp only [owesChunk,last] at due; cases due
  | some x =>
    have ⟨h,t,a⟩ := x
    simp only [owesChunk,last,Bool.and_eq_true,Bool.not_eq_true'] at due
    have ⟨⟨old,yes⟩,unpaid⟩ := due
    simp only [tickChunkOk,last,exact,Bool.and_eq_true,beq_iff_eq] at ok
    have data : b = render t (tickCount ls ep tm h) := ok.1.1.trans (congrArg (render t) ok.1.2)
    simp only [served,Bool.and_eq_true] at yes
    have ⟨⟨⟨⟨live,_⟩,_⟩,full⟩,first⟩ := yes
    have began : started (sendsTo f (connSteps tr f)) := by
      cases w : sendsTo f (connSteps tr f) with
      | nil => simp only [w] at first; cases first
      | cons p ps => simp only [w,beq_iff_eq] at first; refine first
    have ⟨v,ts,bytes,pre,cov⟩ := prev.2 live began full
    have ⟨eq,sends,whole',paid'⟩ := sentFacts live call
    have freeze : wireVerdict (tr ++ [ev]) f = serve := by
      refine Eq.trans ?_ v
      simp only [wireVerdict,eq,sendFreeze,beforeFirstSend,call,↓reduceIte,ite_self,List.append_nil]
    have ne : ev.call ≠ .clockGettime := fun e ↦ by cases call.symm.trans e
    cases cov with
    | inl done => cases (done.2 _ _ _ last old).symm.trans unpaid
    | inr debt =>
      have ⟨h',t',a',c,_,_,ticks⟩ := debt
      cases Option.some.inj (c.symm.trans last)
      have next : pre ++ (ts ++ [(t,tickCount ls ep tm h)]) = ticksOf ls ep tm [] (tr ++ [ev]) := by
        simp only [noTick ne,← ticks,List.append_assoc]
      have expected' : expected serve (ts ++ [(t,tickCount ls ep tm h)]) = expected serve ts ++ b := by
        simp only [expected,↓reduceIte,List.map_append,List.map_cons,List.map_nil,List.flatten_append,
          List.flatten_cons,List.flatten_nil,List.append_nil,List.append_assoc,data]
      refine ⟨⟨_,⟨pre,[],(List.append_nil _).trans next⟩,?_⟩,fun _ _ good ↦
        ⟨freeze,_,?_,⟨pre,.inl ⟨next,paid'⟩⟩⟩⟩
      · have ⟨tail,take⟩ := payloadPrefix b ev.ret
        refine ⟨tail,?_⟩
        simp only [sends,appendedBytes,bytes,List.append_assoc,take,freeze,expected']
      · simp only [sends,appendedBytes,bytes,whole' good,expected']

theorem quietStream {ls ep tm tr f ev} (prev : stream ls ep tm tr f)
    (silent : sent f ev = []) (ne : ev.call ≠ .clockGettime) : stream ls ep tm (tr ++ [ev]) f := by
  refine silentStream prev silent (fun t eq ↦ False.elim (ne ?_)) (fun e ↦ False.elim (ne e))
  simp only [eq]

theorem otherStream {ls ep tm tr f ev g b} (prev : stream ls ep tm tr f)
    (call : ev.call = .sendto g b) (ne : g ≠ f) : stream ls ep tm (tr ++ [ev]) f := by
  refine quietStream prev ?_ (fun e ↦ by cases call.symm.trans e)
  simp only [sent,call,neqBool ne,Bool.false_eq_true,↓reduceIte]

theorem clockStream {ls ep tm tr f s ev fs ws t} (prev : stream ls ep tm tr f)
    (seen : Past ls ep tm tr s) (os : svc fs ws s ev t) (pc : s.pc = pcAt 280) :
    stream ls ep tm (tr ++ [ev]) f := by
  have ⟨_,ctx,_,old,hist,members⟩ := recover seen pc (by omega)
  have ⟨_,_,_,_,nr,clock,_⟩ :=
    blockAt (start := 277) (n := 3) ctx.2.2.2.2.2 pc (by decide +kernel) (by decide +kernel) clockArgs_proof
  have call : request s = .clockGettime := by simp only [request,nr,clock]; refine rfl
  have c := os.2.1.trans call
  refine silentStream prev (by simp only [sent,c]) (fun sec _ live began ↦ ?_) (fun _ ↦ ?_)
  · simp only [book280] at old
    have obs := hist f (old.1.2.2.1 _ ((members _).mpr live))
    simp only [claim280] at obs
    refine ⟨locate (scanFound seen) pc (by omega),?_⟩
    cases obs live with
    | inl wait =>
      have empty : sendsTo f (connSteps tr f) = [] := wait.1.2.2.2.2.2
      simp only [empty,started] at began
    | inr page => refine (pageEq live).trans page.2
  · have k := os.2.2.1
    cases r : ev.ret <;> simp only [kernelReply,call,r] at k <;> first | refine ⟨_,rfl⟩ | cases k.2

theorem streamStep {ls ep tm tr f s ev fs ws t} (prev : stream ls ep tm tr f)
    (seen : Past ls ep tm tr s) (os : svc fs ws s ev t) : stream ls ep tm (tr ++ [ev]) f := by
  have ⟨o,n,start,run'⟩ := seen
  have sites := (checkedFetch os.1).1.1
  simp only [trailCheck,Bool.and_eq_true] at sites
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  have atSite := sites.2
  simp only [test,Bool.not_true,Bool.false_or,trapBlocks,List.any_cons,
    List.any_nil,Bool.or_false,Bool.or_eq_true,beq_iff_eq] at atSite
  have quiet : (s.getX 8).toNat ≠ 206 → (s.getX 8).toNat ≠ 113 → stream ls ep tm (tr ++ [ev]) f := by
    refine fun no time ↦ quietStream prev ?_ ?_
    · simp only [os.2.1,request,sent]
      split
      · have bad : ∀ g b, request s ≠ .sendto g b := by
          refine fun g b ↦ ?_
          simp only [request]
          split <;> first | refine False.elim (no ‹_›) | (refine fun e ↦ by cases e) | (split <;> refine fun e ↦ by cases e)
        refine False.elim (bad _ _ ‹_›)
      · refine rfl
    · simp only [os.2.1,request]
      split <;> first | refine False.elim (time ‹_›) | (refine fun e ↦ by cases e) | (split <;> refine fun e ↦ by cases e)
  have initial : s.pc = pcAt 198 ∨ s.pc = pcAt 213 → stream ls ep tm (tr ++ [ev]) f := by
    refine fun pc ↦ ?_
    have ⟨due,call⟩ := (clientDuties_proof ls ep tm o n tr s start run').2.2 pc
    have c := os.2.1.trans call
    refine (Decidable.em ((s.getX 0).toNat = f)).elim (fun e ↦ ?_) (otherStream prev c)
    cases e
    refine firstStream due c
  refine atSite.elim (fun pc ↦ ?_) (fun a ↦ a.elim (fun pc ↦ ?_) (fun a ↦
    a.elim (fun pc ↦ initial (.inl pc)) (fun a ↦ a.elim (fun pc ↦ initial (.inr pc)) (fun a ↦
    a.elim (fun pc ↦ ?_) (fun a ↦ a.elim (fun pc ↦ ?_) (fun a ↦ a.elim (fun pc ↦ ?_) (fun a ↦
    a.elim (fun pc ↦ ?_) (fun a ↦ a.elim (fun pc ↦ ?_) (fun a ↦ a.elim (clockStream prev seen os)
      (fun a ↦ a.elim (fun pc ↦ ?_) (fun pc ↦ ?_)))))))))))
  · have tag : (s.getX 8).toNat = 22 := (recover seen pc (by omega)).2.2.2.1.2.2
    refine quiet (by omega) (by omega)
  · have tag : (s.getX 8).toNat = 63 := (recover seen pc (by omega)).2.2.2.1.2.2.1
    refine quiet (by omega) (by omega)
  · have tag : (s.getX 8).toNat = 57 := (recover seen pc (by omega)).2.2.2.1.2.2.1
    refine quiet (by omega) (by omega)
  · have tag : (s.getX 8).toNat = 242 := (recover seen pc (by omega)).2.2.2.1.2.2
    refine quiet (by omega) (by omega)
  · have tag : (s.getX 8).toNat = 21 := (recover seen pc (by omega)).2.2.2.1.2.2.1
    refine quiet (by omega) (by omega)
  · have tag : (s.getX 8).toNat = 57 := (recover seen pc (by omega)).2.2.2.1.2.2
    refine quiet (by omega) (by omega)
  · have tag : (s.getX 8).toNat = 63 := (recover seen pc (by omega)).2.2.2.1.2.2
    refine quiet (by omega) (by omega)
  · have ⟨b,call,due,ok⟩ := (exactScan_proof ls ep tm o n tr s start run').1 pc
    have c := os.2.1.trans call
    refine (Decidable.em ((s.getX 16#5).toNat = f)).elim (fun e ↦ ?_) (otherStream prev c)
    cases e
    refine chunkStream prev due ok c
  · have tag : (s.getX 8).toNat = 57 := (recover seen pc (by omega)).2.2.2.1.2.2.1
    refine quiet (by omega) (by omega)

theorem generationWire_proof : generationWire := by
  refine fun ls ep tm s n tr t start run' ↦ ⟨(prefixSafety_proof ep n _ _ s tr t start.1.1.1.1 run').1,fun f ↦ ?_⟩
  have step' : ∀ h u, Past ls ep tm h u → stream ls ep tm h f →
      ∀ more v, prefixRun ep 1 (openAfter (ls ++ [ep,tm]) h) (watchTrace ep (tm :: ls) h) u more v →
        stream ls ep tm (h ++ more) f := by
    refine fun h u seen prev more v one ↦ ?_
    have ⟨z,move⟩ := one
    cases move with
    | inl cpu =>
      have ⟨_,nil,_⟩ := cpu
      simp only [nil,List.append_nil]; refine prev
    | inr os =>
      have ⟨ev,tail,e,svc',nil,_⟩ := os
      simp only [e,nil]; refine streamStep prev seen svc'
  refine (inductPast (P := fun h _ => stream ls ep tm h f) start step' n 0 [] s tr t
    ⟨rfl,rfl⟩ (emptyStream rfl) run').1
