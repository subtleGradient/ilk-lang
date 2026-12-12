/-! Proofs of the closed laws of `tick:render`: facts about the law's own definitions, not about machine words. -/

open IlkLean.Linux Tick

theorem dec_length : ∀ w n, (dec w n).length = w
  | 0, _ => rfl
  | w + 1, n => by simp only [dec, List.length_append, dec_length w (n / 10), List.length_singleton]

theorem update_length (t c : Nat) : (update t c).length = 41 := by
  simp only [update, List.length_append, dec_length]
  refine rfl

theorem render_length_proof : render_length := by
  refine fun t c => ?_
  simp only [render, chunk, List.length_append, update_length]
  refine rfl

theorem render_chunk_proof : render_chunk :=
  fun t c => ⟨update t c, List.ne_nil_of_length_pos (by have h := update_length t c; omega), rfl⟩

theorem ex_render_proof : ex_render := by refine (?_ : _ = _); decide +kernel
theorem ex_render_wide_proof : ex_render_wide := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_hex_proof : ex_hex := by refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_head_proof : ex_head := by refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_not_found_proof : ex_not_found := by refine ⟨?_, ?_⟩ <;> decide +kernel


/-! # Proof: `tick:render/aarch64` obeys `law_aarch64` (it returns; footprint, functional law, return, stack)

AI-owned. The statement is `law_aarch64` in `laws/render.aarch64.ilk.lean`; `ilk prove` pins this proof to it. It
follows [the `slots` proof](slots.ilk.lean) and, behind it, `gather`'s. What is new here:

1. **Data after the code.** Words 29 to 40 of the cell are its template. The proof runs the 29 instructions alone
   (`codeAt`), so that the closed checks on "every instruction" (`keeps_x`) are about words that run, and the library's
   `run_prefix` carries the run to the whole cell (`cellAt`), which is what the law names.
2. **The buffer as a function of the offset.** `BytesAre mem out n f` (library, Mem.lean): the n bytes at `out` are
   `f 0, f 1, …`. The copy loop extends it a word at a time over the template's bytes `tb`; each digit is one
   `upd` (`fT`, then `fC`). At the end the 48 bytes are `fC t c 5`, and `out_is_render` evaluates that function at
   the 47 offsets and compares it, element by element, with `Tick.render t c` taken apart (`render_bv`).
3. **Digits.** `d10 k n` is n divided by ten k times, the way both the cell (`udiv` in a loop) and `Tick.dec`
   (recursion) nest it, so the two sides meet as the same terms. `udiv` by the constant 10 never divides by zero.
4. **No request byte.** Every access is `okAccess`: a load inside the template or a store inside `out`. -/
open IlkLean.A64

/-! ## The cell, decoded: its 29 instructions, and its 12 words of data -/

def insts : List Inst := [
  .adr 0x0#2 0x0001d#19 0x09#5,               --  0  adr x9, L6
  .movz true 0x0#2 0x0000#16 0x0a#5,          --  1  mov x10, #0
  .ldrW 0x0a#5 true 0x09#5 0x0b#5,            --  2  L1: ldr w11, [x9, x10, lsl #2]
  .strW 0x0a#5 true 0x00#5 0x0b#5,            --  3  str w11, [x0, x10, lsl #2]
  .addImm false 0x001#12 0x0a#5 0x0a#5,       --  4  add x10, x10, #1
  .subsImmW false 0x00c#12 0x0a#5 0x1f#5,     --  5  cmp w10, #12
  .bCond 0x7fffc#19 0x1#4,                    --  6  b.ne L1
  .movz true 0x0#2 0x000a#16 0x0c#5,          --  7  mov x12, #10
  .movz true 0x0#2 0x0018#16 0x0a#5,          --  8  mov x10, #24
  .udiv 0x0c#5 0x01#5 0x0d#5,                 --  9  L2: udiv x13, x1, x12
  .msub 0x0c#5 0x01#5 0x0d#5 0x0e#5,          -- 10  msub x14, x13, x12, x1
  .addImm false 0x030#12 0x0e#5 0x0e#5,       -- 11  add x14, x14, #48
  .strb 0x0a#5 0x00#5 0x0e#5,                 -- 12  strb w14, [x0, x10]
  .orrShift 0x0d#5 0x00#6 0x1f#5 0x01#5,      -- 13  mov x1, x13
  .subsImmW false 0x00f#12 0x0a#5 0x1f#5,     -- 14  cmp w10, #15
  .bCond 0x00003#19 0x0#4,                    -- 15  b.eq L3
  .subsImmW false 0x001#12 0x0a#5 0x0a#5,     -- 16  subs w10, w10, #1
  .b 0x3fffff8#26,                            -- 17  b L2
  .movz true 0x0#2 0x0020#16 0x0a#5,          -- 18  L3: mov x10, #32
  .udiv 0x0c#5 0x02#5 0x0d#5,                 -- 19  L4: udiv x13, x2, x12
  .msub 0x0c#5 0x02#5 0x0d#5 0x0e#5,          -- 20  msub x14, x13, x12, x2
  .addImm false 0x030#12 0x0e#5 0x0e#5,       -- 21  add x14, x14, #48
  .strb 0x0a#5 0x00#5 0x0e#5,                 -- 22  strb w14, [x0, x10]
  .orrShift 0x0d#5 0x00#6 0x1f#5 0x02#5,      -- 23  mov x2, x13
  .subsImmW false 0x01c#12 0x0a#5 0x1f#5,     -- 24  cmp w10, #28
  .bCond 0x00003#19 0x0#4,                    -- 25  b.eq L5
  .subsImmW false 0x001#12 0x0a#5 0x0a#5,     -- 26  subs w10, w10, #1
  .b 0x3fffff8#26,                            -- 27  b L4
  .ret 0x1e#5                                 -- 28  L5: ret
]

theorem insts_ok : (Cell.TickRenderAarch64.words.take 29).map decode = insts := rfl

-- The instructions alone, and the whole cell as the law writes it.
abbrev codeAt (base : BitVec 64) : Env :=
  { base := base, code := Cell.TickRenderAarch64.words.take 29, allow := allowAll }

abbrev cellAt (base : BitVec 64) : Env :=
  { base := base, code := Cell.TickRenderAarch64.words, allow := allowAll }

theorem instAt_code (base k : BitVec 64) :
    instAt (codeAt base) (base + k) = if k.toNat % 4 = 0 then insts[k.toNat / 4]? else none := by
  simp only [← insts_ok]
  refine instAt_base_add base _ _ k

/-- Word j of the template (word 29 + j of the cell). -/
def tw : Nat → BitVec 32
  | 0 => 0x0a0d3932#32
  | 1 => 0x7263733c#32
  | 2 => 0x3e747069#32
  | 3 => 0x30222874#32
  | 4 => 0x30303030#32
  | 5 => 0x30303030#32
  | 6 => 0x222c2230#32
  | 7 => 0x30303030#32
  | 8 => 0x3c292230#32
  | 9 => 0x7263732f#32
  | 10 => 0x3e747069#32
  | 11 => 0x000a0d0a#32
  | _ => 0#32

/-- Byte i of the template: `Tick.render 0 0` and a zero byte. -/
def tb : Nat → BitVec 8
  | 0 => 0x32#8 | 1 => 0x39#8 | 2 => 0x0d#8 | 3 => 0x0a#8 | 4 => 0x3c#8 | 5 => 0x73#8 | 6 => 0x63#8 | 7 => 0x72#8
  | 8 => 0x69#8 | 9 => 0x70#8 | 10 => 0x74#8 | 11 => 0x3e#8 | 12 => 0x74#8 | 13 => 0x28#8 | 14 => 0x22#8 | 15 => 0x30#8
  | 16 => 0x30#8 | 17 => 0x30#8 | 18 => 0x30#8 | 19 => 0x30#8 | 20 => 0x30#8 | 21 => 0x30#8 | 22 => 0x30#8 | 23 => 0x30#8
  | 24 => 0x30#8 | 25 => 0x22#8 | 26 => 0x2c#8 | 27 => 0x22#8 | 28 => 0x30#8 | 29 => 0x30#8 | 30 => 0x30#8 | 31 => 0x30#8
  | 32 => 0x30#8 | 33 => 0x22#8 | 34 => 0x29#8 | 35 => 0x3c#8 | 36 => 0x2f#8 | 37 => 0x73#8 | 38 => 0x63#8 | 39 => 0x72#8
  | 40 => 0x69#8 | 41 => 0x70#8 | 42 => 0x74#8 | 43 => 0x3e#8 | 44 => 0x0a#8 | 45 => 0x0d#8 | 46 => 0x0a#8 | 47 => 0x00#8
  | _ => 0#8

theorem tw_ok : ∀ j, j < 12 → Cell.TickRenderAarch64.words.getD (29 + j) 0 = tw j := by decide +kernel

theorem tw_bytes : ∀ j, j < 12 → ∀ r, r < 4 → (tw j).extractLsb' (8 * r) 8 = tb (4 * j + r) := by decide +kernel

/-! ## What the cell writes: digits -/

/-- n divided by ten, k times. -/
def d10 : Nat → Nat → Nat
  | 0, n => n
  | k + 1, n => d10 k n / 10

/-- The ASCII digit of n's last decimal place. -/
def digit (n : Nat) : BitVec 8 := BitVec.ofNat 8 (48 + n % 10)

/-- The buffer after k digits of the time: the template, with offsets 24, 23, … holding t's digits from the right. -/
def fT (t : Nat) : Nat → Nat → BitVec 8
  | 0 => tb
  | k + 1 => upd (fT t k) (24 - k) (digit (d10 k t))

/-- The buffer after all ten digits of the time and k of the count (offsets 32, 31, …). -/
def fC (t c : Nat) : Nat → Nat → BitVec 8
  | 0 => fT t 10
  | k + 1 => upd (fC t c k) (32 - k) (digit (d10 k c))

theorem bytesAre_write8' {m : Mem} {lo n : Nat} {f : Nat → BitVec 8} (h : BytesAre m lo n f) (hlen : lo + n ≤ 2 ^ 64)
    (a : BitVec 64) (b : BitVec 8) (p : Nat) (ha : a.toNat = lo + p) (g : Nat → BitVec 8) (hg : upd f p b = g) :
    BytesAre (write8 m a b) lo n g :=
  hg ▸ bytesAre_write8 h hlen a b p ha

/-! ## What every access must satisfy, and the invariants -/

-- A load inside the template, or a store inside the buffer.
def okAccess (out tpl : Nat) (acc : Access) : Prop :=
  (acc.store = false ∧ acc.inside tpl 48) ∨ (acc.store = true ∧ acc.inside out 48)

-- INVARIANT (everywhere): the buffer's address is still in x0, SP has not moved, x30 is the return address.
def Args (ra : BitVec 64) (out sp : Nat) (s : State) : Prop :=
  (s.getX 0#5).toNat = out ∧ s.sp.toNat = sp ∧ s.getX 30#5 = ra

-- The template still reads as the cell's words.
def Tpl (tpl : Nat) (mem : Mem) : Prop :=
  ∀ j, j < 12 → read32 mem (BitVec.ofNat 64 (tpl + 4 * j)) = tw j

-- INVARIANT at word 2 (`L1`), `AtCopy j`: j words copied, x10 = j < 12, x9 points at the template.
def AtCopy (base ra : BitVec 64) (out tpl t c sp j : Nat) (s : State) : Prop :=
  BytesAre s.mem out (4 * j) tb ∧ Tpl tpl s.mem ∧ Args ra out sp s ∧ s.pc = base + 8#64 ∧
  (s.getX 1#5).toNat = t ∧ (s.getX 2#5).toNat = c ∧ (s.getX 9#5).toNat = tpl ∧ (s.getX 10#5).toNat = j ∧ j < 12

-- INVARIANT at word 9 (`L2`), `AtTime k`: k digits of the time written, x1 = t / 10^k, x10 = 24 - k.
def AtTime (base ra : BitVec 64) (out t c sp k : Nat) (s : State) : Prop :=
  BytesAre s.mem out 48 (fT t k) ∧ Args ra out sp s ∧ s.pc = base + 36#64 ∧ (s.getX 1#5).toNat = d10 k t ∧
  (s.getX 2#5).toNat = c ∧ s.getX 12#5 = 10#64 ∧ (s.getX 10#5).toNat = 24 - k ∧ k ≤ 9

-- INVARIANT at word 19 (`L4`), `AtCount k`: the time is written and k digits of the count, x2 = c / 10^k, x10 = 32 - k.
def AtCount (base ra : BitVec 64) (out t c sp k : Nat) (s : State) : Prop :=
  BytesAre s.mem out 48 (fC t c k) ∧ Args ra out sp s ∧ s.pc = base + 76#64 ∧ (s.getX 2#5).toNat = d10 k c ∧
  s.getX 12#5 = 10#64 ∧ (s.getX 10#5).toNat = 32 - k ∧ k ≤ 4

/-! ## Entry: words 0–1 -/

theorem entry {base ra : BitVec 64} {out tpl t c sp : Nat} {s : State} (qt : tpl + 48 ≤ 2 ^ 64)
    (htpl : tpl = base.toNat + 116) (hf : Args ra out sp s) (hpc : s.pc = base + 0#64)
    (h1 : (s.getX 1#5).toNat = t) (h2 : (s.getX 2#5).toNat = c) (htp : Tpl tpl s.mem) :
    Runs (codeAt base) (frameEvent sp (okAccess out tpl)) 2 s (AtCopy base ra out tpl t c sp 0) := by
  have ⟨h0, hsp, h30⟩ := hf
  have hb0 : BytesAre s.mem out 0 tb := fun i hi ↦ absurd hi (Nat.not_lt_zero i)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk,
    addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq, decide_eq_false_iff_not,
    Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, not_true_eq_false,
    not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_adr, exec_movz, AtCopy, Args, htp, hb0]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, h0, h1, h2, hsp, h30, htpl, and_true, true_and]
  and_intros <;> omega

/-! ## The copy loop: words 2–6 (and 7–8 after its last pass) -/

-- One word of the template, not the last: load it, store it, count. Words 2–6.
theorem copy_step {base ra : BitVec 64} {out tpl t c sp j : Nat} {s : State} (qo : out + 48 ≤ 2 ^ 64)
    (qt : tpl + 48 ≤ 2 ^ 64) (hd : out + 48 ≤ tpl ∨ tpl + 48 ≤ out) (ha : AtCopy base ra out tpl t c sp j s)
    (hj : j + 1 < 12) :
    Runs (codeAt base) (frameEvent sp (okAccess out tpl)) 5 s (AtCopy base ra out tpl t c sp (j + 1)) := by
  have ⟨hb, htp, hf, hpc, h1, h2, h9, h10, hjj⟩ := ha
  have ⟨h0, hsp, h30⟩ := hf
  have e9 : s.getX 9#5 + s.getX 10#5 <<< 2 = BitVec.ofNat 64 (tpl + 4 * j) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, h9, h10]
    omega)
  have hl : read32 s.mem (BitVec.ofNat 64 (tpl + 4 * j)) = tw j := htp j hjj
  have e0 : (s.getX 0#5 + s.getX 10#5 <<< 2).toNat = out + 4 * j := by
    simp only [BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, h0, h10]
    omega
  have hq : ¬ (BitVec.setWidth 32 (s.getX 10#5 + 1#64) = 12#32) := fun e ↦ by
    have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_setWidth, BitVec.toNat_add, BitVec.reduceToNat, h10] at e'
    omega
  have hb' : BytesAre (write32 s.mem (s.getX 0#5 + s.getX 10#5 <<< 2) (tw j)) out (4 * (j + 1)) tb :=
    bytesAre_write32 hb (by omega) _ _ e0 (tw_bytes j hjj)
  have htp' : Tpl tpl (write32 s.mem (s.getX 0#5 + s.getX 10#5 <<< 2) (tw j)) := fun j' hj' ↦
    (read32_write32_apart s.mem _ (tw j) (tpl + 4 * j') out 48 tpl 48 (by omega) (by omega) qo (by omega) (by omega)
      qt hd).trans (htp j' hj')
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk,
    addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq, decide_eq_false_iff_not,
    Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, not_true_eq_false,
    not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_ldrW, exec_strW, exec_addImm, exec_subsImmW, exec_bCond, e9, hl, hq, hb', htp', AtCopy, Args]
  refine ⟨Or.inl ⟨rfl, ?_, ?_⟩, Or.inr ⟨rfl, ?_, ?_⟩, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, h0, h1, h2, h9, h10, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

-- The last word (j = 11), then x12 = 10 and x10 = 24 for the time's digits. Words 2–8.
theorem copy_last {base ra : BitVec 64} {out tpl t c sp j : Nat} {s : State} (qo : out + 48 ≤ 2 ^ 64)
    (qt : tpl + 48 ≤ 2 ^ 64) (ha : AtCopy base ra out tpl t c sp j s) (hj : j = 11) :
    Runs (codeAt base) (frameEvent sp (okAccess out tpl)) 7 s (AtTime base ra out t c sp 0) := by
  have ⟨hb, htp, hf, hpc, h1, h2, h9, h10, hjj⟩ := ha
  have ⟨h0, hsp, h30⟩ := hf
  have e9 : s.getX 9#5 + s.getX 10#5 <<< 2 = BitVec.ofNat 64 (tpl + 4 * j) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, h9, h10]
    omega)
  have hl : read32 s.mem (BitVec.ofNat 64 (tpl + 4 * j)) = tw j := htp j hjj
  have e0 : (s.getX 0#5 + s.getX 10#5 <<< 2).toNat = out + 4 * j := by
    simp only [BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, h0, h10]
    omega
  have hq : BitVec.setWidth 32 (s.getX 10#5 + 1#64) = 12#32 := BitVec.eq_of_toNat_eq (by
    simp only [BitVec.toNat_setWidth, BitVec.toNat_add, BitVec.reduceToNat, h10]
    omega)
  have e48 : 4 * j + 4 = 48 := by omega
  have hb1 : BytesAre (write32 s.mem (s.getX 0#5 + s.getX 10#5 <<< 2) (tw j)) out (4 * j + 4) tb :=
    bytesAre_write32 hb (by omega) _ _ e0 (tw_bytes j hjj)
  have hb' : BytesAre (write32 s.mem (s.getX 0#5 + s.getX 10#5 <<< 2) (tw j)) out 48 (fT t 0) := e48 ▸ hb1
  have hd0 : d10 0 t = t := rfl
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk,
    addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq, decide_eq_false_iff_not,
    Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, not_true_eq_false,
    not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_ldrW, exec_strW, exec_addImm, exec_subsImmW, exec_bCond, exec_movz, e9, hl, hq, hb', AtTime, Args]
  refine ⟨Or.inl ⟨rfl, ?_, ?_⟩, Or.inr ⟨rfl, ?_, ?_⟩, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, h0, h1, h2, h9, h10, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

theorem copy_loop {base ra : BitVec 64} {out tpl t c sp : Nat} (qo : out + 48 ≤ 2 ^ 64) (qt : tpl + 48 ≤ 2 ^ 64)
    (hd : out + 48 ≤ tpl ∨ tpl + 48 ≤ out) :
    ∀ (n j : Nat) (s : State), j + n = 11 → AtCopy base ra out tpl t c sp j s →
      Reaches (codeAt base) (frameEvent sp (okAccess out tpl)) s (AtTime base ra out t c sp 0)
  | 0, j, s, hn, ha => reaches_runs (copy_last qo qt ha (by omega)) (fun s' h ↦ reaches_here h)
  | n + 1, j, s, hn, ha =>
    reaches_runs (copy_step qo qt hd ha (by omega)) (fun s' h ↦ copy_loop qo qt hd n (j + 1) s' (by omega) h)

/-! ## The time's ten digits: words 9–17 (and 18 after the last) -/

-- One digit, not the last (k < 9): divide by ten, write the remainder as a digit at offset 24 - k, step x10 down.
-- Words 9–17.
theorem time_step {base ra : BitVec 64} {out tpl t c sp k : Nat} {s : State} (qo : out + 48 ≤ 2 ^ 64)
    (ha : AtTime base ra out t c sp k s) (hk : k < 9) :
    Runs (codeAt base) (frameEvent sp (okAccess out tpl)) 9 s (AtTime base ra out t c sp (k + 1)) := by
  have ⟨hb, hf, hpc, hv, h2, h12, h10, hkk⟩ := ha
  have ⟨h0, hsp, h30⟩ := hf
  have hx := (s.getX 1#5).isLt
  have hs1 : d10 (k + 1) t = d10 k t / 10 := rfl
  have hq : ¬ (BitVec.setWidth 32 (s.getX 10#5) = 15#32) := fun e ↦ by
    have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_setWidth, BitVec.reduceToNat, h10] at e'
    omega
  have ea : (s.getX 0#5 + s.getX 10#5).toNat = out + (24 - k) := by
    simp only [BitVec.toNat_add, h0, h10]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk,
    addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq, decide_eq_false_iff_not,
    Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, not_true_eq_false,
    not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_udiv, exec_msub, exec_addImm, exec_strb, exec_orrShift, exec_subsImmW, exec_bCond, exec_b, h12, hq, AtTime, Args]
  refine ⟨Or.inr ⟨rfl, ?_, ?_⟩, bytesAre_write8' hb qo _ _ (24 - k) ea _
    (congrArg (upd _ _) (BitVec.eq_of_toNat_eq ?_)), ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, digit, h0, h2, h10, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

-- The last digit (k = 9): the same, then out of the loop, and x10 = 32 for the count's digits. Words 9–15 and 18.
theorem time_last {base ra : BitVec 64} {out tpl t c sp k : Nat} {s : State} (qo : out + 48 ≤ 2 ^ 64)
    (ha : AtTime base ra out t c sp k s) (hk : k = 9) :
    Runs (codeAt base) (frameEvent sp (okAccess out tpl)) 8 s (AtCount base ra out t c sp 0) := by
  have ⟨hb, hf, hpc, hv, h2, h12, h10, hkk⟩ := ha
  have ⟨h0, hsp, h30⟩ := hf
  cases hk
  have hx := (s.getX 1#5).isLt
  have hd0 : d10 0 c = c := rfl
  have hq : BitVec.setWidth 32 (s.getX 10#5) = 15#32 := BitVec.eq_of_toNat_eq (by
    simp only [BitVec.toNat_setWidth, BitVec.reduceToNat]
    omega)
  have ea : (s.getX 0#5 + s.getX 10#5).toNat = out + (24 - 9) := by
    simp only [BitVec.toNat_add, h0, h10]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk,
    addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq, decide_eq_false_iff_not,
    Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, not_true_eq_false,
    not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_udiv, exec_msub, exec_addImm, exec_strb, exec_orrShift, exec_subsImmW, exec_bCond, exec_movz, h12, hq, h30, AtCount, Args]
  refine ⟨Or.inr ⟨rfl, ?_, ?_⟩, bytesAre_write8' hb qo _ _ (24 - 9) ea _
    (congrArg (upd _ _) (BitVec.eq_of_toNat_eq ?_)), ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, digit, h0, h2, h10, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

theorem time_loop {base ra : BitVec 64} {out tpl t c sp : Nat} (qo : out + 48 ≤ 2 ^ 64) :
    ∀ (n k : Nat) (s : State), k + n = 9 → AtTime base ra out t c sp k s →
      Reaches (codeAt base) (frameEvent sp (okAccess out tpl)) s (AtCount base ra out t c sp 0)
  | 0, k, s, hn, ha => reaches_runs (time_last qo ha (by omega)) (fun s' h ↦ reaches_here h)
  | n + 1, k, s, hn, ha =>
    reaches_runs (time_step qo ha (by omega)) (fun s' h ↦ time_loop qo n (k + 1) s' (by omega) h)

/-! ## The count's five digits: words 19–27, and the return (28) -/

-- One digit, not the last (k < 4): divide by ten, write the remainder as a digit at offset 32 - k, step x10 down.
-- Words 19–27.
theorem count_step {base ra : BitVec 64} {out tpl t c sp k : Nat} {s : State} (qo : out + 48 ≤ 2 ^ 64)
    (ha : AtCount base ra out t c sp k s) (hk : k < 4) :
    Runs (codeAt base) (frameEvent sp (okAccess out tpl)) 9 s (AtCount base ra out t c sp (k + 1)) := by
  have ⟨hb, hf, hpc, hv, h12, h10, hkk⟩ := ha
  have ⟨h0, hsp, h30⟩ := hf
  have hx := (s.getX 2#5).isLt
  have hs1 : d10 (k + 1) c = d10 k c / 10 := rfl
  have hq : ¬ (BitVec.setWidth 32 (s.getX 10#5) = 28#32) := fun e ↦ by
    have e' := congrArg BitVec.toNat e
    simp only [BitVec.toNat_setWidth, BitVec.reduceToNat, h10] at e'
    omega
  have ea : (s.getX 0#5 + s.getX 10#5).toNat = out + (32 - k) := by
    simp only [BitVec.toNat_add, h0, h10]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk,
    addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq, decide_eq_false_iff_not,
    Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, not_true_eq_false,
    not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_udiv, exec_msub, exec_addImm, exec_strb, exec_orrShift, exec_subsImmW, exec_bCond, exec_b, h12, hq, AtCount, Args]
  refine ⟨Or.inr ⟨rfl, ?_, ?_⟩, bytesAre_write8' hb qo _ _ (32 - k) ea _
    (congrArg (upd _ _) (BitVec.eq_of_toNat_eq ?_)), ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, digit, h0, h10, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

-- The last digit (k = 4): the same, then out of the loop, and the return. Words 19–25 and 28.
theorem count_last {base ra : BitVec 64} {out tpl t c sp k : Nat} {s : State} (qo : out + 48 ≤ 2 ^ 64)
    (ha : AtCount base ra out t c sp k s) (hk : k = 4) :
    Runs (codeAt base) (frameEvent sp (okAccess out tpl)) 8 s (fun s' ↦ BytesAre s'.mem out 48 (fC t c 5) ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨hb, hf, hpc, hv, h12, h10, hkk⟩ := ha
  have ⟨h0, hsp, h30⟩ := hf
  cases hk
  have hx := (s.getX 2#5).isLt
  have hd0 : d10 0 c = c := rfl
  have hq : BitVec.setWidth 32 (s.getX 10#5) = 28#32 := BitVec.eq_of_toNat_eq (by
    simp only [BitVec.toNat_setWidth, BitVec.reduceToNat]
    omega)
  have ea : (s.getX 0#5 + s.getX 10#5).toNat = out + (32 - 4) := by
    simp only [BitVec.toNat_add, h0, h10]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk,
    addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq, decide_eq_false_iff_not,
    Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, not_true_eq_false,
    not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_udiv, exec_msub, exec_addImm, exec_strb, exec_orrShift, exec_subsImmW, exec_bCond, exec_ret, h12, hq, h30, AtCount, Args]
  refine ⟨Or.inr ⟨rfl, ?_, ?_⟩, bytesAre_write8' hb qo _ _ (32 - 4) ea _
    (congrArg (upd _ _) (BitVec.eq_of_toNat_eq ?_))⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, digit, h0, h10, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

theorem count_loop {base ra : BitVec 64} {out tpl t c sp : Nat} (qo : out + 48 ≤ 2 ^ 64) :
    ∀ (n k : Nat) (s : State), k + n = 4 → AtCount base ra out t c sp k s →
      Reaches (codeAt base) (frameEvent sp (okAccess out tpl)) s (fun s' ↦
        BytesAre s'.mem out 48 (fC t c 5) ∧ s'.pc = ra ∧ s'.sp.toNat = sp)
  | 0, k, s, hn, ha => reaches_runs (count_last qo ha (by omega)) (fun s' h ↦ reaches_here h)
  | n + 1, k, s, hn, ha =>
    reaches_runs (count_step qo ha (by omega)) (fun s' h ↦ count_loop qo n (k + 1) s' (by omega) h)

/-! ## The 48 bytes are the law's

`Tick.render t c` taken apart into lists of `BitVec 8` (`rb`): three constant pieces and the two numbers' digits
(`decb`, which is `Tick.dec` with each digit as a byte of the model). Then `fC t c 5`, evaluated at the offsets 0 to 46,
is `rb t c` element by element, and at 47 it is the zero byte. -/

def decb : Nat → Nat → List (BitVec 8)
  | 0, _ => []
  | w + 1, n => decb w (n / 10) ++ [BitVec.ofNat 8 (48 + n % 10)]

theorem dec_eq : ∀ w n, dec w n = (decb w n).map UInt8.ofBitVec
  | 0, _ => rfl
  | w + 1, n => by
    simp only [dec, decb, List.map_append, dec_eq w (n / 10), List.map_cons, List.map_nil]
    refine rfl

def rb (t c : Nat) : List (BitVec 8) :=
  [0x32#8, 0x39#8, 0x0d#8, 0x0a#8, 0x3c#8, 0x73#8, 0x63#8, 0x72#8, 0x69#8, 0x70#8, 0x74#8, 0x3e#8, 0x74#8, 0x28#8, 0x22#8] ++ decb 10 t ++
    [0x22#8, 0x2c#8, 0x22#8] ++ decb 5 c ++
    [0x22#8, 0x29#8, 0x3c#8, 0x2f#8, 0x73#8, 0x63#8, 0x72#8, 0x69#8, 0x70#8, 0x74#8, 0x3e#8, 0x0a#8, 0x0d#8, 0x0a#8]

theorem render_bv (t c : Nat) : render t c = (rb t c).map UInt8.ofBitVec := by
  have h41 : hex 41 = ([0x32#8, 0x39#8] : List (BitVec 8)).map UInt8.ofBitVec := by decide +kernel
  have hcr : crlf = ([0x0d#8, 0x0a#8] : List (BitVec 8)).map UInt8.ofBitVec := by decide +kernel
  have hA : ascii "<script>t(\"" = ([0x3c#8, 0x73#8, 0x63#8, 0x72#8, 0x69#8, 0x70#8, 0x74#8, 0x3e#8, 0x74#8, 0x28#8,
      0x22#8] : List (BitVec 8)).map UInt8.ofBitVec := by decide +kernel
  have hB : ascii "\",\"" = ([0x22#8, 0x2c#8, 0x22#8] : List (BitVec 8)).map UInt8.ofBitVec := by decide +kernel
  have hC : ascii "\")</script>\n" = ([0x22#8, 0x29#8, 0x3c#8, 0x2f#8, 0x73#8, 0x63#8, 0x72#8, 0x69#8, 0x70#8, 0x74#8,
      0x3e#8, 0x0a#8] : List (BitVec 8)).map UInt8.ofBitVec := by decide +kernel
  simp only [render, chunk, update_length]
  simp only [update, dec_eq, h41, hcr, hA, hB, hC, rb, List.map_append, List.map_cons, List.map_nil, List.cons_append,
    List.nil_append, List.append_assoc]

theorem range47 : List.range 47 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22,
    23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46] := by
  decide +kernel

theorem out_is_render {mem : Nat → BitVec 8} {out t c : Nat} (h : ∀ i, i < 48 → mem (out + i) = fC t c 5 i) :
    bytesAt mem out 47 = render t c ∧ mem (out + 47) = 0#8 := by
  refine ⟨?_, ?_⟩
  · have e : (List.range 47).map (fun i ↦ mem (out + i)) = (List.range 47).map (fC t c 5) :=
      List.map_congr_left (fun i hi ↦ h i (by
        have hlt := List.mem_range.mp hi
        omega))
    simp only [bytesAt, e, render_bv]
    refine congrArg (List.map UInt8.ofBitVec) ?_
    simp only [range47, List.map_cons, List.map_nil, rb, fC, fT, upd, tb, decb, digit, d10, Nat.reduceEqDiff,
      Nat.reduceSub, ↓reduceIte, List.cons_append, List.nil_append, List.append_assoc]
  · simp only [h 47 (by omega), fC, fT, upd, tb, Nat.reduceEqDiff, Nat.reduceSub, ↓reduceIte]

/-! ## From `okAccess` to the law's footprint and the stack clause -/

theorem ok_load {out tpl : Nat} {acc : Access} {a : Nat} (hok : okAccess out tpl acc) (hst : acc.store = false)
    (qt : tpl + 48 ≤ 2 ^ 64) (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) : within a tpl 48 :=
  Or.elim hok (fun h ↦ touches_inside h.2 qt ha ht) (fun h ↦ absurd (hst.symm.trans h.1) (fun c ↦ nomatch c))

theorem ok_store {out tpl : Nat} {acc : Access} {a : Nat} (hok : okAccess out tpl acc) (hst : acc.store = true)
    (qo : out + 48 ≤ 2 ^ 64) (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) : within a out 48 :=
  Or.elim hok (fun h ↦ absurd (h.1.symm.trans hst) (fun c ↦ nomatch c)) (fun h ↦ touches_inside h.2 qo ha ht)

theorem ok_above {out tpl sp limit : Nat} {acc : Access} {a : Nat} (hok : okAccess out tpl acc)
    (qo : out + 48 ≤ 2 ^ 64) (qt : tpl + 48 ≤ 2 ^ 64) (hoo : outsideStack limit sp out 48)
    (hot : outsideStack limit sp tpl 48) (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a))
    (hla : limit ≤ a) : sp ≤ a :=
  Or.elim hok (fun h ↦ inside_above h.2 qt hot ha ht hla) (fun h ↦ inside_above h.2 qo hoo ha ht hla)

-- No instruction of the cell (its 29 instructions: the data words never run) has x18–x30 or v8–v15 as a destination.
theorem keeps_x : ∀ r, r < 31 → 18 ≤ r → keepsX ((Cell.TickRenderAarch64.words.take 29).map decode) r = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 31 → 18 ≤ r → keepsX insts r = true)

theorem keeps_v :
    ∀ r, r < 16 → 8 ≤ r → keepsV ((Cell.TickRenderAarch64.words.take 29).map decode) (BitVec.ofNat 5 r) = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 16 → 8 ≤ r → keepsV insts (BitVec.ofNat 5 r) = true)

/-! ## The law -/

theorem render_call (base : BitVec 64) (s₀ : State) (limit out t c sp tpl : Nat) (h0 : (s₀.xn 0).toNat = out)
    (h1 : (s₀.xn 1).toNat = t) (h2 : (s₀.xn 2).toNat = c) (hsp : s₀.sp.toNat = sp)
    (htpl : tpl = base.toNat + 116) (hpre : pre out tpl)
    (hmap : ∀ j, j < 12 → s₀.wordAt (tpl + 4 * j) = Cell.TickRenderAarch64.words.getD (29 + j) 0)
    (hpc : s₀.pc = base) (hout : 4 * Cell.TickRenderAarch64.words.length ≤ (s₀.xn 30 - base).toNat)
    (hoo : outsideStack limit sp out 48) (hot : outsideStack limit sp tpl 48) :
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns (cellAt base) s₀ k s₁ log ∧
      footprint out tpl (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional out t c s₁.byteAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events (cellAt base) k s₀) := by
  have ⟨qo, qt, hd⟩ := hpre
  have htp : Tpl tpl s₀.mem := fun j hj ↦
    ((wordAt_eq s₀ (tpl + 4 * j) (by omega)).symm.trans (hmap j hj)).trans (tw_ok j hj)
  have hpc0 : s₀.pc = base + 0#64 := by
    simp only [BitVec.add_zero]
    refine hpc
  have hreach : Reaches (codeAt base) (frameEvent sp (okAccess out tpl)) s₀ (fun s' ↦
      BytesAre s'.mem out 48 (fC t c 5) ∧ s'.pc = s₀.getX 30#5 ∧ s'.sp.toNat = sp) :=
    reaches_runs (entry qt htpl ⟨h0, hsp, rfl⟩ hpc0 h1 h2 htp) (fun s₁ a₁ ↦
      reaches_trans (copy_loop qo qt hd 11 0 s₁ rfl a₁) (fun s₂ a₂ ↦
        reaches_trans (time_loop qo 9 0 s₂ rfl a₂) (fun s₃ a₃ ↦ count_loop qo 4 0 s₃ rfl a₃)))
  have ⟨k, s₁, log, hrunP, hev, hbytes, hret, hsp1⟩ := hreach
  -- the run of the 29 instructions is a run of the whole cell
  have hrun : run (cellAt base) k s₀ = .ok (s₁, log) := by
    have h := run_prefix (post := Cell.TickRenderAarch64.words.drop 29) k s₀ s₁ log hrunP
    simp only [List.take_append_drop] at h
    refine h
  have hevs : events (cellAt base) k s₀ = events (codeAt base) k s₀ := by
    have h := events_prefix (post := Cell.TickRenderAarch64.words.drop 29) k s₀ s₁ log hrunP
    simp only [List.take_append_drop] at h
    refine h
  have hG : ∀ a, a ∈ log → okAccess out tpl a := fun a ha ↦ by
    have ⟨e, he, hacc⟩ := log_events _ s₀ s₁ _ hrunP a ha
    refine (hev e he).2.2 a hacc
  have hstack : respectsStack limit (events (codeAt base) k s₀) :=
    respectsStack_of_fixed (fun e he ↦ ⟨(hev e he).1, (hev e he).2.1, fun acc hacc a ha ht hla ↦
      ok_above ((hev e he).2.2 acc hacc) qo qt hoo hot ha ht hla⟩)
  have hRet : Returns (cellAt base) s₀ k s₁ log := returns_of_run hpc hrun hret (fetch_none_of_far hout)
  have hfun : functional out t c s₁.byteAt := out_is_render (fun i hi ↦ by
    simp only [byteAt_eq s₁ (out + i) (by omega)]
    refine hbytes i hi)
  refine ⟨k, s₁, log, hRet, ⟨fun a hl ↦ ?_, fun a hl ↦ ?_, fun a hn ↦ ?_⟩, hfun,
    returnsAapcs64_of_run hrunP hret hsp1 keeps_x keeps_v, hevs ▸ hstack⟩
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_load (hG acc hmem) hst qt ha ht
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_store (hG acc hmem) hst qo ha ht
  · refine (Decidable.em (a < 2 ^ 64)).elim (fun ha ↦ ?_) (fun ha ↦ ?_)
    · simp only [byteAt_eq _ _ ha, byteAt_eq _ _ ha]
      refine run_mem _ _ s₀ s₁ _ hrun (fun ac hac hst ht ↦ hn (ok_store (hG ac hac) hst qo ha ht))
    · simp only [State.byteAt, ha, ↓reduceIte]

theorem law_aarch64_proof : law_aarch64 :=
  fun base s₀ limit hpre hmap hpc hout _ hoo hot _ _ ↦
    render_call base s₀ limit _ _ _ _ _ rfl rfl rfl rfl rfl hpre hmap hpc hout hoo hot
