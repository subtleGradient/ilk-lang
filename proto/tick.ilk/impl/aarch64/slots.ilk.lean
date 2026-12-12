/-! Proof of the closed law of `tick:slots`: a fact about the law's own definitions, not about machine words. -/

open IlkLean.Linux Tick

theorem ex_slots_proof : ex_slots :=
  ⟨(⟨of_decide_eq_true rfl, rfl⟩ : 1 < 3 ∧ [waiting, free, serving].getD 1 free = free),
   rfl,
   (of_decide_eq_true rfl : ∀ i, i < 2 → [waiting, serving].getD i free ≠ free),
   rfl⟩

/-! # Proof: `tick:slots/aarch64` obeys `law_aarch64` (it returns; footprint, functional law, return, stack)

AI-owned. The statement is `law_aarch64` in `laws/slots.aarch64.ilk.lean`; `ilk prove` pins this proof to it. It follows
[the `gather` proof](../../../dllm.ilk/impl/aarch64/gather.ilk.lean): decode once (`insts_ok`), cut the run at the loop
head (`AtLoop`, word 3), run each straight-line block by rewriting, close the arithmetic with `omega`. The flags of
`cmp w13, #2` are kept as a record (`sub_flags32`), for the reason given beside that lemma in the library's Bits.lean.

The cell stores nothing until the loop is over, so the invariant says the memory is still the entry memory `m₀`, and
`count m₀ tblA i` is what x11 holds after `i` slots: the number of them whose mode word is 2. `count_spec` shows that
this is the law's `CountLaw` count of the law's `modes`. The loop compare is unsigned (`b.cs`), so no size needs a
sign split. -/
open IlkLean.A64

/-! ## The cell, decoded -/

def insts : List Inst := [
  .movz true 0x0#2 0x0000#16 0x0a#5,          --  0  mov x10, #0
  .movz true 0x0#2 0x0000#16 0x0b#5,          --  1  mov x11, #0
  .movz true 0x0#2 0x0000#16 0x0c#5,          --  2  mov x12, #0
  .subsShift 0x02#5 0x00#6 0x0c#5 0x1f#5,     --  3  L1: cmp x12, x2
  .bCond 0x00008#19 0x2#4,                    --  4  b.cs L2
  .ldrW 0x0a#5 true 0x00#5 0x0d#5,            --  5  ldr w13, [x0, x10, lsl #2]
  .addImm false 0x004#12 0x0a#5 0x0a#5,       --  6  add x10, x10, #4
  .addImm false 0x001#12 0x0c#5 0x0c#5,       --  7  add x12, x12, #1
  .subsImmW false 0x002#12 0x0d#5 0x1f#5,     --  8  cmp w13, #2
  .bCond 0x7fffa#19 0x1#4,                    --  9  b.ne L1
  .addImm false 0x001#12 0x0b#5 0x0b#5,       -- 10  add x11, x11, #1
  .b 0x3fffff8#26,                            -- 11  b L1
  .strW 0x1f#5 false 0x01#5 0x0b#5,           -- 12  L2: str w11, [x1, xzr]
  .ret 0x1e#5                                 -- 13  ret
]

theorem insts_ok : Cell.TickSlotsAarch64.words.map decode = insts := rfl

abbrev cellAt (base : BitVec 64) : Env :=
  { base := base, code := Cell.TickSlotsAarch64.words, allow := allowAll }

theorem instAt_cell (base k : BitVec 64) :
    instAt (cellAt base) (base + k) = if k.toNat % 4 = 0 then insts[k.toNat / 4]? else none := by
  simp only [← insts_ok]
  refine instAt_base_add base _ _ k

/-! ## What every access must satisfy: a load inside the table's first n slots, or a store inside the count -/

def okAccess (tblA out n : Nat) (acc : Access) : Prop :=
  (acc.store = false ∧ acc.inside tblA (16 * n)) ∨ (acc.store = true ∧ acc.inside out 4)

-- INVARIANT (everywhere): the arguments are still in their registers, SP has not moved, x30 is the return address.
def Args (ra : BitVec 64) (tblA out n sp : Nat) (s : State) : Prop :=
  (s.getX 0#5).toNat = tblA ∧ (s.getX 1#5).toNat = out ∧ (s.getX 2#5).toNat = n ∧ s.sp.toNat = sp ∧
  s.getX 30#5 = ra

/-- What x11 holds after `i` slots: how many of them have the mode word 2, in the entry memory. -/
def count (m₀ : Mem) (tblA : Nat) : Nat → Nat
  | 0 => 0
  | i + 1 => count m₀ tblA i + (if read32 m₀ (BitVec.ofNat 64 (tblA + 16 * i)) = 2#32 then 1 else 0)

theorem count_le (m₀ : Mem) (tblA : Nat) : ∀ i, count m₀ tblA i ≤ i
  | 0 => Nat.le_refl 0
  | i + 1 => by
    have h := count_le m₀ tblA i
    simp only [count]
    split <;> omega

-- INVARIANT at word 3 (`L1`), `AtLoop i`: i slots done, x12 = i, x10 = 4 i, x11 = their count; nothing stored yet.
def AtLoop (base ra : BitVec 64) (m₀ : Mem) (tblA out n sp i : Nat) (s : State) : Prop :=
  s.mem = m₀ ∧ Args ra tblA out n sp s ∧ s.pc = base + 12#64 ∧ (s.getX 10#5).toNat = 4 * i ∧
  (s.getX 12#5).toNat = i ∧ (s.getX 11#5).toNat = count m₀ tblA i ∧ i ≤ n

/-! ## Entry: words 0–2 -/

theorem entry {base ra : BitVec 64} {tblA out n sp : Nat} {s : State} (hf : Args ra tblA out n sp s)
    (hpc : s.pc = base + 0#64) :
    Runs (cellAt base) (frameEvent sp (okAccess tblA out n)) 3 s (AtLoop base ra s.mem tblA out n sp 0) := by
  have ⟨h0, h1, h2, hsp, h30⟩ := hf
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_movz, AtLoop, Args, count]
  simp only [h0, h1, h2, hsp, h30, and_true, true_and, Nat.zero_le]

/-! ## The loop: words 3–11 -/

-- One slot (i < n): load its mode, step both counters, and count it if it is 2. Nine instructions when it is,
-- seven when it is not.
theorem step_hit {base ra : BitVec 64} {m₀ : Mem} {tblA out n sp i : Nat} {s : State}
    (qn : n < 2 ^ 32) (qt : tblA + 16 * n ≤ 2 ^ 64) (ha : AtLoop base ra m₀ tblA out n sp i s) (hi : i < n)
    (hw : read32 m₀ (BitVec.ofNat 64 (tblA + 16 * i)) = 2#32) :
    Runs (cellAt base) (frameEvent sp (okAccess tblA out n)) 9 s (AtLoop base ra m₀ tblA out n sp (i + 1)) := by
  have ⟨hm, hf, hpc, h10, h12, h11, hin⟩ := ha
  have ⟨h0, h1, h2, hsp, h30⟩ := hf
  have hcl := count_le m₀ tblA i
  have hc : ¬ ((s.getX 2#5).toNat ≤ (s.getX 12#5).toNat) := by omega
  have e0 : s.getX 0#5 + s.getX 10#5 <<< 2 = BitVec.ofNat 64 (tblA + 16 * i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, h0, h10]
    omega)
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_cs, sub_flags32, cond_ne_mk,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    decide_eq_true_eq, decide_eq_false_iff_not, decide_true, Bool.true_eq_false, not_true_eq_false, not_false_eq_true,
    exec_subsShift, exec_bCond, exec_ldrW, exec_addImm, exec_subsImmW, exec_b, hc, e0, hm, hw, AtLoop, Args, count]
  refine ⟨Or.inl ⟨rfl, ?_, ?_⟩, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, h0, h1, h2, h10, h11, h12,
      hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

theorem step_miss {base ra : BitVec 64} {m₀ : Mem} {tblA out n sp i : Nat} {s : State}
    (qn : n < 2 ^ 32) (qt : tblA + 16 * n ≤ 2 ^ 64) (ha : AtLoop base ra m₀ tblA out n sp i s) (hi : i < n)
    (hw : ¬ (read32 m₀ (BitVec.ofNat 64 (tblA + 16 * i)) = 2#32)) :
    Runs (cellAt base) (frameEvent sp (okAccess tblA out n)) 7 s (AtLoop base ra m₀ tblA out n sp (i + 1)) := by
  have ⟨hm, hf, hpc, h10, h12, h11, hin⟩ := ha
  have ⟨h0, h1, h2, hsp, h30⟩ := hf
  have hcl := count_le m₀ tblA i
  have hc : ¬ ((s.getX 2#5).toNat ≤ (s.getX 12#5).toNat) := by omega
  have e0 : s.getX 0#5 + s.getX 10#5 <<< 2 = BitVec.ofNat 64 (tblA + 16 * i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, h0, h10]
    omega)
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_cs, sub_flags32, cond_ne_mk,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    decide_eq_true_eq, decide_eq_false_iff_not, decide_true, Bool.true_eq_false, not_true_eq_false, not_false_eq_true,
    exec_subsShift, exec_bCond, exec_ldrW, exec_addImm, exec_subsImmW, exec_b, hc, e0, hm, hw, AtLoop, Args, count]
  refine ⟨Or.inl ⟨rfl, ?_, ?_⟩, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, h0, h1, h2, h10, h11, h12,
      hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

/-! ## The end: words 3–4, then 12–13 -/

-- No slot left (i = n): leave the loop, store the count, return.
theorem finish {base ra : BitVec 64} {m₀ : Mem} {tblA out n sp i : Nat} {s : State}
    (qo : out + 4 ≤ 2 ^ 64) (ha : AtLoop base ra m₀ tblA out n sp i s) (hi : i = n) :
    Runs (cellAt base) (frameEvent sp (okAccess tblA out n)) 4 s (fun s' ↦
      s'.mem = write32 m₀ (s.getX 1#5) ((s.getX 11#5).setWidth 32) ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨hm, hf, hpc, h10, h12, h11, hin⟩ := ha
  have ⟨h0, h1, h2, hsp, h30⟩ := hf
  have hc : (s.getX 2#5).toNat ≤ (s.getX 12#5).toNat := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_cs, sub_flags32, cond_ne_mk,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, BitVec.add_zero,
    exec_subsShift, exec_bCond, exec_strW, exec_ret, hc, hm, h30]
  refine Or.inr ⟨rfl, ?_, ?_⟩ <;> simp only [h1] <;> omega

theorem loop {base ra : BitVec 64} {m₀ : Mem} {tblA out n sp : Nat} (qn : n < 2 ^ 32)
    (qt : tblA + 16 * n ≤ 2 ^ 64) :
    ∀ (k i : Nat) (s : State), i + k = n → AtLoop base ra m₀ tblA out n sp i s →
      Reaches (cellAt base) (frameEvent sp (okAccess tblA out n)) s (AtLoop base ra m₀ tblA out n sp n)
  | 0, i, s, hk, ha => by
    have e : i = n := by omega
    cases e
    refine reaches_here ha
  | k + 1, i, s, hk, ha =>
    (Decidable.em (read32 m₀ (BitVec.ofNat 64 (tblA + 16 * i)) = 2#32)).elim
      (fun hw ↦ reaches_runs (step_hit qn qt ha (by omega) hw) (fun s' h ↦ loop qn qt k (i + 1) s' (by omega) h))
      (fun hw ↦ reaches_runs (step_miss qn qt ha (by omega) hw) (fun s' h ↦ loop qn qt k (i + 1) s' (by omega) h))

/-! ## The count is the law's -/

theorem count_spec (s₀ : State) (tblA n : Nat) (qt : tblA + 16 * n ≤ 2 ^ 64) :
    ∀ i, i ≤ n → count s₀.mem tblA i = ((modes s₀.wordAt tblA i).filter fun m ↦ m == serving).length
  | 0, _ => rfl
  | i + 1, hi => by
    have ih := count_spec s₀ tblA n qt i (by omega)
    have hw := wordAt_eq s₀ (tblA + 16 * i) (by omega)
    simp only [modes] at ih
    simp only [count, modes, List.range_succ, List.map_append, List.filter_append, List.length_append, List.map_cons,
      List.map_nil, ih, hw]
    refine (Decidable.em (read32 s₀.mem (BitVec.ofNat 64 (tblA + 16 * i)) = 2#32)).elim (fun h ↦ ?_) (fun h ↦ ?_)
    · simp only [h, ↓reduceIte]
      refine rfl
    · have hb : ((read32 s₀.mem (BitVec.ofNat 64 (tblA + 16 * i))).toNat == serving) = false := by
        simp only [serving, beq_eq_false_iff_ne, ne_eq]
        refine fun e ↦ h (BitVec.eq_of_toNat_eq e)
      simp only [h, ↓reduceIte, List.filter_cons, hb, List.filter_nil, List.length_nil, Bool.false_eq_true]

/-! ## From `okAccess` to the law's footprint and the stack clause -/

theorem ok_load {tblA out n : Nat} {acc : Access} {a : Nat} (hok : okAccess tblA out n acc)
    (hst : acc.store = false) (qt : tblA + 16 * n ≤ 2 ^ 64) (ha : a < 2 ^ 64)
    (ht : acc.touches (BitVec.ofNat 64 a)) : within a tblA (16 * n) :=
  Or.elim hok (fun h ↦ touches_inside h.2 qt ha ht) (fun h ↦ absurd (hst.symm.trans h.1) (fun c ↦ nomatch c))

theorem ok_store {tblA out n : Nat} {acc : Access} {a : Nat} (hok : okAccess tblA out n acc)
    (hst : acc.store = true) (qo : out + 4 ≤ 2 ^ 64) (ha : a < 2 ^ 64)
    (ht : acc.touches (BitVec.ofNat 64 a)) : within a out 4 :=
  Or.elim hok (fun h ↦ absurd (h.1.symm.trans hst) (fun c ↦ nomatch c)) (fun h ↦ touches_inside h.2 qo ha ht)

theorem ok_above {tblA out n sp limit : Nat} {acc : Access} {a : Nat} (hok : okAccess tblA out n acc)
    (qt : tblA + 16 * n ≤ 2 ^ 64) (qo : out + 4 ≤ 2 ^ 64) (hot : outsideStack limit sp tblA (16 * n))
    (hoo : outsideStack limit sp out 4) (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a))
    (hla : limit ≤ a) : sp ≤ a :=
  Or.elim hok (fun h ↦ inside_above h.2 qt hot ha ht hla) (fun h ↦ inside_above h.2 qo hoo ha ht hla)

theorem keeps_x : ∀ r, r < 31 → 18 ≤ r → keepsX (Cell.TickSlotsAarch64.words.map decode) r = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 31 → 18 ≤ r → keepsX insts r = true)

theorem keeps_v : ∀ r, r < 16 → 8 ≤ r → keepsV (Cell.TickSlotsAarch64.words.map decode) (BitVec.ofNat 5 r) = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 16 → 8 ≤ r → keepsV insts (BitVec.ofNat 5 r) = true)

/-! ## The law -/

theorem slots_call (base : BitVec 64) (s₀ : State) (limit tblA out n sp : Nat) (h0 : (s₀.xn 0).toNat = tblA)
    (h1 : (s₀.xn 1).toNat = out) (h2 : (s₀.xn 2).toNat = n) (hsp : s₀.sp.toNat = sp) (hpre : pre tblA out n)
    (hpc : s₀.pc = base) (hout : 4 * Cell.TickSlotsAarch64.words.length ≤ (s₀.xn 30 - base).toNat)
    (hot : outsideStack limit sp tblA (16 * n)) (hoo : outsideStack limit sp out 4) :
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns (cellAt base) s₀ k s₁ log ∧
      footprint tblA out n (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional tblA out n s₀.wordAt s₁.wordAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events (cellAt base) k s₀) := by
  have ⟨qn, qt, qo⟩ := hpre
  have hpc0 : s₀.pc = base + 0#64 := by
    simp only [BitVec.add_zero]
    refine hpc
  have hf : Args (s₀.getX 30#5) tblA out n sp s₀ := ⟨h0, h1, h2, hsp, rfl⟩
  have hreach : Reaches (cellAt base) (frameEvent sp (okAccess tblA out n)) s₀ (fun s' ↦
      read32 s'.mem (BitVec.ofNat 64 out) = BitVec.ofNat 32 (count s₀.mem tblA n) ∧ s'.pc = s₀.getX 30#5 ∧
      s'.sp.toNat = sp) :=
    reaches_runs (entry hf hpc0) (fun s₁ a₁ ↦ reaches_trans (loop qn qt n 0 s₁ (by omega) a₁) (fun s₂ a₂ ↦
      reaches_runs (finish qo a₂ rfl) (fun s₃ a₃ ↦ reaches_here ⟨by
        have ⟨_, hf₂, _, _, _, h11, _⟩ := a₂
        simp only [a₃.1]
        refine (read32_write32_at _ _ _ out hf₂.2.1).trans (setWidth32_of_toNat h11), a₃.2.1, a₃.2.2⟩)))
  have ⟨k, s₁, log, hrun, hev, hcnt, hret, hsp1⟩ := hreach
  have hG : ∀ a, a ∈ log → okAccess tblA out n a := fun a ha ↦ by
    have ⟨e, he, hacc⟩ := log_events _ s₀ s₁ _ hrun a ha
    refine (hev e he).2.2 a hacc
  have hstack : respectsStack limit (events (cellAt base) k s₀) :=
    respectsStack_of_fixed (fun e he ↦ ⟨(hev e he).1, (hev e he).2.1, fun acc hacc a ha ht hla ↦
      ok_above ((hev e he).2.2 acc hacc) qt qo hot hoo ha ht hla⟩)
  have hRet : Returns (cellAt base) s₀ k s₁ log := returns_of_run hpc hrun hret (fetch_none_of_far hout)
  have hfun : functional tblA out n s₀.wordAt s₁.wordAt := by
    have hc := count_le s₀.mem tblA n
    simp only [functional, CountLaw, wordAt_eq s₁ out qo, hcnt, ← count_spec s₀ tblA n qt n (Nat.le_refl n),
      BitVec.toNat_ofNat]
    omega
  refine ⟨k, s₁, log, hRet, ⟨fun a hl ↦ ?_, fun a hl ↦ ?_, fun a hn ↦ ?_⟩, hfun,
    returnsAapcs64_of_run hrun hret hsp1 keeps_x keeps_v, hstack⟩
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_load (hG acc hmem) hst qt ha ht
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_store (hG acc hmem) hst qo ha ht
  · refine (Decidable.em (a < 2 ^ 64)).elim (fun ha ↦ ?_) (fun ha ↦ ?_)
    · simp only [byteAt_eq _ _ ha, byteAt_eq _ _ ha]
      refine run_mem _ _ s₀ s₁ _ hrun (fun ac hac hst ht ↦ hn (ok_store (hG ac hac) hst qo ha ht))
    · simp only [State.byteAt, ha, ↓reduceIte]

theorem law_aarch64_proof : law_aarch64 :=
  fun base s₀ limit hpre hpc hout _ hot hoo _ _ ↦
    slots_call base s₀ limit _ _ _ _ rfl rfl rfl rfl hpre hpc hout hot hoo
