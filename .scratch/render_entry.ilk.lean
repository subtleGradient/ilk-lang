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
    BitVec.add_zero,
    exec_adr, exec_movz, AtCopy, Args, htp, hb0]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_mul, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,
      BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, h0, h1, h2, hsp, h30, htpl, and_true, true_and]

