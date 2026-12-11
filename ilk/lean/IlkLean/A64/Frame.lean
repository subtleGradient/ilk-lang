-- What a run leaves alone. Lemmas only; core Lean only; nothing here is trusted.
--
--   * memory (bridge 2 of the model's notes): a byte that no reported store touches is unchanged by a run;
--   * registers: an X or V register that no instruction of the cell names as a destination is unchanged by a run.
--     `Inst.xDest` and `Inst.vDest` list the destination fields; `exec_x` and `exec_v` prove that nothing else is
--     written, so the lists are checked, not trusted;
--   * `touches_range`: the bytes of an access that does not wrap, as a range of natural-number addresses.
import IlkLean.A64.Sym

namespace IlkLean.A64

theorem write8_other (m : Mem) (a b : BitVec 64) (v : BitVec 8) (h : b ≠ a) : write8 m a v b = m b := by
  simp only [write8, h, ↓reduceIte]

-- A 32-bit store changes only its own four bytes.
theorem write32_other (m : Mem) (addr a : BitVec 64) (w : BitVec 32) (h : 4 ≤ (a - addr).toNat) :
    write32 m addr w a = m a := by
  have ha := a.isLt
  have hb := addr.isLt
  simp only [BitVec.toNat_sub] at h
  have ne : ∀ k : Nat, k < 4 → a ≠ addr + BitVec.ofNat 64 k := by
    intro k hk e
    have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_add, BitVec.toNat_ofNat] at e'
    omega
  have n0 : a ≠ addr := fun e => ne 0 (by omega) (by rw [e]; exact (BitVec.add_zero addr).symm)
  have n1 : a ≠ addr + 1 := ne 1 (by omega)
  have n2 : a ≠ addr + 2 := ne 2 (by omega)
  have n3 : a ≠ addr + 3 := ne 3 (by omega)
  simp only [write32, write8, n0, n1, n2, n3, ↓reduceIte]

-- An instruction changes only the bytes of the store it reports.
theorem exec_mem {i : Inst} {s s' : State} {acc : Option Access} (h : exec i s = .ok (s', acc)) (a : BitVec 64)
    (ha : ∀ ac, acc = some ac → ac.store = true → ¬ ac.touches a) : s'.mem a = s.mem a := by
  cases i with
  | strW rm sc rn rt =>
    rw [exec_strW] at h
    by_cases hm : spMisaligned s rn = true
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      have hn := ha _ rfl rfl
      simp only [Access.touches] at hn
      simp only [mem_next, mem_setMem]
      exact write32_other _ _ _ _ (by omega)
  | st1Post4s rn rt =>
    rw [exec_st1Post4s] at h
    by_cases hm : spMisaligned s rn = true
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      have hn := ha _ rfl rfl
      simp only [Access.touches, BitVec.toNat_sub] at hn
      have h1 := a.isLt
      have h2 := (s.getXSP rn).isLt
      simp only [mem_next, mem_setXSP, mem_setMem]
      rw [write32_other, write32_other, write32_other, write32_other]
      all_goals simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
      all_goals omega
  | _ =>
    simp only [exec, pureStep, loadStep] at h
    (repeat (split at h)) <;> first
      | (cases h; exact rfl)
      | (cases h; simp only [mem_setX, mem_setXSP, setW_eq, mem_setV, mem_next]; done)
      | cases h

/-! ## Registers: the destination fields -/

-- The register fields an instruction may write as an X register. Number 31 there means SP, or nothing at all.
def Inst.xDest : Inst → List (BitVec 5)
  | .addImm _ _ _ rd => [rd]
  | .subsImmW _ _ _ rd => [rd]
  | .ubfm _ _ _ rd => [rd]
  | .andImm _ _ _ _ rd => [rd]
  | .addExt _ _ _ rd => [rd]
  | .subExt _ _ _ rd => [rd]
  | .addShift _ _ _ rd => [rd]
  | .subsShift _ _ _ rd => [rd]
  | .orrShift _ _ _ rd => [rd]
  | .movz _ _ _ rd => [rd]
  | .movnW _ _ rd => [rd]
  | .madd _ _ _ rd => [rd]
  | .csinvW _ _ _ rd => [rd]
  | .ldrW _ _ _ rt => [rt]
  | .ld1Post4s rn _ => [rn]
  | .st1Post4s rn _ => [rn]
  | _ => []

-- The register fields an instruction may write as a V register.
def Inst.vDest : Inst → List (BitVec 5)
  | .dup4s _ rd => [rd]
  | .movi4s _ _ rd => [rd]
  | .insS _ _ rd => [rd]
  | .orrV _ _ rd => [rd]
  | .andV _ _ rd => [rd]
  | .bicV _ _ rd => [rd]
  | .ld1Post4s _ rt => [rt]
  | .cmeqZ4s _ rd => [rd]
  | .cmgeZ4s _ rd => [rd]
  | .cmeq4s _ _ rd => [rd]
  | .cmge4s _ _ rd => [rd]
  | .sub4s _ _ rd => [rd]
  | .add4s _ _ rd => [rd]
  | .abs4s _ rd => [rd]
  | _ => []

theorem exec_x {i : Inst} {s s' : State} {acc : Option Access} (h : exec i s = .ok (s', acc)) (r : Fin 31)
    (hr : ∀ d, d ∈ i.xDest → d.toNat ≠ r.val) : s'.x r = s.x r := by
  cases i <;> simp only [exec, pureStep, loadStep, storeStep] at h <;> (repeat (split at h)) <;> first
    | (cases h; exact rfl)
    | (cases h
       simp only [x_setX, x_setXSP, setW_eq, x_setV, State.next]
       split
       · exact absurd (Eq.symm ‹_ = _›) (hr _ (List.mem_singleton.mpr rfl))
       · exact rfl)
    | cases h

theorem exec_v {i : Inst} {s s' : State} {acc : Option Access} (h : exec i s = .ok (s', acc)) (r : BitVec 5)
    (hr : ∀ d, d ∈ i.vDest → d ≠ r) : s'.v r = s.v r := by
  cases i <;> simp only [exec, pureStep, loadStep, storeStep] at h <;> (repeat (split at h)) <;> first
    | (cases h; exact rfl)
    | (cases h
       simp only [v_setX, v_setXSP, setW_eq, v_setV, State.next]
       split
       · exact absurd (Eq.symm ‹_ = _›) (hr _ (List.mem_singleton.mpr rfl))
       · exact rfl)
    | (cases h; simp only [v_setX, v_setXSP, setW_eq, State.next]; done)
    | cases h

/-! ## Whole runs -/

-- Bridge (2): a byte that no reported store touches is the same after a run as before it.
theorem run_mem {env : Env} (a : BitVec 64) : ∀ (n : Nat) (s s' : State) (log : List Access),
    run env n s = .ok (s', log) → (∀ ac, ac ∈ log → ac.store = true → ¬ ac.touches a) → s'.mem a = s.mem a := by
  intro n
  induction n with
  | zero =>
    intro s s' log h _
    cases h
    exact rfl
  | succ n ih =>
    intro s s' log h hl
    have ⟨s₁, acc, l, hs, hr, e⟩ := run_succ_ok.mp h
    have ⟨w, _, he⟩ := step_ok hs
    cases e
    have h₁ : s₁.mem a = s.mem a := by
      refine exec_mem he a (fun ac hac => ?_)
      cases hac
      exact hl ac List.mem_cons_self
    have h₂ : s'.mem a = s₁.mem a := by
      refine ih s₁ s' l hr (fun ac hac => ?_)
      cases acc with
      | none => exact hl ac hac
      | some x => exact hl ac (List.mem_cons_of_mem x hac)
    rw [h₂, h₁]

-- A fetched word is one of the cell's words.
theorem fetch_mem {env : Env} {pc : BitVec 64} {w : BitVec 32} (h : fetch env pc = some w) : w ∈ env.code := by
  simp only [fetch] at h
  by_cases hm : (pc - env.base).toNat % 4 = 0
  · simp only [hm, ↓reduceIte] at h
    exact List.mem_of_getElem? h
  · simp only [hm, ↓reduceIte] at h
    cases h

-- An X register that no instruction of the cell has as a destination is the same after a run as before it.
theorem run_x {env : Env} (r : Fin 31) (hc : ∀ i, i ∈ env.code.map decode → ∀ d, d ∈ i.xDest → d.toNat ≠ r.val) :
    ∀ (n : Nat) (s s' : State) (log : List Access), run env n s = .ok (s', log) → s'.x r = s.x r := by
  intro n
  induction n with
  | zero =>
    intro s s' log h
    cases h
    exact rfl
  | succ n ih =>
    intro s s' log h
    have ⟨s₁, acc, l, hs, hr, _⟩ := run_succ_ok.mp h
    have ⟨w, hw, he⟩ := step_ok hs
    rw [ih s₁ s' l hr]
    exact exec_x he r (hc _ (List.mem_map_of_mem (fetch_mem hw)))

-- The same for a V register.
theorem run_v {env : Env} (r : BitVec 5) (hc : ∀ i, i ∈ env.code.map decode → ∀ d, d ∈ i.vDest → d ≠ r) :
    ∀ (n : Nat) (s s' : State) (log : List Access), run env n s = .ok (s', log) → s'.v r = s.v r := by
  intro n
  induction n with
  | zero =>
    intro s s' log h
    cases h
    exact rfl
  | succ n ih =>
    intro s s' log h
    have ⟨s₁, acc, l, hs, hr, _⟩ := run_succ_ok.mp h
    have ⟨w, hw, he⟩ := step_ok hs
    rw [ih s₁ s' l hr]
    exact exec_v he r (hc _ (List.mem_map_of_mem (fetch_mem hw)))

-- The two checks as computations over a decoded cell, for `decide`.
def keepsX (is : List Inst) (r : Nat) : Bool :=
  is.all (fun i => i.xDest.all (fun d => d.toNat != r))

def keepsV (is : List Inst) (r : BitVec 5) : Bool :=
  is.all (fun i => i.vDest.all (fun d => d != r))

theorem run_keepsX {env : Env} {r : Nat} (hr : r < 31) (hk : keepsX (env.code.map decode) r = true) {n : Nat}
    {s s' : State} {log : List Access} (h : run env n s = .ok (s', log)) : s'.x ⟨r, hr⟩ = s.x ⟨r, hr⟩ := by
  refine run_x ⟨r, hr⟩ (fun i hi d hd => ?_) n s s' log h
  simp only [keepsX, List.all_eq_true, bne_iff_ne, ne_eq] at hk
  exact hk i hi d hd

theorem run_keepsV {env : Env} {r : BitVec 5} (hk : keepsV (env.code.map decode) r = true) {n : Nat}
    {s s' : State} {log : List Access} (h : run env n s = .ok (s', log)) : s'.v r = s.v r := by
  refine run_v r (fun i hi d hd => ?_) n s s' log h
  simp only [keepsV, List.all_eq_true, bne_iff_ne, ne_eq] at hk
  exact hk i hi d hd

/-! ## The law's views (State.lean), in the terms above -/

theorem xn_eq (s : State) (r : Nat) (hr : r < 31) : s.xn r = s.x ⟨r, hr⟩ := by
  have e : (BitVec.ofNat 5 r).toNat = r := by
    simp only [BitVec.toNat_ofNat]
    omega
  have hlt : (BitVec.ofNat 5 r).toNat < 31 := by omega
  simp only [State.xn, State.getX, hlt, ↓reduceDIte]
  exact congrArg s.x (Fin.ext e)

theorem getX_eq_xn (s : State) (r : Nat) : s.getX (BitVec.ofNat 5 r) = s.xn r := rfl

theorem byteAt_eq (s : State) (a : Nat) (h : a < 2 ^ 64) : s.byteAt a = s.mem (BitVec.ofNat 64 a) := by
  simp only [State.byteAt, h, ↓reduceIte]

-- The bytes of an access that does not wrap past 2^64 are the addresses from its start up to its length.
theorem touches_range {acc : Access} {a : Nat} (ha : a < 2 ^ 64) (hw : acc.addr.toNat + acc.bytes ≤ 2 ^ 64)
    (h : acc.touches (BitVec.ofNat 64 a)) : acc.addr.toNat ≤ a ∧ a < acc.addr.toNat + acc.bytes := by
  have hb := acc.addr.isLt
  simp only [Access.touches, BitVec.toNat_sub, BitVec.toNat_ofNat] at h
  -- one inequality per `omega`: given a conjunction as its goal it reaches for Classical.choice (Lean 4.34)
  exact ⟨by omega, by omega⟩

end IlkLean.A64
