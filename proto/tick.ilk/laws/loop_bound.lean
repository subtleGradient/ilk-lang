
theorem fuelAt {s : State} {i} (pc : s.pc = pcAt i) (hi : i < 324) :
    loopFuel s = rankAt i s := by
  have e : (s.pc.toNat - 0x4000e8)/4 = i := by
    simp only [pc,pcAt,BitVec.toNat_ofNat]; omega
  simp only [loopFuel,e]

theorem fuelDrop {s t} (active : Active grid s) (move : internalStep s t) :
    loopFuel t < loopFuel s := by
  have ⟨ctx,i,r,pc,inv⟩ := active
  have ⟨j,b,q,lt⟩ := descent137to324 i r.1 r.2 s pc ctx inv t move
  simp only [fuelAt pc r.2,fuelAt q b.2]; refine lt

theorem fuelLimit (s : State) (i : Nat) : rankAt i s ≤ 2000000 := by
  simp only [rankAt]
  repeat first | omega | split

theorem advancePure {ep n fs ws o tr s t} (run' : prefixRun ep n fs ws o tr s)
    (move : internalStep s t) : prefixRun ep (n+1) fs ws o tr t := by
  have next := extendRun ep n fs ws o tr s run' [] t ⟨t,.inl ⟨move,rfl,rfl⟩⟩
  simp only [List.append_nil] at next
  refine next

theorem pureLength {ep fs ws o tr} (setup : ready o) :
    ∀ k n s t, prefixRun ep n fs ws o tr s →
      prefixRun ep k (openAfter fs tr) (watchTrace ep ws tr) s [] t →
      k + loopFuel t ≤ loopFuel s
  | 0, _, s, t, _, h => by
    have e : t = s := h.2
    simp only [e,Nat.zero_add,Nat.le_refl]
  | k+1, n, s, t, run', h => by
    have ⟨u,step'⟩ := h
    cases step' with
    | inr os =>
      have ⟨_,_,e,_⟩ := os
      cases e
    | inl cpu =>
      have lt := fuelDrop (startIndex rows137to324 classifyTrap initGrid setup run').2 cpu.1
      have le := pureLength setup k (n+1) u t (advancePure run' cpu.1) cpu.2
      omega

theorem findTrap {ep fs ws o tr} (setup : ready o) :
    ∀ b n s, prefixRun ep n fs ws o tr s → loopFuel s < b →
      ∃ k t, k ≤ loopFuel s ∧ prefixRun ep k (openAfter fs tr) (watchTrace ep ws tr) s [] t ∧ atTrap t := by
  refine Nat.rec ?_ ?_
  · refine fun _ _ _ lt ↦ False.elim (Nat.not_lt_zero _ lt)
  · refine fun b ih n s run' lt ↦ ?_
    refine (Decidable.em (fetch loopEnv s.pc = some 0xd4000001)).elim
      (fun trap ↦ ⟨0,s,Nat.zero_le _,⟨rfl,rfl⟩,trap⟩) (fun ne ↦ ?_)
    have ⟨u,move⟩ := pureNext setup run' ne
    have drop := fuelDrop (startIndex rows137to324 classifyTrap initGrid setup run').2 move
    have ⟨k,t,le,path,trap⟩ := ih (n+1) u (advancePure run' move) (by omega)
    refine ⟨k+1,t,by omega,⟨u,.inl ⟨move,path⟩⟩,trap⟩

theorem trapBound_proof : trapBound := by
  refine fun ep n fs ws o tr s setup run' ↦ ⟨fuelLimit s _,
    fun _ move ↦ fuelDrop (startIndex rows137to324 classifyTrap initGrid setup run').2 move,
    fun k t ↦ pureLength setup k n s t run',findTrap setup _ n s run' (Nat.lt_succ_self _)⟩
