
-- Bind external opcodes to their sites using the fetched words. This is
-- needed even for progress: a second BL with the same displacement would
-- not have the same target or the same argument proof.
def boundaryIndex (i : Nat) : Bool :=
  let p := loopEnv.base + BitVec.ofNat 64 (4*i)
  let w := (fetch loopEnv p).getD 0
  !externalWord w || (p == pcAt 183 || p == pcAt 284 || p == pcAt 286 || p == pcAt 289)

theorem externalSite {s : State} {w} (f : fetch loopEnv s.pc = some w) (ext : externalWord w = true) :
    s.pc = pcAt 183 ∨ s.pc = pcAt 284 ∨ s.pc = pcAt 286 ∨ s.pc = pcAt 289 := by
  have all : (List.range loopEnv.code.length).all boundaryIndex = true := by decide +kernel
  have ⟨i,mem,eq⟩ := fetchIndex f
  have h := List.all_eq_true.mp all i mem
  simp only [boundaryIndex,eq,f,Option.getD_some,ext,Bool.not_true,Bool.false_or,Bool.or_eq_true,beq_iff_eq] at h
  refine h.elim (fun a ↦ a.elim (fun b ↦ b.elim Or.inl (fun x ↦ .inr (.inl x)))
    (fun x ↦ .inr (.inr (.inl x)))) (fun x ↦ .inr (.inr (.inr x)))

theorem completesStep {s i j code Q} (pc : State.pc s = pcAt i)
    (done : completes s i j code Q) : ∃ t, internalStep s t := by
  have ⟨_,t,_,_,move⟩ := done.1
  have same : s.setPC (pcAt i) = s := by simp only [← pc]; refine rfl
  simp only [same] at move
  refine ⟨t,move⟩

theorem pureNext {ep n fs ws o tr s} (setup : ready o) (run' : prefixRun ep n fs ws o tr s)
    (ne : ¬ atTrap s) : ∃ t, internalStep s t := by
  have reach := (projectPrefix ep n fs ws o tr s 0 setup.1 run').2
  have either := controlProgress_proof _ s reach
  refine either.elim (fun cpu ↦ ?_) (fun other ↦ other.elim (fun trap ↦ False.elim (ne trap)) ?_)
  · have ⟨t,a,h⟩ := cpu
    refine ⟨t,.inl ⟨a,h⟩⟩
  refine fun ext ↦ ?_
  have ⟨w,f,ok⟩ := ext
  have ⟨start,zero,table,arena,sp,_⟩ := setup
  refine (externalSite f ok).elim (fun pc ↦ ?_) (fun a ↦ a.elim (fun pc ↦ ?_)
    (fun b ↦ b.elim (fun pc ↦ ?_) (fun pc ↦ ?_)))
  · have ⟨_,_,_,_,_,_,done⟩ := reachableParse_proof ep n fs ws o tr s setup run' pc
    refine completesStep pc done
  · refine completesStep pc (reachableCount_proof ep n fs ws o tr s start zero table arena sp run' pc).2.2
  · have ⟨t,h,_⟩ := (secondsAccess_proof ep n fs ws o tr s arena run' pc).2
    refine ⟨t,h⟩
  · refine completesStep pc (reachableRender_proof ep n fs ws o tr s setup run' pc).2

-- Zero seconds with a zero timespec witnesses K-clock consistency. EINTR
-- witnesses the other result relations. Neither choice restricts the run.
def clockZero (m : Mem) : Mem := fun a =>
  if 268436495 < a.toNat ∧ a.toNat < 268436512 then 0 else m a

theorem possibleReply (fs ws : List Nat) (s : State) (shape : osShape (s.getX 1).toNat (request s)) :
    ∃ r m, kernelReply fs ws s r m := by
  cases c : request s with
  | clockGettime =>
    simp only [c,osShape] at shape
    refine ⟨.time 0,clockZero s.mem,?_⟩
    simp only [kernelReply,c,shape]
    refine ⟨rfl,by decide +kernel,fun a outside ↦ ?_,?_⟩
    · refine if_neg (by omega)
    · simp only [read32,clockZero,BitVec.reduceAdd,BitVec.reduceToNat,BitVec.reduceOfNat,
        Nat.reduceAdd,Nat.reduceLT,and_self,↓reduceIte]
      refine rfl
  | other nr => simp only [c,osShape] at shape
  | _ =>
    refine ⟨.err 4,s.mem,?_⟩
    simp only [kernelReply,c]
    refine ⟨rfl,by omega,by omega,True.intro⟩

theorem resumeOne {s fs ws} (ep : Nat) (trap : atTrap s) (r m) (ok : kernelReply fs ws s r m) :
    prefixRun ep 1 fs ws s [⟨request s,r⟩] (resume s (resultX r) m) :=
  ⟨_,.inr ⟨⟨request s,r⟩,[],rfl,⟨trap,rfl,ok,rfl⟩,rfl,rfl⟩⟩

theorem loopProgress_proof : loopProgress := by
  refine fun ep n fs ws o tr s setup run' ↦ ?_
  have ⟨start,zero,_,base,_⟩ := setup
  have ⟨_,⟨_,arena,_,lit,water,trail⟩,_⟩ := startIndex rows137to324 classifyTrap initGrid setup run'
  have os : atTrap s → userBuffers s ∧ (∀ nr, request s ≠ .other nr) ∧
      canResume ep (openAfter fs tr) (watchTrace ep ws tr) s := by
    refine fun trap ↦ ⟨kernelBuffers_proof ep n fs ws o tr s start base run' trap,
      (replyFrame_proof ep n fs ws o tr s start zero base run' lit trap).1,
      possibleReply _ _ s (classifyTrap s trail water arena lit trap),resumeOne ep trap⟩
  refine ⟨os,pureNext setup run',?_⟩
  have step' : ∃ more u, prefixRun ep 1 (openAfter fs tr) (watchTrace ep ws tr) s more u := by
    refine (Decidable.em (fetch loopEnv s.pc = some 0xd4000001)).elim (fun trap ↦ ?_) (fun ne ↦ ?_)
    · have ⟨r,m,ok⟩ := (os trap).2.2.1
      refine ⟨_,_,resumeOne ep trap r m ok⟩
    · have ⟨u,move⟩ := pureNext setup run' ne
      refine ⟨[],u,u,.inl ⟨move,rfl,rfl⟩⟩
  have ⟨more,u,one⟩ := step'
  refine ⟨more,u,one,extendRun ep n fs ws o tr s run' more u one⟩
