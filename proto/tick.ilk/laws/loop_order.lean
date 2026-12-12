
-- Between traps only two results prescribe the very next syscall.
theorem snocLast (tr : Trace) (ev : IlkLean.Linux.Step) : (tr ++ [ev]).getLast? = some ev := by
  simp only [List.getLast?_append]; refine rfl

theorem snocTicking (tm : Nat) (tr : Trace) (ev : IlkLean.Linux.Step) :
    ticking tm (tr ++ [ev]) = (match ev.call,ev.ret with
      | .read g _,.bytes b => g == tm && b.length == 8
      | _,_ => false) := by
  cases ev with
  | mk c r => cases c <;> cases r <;> simp only [ticking,snocLast] <;> refine rfl

theorem snocAccepted (tr : Trace) (ev : IlkLean.Linux.Step) :
    justAccepted (tr ++ [ev]) = (match ev.call,ev.ret with
      | .accept4 _,.ok f => some f
      | _,_ => none) := by
  cases ev with
  | mk c r => cases c <;> cases r <;> simp only [justAccepted,snocLast] <;> refine rfl

def freeNext (tm : Nat) (tr : Trace) : Prop := ticking tm tr = false ∧ justAccepted tr = none

def newFd (tm : Nat) (tr : Trace) (f : Nat) : Prop :=
  ticking tm tr = false ∧ justAccepted tr = some f

def acceptedNext (tm : Nat) (tr : Trace) (x : BitVec 64) : Prop :=
  ((x.setWidth 32).toInt < 0 → freeNext tm tr) ∧
  (0 ≤ (x.setWidth 32).toInt → newFd tm tr x.toNat)

theorem acceptNext {s t fs ws ev} (os : svc fs ws s ev t)
    (tag : (s.getX 8).toNat = 242) (shape : osShape (s.getX 1).toNat (request s)) (tm tr) :
    acceptedNext tm (tr ++ [ev]) (t.getX 0#5) := by
  have call : request s = .accept4 (s.getX 0).toNat := by
    simp only [request, tag] at shape
    simp only [request, tag]
    split at shape <;> first | (simp only [‹_ ∧ _ ∧ _›, and_true, ↓reduceIte]) | refine False.elim shape
  have k := os.2.2.1
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  simp only [acceptedNext,x0,freeNext,newFd,snocTicking,snocAccepted,os.2.1,call]
  cases r : ev.ret <;> simp only [kernelReply,call,r,kernelStep] at k
  · have ⟨sign,eq⟩ := smallResult _ k.2.1
    refine ⟨fun h ↦ False.elim (by omega),fun _ ↦ ⟨True.intro,congrArg some eq.symm⟩⟩
  · cases k.1
  · cases k.1
  · cases k.1
  · refine ⟨fun _ ↦ ⟨True.intro,rfl⟩,fun h ↦ False.elim ?_⟩
    have small := errnoBound _ 0 k.2.1 k.2.2.1 h
    simp only [resultX,BitVec.toNat_neg,BitVec.toNat_ofNat] at small
    omega

def timerNext (tm : Nat) (tr : Trace) (x : BitVec 64) : Prop :=
  justAccepted tr = none ∧ (ticking tm tr = true ↔ (x.setWidth 32).toNat = 8)

theorem timerResult {s t fs ws ev tm} (os : svc fs ws s ev t)
    (call : request s = .read tm 8) (tr : Trace) : timerNext tm (tr ++ [ev]) (t.getX 0#5) := by
  have k := os.2.2.1
  have x0 : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  simp only [timerNext,x0,snocTicking,snocAccepted,os.2.1,call]
  cases r : ev.ret <;> simp only [kernelReply,call,r,kernelStep] at k
  · cases k.1
  · simp only [selfNat,Bool.true_and,beq_iff_eq,resultX,BitVec.toNat_setWidth,BitVec.toNat_ofNat]
    have le := of_decide_eq_true k.1
    refine ⟨True.intro,fun h ↦ by omega,fun h ↦ by omega⟩
  · cases k.1
  · cases k.1
  · refine ⟨True.intro,(fun bad ↦ by cases bad),fun eq ↦ False.elim ?_⟩
    simp only [resultX,BitVec.toNat_setWidth,BitVec.toNat_neg,BitVec.toNat_ofNat] at eq
    have pos := k.2.1
    have bd := k.2.2.1
    omega

theorem clockNext {tm tr} {s : State} (prev : timerNext tm tr (s.getX 0#5)) :
    justAccepted tr = none ∧
    (ticking tm tr = true ↔ ¬ conditionHolds 1#4
      (addWithCarry ((s.getX 0#5).setWidth 32) (~~~8#32) true).2 = true) := by
  simp only [testNE]
  refine ⟨prev.1,fun h ne ↦ ne (prev.2.mp h),fun h ↦ prev.2.mpr (Decidable.byContradiction h)⟩

theorem setupRegister (r : Nat) (lo : 19 ≤ r) (hi : r ≤ 21)
    (outer : keepsX (loopEnv.code.map decode) r = true)
    (parser : keepsX (Cell.TickLoopAarch64.parseBody.map decode) r = true)
    (counter : keepsX (Cell.TickLoopAarch64.slotsBody.map decode) r = true)
    {ls ep tm o n tr t} (start : traceStart ls ep tm o)
    (run' : prefixRun ep n (ls ++ [ep,tm]) (tm :: ls) o tr t) : t.xn r = o.xn r := by
  refine inductPast (P := fun _ s => s.xn r = o.xn r) start ?_ n 0 [] o tr t ⟨rfl,rfl⟩ rfl run'
  refine fun h s seen prev more u one ↦ Eq.trans ?_ prev
  have ⟨z,move⟩ := one
  cases move with
  | inr os =>
    have ⟨ev,tail,_,svc',_,e⟩ := os
    cases e
    have ne : BitVec.ofNat 5 r ≠ 0 := fun eq ↦ by
      have x := congrArg BitVec.toNat eq
      simp only [BitVec.toNat_ofNat,BitVec.reduceToNat] at x; omega
    refine svcRegs svc' _ ne
  | inl inner =>
    have ⟨step',_,e⟩ := inner
    cases e
    have reg : ∀ a : State, a.xn r = a.x ⟨r,by omega⟩ := by
      refine fun a ↦ ?_
      simp only [State.xn,State.getX,BitVec.toNat_ofNat,Nat.mod_eq_of_lt (show r < 2^5 by omega)]
      split <;> first | refine rfl | omega
    simp only [reg]
    have body : ∀ d code, bodyRun s u d code → keepsX (code.map decode) r = true →
        u.x ⟨r,by omega⟩ = s.x ⟨r,by omega⟩ := by
      refine fun d code b keep ↦ ?_
      have ⟨_,_,_,log,_⟩ := b
      have keep' := run_keepsX (env := ⟨s.pc+d,code,allowAll⟩) (r := r) (by omega) keep log
      have ne : BitVec.ofNat 5 r ≠ 30 := fun eq ↦ by
        have x := congrArg BitVec.toNat eq
        simp only [BitVec.toNat_ofNat,BitVec.reduceToNat] at x; omega
      simp only [← reg,State.xn,getX_set,ne,↓reduceIte] at keep'
      simp only [← reg]
      refine keep'
    cases step' with
    | inl cpu =>
      have ⟨a,st⟩ := cpu
      have log : run loopEnv 1 s = .ok (u,logOf a []) := run_succ_ok.mpr ⟨u,a,[],st,rfl,rfl⟩
      refine run_keepsX (r := r) (by omega) outer log
    | inr ext =>
      have ⟨w,fetch',b⟩ := ext
      simp only [boundary] at b
      split at b
      · refine body _ _ b parser
      · refine body _ _ b counter
      · have all : (List.range loopEnv.code.length).all renderSite = true := by decide +kernel
        have ⟨j,hj,off⟩ := fetchIndex fetch'
        have pc := List.all_eq_true.mp all j hj
        have same : (0x9400006f#32 != 0x9400006f) = false := rfl
        simp only [renderSite,off,fetch',Option.getD_some,same,Bool.false_or,beq_iff_eq] at pc
        have ⟨_,ctx,grid',_⟩ := recover seen pc (by omega)
        simp only [card289] at grid'
        have c := renderProgress_proof s ctx.2.2.1 ctx.2.2.2.1.2.1 grid'.2.2
        simp only [bodyRun,pc] at b
        have ⟨k,log,ret⟩ := b
        simp only [← reg]
        refine (c.2 k u log ret).2.2.2.1 r (by omega) (by omega)
      · cases b
        have ne : BitVec.ofNat 5 r ≠ 1 := fun eq ↦ by
          have x := congrArg BitVec.toNat eq
          simp only [BitVec.toNat_ofNat,BitVec.reduceToNat] at x; omega
        simp only [← reg,State.xn,getX_set,ne,↓reduceIte]
      · cases b

theorem epollIdentity {ls ep tm tr s} (seen : Past ls ep tm tr s) : (s.getX 19#5).toNat = ep := by
  have ⟨o,n,start,run'⟩ := seen
  have eq := setupRegister 19 (by omega) (by omega) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) start run'
  refine (congrArg BitVec.toNat eq).trans start.2.2.1

theorem readyWait {ls ep tm tr s} (seen : Past ls ep tm tr s) (pc : s.pc = pcAt 144)
    (free : freeNext tm tr) (reg : s.getX 0 = s.getX 19#5) :
    request s = .epollWait ep E ∧ busy 43000 ls ep tm tr = false := by
  have ⟨o,n,start,run'⟩ := seen
  have ctx := (recover seen pc (by omega)).2.1
  have ⟨x,_,_,_,nr,fd,_,len,d,z,sig,_⟩ :=
    blockAt (start := 137) (n := 7) ctx.2.2.2.2.2 pc (by decide +kernel) (by decide +kernel) waitArgs_proof
  refine ⟨?_,?_⟩
  · have tag : (s.getX 8).toNat = 22 := (congrArg BitVec.toNat nr).trans rfl
    have timeout : (s.getX 3).toNat = 4294967295 := (congrArg BitVec.toNat d).trans rfl
    simp only [request,tag,reg,epollIdentity seen,len,timeout,z,sig,↓reduceIte,and_true]; refine rfl
  · simp only [busy,free.1,free.2,Option.isSome_none,Bool.false_or]
    refine List.any_eq_false.mpr fun f mem ↦ ?_
    have ⟨a,b,c⟩ := (clientDuties_proof ls ep tm o n tr s start run').1 pc f mem
    simp only [a,b,c,Bool.false_or]
    refine fun e ↦ by cases e

theorem addNow {ls ep tm tr s} (seen : Past ls ep tm tr s) (pc : s.pc = pcAt 252)
    (trap : atTrap s) (fresh : newFd tm tr (s.getX 14#5).toNat) (reg : s.getX 0#5 = s.getX 19#5) :
    ∀ r, allowed 43000 exact ls ep tm tr ⟨request s,r⟩ = true := by
  have ⟨_,ctx,_,old,_⟩ := recover seen pc (by omega)
  have ⟨_,arena,_,lit,water,trail⟩ := ctx
  simp only [book252] at old
  have ⟨⟨xs,e,_,size,_⟩,_,tag,room⟩ := old
  have le : (clients ls ep tm tr).length ≤ 43000 := by simp only [e,List.length_cons]; omega
  have ⟨x,_,_,_,_,_,_,arg,_,fd,_⟩ :=
    blockAt (start := 244) (n := 8) trail pc (by decide +kernel) (by decide +kernel) addArgs_proof
  have shape := classifyTrap s trail water arena lit trap
  have nr : (s.getX 8).toNat = 21 := tag
  have a : (s.getX 0).toNat = ep := (congrArg BitVec.toNat reg).trans (epollIdentity seen)
  have b : (s.getX 2).toNat = (s.getX 14#5).toNat := congrArg BitVec.toNat (arg.trans fd.symm)
  have call : request s = .epollAdd ep (s.getX 14#5).toNat := by
    simp only [request,nr] at shape
    simp only [request,nr]
    split at shape <;> first | refine False.elim shape | (simp only [‹_ ∧ _ ∧ _ ∧ _›,and_true,↓reduceIte,a,b])
  refine fun _ ↦ ?_
  simp only [allowed,fresh.1,fresh.2,call,overCap,decide_eq_false (Nat.not_lt.mpr le),Bool.and_false,
    selfNat,Bool.not_false,Bool.and_true,Bool.false_eq_true,↓reduceIte]

theorem overflowNow {ls ep tm tr s} (seen : Past ls ep tm tr s) (pc : s.pc = pcAt 268)
    (fresh : newFd tm tr (s.getX 0#5).toNat) (full : 43000 ≤ (s.getX 24#5).toNat) :
    ∀ r, allowed 43000 exact ls ep tm tr ⟨request s,r⟩ = true := by
  have old := (recover seen pc (by omega)).2.2.2.1
  simp only [book268] at old
  have ⟨⟨xs,e,_,size,_⟩,_,tag⟩ := old
  have over : 43000 < (clients ls ep tm tr).length := by simp only [e,List.length_cons]; omega
  have nr : (s.getX 8).toNat = 57 := tag
  have accepted' := fresh.2
  have hit : overCap 43000 ls ep tm tr (s.getX 0#5).toNat = true := by
    simp only [justAccepted] at accepted'
    simp only [overCap,decide_eq_true over,Bool.and_true]
    cases last : tr.getLast? with
    | none => simp only [last] at accepted'; cases accepted'
    | some ev =>
      cases ev with
      | mk x r =>
        simp only [last] at accepted'
        cases x <;> cases r <;> cases accepted'
        refine selfNat _
  have call : request s = .close (s.getX 0#5).toNat := by simp only [request,nr]; refine rfl
  refine fun _ ↦ ?_
  simp only [allowed,fresh.1,fresh.2,call,hit,selfNat,Bool.and_true,Bool.false_eq_true,↓reduceIte]
