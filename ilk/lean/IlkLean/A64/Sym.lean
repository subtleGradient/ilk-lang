-- Symbolic execution of the model, one instruction at a time. Lemmas only; core Lean only; nothing here is
-- trusted (the kernel checks every statement against State.lean, Decode.lean and Sem.lean).
--
--   * setters for the fields the instructions write (`setSP`, `setPC`, `setFlags`, `setMem`, beside State.lean's
--     `setX`, `setV`), and what each accessor reads after each setter;
--   * ONE lemma per admitted encoding, `exec_<constructor>`, giving its effect with those setters. A change to one
--     instruction's semantics in Sem.lean breaks that instruction's lemma and no other;
--   * `step_eq`, `instAt_base_add`: a step is the decoded instruction at the PC, applied.
--
-- A proof rewrites with these (`simp only [...]`) until `Runs env G n s Q` (Run.lean) has become the accesses'
-- conditions and `Q` of the final state, with every register read written in terms of the entry state.
import IlkLean.A64.Run
import IlkLean.A64.Bits

namespace IlkLean.A64

def State.setSP (s : State) (v : BitVec 64) : State := { s with sp := v }
def State.setPC (s : State) (v : BitVec 64) : State := { s with pc := v }
def State.setFlags (s : State) (f : Flags) : State := { s with nzcv := f }
def State.setMem (s : State) (m : Mem) : State := { s with mem := m }

/-! ## Register numbers: 31 is SP or zero -/

theorem lt31_of_ne {r : BitVec 5} (h : r ≠ 31#5) : r.toNat < 31 := by
  have hr := r.isLt
  have hne : r.toNat ≠ 31 := fun e ↦ h (BitVec.eq_of_toNat_eq e)
  omega

theorem getXSP_eq (s : State) (r : BitVec 5) : s.getXSP r = if r = 31#5 then s.sp else s.getX r := by
  refine (Decidable.em (r = 31#5)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · cases h
    refine rfl
  · have hlt := lt31_of_ne h
    simp only [State.getXSP, State.getX, hlt, ↓reduceDIte, h, ↓reduceIte]

theorem setXSP_eq (s : State) (r : BitVec 5) (v : BitVec 64) :
    s.setXSP r v = if r = 31#5 then s.setSP v else s.setX r v := by
  refine (Decidable.em (r = 31#5)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · cases h
    refine rfl
  · have hlt := lt31_of_ne h
    simp only [State.setXSP, State.setX, hlt, ↓reduceIte, h]

theorem setW_eq (s : State) (r : BitVec 5) (v : BitVec 32) : s.setW r v = s.setX r (v.setWidth 64) := rfl

theorem getX_31 (s : State) : s.getX 31#5 = 0#64 := rfl

/-! ## What an accessor reads after a setter -/

theorem getX_setX (s : State) (r r' : BitVec 5) (v : BitVec 64) :
    (s.setX r v).getX r' = if r' = r then (if r = 31#5 then 0#64 else v) else s.getX r' := by
  refine (Decidable.em (r = 31#5)).elim (fun h31 ↦ ?_) (fun h31 ↦ ?_)
  · cases h31
    refine (Decidable.em (r' = 31#5)).elim (fun h ↦ ?_) (fun h ↦ ?_)
    · cases h
      refine rfl
    · simp only [h, ↓reduceIte]
      refine rfl
  · have hlt := lt31_of_ne h31
    refine (Decidable.em (r' = r)).elim (fun h ↦ ?_) (fun h ↦ ?_)
    · cases h
      simp only [State.setX, State.getX, hlt, ↓reduceDIte, ↓reduceIte, h31]
    · have hne : r'.toNat ≠ r.toNat := fun e ↦ h (BitVec.eq_of_toNat_eq e)
      simp only [State.setX, hlt, h, ↓reduceIte, State.getX]
      refine (Decidable.em (r'.toNat < 31)).elim (fun hr' ↦ ?_) (fun hr' ↦ ?_)
      · simp only [hr', ↓reduceDIte, hne, ↓reduceIte]
      · simp only [hr', ↓reduceDIte]

theorem getX_setSP (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setSP v).getX r = s.getX r := rfl
theorem getX_setPC (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setPC v).getX r = s.getX r := rfl
theorem getX_setFlags (s : State) (r : BitVec 5) (f : Flags) : (s.setFlags f).getX r = s.getX r := rfl
theorem getX_setMem (s : State) (r : BitVec 5) (m : Mem) : (s.setMem m).getX r = s.getX r := rfl
theorem getX_setV (s : State) (r r' : BitVec 5) (v : BitVec 128) : (s.setV r' v).getX r = s.getX r := rfl
theorem getX_next (s : State) (r : BitVec 5) : s.next.getX r = s.getX r := rfl

theorem sp_setX (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setX r v).sp = s.sp := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setX, h, ↓reduceIte]
  · simp only [State.setX, h, ↓reduceIte]
theorem sp_setSP (s : State) (v : BitVec 64) : (s.setSP v).sp = v := rfl
theorem sp_setPC (s : State) (v : BitVec 64) : (s.setPC v).sp = s.sp := rfl
theorem sp_setFlags (s : State) (f : Flags) : (s.setFlags f).sp = s.sp := rfl
theorem sp_setMem (s : State) (m : Mem) : (s.setMem m).sp = s.sp := rfl
theorem sp_setV (s : State) (r : BitVec 5) (v : BitVec 128) : (s.setV r v).sp = s.sp := rfl
theorem sp_next (s : State) : s.next.sp = s.sp := rfl

theorem pc_setX (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setX r v).pc = s.pc := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setX, h, ↓reduceIte]
  · simp only [State.setX, h, ↓reduceIte]
theorem pc_setSP (s : State) (v : BitVec 64) : (s.setSP v).pc = s.pc := rfl
theorem pc_setPC (s : State) (v : BitVec 64) : (s.setPC v).pc = v := rfl
theorem pc_setFlags (s : State) (f : Flags) : (s.setFlags f).pc = s.pc := rfl
theorem pc_setMem (s : State) (m : Mem) : (s.setMem m).pc = s.pc := rfl
theorem pc_setV (s : State) (r : BitVec 5) (v : BitVec 128) : (s.setV r v).pc = s.pc := rfl
theorem pc_next (s : State) : s.next.pc = s.pc + 4#64 := rfl

theorem nzcv_setX (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setX r v).nzcv = s.nzcv := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setX, h, ↓reduceIte]
  · simp only [State.setX, h, ↓reduceIte]
theorem nzcv_setSP (s : State) (v : BitVec 64) : (s.setSP v).nzcv = s.nzcv := rfl
theorem nzcv_setPC (s : State) (v : BitVec 64) : (s.setPC v).nzcv = s.nzcv := rfl
theorem nzcv_setFlags (s : State) (f : Flags) : (s.setFlags f).nzcv = f := rfl
theorem nzcv_setMem (s : State) (m : Mem) : (s.setMem m).nzcv = s.nzcv := rfl
theorem nzcv_setV (s : State) (r : BitVec 5) (v : BitVec 128) : (s.setV r v).nzcv = s.nzcv := rfl
theorem nzcv_next (s : State) : s.next.nzcv = s.nzcv := rfl

theorem mem_setX (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setX r v).mem = s.mem := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setX, h, ↓reduceIte]
  · simp only [State.setX, h, ↓reduceIte]
theorem mem_setXSP (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setXSP r v).mem = s.mem := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setXSP, h, ↓reduceIte]
  · simp only [State.setXSP, h, ↓reduceIte]
theorem mem_setSP (s : State) (v : BitVec 64) : (s.setSP v).mem = s.mem := rfl
theorem mem_setPC (s : State) (v : BitVec 64) : (s.setPC v).mem = s.mem := rfl
theorem mem_setFlags (s : State) (f : Flags) : (s.setFlags f).mem = s.mem := rfl
theorem mem_setMem (s : State) (m : Mem) : (s.setMem m).mem = m := rfl
theorem mem_setV (s : State) (r : BitVec 5) (v : BitVec 128) : (s.setV r v).mem = s.mem := rfl
theorem mem_next (s : State) : s.next.mem = s.mem := rfl

theorem x_setX (s : State) (r : BitVec 5) (v : BitVec 64) (i : Fin 31) :
    (s.setX r v).x i = if i.val = r.toNat then v else s.x i := by
  have hi := i.isLt
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setX, h, ↓reduceIte]
  · have hne : i.val ≠ r.toNat := by omega
    simp only [State.setX, h, ↓reduceIte, hne]
theorem x_setXSP (s : State) (r : BitVec 5) (v : BitVec 64) (i : Fin 31) :
    (s.setXSP r v).x i = if i.val = r.toNat then v else s.x i := by
  have hi := i.isLt
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setXSP, h, ↓reduceIte]
  · have hne : i.val ≠ r.toNat := by omega
    simp only [State.setXSP, h, ↓reduceIte, hne]
theorem x_setSP (s : State) (v : BitVec 64) : (s.setSP v).x = s.x := rfl
theorem x_setPC (s : State) (v : BitVec 64) : (s.setPC v).x = s.x := rfl
theorem x_setFlags (s : State) (f : Flags) : (s.setFlags f).x = s.x := rfl
theorem x_setMem (s : State) (m : Mem) : (s.setMem m).x = s.x := rfl
theorem x_setV (s : State) (r : BitVec 5) (v : BitVec 128) : (s.setV r v).x = s.x := rfl
theorem x_next (s : State) : s.next.x = s.x := rfl

theorem v_setX (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setX r v).v = s.v := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setX, h, ↓reduceIte]
  · simp only [State.setX, h, ↓reduceIte]
theorem v_setXSP (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setXSP r v).v = s.v := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setXSP, h, ↓reduceIte]
  · simp only [State.setXSP, h, ↓reduceIte]
theorem v_setSP (s : State) (v : BitVec 64) : (s.setSP v).v = s.v := rfl
theorem v_setPC (s : State) (v : BitVec 64) : (s.setPC v).v = s.v := rfl
theorem v_setFlags (s : State) (f : Flags) : (s.setFlags f).v = s.v := rfl
theorem v_setMem (s : State) (m : Mem) : (s.setMem m).v = s.v := rfl
theorem v_setV (s : State) (r : BitVec 5) (v : BitVec 128) (i : BitVec 5) :
    (s.setV r v).v i = if i = r then v else s.v i := rfl
theorem v_next (s : State) : s.next.v = s.v := rfl

theorem fpcr_setX (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setX r v).fpcr = s.fpcr := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setX, h, ↓reduceIte]
  · simp only [State.setX, h, ↓reduceIte]
theorem fpcr_setXSP (s : State) (r : BitVec 5) (v : BitVec 64) : (s.setXSP r v).fpcr = s.fpcr := by
  refine (Decidable.em (r.toNat < 31)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [State.setXSP, h, ↓reduceIte]
  · simp only [State.setXSP, h, ↓reduceIte]
theorem fpcr_setV (s : State) (r : BitVec 5) (v : BitVec 128) : (s.setV r v).fpcr = s.fpcr := rfl
theorem fpcr_next (s : State) : s.next.fpcr = s.fpcr := rfl

/-! ## The same, bundled: one name per accessor for `simp only`

Custom simp sets need an attribute, which the subset has none of. A conjunction is a rule set too. -/

theorem getX_set (s : State) (r : BitVec 5) :
    (∀ r' v, (s.setX r' v).getX r = if r = r' then (if r' = 31#5 then 0#64 else v) else s.getX r) ∧
    (∀ v, (s.setSP v).getX r = s.getX r) ∧ (∀ v, (s.setPC v).getX r = s.getX r) ∧
    (∀ f, (s.setFlags f).getX r = s.getX r) ∧ (∀ m, (s.setMem m).getX r = s.getX r) ∧
    (∀ r' v, (s.setV r' v).getX r = s.getX r) ∧ s.next.getX r = s.getX r :=
  ⟨fun r' v ↦ getX_setX s r' r v, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ _ ↦ rfl, rfl⟩

theorem sp_set (s : State) :
    (∀ r v, (s.setX r v).sp = s.sp) ∧ (∀ v, (s.setSP v).sp = v) ∧ (∀ v, (s.setPC v).sp = s.sp) ∧
    (∀ f, (s.setFlags f).sp = s.sp) ∧ (∀ m, (s.setMem m).sp = s.sp) ∧ (∀ r v, (s.setV r v).sp = s.sp) ∧
    s.next.sp = s.sp :=
  ⟨sp_setX s, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ _ ↦ rfl, rfl⟩

theorem pc_set (s : State) :
    (∀ r v, (s.setX r v).pc = s.pc) ∧ (∀ v, (s.setSP v).pc = s.pc) ∧ (∀ v, (s.setPC v).pc = v) ∧
    (∀ f, (s.setFlags f).pc = s.pc) ∧ (∀ m, (s.setMem m).pc = s.pc) ∧ (∀ r v, (s.setV r v).pc = s.pc) ∧
    s.next.pc = s.pc + 4#64 :=
  ⟨pc_setX s, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ _ ↦ rfl, rfl⟩

theorem nzcv_set (s : State) :
    (∀ r v, (s.setX r v).nzcv = s.nzcv) ∧ (∀ v, (s.setSP v).nzcv = s.nzcv) ∧ (∀ v, (s.setPC v).nzcv = s.nzcv) ∧
    (∀ f, (s.setFlags f).nzcv = f) ∧ (∀ m, (s.setMem m).nzcv = s.nzcv) ∧ (∀ r v, (s.setV r v).nzcv = s.nzcv) ∧
    s.next.nzcv = s.nzcv :=
  ⟨nzcv_setX s, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ _ ↦ rfl, rfl⟩

theorem fpcr_set (s : State) :
    (∀ r v, (s.setX r v).fpcr = s.fpcr) ∧ (∀ v, (s.setSP v).fpcr = s.fpcr) ∧ (∀ v, (s.setPC v).fpcr = s.fpcr) ∧
    (∀ f, (s.setFlags f).fpcr = s.fpcr) ∧ (∀ m, (s.setMem m).fpcr = s.fpcr) ∧ (∀ r v, (s.setV r v).fpcr = s.fpcr) ∧
    s.next.fpcr = s.fpcr :=
  ⟨fpcr_setX s, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ _ ↦ rfl, rfl⟩

theorem mem_set (s : State) :
    (∀ r v, (s.setX r v).mem = s.mem) ∧ (∀ v, (s.setSP v).mem = s.mem) ∧ (∀ v, (s.setPC v).mem = s.mem) ∧
    (∀ f, (s.setFlags f).mem = s.mem) ∧ (∀ m, (s.setMem m).mem = m) ∧ (∀ r v, (s.setV r v).mem = s.mem) ∧
    s.next.mem = s.mem :=
  ⟨mem_setX s, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ _ ↦ rfl, rfl⟩

theorem getV_set (s : State) (r : BitVec 5) :
    (∀ r' v, (s.setX r' v).getV r = s.getV r) ∧ (∀ v, (s.setSP v).getV r = s.getV r) ∧
    (∀ v, (s.setPC v).getV r = s.getV r) ∧ (∀ f, (s.setFlags f).getV r = s.getV r) ∧
    (∀ m, (s.setMem m).getV r = s.getV r) ∧ (∀ r' v, (s.setV r' v).getV r = if r = r' then v else s.getV r) ∧
    s.next.getV r = s.getV r :=
  ⟨fun r' v ↦ congrFun (v_setX s r' v) r, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ ↦ rfl, fun _ _ ↦ rfl, rfl⟩

/-! ## One lemma per admitted encoding

Each is `exec` of one constructor, restated with the setters above and with AddWithCarry's result as `+` or `-`.
The comment names Arm's encoding id (Decode.lean's table). -/

-- ADD_64_addsub_imm
theorem exec_addImm (sh : Bool) (imm12 : BitVec 12) (rn rd : BitVec 5) (s : State) :
    exec (.addImm sh imm12 rn rd) s = .ok ((s.setXSP rd (s.getXSP rn +
      (if sh = true then imm12.setWidth 64 <<< 12 else imm12.setWidth 64))).next, none) := by
  simp only [exec, pureStep, addWithCarry_add]

-- SUBS_32S_addsub_imm
theorem exec_subsImmW (sh : Bool) (imm12 : BitVec 12) (rn rd : BitVec 5) (s : State) :
    exec (.subsImmW sh imm12 rn rd) s = .ok (((s.setW rd (addWithCarry (s.getWSP rn)
      (~~~(if sh = true then imm12.setWidth 32 <<< 12 else imm12.setWidth 32)) true).1).setFlags (addWithCarry
      (s.getWSP rn) (~~~(if sh = true then imm12.setWidth 32 <<< 12 else imm12.setWidth 32)) true).2).next, none) :=
  rfl

-- UBFM_64M_bitfield
theorem exec_ubfm (immr imms : BitVec 6) (rn rd : BitVec 5) (s : State) :
    exec (.ubfm immr imms rn rd) s = match decodeBitMasks true imms immr false with
      | some (wmask, tmask) =>
        .ok ((s.setX rd (((s.getX rn).rotateRight immr.toNat &&& wmask) &&& tmask)).next, none)
      | none => .error (.reserved s.pc) := rfl

-- AND_64_log_imm
theorem exec_andImm (n : Bool) (immr imms : BitVec 6) (rn rd : BitVec 5) (s : State) :
    exec (.andImm n immr imms rn rd) s = match decodeBitMasks n imms immr true with
      | some (imm, _) => .ok ((s.setXSP rd (s.getX rn &&& imm)).next, none)
      | none => .error (.reserved s.pc) := rfl

-- ADD_64_addsub_ext
theorem exec_addExt (rm : BitVec 5) (imm3 : BitVec 3) (rn rd : BitVec 5) (s : State) :
    exec (.addExt rm imm3 rn rd) s =
      .ok ((s.setXSP rd (s.getXSP rn + (s.getX rm <<< imm3.toNat))).next, none) := by
  simp only [exec, pureStep, addWithCarry_add]

-- SUB_64_addsub_ext
theorem exec_subExt (rm : BitVec 5) (imm3 : BitVec 3) (rn rd : BitVec 5) (s : State) :
    exec (.subExt rm imm3 rn rd) s =
      .ok ((s.setXSP rd (s.getXSP rn - (s.getX rm <<< imm3.toNat))).next, none) := by
  simp only [exec, pureStep, addWithCarry_sub]

-- ADD_64_addsub_shift
theorem exec_addShift (rm : BitVec 5) (imm6 : BitVec 6) (rn rd : BitVec 5) (s : State) :
    exec (.addShift rm imm6 rn rd) s =
      .ok ((s.setX rd (s.getX rn + (s.getX rm <<< imm6.toNat))).next, none) := by
  simp only [exec, pureStep, addWithCarry_add]

-- SUBS_64_addsub_shift
theorem exec_subsShift (rm : BitVec 5) (imm6 : BitVec 6) (rn rd : BitVec 5) (s : State) :
    exec (.subsShift rm imm6 rn rd) s =
      .ok (((s.setX rd (s.getX rn - (s.getX rm <<< imm6.toNat))).setFlags
        (addWithCarry (s.getX rn) (~~~(s.getX rm <<< imm6.toNat)) true).2).next, none) := by
  simp only [exec, pureStep, addWithCarry_sub]
  refine rfl

-- ORR_64_log_shift
theorem exec_orrShift (rm : BitVec 5) (imm6 : BitVec 6) (rn rd : BitVec 5) (s : State) :
    exec (.orrShift rm imm6 rn rd) s =
      .ok ((s.setX rd (s.getX rn ||| (s.getX rm <<< imm6.toNat))).next, none) := rfl

-- MOVZ_32_movewide, MOVZ_64_movewide
theorem exec_movz (sf : Bool) (hw : BitVec 2) (imm16 : BitVec 16) (rd : BitVec 5) (s : State) :
    exec (.movz sf hw imm16 rd) s =
      if sf = true then .ok ((s.setX rd (imm16.setWidth 64 <<< (16 * hw.toNat))).next, none)
      else .ok ((s.setW rd (imm16.setWidth 32 <<< (16 * hw.toNat))).next, none) := rfl

-- MOVN_32_movewide
theorem exec_movnW (hw : BitVec 2) (imm16 : BitVec 16) (rd : BitVec 5) (s : State) :
    exec (.movnW hw imm16 rd) s = .ok ((s.setW rd (~~~(imm16.setWidth 32 <<< (16 * hw.toNat)))).next, none) := rfl

-- MADD_64A_dp_3src
theorem exec_madd (rm ra rn rd : BitVec 5) (s : State) :
    exec (.madd rm ra rn rd) s =
      .ok ((s.setX rd (BitVec.ofNat 64 ((s.getX ra).toNat + (s.getX rn).toNat * (s.getX rm).toNat))).next, none) :=
  rfl

-- CSINV_32_condsel
theorem exec_csinvW (rm : BitVec 5) (cond : BitVec 4) (rn rd : BitVec 5) (s : State) :
    exec (.csinvW rm cond rn rd) s =
      .ok ((s.setW rd (if conditionHolds cond s.nzcv = true then s.getW rn else ~~~(s.getW rm))).next, none) := rfl

-- B_only_condbranch
theorem exec_bCond (imm19 : BitVec 19) (cond : BitVec 4) (s : State) :
    exec (.bCond imm19 cond) s = .ok (if conditionHolds cond s.nzcv = true
      then s.setPC (s.pc + (imm19 ++ (0 : BitVec 2)).signExtend 64) else s.next, none) := by
  refine (Decidable.em (conditionHolds cond s.nzcv = true)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [exec, h, ↓reduceIte, pureStep]
    refine rfl
  · simp only [exec, h, pureStep]
    refine rfl

-- B_only_branch_imm
theorem exec_b (imm26 : BitVec 26) (s : State) :
    exec (.b imm26) s = .ok (s.setPC (s.pc + (imm26 ++ (0 : BitVec 2)).signExtend 64), none) := rfl

-- RET_64R_branch_reg
theorem exec_ret (rn : BitVec 5) (s : State) : exec (.ret rn) s = .ok (s.setPC (s.getX rn), none) := rfl

-- LDR_32_ldst_regoff
theorem exec_ldrW (rm : BitVec 5) (sc : Bool) (rn rt : BitVec 5) (s : State) :
    exec (.ldrW rm sc rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok ((s.setW rt (read32 s.mem (s.getXSP rn + (s.getX rm <<< (if sc = true then 2 else 0))))).next,
        some { store := false, addr := s.getXSP rn + (s.getX rm <<< (if sc = true then 2 else 0)), bytes := 4 }) :=
  rfl

-- STR_32_ldst_regoff
theorem exec_strW (rm : BitVec 5) (sc : Bool) (rn rt : BitVec 5) (s : State) :
    exec (.strW rm sc rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok ((s.setMem (write32 s.mem (s.getXSP rn + (s.getX rm <<< (if sc = true then 2 else 0)))
          (s.getW rt))).next,
        some { store := true, addr := s.getXSP rn + (s.getX rm <<< (if sc = true then 2 else 0)), bytes := 4 }) :=
  rfl

-- DUP_asimdins_DR_r
theorem exec_dup4s (rn rd : BitVec 5) (s : State) :
    exec (.dup4s rn rd) s =
      .ok ((s.setV rd (ofLanes (s.getW rn) (s.getW rn) (s.getW rn) (s.getW rn))).next, none) := rfl

-- MOVI_asimdimm_L_sl
theorem exec_movi4s (shift : BitVec 2) (imm8 : BitVec 8) (rd : BitVec 5) (s : State) :
    exec (.movi4s shift imm8 rd) s =
      .ok ((s.setV rd (ofLanes (imm8.setWidth 32 <<< (8 * shift.toNat)) (imm8.setWidth 32 <<< (8 * shift.toNat))
        (imm8.setWidth 32 <<< (8 * shift.toNat)) (imm8.setWidth 32 <<< (8 * shift.toNat)))).next, none) := rfl

-- INS_asimdins_IR_r
theorem exec_insS (index : BitVec 2) (rn rd : BitVec 5) (s : State) :
    exec (.insS index rn rd) s =
      .ok ((s.setV rd (ofLanes (if index = 0 then s.getW rn else lane (s.getV rd) 0)
        (if index = 1 then s.getW rn else lane (s.getV rd) 1) (if index = 2 then s.getW rn else lane (s.getV rd) 2)
        (if index = 3 then s.getW rn else lane (s.getV rd) 3))).next, none) := rfl

-- ORR_asimdsame_only
theorem exec_orrV (rm rn rd : BitVec 5) (s : State) :
    exec (.orrV rm rn rd) s = .ok ((s.setV rd (s.getV rn ||| s.getV rm)).next, none) := rfl

-- AND_asimdsame_only
theorem exec_andV (rm rn rd : BitVec 5) (s : State) :
    exec (.andV rm rn rd) s = .ok ((s.setV rd (s.getV rn &&& s.getV rm)).next, none) := rfl

-- BIC_asimdsame_only
theorem exec_bicV (rm rn rd : BitVec 5) (s : State) :
    exec (.bicV rm rn rd) s = .ok ((s.setV rd (s.getV rn &&& ~~~(s.getV rm))).next, none) := rfl

-- LD1_asisdlsep_I1_i1
theorem exec_ld1Post4s (rn rt : BitVec 5) (s : State) :
    exec (.ld1Post4s rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok (((s.setV rt (ofLanes (read32 s.mem (s.getXSP rn)) (read32 s.mem (s.getXSP rn + 4))
          (read32 s.mem (s.getXSP rn + 8)) (read32 s.mem (s.getXSP rn + 12)))).setXSP rn (s.getXSP rn + 16)).next,
        some { store := false, addr := s.getXSP rn, bytes := 16 }) := rfl

-- ST1_asisdlsep_I1_i1
theorem exec_st1Post4s (rn rt : BitVec 5) (s : State) :
    exec (.st1Post4s rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok (((s.setMem (store4 s.mem (s.getXSP rn) (s.getV rt))).setXSP rn (s.getXSP rn + 16)).next,
        some { store := true, addr := s.getXSP rn, bytes := 16 }) := rfl

-- CMEQ_asimdmisc_Z
theorem exec_cmeqZ4s (rn rd : BitVec 5) (s : State) :
    exec (.cmeqZ4s rn rd) s =
      .ok ((s.setV rd (map4 (fun a ↦ mask32 (decide (a.toInt = 0))) (s.getV rn))).next, none) := rfl

-- CMGE_asimdmisc_Z
theorem exec_cmgeZ4s (rn rd : BitVec 5) (s : State) :
    exec (.cmgeZ4s rn rd) s =
      .ok ((s.setV rd (map4 (fun a ↦ mask32 (decide (a.toInt ≥ 0))) (s.getV rn))).next, none) := rfl

-- CMEQ_asimdsame_only
theorem exec_cmeq4s (rm rn rd : BitVec 5) (s : State) :
    exec (.cmeq4s rm rn rd) s =
      .ok ((s.setV rd (zip4 (fun a b ↦ mask32 (decide (a = b))) (s.getV rn) (s.getV rm))).next, none) := rfl

-- CMGE_asimdsame_only
theorem exec_cmge4s (rm rn rd : BitVec 5) (s : State) :
    exec (.cmge4s rm rn rd) s = .ok ((s.setV rd (zip4 (fun a b ↦ mask32 (decide (a.toInt ≥ b.toInt)))
      (s.getV rn) (s.getV rm))).next, none) := rfl

-- SUB_asimdsame_only
theorem exec_sub4s (rm rn rd : BitVec 5) (s : State) :
    exec (.sub4s rm rn rd) s = .ok ((s.setV rd (zip4 (fun a b ↦ a - b) (s.getV rn) (s.getV rm))).next, none) := rfl

-- ADD_asimdsame_only
theorem exec_add4s (rm rn rd : BitVec 5) (s : State) :
    exec (.add4s rm rn rd) s = .ok ((s.setV rd (zip4 (fun a b ↦ a + b) (s.getV rn) (s.getV rm))).next, none) := rfl

-- ABS_asimdmisc_R
theorem exec_abs4s (rn rd : BitVec 5) (s : State) :
    exec (.abs4s rn rd) s =
      .ok ((s.setV rd (map4 (fun a ↦ BitVec.ofNat 32 a.toInt.natAbs) (s.getV rn))).next, none) := rfl

-- FMUL_asimdsame_only
theorem exec_fmul4s (rm rn rd : BitVec 5) (s : State) :
    exec (.fmul4s rm rn rd) s =
      if s.fpcr = 0 then .ok ((s.setV rd (zip4 fpMul32 (s.getV rn) (s.getV rm))).next, none)
      else .error (.fpcr s.pc s.fpcr) := rfl

-- LD1_asisdlse_R4_4v
theorem exec_ld1Four4s (rn rt : BitVec 5) (s : State) :
    exec (.ld1Four4s rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok (((((s.setV rt (load4 s.mem (s.getXSP rn))).setV (rt + 1) (load4 s.mem (s.getXSP rn + 16))).setV
          (rt + 2) (load4 s.mem (s.getXSP rn + 32))).setV (rt + 3) (load4 s.mem (s.getXSP rn + 48))).next,
        some { store := false, addr := s.getXSP rn, bytes := 64 }) := rfl

-- LD1_asisdlsep_I4_i4
theorem exec_ld1FourPost4s (rn rt : BitVec 5) (s : State) :
    exec (.ld1FourPost4s rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok ((((((s.setV rt (load4 s.mem (s.getXSP rn))).setV (rt + 1) (load4 s.mem (s.getXSP rn + 16))).setV
          (rt + 2) (load4 s.mem (s.getXSP rn + 32))).setV (rt + 3) (load4 s.mem (s.getXSP rn + 48))).setXSP rn
          (s.getXSP rn + 64)).next,
        some { store := false, addr := s.getXSP rn, bytes := 64 }) := rfl

-- ST1_asisdlsep_I4_i4
theorem exec_st1FourPost4s (rn rt : BitVec 5) (s : State) :
    exec (.st1FourPost4s rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok (((s.setMem (store4 (store4 (store4 (store4 s.mem (s.getXSP rn) (s.getV rt)) (s.getXSP rn + 16)
          (s.getV (rt + 1))) (s.getXSP rn + 32) (s.getV (rt + 2))) (s.getXSP rn + 48) (s.getV (rt + 3)))).setXSP rn
          (s.getXSP rn + 64)).next,
        some { store := true, addr := s.getXSP rn, bytes := 64 }) := rfl

-- ADR_only_pcreladdr
theorem exec_adr (immlo : BitVec 2) (immhi : BitVec 19) (rd : BitVec 5) (s : State) :
    exec (.adr immlo immhi rd) s = .ok ((s.setX rd (s.pc + (immhi ++ immlo).signExtend 64)).next, none) := rfl

-- UDIV_64_dp_2src
theorem exec_udiv (rm rn rd : BitVec 5) (s : State) :
    exec (.udiv rm rn rd) s = .ok ((s.setX rd (if s.getX rm = 0 then 0
      else BitVec.ofNat 64 ((s.getX rn).toNat / (s.getX rm).toNat))).next, none) := rfl

-- MSUB_64A_dp_3src
theorem exec_msub (rm ra rn rd : BitVec 5) (s : State) :
    exec (.msub rm ra rn rd) s = .ok ((s.setX rd (s.getX ra - s.getX rn * s.getX rm)).next, none) := rfl

-- LDRB_32BL_ldst_regoff
theorem exec_ldrb (rm rn rt : BitVec 5) (s : State) :
    exec (.ldrb rm rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok ((s.setW rt ((s.mem (s.getXSP rn + s.getX rm)).setWidth 32)).next,
        some { store := false, addr := s.getXSP rn + s.getX rm, bytes := 1 }) := rfl

-- STRB_32BL_ldst_regoff
theorem exec_strb (rm rn rt : BitVec 5) (s : State) :
    exec (.strb rm rn rt) s =
      if spMisaligned s rn = true then .error (.spAlign s.pc s.sp)
      else .ok ((s.setMem (write8 s.mem (s.getXSP rn + s.getX rm) ((s.getX rt).setWidth 8))).next,
        some { store := true, addr := s.getXSP rn + s.getX rm, bytes := 1 }) := rfl

-- CheckSPAlignment applies only when the base register number is 31.
theorem spMisaligned_eq (s : State) (rn : BitVec 5) :
    spMisaligned s rn = (decide (rn = 31#5) && decide (s.sp.toNat % 16 ≠ 0)) := rfl

/-! ## A step is the decoded instruction at the PC, applied -/

-- `step`, once the instruction is known.
def stepInst (env : Env) (i : Inst) (s : State) : Except Fault (State × Option Access) :=
  match exec i s with
  | .error f => .error f
  | .ok (s', none) => .ok (s', none)
  | .ok (s', some acc) => if env.allow acc = true then .ok (s', some acc) else .error (.access s.pc acc)

-- The decoded instruction at `pc`, if `pc` holds one of the cell's words.
def instAt (env : Env) (pc : BitVec 64) : Option Inst :=
  match fetch env pc with
  | some w => some (decode w)
  | none => none

def stepAt (env : Env) (oi : Option Inst) (s : State) : Except Fault (State × Option Access) :=
  match oi with
  | none => .error (.fetch s.pc)
  | some i => stepInst env i s

theorem step_eq (env : Env) (s : State) : step env s = stepAt env (instAt env s.pc) s := by
  simp only [step, stepAt, instAt, stepInst]
  cases fetch env s.pc with
  | none => refine rfl
  | some w => refine rfl

theorem fetch_base_add (base : BitVec 64) (code : List (BitVec 32)) (allow : Access → Bool) (k : BitVec 64) :
    fetch { base := base, code := code, allow := allow } (base + k) =
      if k.toNat % 4 = 0 then code[k.toNat / 4]? else none := by
  have e : base + k - base = k := by
    refine BitVec.eq_of_toNat_eq ?_
    have hb := base.isLt
    have hk := k.isLt
    simp only [BitVec.toNat_sub, BitVec.toNat_add]
    omega
  simp only [fetch, e]

-- The instruction `k` bytes into the cell is the decoding of word k / 4.
theorem instAt_base_add (base : BitVec 64) (code : List (BitVec 32)) (allow : Access → Bool) (k : BitVec 64) :
    instAt { base := base, code := code, allow := allow } (base + k) =
      if k.toNat % 4 = 0 then (code.map decode)[k.toNat / 4]? else none := by
  simp only [instAt, fetch_base_add, List.getElem?_map]
  refine (Decidable.em (k.toNat % 4 = 0)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [h, ↓reduceIte]
    cases code[k.toNat / 4]? with
    | none => refine rfl
    | some w => refine rfl
  · simp only [h, ↓reduceIte]

theorem allowAll_eq (a : Access) : allowAll a = true := rfl

-- The rules that turn `Runs env G (n + 1) s Q` into one executed instruction, its event's condition, and
-- `Runs env G n s' Q`; and the two event predicates of a one-frame cell (Run.lean) applied to a known event.
theorem runs_rules (env : Env) (G : Event → Prop) (Q : State → Prop) :
    (∀ n s, Runs env G (n + 1) s Q = RunsFrom env G n s.sp (stepAt env (instAt env s.pc) s) Q) ∧
    (∀ n sp s' acc,
      RunsFrom env G n sp (.ok (s', acc)) Q = (G { sp := sp, spNext := s'.sp, acc := acc } ∧ Runs env G n s' Q)) ∧
    (∀ s, Runs env G 0 s Q = Q s) :=
  ⟨fun n s ↦ by simp only [runs_succ, step_eq], fun _ _ _ _ ↦ rfl, fun s ↦ runs_zero env G s Q⟩

theorem event_rules :
    (∀ sp spn, quietEvent { sp := sp, spNext := spn, acc := none } = True) ∧
    (∀ F A sp spn, frameEvent F A { sp := sp, spNext := spn, acc := none } = (sp.toNat = F ∧ spn.toNat = F)) ∧
    (∀ F A sp spn a,
      frameEvent F A { sp := sp, spNext := spn, acc := some a } = (sp.toNat = F ∧ spn.toNat = F ∧ A a)) :=
  ⟨quietEvent_none, frameEvent_none, frameEvent_some⟩

end IlkLean.A64
