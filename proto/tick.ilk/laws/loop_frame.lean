
theorem bodyMapped {s i j code Q d}
    (pc : State.pc s = pcAt i) (target : pcAt i + d = pcAt j)
    (done : completes s i j code Q) : bodyFootprint s d code := by
  refine fun k t log ret ↦ ?_
  have next : s.pc + 4 = pcAt (i+1) := by
    simp only [pc,pcAt,show 0x4000e8 + 4*(i+1) = 0x4000e8 + 4*i + 4 from by omega]
    simp only [BitVec.ofNat_add]
    refine rfl
  have base := (congrArg (fun p ↦ p+d) pc).trans target
  simp only [base,next] at ret
  refine (done.2 k t log ret).1

theorem frameBody {s d code t} (map' : bodyFootprint s d code) (body : bodyRun s t d code) :
    arenaFrame s t := by
  have ⟨k,log,ret⟩ := body
  have m := map' k t log ret
  refine fun a outside ↦ run_mem a k ((s.setX 30 (s.pc+4)).setPC (s.pc+d)) t log ret.2.1 ?_
  refine fun ac mem st hit ↦ outside (m.2 _ ⟨a.isLt,ac,mem,st,?_⟩)
  simp only [BitVec.ofNat_toNat,BitVec.setWidth_eq]; refine hit

theorem frameSvc {s t fs ws ev} (shape : osShape (s.getX 1).toNat (request s))
    (os : svc fs ws s ev t) : arenaFrame s t := by
  have k := os.2.2.1
  refine fun a outside ↦ ?_
  have far : a.toNat < 268435456 ∨ 269496320 ≤ a.toNat := by
    refine (Decidable.em (a.toNat < 268435456)).elim Or.inl (fun ge ↦ .inr ?_)
    refine Nat.le_of_not_lt (fun lt ↦ outside ⟨Nat.le_of_not_lt ge,lt⟩)
  cases c : request s <;> cases r : ev.ret <;>
    simp only [kernelReply,c,r,kernelStep,osShape,Bool.and_eq_true,decide_eq_true_eq] at k shape <;> first
    | refine False.elim shape
    | refine False.elim k.2
    | refine False.elim (Bool.false_ne_true k.1)
    | refine congrFun k.2 _
    | refine congrFun k.2.2.2 _
    | refine congrFun k.2.2 _
    | refine k.2.2.2.1 _ (by omega)
    | refine k.2.1 _ (by omega)
    | refine k.2.2.1 _ (by omega)

theorem frameCPU {s t a} (step' : IlkLean.A64.step loopEnv s = .ok (t,a))
    (safe : ∀ u ac, IlkLean.A64.step loopEnv s = .ok (u,some ac) →
      ∀ i, i < ac.bytes → writable (ac.addr.toNat+i)) : arenaFrame s t := by
  have ⟨_,_,ex⟩ := step_ok step'
  refine fun p outside ↦ exec_mem ex p (fun ac eq _ hit ↦ ?_)
  cases eq
  have addr := safe t ac step' _ hit
  have bound := safe t ac step' 0 (Nat.lt_of_le_of_lt (Nat.zero_le _) hit)
  have lo := ac.addr.isLt
  have hi := p.isLt
  simp only [writable,BitVec.toNat_sub] at addr bound
  refine outside ⟨by omega,by omega⟩

theorem localMap {ls ep tm tr s} (seen : Past ls ep tm tr s) : localFootprint s := by
  have ⟨o,n,start,run'⟩ := seen
  have setup := start.1.1.1
  have ⟨entry,zero,table,arena,sp,_⟩ := setup
  have access := indexedAccess_proof ep n _ _ o tr s setup run'
  have ⟨_,⟨_,base,_,lit,water,trail⟩,_⟩ := startIndex rows137to324 classifyTrap initGrid setup run'
  have calls : ∀ w, fetch loopEnv s.pc = some w → externalWord w = true → externalFootprint s w := by
    refine fun w f ext ↦ ?_
    have sites := externalSite f ext
    refine sites.elim (fun pc ↦ ?_) (fun a ↦ a.elim (fun pc ↦ ?_) (fun b ↦ b.elim (fun pc ↦ ?_) (fun pc ↦ ?_)))
    · have ⟨_,_,_,_,_,_,done⟩ := reachableParse_proof ep n _ _ o tr s setup run' pc
      have eq : w = 0x94000090 := Option.some.inj (f.symm.trans (by simp only [pc]; decide +kernel))
      cases eq
      refine bodyMapped pc rfl done
    · have done := (reachableCount_proof ep n _ _ o tr s entry zero table arena sp run' pc).2.2
      have eq : w = 0x9400009d := Option.some.inj (f.symm.trans (by simp only [pc]; decide +kernel))
      cases eq
      refine bodyMapped pc rfl done
    · have eq : w = 0xf9420b61 := Option.some.inj (f.symm.trans (by simp only [pc]; decide +kernel))
      cases eq
      refine (secondsAccess_proof ep n _ _ o tr s arena run' pc).1
    · have done := (reachableRender_proof ep n _ _ o tr s setup run' pc).2
      have eq : w = 0x9400006f := Option.some.inj (f.symm.trans (by simp only [pc]; decide +kernel))
      cases eq
      refine bodyMapped pc rfl done
  refine ⟨access.2.2,calls,kernelBuffers_proof ep n _ _ o tr s entry arena run',?_,
    fun _ _ _ _ os ↦ frameSvc (classifyTrap s trail water base lit os.1) os⟩
  refine fun t inner ↦ ?_
  cases inner with
  | inl cpu =>
    have ⟨_,st⟩ := cpu
    refine frameCPU st access.2.2
  | inr other =>
    have ⟨w,f,b⟩ := other
    simp only [boundary] at b
    split at b
    · refine frameBody (calls _ f rfl) b
    · refine frameBody (calls _ f rfl) b
    · refine frameBody (calls _ f rfl) b
    · cases b; refine fun _ _ ↦ rfl
    · cases b

theorem loopFootprint_proof : loopFootprint := by
  refine fun ls ep tm o n tr t start run' ↦ ⟨localMap ⟨o,n,start,run'⟩,?_⟩
  refine inductPast (P := fun _ s ↦ arenaFrame o s) start ?_ n 0 [] o tr t ⟨rfl,rfl⟩ (fun _ _ ↦ rfl) run'
  refine fun h s seen prev more u one a outside ↦ Eq.trans ?_ (prev a outside)
  have ⟨_,_,_,cpu,os⟩ := localMap seen
  have ⟨z,move⟩ := one
  cases move with
  | inl inner =>
    have ⟨st,_,e⟩ := inner
    cases e
    refine cpu _ st a outside
  | inr external =>
    have ⟨_,_,_,svc',_,e⟩ := external
    cases e
    refine os _ _ _ _ svc' a outside
