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
    refine fun k hk e ↦ ?_
    have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_add, BitVec.toNat_ofNat] at e'
    omega
  have n0 : a ≠ addr := fun e ↦ ne 0 (by omega) (by simp only [e]; refine (BitVec.add_zero addr).symm)
  have n1 : a ≠ addr + 1 := ne 1 (by omega)
  have n2 : a ≠ addr + 2 := ne 2 (by omega)
  have n3 : a ≠ addr + 3 := ne 3 (by omega)
  simp only [write32, write8, n0, n1, n2, n3, ↓reduceIte]

-- ST1's sixteen bytes from one register change only themselves.
theorem store4_other (m : Mem) (addr a : BitVec 64) (v : BitVec 128) (h : 16 ≤ (a - addr).toNat) :
    store4 m addr v a = m a := by
  have h1 := a.isLt
  have h2 := addr.isLt
  simp only [BitVec.toNat_sub] at h
  have d0 : 4 ≤ (a - addr).toNat := by
    simp only [BitVec.toNat_sub]
    omega
  have d4 : 4 ≤ (a - (addr + 4)).toNat := by
    simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
    omega
  have d8 : 4 ≤ (a - (addr + 8)).toNat := by
    simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
    omega
  have d12 : 4 ≤ (a - (addr + 12)).toNat := by
    simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
    omega
  simp only [store4, write32_other _ _ _ _ d12, write32_other _ _ _ _ d8, write32_other _ _ _ _ d4,
    write32_other _ _ _ _ d0]

-- An instruction changes only the bytes of the store it reports.
theorem exec_mem {i : Inst} {s s' : State} {acc : Option Access} (h : exec i s = .ok (s', acc)) (a : BitVec 64)
    (ha : ∀ ac, acc = some ac → ac.store = true → ¬ ac.touches a) : s'.mem a = s.mem a := by
  cases i with
  | strW rm sc rn rt =>
    simp only [exec_strW] at h
    refine (Decidable.em (spMisaligned s rn = true)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      have hn := ha _ rfl rfl
      simp only [Access.touches] at hn
      simp only [mem_next, mem_setMem]
      refine write32_other _ _ _ _ (by omega)
  | st1Post4s rn rt =>
    simp only [exec_st1Post4s] at h
    refine (Decidable.em (spMisaligned s rn = true)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      have hn := ha _ rfl rfl
      simp only [Access.touches, BitVec.toNat_sub] at hn
      have h1 := a.isLt
      have h2 := (s.getXSP rn).isLt
      simp only [mem_next, mem_setXSP, mem_setMem, store4]
      have d0 : 4 ≤ (a - s.getXSP rn).toNat := by
        simp only [BitVec.toNat_sub]
        omega
      have d4 : 4 ≤ (a - (s.getXSP rn + 4)).toNat := by
        simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
        omega
      have d8 : 4 ≤ (a - (s.getXSP rn + 8)).toNat := by
        simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
        omega
      have d12 : 4 ≤ (a - (s.getXSP rn + 12)).toNat := by
        simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
        omega
      simp only [write32_other _ _ _ _ d12, write32_other _ _ _ _ d8, write32_other _ _ _ _ d4,
        write32_other _ _ _ _ d0]
  | strb rm rn rt =>
    simp only [exec_strb] at h
    refine (Decidable.em (spMisaligned s rn = true)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      have hn := ha _ rfl rfl
      simp only [mem_next, mem_setMem]
      refine write8_other _ _ _ _ (fun e ↦ hn ?_)
      cases e
      have hb := (s.getXSP rn + s.getX rm).isLt
      simp only [Access.touches, BitVec.toNat_sub]
      omega
  | st1FourPost4s rn rt =>
    simp only [exec_st1FourPost4s] at h
    refine (Decidable.em (spMisaligned s rn = true)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      have hn := ha _ rfl rfl
      simp only [Access.touches, BitVec.toNat_sub] at hn
      have h1 := a.isLt
      have h2 := (s.getXSP rn).isLt
      simp only [mem_next, mem_setXSP, mem_setMem]
      have e0 : 16 ≤ (a - s.getXSP rn).toNat := by
        simp only [BitVec.toNat_sub]
        omega
      have e16 : 16 ≤ (a - (s.getXSP rn + 16)).toNat := by
        simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
        omega
      have e32 : 16 ≤ (a - (s.getXSP rn + 32)).toNat := by
        simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
        omega
      have e48 : 16 ≤ (a - (s.getXSP rn + 48)).toNat := by
        simp only [BitVec.toNat_sub, BitVec.toNat_add, BitVec.reduceToNat]
        omega
      simp only [store4_other _ _ _ _ e48, store4_other _ _ _ _ e32, store4_other _ _ _ _ e16,
        store4_other _ _ _ _ e0]
  | _ =>
    simp only [exec, pureStep, loadStep] at h
    (repeat (split at h)) <;> first
      | (cases h; refine rfl)
      | (cases h; simp only [mem_setX, mem_setXSP, setW_eq, mem_setV, mem_next])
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
  | .adr _ _ rd => [rd]
  | .udiv _ _ rd => [rd]
  | .msub _ _ _ rd => [rd]
  | .ldrb _ _ rt => [rt]
  | .ld1Post4s rn _ => [rn]
  | .st1Post4s rn _ => [rn]
  | .ld1FourPost4s rn _ => [rn]
  | .st1FourPost4s rn _ => [rn]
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
  | .fmul4s _ _ rd => [rd]
  | .ld1Four4s _ rt => [rt, rt + 1, rt + 2, rt + 3]
  | .ld1FourPost4s _ rt => [rt, rt + 1, rt + 2, rt + 3]
  | _ => []

theorem exec_x {i : Inst} {s s' : State} {acc : Option Access} (h : exec i s = .ok (s', acc)) (r : Fin 31)
    (hr : ∀ d, d ∈ i.xDest → d.toNat ≠ r.val) : s'.x r = s.x r := by
  cases i <;> simp only [exec, pureStep, loadStep, storeStep] at h <;> (repeat (split at h)) <;> first
    | (cases h; refine rfl)
    | (cases h
       simp only [x_setX, x_setXSP, setW_eq, x_setV, State.next]
       split
       · refine absurd (Eq.symm ‹_ = _›) (hr _ (List.mem_singleton.mpr rfl))
       · refine rfl)
    | cases h

theorem exec_v {i : Inst} {s s' : State} {acc : Option Access} (h : exec i s = .ok (s', acc)) (r : BitVec 5)
    (hr : ∀ d, d ∈ i.vDest → d ≠ r) : s'.v r = s.v r := by
  cases i with
  | ld1Four4s rn rt =>
    have n0 : ¬ r = rt := fun e ↦ hr rt List.mem_cons_self e.symm
    have n1 : ¬ r = rt + 1 := fun e ↦ hr (rt + 1) (List.mem_cons_of_mem _ List.mem_cons_self) e.symm
    have n2 : ¬ r = rt + 2 :=
      fun e ↦ hr (rt + 2) (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self)) e.symm
    have n3 : ¬ r = rt + 3 := fun e ↦ hr (rt + 3)
      (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self))) e.symm
    simp only [exec_ld1Four4s] at h
    refine (Decidable.em (spMisaligned s rn = true)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      simp only [v_next, v_setV, n0, n1, n2, n3, ↓reduceIte]
  | ld1FourPost4s rn rt =>
    have n0 : ¬ r = rt := fun e ↦ hr rt List.mem_cons_self e.symm
    have n1 : ¬ r = rt + 1 := fun e ↦ hr (rt + 1) (List.mem_cons_of_mem _ List.mem_cons_self) e.symm
    have n2 : ¬ r = rt + 2 :=
      fun e ↦ hr (rt + 2) (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self)) e.symm
    have n3 : ¬ r = rt + 3 := fun e ↦ hr (rt + 3)
      (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self))) e.symm
    simp only [exec_ld1FourPost4s] at h
    refine (Decidable.em (spMisaligned s rn = true)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · simp only [hm, ↓reduceIte] at h
      cases h
    · simp only [hm] at h
      cases h
      simp only [v_next, v_setXSP, v_setV, n0, n1, n2, n3, ↓reduceIte]
  | _ =>
    simp only [exec, pureStep, loadStep, storeStep] at h
    (repeat (split at h)) <;> first
      | (cases h; refine rfl)
      | (cases h
         simp only [v_setX, v_setXSP, setW_eq, v_setV, State.next]
         split
         · refine absurd (Eq.symm ‹_ = _›) (hr _ (List.mem_singleton.mpr rfl))
         · refine rfl)
      | (cases h; simp only [v_setX, v_setXSP, setW_eq, State.next])
      | cases h

-- No admitted instruction writes FPCR: after any instruction that does not fault it is what it was.
theorem exec_fpcr {i : Inst} {s s' : State} {acc : Option Access} (h : exec i s = .ok (s', acc)) :
    s'.fpcr = s.fpcr := by
  cases i <;> simp only [exec, pureStep, loadStep, storeStep] at h <;> (repeat (split at h)) <;> first
    | (cases h; refine rfl)
    | (cases h; simp only [fpcr_setX, fpcr_setXSP, setW_eq, fpcr_setV, fpcr_next, State.next])
    | cases h

/-! ## Whole runs -/

-- Bridge (2): a byte that no reported store touches is the same after a run as before it.
theorem run_mem {env : Env} (a : BitVec 64) : ∀ (n : Nat) (s s' : State) (log : List Access),
    run env n s = .ok (s', log) → (∀ ac, ac ∈ log → ac.store = true → ¬ ac.touches a) → s'.mem a = s.mem a
  | 0, s, s', log, h, _ => by
    cases h
    refine rfl
  | n + 1, s, s', log, h, hl => by
    have ⟨s₁, acc, l, hs, hr, e⟩ := run_succ_ok.mp h
    have ⟨w, _, he⟩ := step_ok hs
    cases e
    have h₁ : s₁.mem a = s.mem a := by
      refine exec_mem he a (fun ac hac ↦ ?_)
      cases hac
      refine hl ac List.mem_cons_self
    have h₂ : s'.mem a = s₁.mem a := by
      refine run_mem a n s₁ s' l hr (fun ac hac ↦ ?_)
      cases acc with
      | none => refine hl ac hac
      | some x => refine hl ac (List.mem_cons_of_mem x hac)
    simp only [h₂, h₁]

-- A fetched word is one of the cell's words.
theorem fetch_mem {env : Env} {pc : BitVec 64} {w : BitVec 32} (h : fetch env pc = some w) : w ∈ env.code := by
  simp only [fetch] at h
  refine (Decidable.em ((pc - env.base).toNat % 4 = 0)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
  · simp only [hm, ↓reduceIte] at h
    refine List.mem_of_getElem? h
  · simp only [hm, ↓reduceIte] at h
    cases h

-- An X register that no instruction of the cell has as a destination is the same after a run as before it.
theorem run_x {env : Env} (r : Fin 31) (hc : ∀ i, i ∈ env.code.map decode → ∀ d, d ∈ i.xDest → d.toNat ≠ r.val) :
    ∀ (n : Nat) (s s' : State) (log : List Access), run env n s = .ok (s', log) → s'.x r = s.x r
  | 0, s, s', log, h => by
    cases h
    refine rfl
  | n + 1, s, s', log, h => by
    have ⟨s₁, acc, l, hs, hr, _⟩ := run_succ_ok.mp h
    have ⟨w, hw, he⟩ := step_ok hs
    simp only [run_x r hc n s₁ s' l hr]
    refine exec_x he r (hc _ (List.mem_map_of_mem (fetch_mem hw)))

-- The same for a V register.
theorem run_v {env : Env} (r : BitVec 5) (hc : ∀ i, i ∈ env.code.map decode → ∀ d, d ∈ i.vDest → d ≠ r) :
    ∀ (n : Nat) (s s' : State) (log : List Access), run env n s = .ok (s', log) → s'.v r = s.v r
  | 0, s, s', log, h => by
    cases h
    refine rfl
  | n + 1, s, s', log, h => by
    have ⟨s₁, acc, l, hs, hr, _⟩ := run_succ_ok.mp h
    have ⟨w, hw, he⟩ := step_ok hs
    simp only [run_v r hc n s₁ s' l hr]
    refine exec_v he r (hc _ (List.mem_map_of_mem (fetch_mem hw)))

-- FPCR is the same after a run as before it, whatever the cell.
theorem run_fpcr {env : Env} : ∀ (n : Nat) (s s' : State) (log : List Access),
    run env n s = .ok (s', log) → s'.fpcr = s.fpcr
  | 0, s, s', log, h => by
    cases h
    refine rfl
  | n + 1, s, s', log, h => by
    have ⟨s₁, acc, l, hs, hr, _⟩ := run_succ_ok.mp h
    have ⟨w, hw, he⟩ := step_ok hs
    simp only [run_fpcr n s₁ s' l hr]
    refine exec_fpcr he

-- The two checks as computations over a decoded cell, for `decide`.
def keepsX (is : List Inst) (r : Nat) : Bool :=
  is.all (fun i ↦ i.xDest.all (fun d ↦ d.toNat != r))

def keepsV (is : List Inst) (r : BitVec 5) : Bool :=
  is.all (fun i ↦ i.vDest.all (fun d ↦ d != r))

theorem run_keepsX {env : Env} {r : Nat} (hr : r < 31) (hk : keepsX (env.code.map decode) r = true) {n : Nat}
    {s s' : State} {log : List Access} (h : run env n s = .ok (s', log)) : s'.x ⟨r, hr⟩ = s.x ⟨r, hr⟩ := by
  refine run_x ⟨r, hr⟩ (fun i hi d hd ↦ ?_) n s s' log h
  simp only [keepsX, List.all_eq_true, bne_iff_ne, ne_eq] at hk
  refine hk i hi d hd

theorem run_keepsV {env : Env} {r : BitVec 5} (hk : keepsV (env.code.map decode) r = true) {n : Nat}
    {s s' : State} {log : List Access} (h : run env n s = .ok (s', log)) : s'.v r = s.v r := by
  refine run_v r (fun i hi d hd ↦ ?_) n s s' log h
  simp only [keepsV, List.all_eq_true, bne_iff_ne, ne_eq] at hk
  refine hk i hi d hd

/-! ## The law's views (State.lean), in the terms above -/

theorem xn_eq (s : State) (r : Nat) (hr : r < 31) : s.xn r = s.x ⟨r, hr⟩ := by
  have e : (BitVec.ofNat 5 r).toNat = r := by
    simp only [BitVec.toNat_ofNat]
    omega
  have hlt : (BitVec.ofNat 5 r).toNat < 31 := by omega
  simp only [State.xn, State.getX, hlt, ↓reduceDIte]
  refine congrArg s.x (Fin.ext e)

theorem getX_eq_xn (s : State) (r : Nat) : s.getX (BitVec.ofNat 5 r) = s.xn r := rfl

theorem byteAt_eq (s : State) (a : Nat) (h : a < 2 ^ 64) : s.byteAt a = s.mem (BitVec.ofNat 64 a) := by
  simp only [State.byteAt, h, ↓reduceIte]

-- The return clause of Abi.lean, from a run that ends at the return address with SP at `sp₀` (the law's entry SP),
-- for a cell none of whose instructions has x18-x30 or v8-v15 as a destination (two closed checks on the decoded cell).
theorem returnsAapcs64_of_run {env : Env} {n : Nat} {s₀ s₁ : State} {log : List Access} {sp₀ : Nat}
    (hrun : run env n s₀ = .ok (s₁, log)) (hpc : s₁.pc = s₀.getX 30#5) (h1 : s₁.sp.toNat = sp₀)
    (kx : ∀ r, r < 31 → 18 ≤ r → keepsX (env.code.map decode) r = true)
    (kv : ∀ r, r < 16 → 8 ≤ r → keepsV (env.code.map decode) (BitVec.ofNat 5 r) = true) :
    returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp₀ s₁.sp.toNat s₁.pc.toNat := by
  refine ⟨congrArg BitVec.toNat hpc, h1, fun r h18 h30 ↦ ?_,
    fun r h8 h15 ↦ congrArg (BitVec.setWidth 64) (run_keepsV (kv r (by omega) h8) hrun)⟩
  have hr : r < 31 := by omega
  simp only [xn_eq _ _ hr]
  refine run_keepsX hr (kx r hr h18) hrun

-- The bytes of an access that does not wrap past 2^64 are the addresses from its start up to its length.
theorem touches_range {acc : Access} {a : Nat} (ha : a < 2 ^ 64) (hw : acc.addr.toNat + acc.bytes ≤ 2 ^ 64)
    (h : acc.touches (BitVec.ofNat 64 a)) : acc.addr.toNat ≤ a ∧ a < acc.addr.toNat + acc.bytes := by
  have hb := acc.addr.isLt
  simp only [Access.touches, BitVec.toNat_sub, BitVec.toNat_ofNat] at h
  -- one inequality per `omega`: given a conjunction as its goal it reaches for Classical.choice (Lean 4.34)
  refine ⟨by omega, by omega⟩

/-! ## An access inside a region

A cell's footprint is usually "every access lies inside one of the law's buffers". `Access.inside` says it for one
access and one buffer; the two lemmas turn it into the law's terms: the bytes touched are bytes of the buffer, and
if the buffer is outside the inactive stack, so are they. -/

-- The access lies inside the bytes [lo, lo + len).
def Access.inside (acc : Access) (lo len : Nat) : Prop :=
  lo ≤ acc.addr.toNat ∧ acc.addr.toNat + acc.bytes ≤ lo + len

-- A byte of an access inside a buffer that does not wrap past 2^64 is a byte of the buffer.
theorem touches_inside {acc : Access} {a lo len : Nat} (hin : acc.inside lo len) (hlen : lo + len ≤ 2 ^ 64)
    (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) : lo ≤ a ∧ a < lo + len := by
  have ⟨r1, r2⟩ := touches_range ha (Nat.le_trans hin.2 hlen) ht
  refine ⟨Nat.le_trans hin.1 r1, Nat.lt_of_lt_of_le r2 hin.2⟩

-- If the buffer is outside the inactive stack (Abi.lean), a byte of the access at or above the stack limit is at or
-- above the entry SP: what `respectsStack_of_fixed` and `respectsStack_of_phases` ask of each access.
theorem inside_above {acc : Access} {a lo len limit sp : Nat} (hin : acc.inside lo len) (hlen : lo + len ≤ 2 ^ 64)
    (ho : outsideStack limit sp lo len) (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a))
    (hla : limit ≤ a) : sp ≤ a := by
  have ⟨r1, r2⟩ := touches_inside hin hlen ha ht
  refine ho.elim (fun c ↦ absurd hla (by omega)) (fun c ↦ Nat.le_trans c r1)

end IlkLean.A64
