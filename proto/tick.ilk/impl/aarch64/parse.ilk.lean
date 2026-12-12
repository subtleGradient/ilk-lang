/-! Proofs of the closed laws of `tick:parse`: facts about the law's own definitions, by evaluation and by
`List.foldl_append`. The proof about the cell's words follows them. -/

open IlkLean.Linux Tick

theorem split_any_way_proof : split_any_way := fun _ _ _ => List.foldl_append

theorem verdict_range_proof : verdict_range := by
  refine fun ⟨k, h, n⟩ => ?_
  simp only [verdict, drop, serve, notFound, pending]
  repeat (first | omega | split)

theorem ex_served_proof : ex_served := by refine (?_ : _ = _); decide +kernel
theorem ex_served_bare_proof : ex_served_bare := by refine (?_ : _ = _); decide +kernel
theorem ex_bare_cr_proof : ex_bare_cr := by refine (?_ : _ = _); decide +kernel
theorem ex_unfinished_proof : ex_unfinished := by refine (?_ : _ = _); decide +kernel
theorem ex_bare_lf_proof : ex_bare_lf := by refine (?_ : _ = _); decide +kernel
theorem ex_other_target_proof : ex_other_target := by refine (?_ : _ = _); decide +kernel
theorem ex_http10_proof : ex_http10 := by refine (?_ : _ = _); decide +kernel
theorem ex_lower_method_proof : ex_lower_method := by refine (?_ : _ = _); decide +kernel
theorem ex_query_proof : ex_query := by refine (?_ : _ = _); decide +kernel
theorem ex_empty_lines_proof : ex_empty_lines := by refine (?_ : _ = _); decide +kernel
theorem ex_pipelined_proof : ex_pipelined := by refine (?_ : _ = _); decide +kernel
theorem ex_after_404_proof : ex_after_404 := by refine (?_ : _ = _); decide +kernel
theorem ex_nothing_proof : ex_nothing := by refine (?_ : _ = _); decide +kernel
theorem ex_binary_proof : ex_binary := by refine (?_ : _ = _); decide +kernel


/-! # Proof: `tick:parse/aarch64` obeys `law_aarch64` (it returns; footprint, functional law, return, stack)

AI-owned. The statement is `law_aarch64` in `laws/parse.aarch64.ilk.lean`; `ilk prove` pins this proof to it. It
follows [the `render` proof](render.ilk.lean) (data after the code, `run_prefix`) and `slots`. How it goes:

1. **Registers.** x5, x6, x7 hold the law's `k`, `h`, `n` as numbers (`St`), small enough that every W compare reads
   them whole: the fields come from one u32 (`entry`: AND, UBFX, LSR), k and h stay below 256 and n below 65536
   because n only grows below R. x10 counts the bytes done. Nothing is stored until the loop is over, so the memory
   is the entry memory `m₀` throughout the loop.
2. **One byte is `Tick.step`.** `iter` splits the way `step` does (h = 4, h = 5, R ≤ n, or the byte counts) and runs
   the matching straight-line blocks; where the byte counts, the request-line match (`k_phase`: `kNew`) and the
   line-end scanner (`h_phase`: `Tick.scan`) are separate stretches of the cell, cut at words 20, 29 and 48. Each block
   lemma is one path through the cell, stated for the case's numbers, proved by rewriting as in `gather`.
3. **All the bytes are `Tick.feed`.** `fd m₀ buf st i` is `step` folded over the first i bytes of the buffer as they
   were at entry; the loop is a recursive theorem over the bytes left, and `fd_spec` shows `fd` is the law's `feed`
   of the law's `bytesAt`. No split of the input is special: the state is all that crosses a call.
4. **The end.** The state is packed back into its u32 (`pack3`), stored, and the verdict is one of five paths
   (`v_phase`: `Tick.verdict`), stored in the other word.
5. **Compares.** Every `cmp w, #imm` leaves its flags as a record (`sub_flags32`, library, where the reason is given);
   `w32_eq` and `w32_le` turn a branch condition into a fact about the number in the register. -/
open IlkLean.A64

/-! ## The cell, decoded: its 69 instructions, and its 4 words of data -/

def insts : List Inst := [
  .ldrW 0x1f#5 false 0x00#5 0x04#5,           --  0  ldr w4, [x0, xzr]
  .andImm true 0x00#6 0x07#6 0x04#5 0x05#5,   --  1  and x5, x4, #0xff
  .ubfm 0x08#6 0x0f#6 0x04#5 0x06#5,          --  2  ubfx x6, x4, #8, #8
  .ubfm 0x10#6 0x3f#6 0x04#5 0x07#5,          --  3  lsr x7, x4, #16
  .adr 0x0#2 0x00041#19 0x09#5,               --  4  adr x9, L15
  .movz true 0x0#2 0x0000#16 0x0a#5,          --  5  mov x10, #0
  .subsShift 0x03#5 0x00#6 0x0a#5 0x1f#5,     --  6  L1: cmp x10, x3
  .bCond 0x0002b#19 0x2#4,                    --  7  b.cs L12
  .ldrb 0x0a#5 0x02#5 0x0b#5,                 --  8  ldrb w11, [x2, x10]
  .addImm false 0x001#12 0x0a#5 0x0a#5,       --  9  add x10, x10, #1
  .subsImmW false 0x004#12 0x06#5 0x1f#5,     -- 10  cmp w6, #4
  .bCond 0x00005#19 0x1#4,                    -- 11  b.ne L2
  .subsImmW false 0x010#12 0x05#5 0x1f#5,     -- 12  cmp w5, #16
  .bCond 0x7fff9#19 0x1#4,                    -- 13  b.ne L1
  .movz true 0x0#2 0x0005#16 0x06#5,          -- 14  mov x6, #5
  .b 0x3fffff7#26,                            -- 15  b L1
  .subsImmW false 0x005#12 0x06#5 0x1f#5,     -- 16  L2: cmp w6, #5
  .bCond 0x7fff5#19 0x0#4,                    -- 17  b.eq L1
  .subsImmW true 0x004#12 0x07#5 0x1f#5,      -- 18  cmp w7, #4, lsl #12
  .bCond 0x7fff3#19 0x2#4,                    -- 19  b.cs L1
  .subsImmW false 0x010#12 0x05#5 0x1f#5,     -- 20  cmp w5, #16
  .bCond 0x00006#19 0x2#4,                    -- 21  b.cs L3
  .ldrb 0x05#5 0x09#5 0x0c#5,                 -- 22  ldrb w12, [x9, x5]
  .subsShift 0x0b#5 0x00#6 0x0c#5 0x1f#5,     -- 23  cmp x12, x11
  .bCond 0x00004#19 0x1#4,                    -- 24  b.ne L4
  .addImm false 0x001#12 0x05#5 0x05#5,       -- 25  add x5, x5, #1
  .b 0x0000003#26,                            -- 26  b L5
  .bCond 0x00002#19 0x0#4,                    -- 27  L3: b.eq L5
  .movz true 0x0#2 0x0011#16 0x05#5,          -- 28  L4: mov x5, #17
  .subsImmW false 0x00d#12 0x0b#5 0x1f#5,     -- 29  L5: cmp w11, #13
  .bCond 0x00007#19 0x1#4,                    -- 30  b.ne L7
  .subsImmW false 0x002#12 0x06#5 0x1f#5,     -- 31  cmp w6, #2
  .bCond 0x00003#19 0x0#4,                    -- 32  b.eq L6
  .movz true 0x0#2 0x0001#16 0x06#5,          -- 33  mov x6, #1
  .b 0x000000e#26,                            -- 34  b L11
  .movz true 0x0#2 0x0003#16 0x06#5,          -- 35  L6: mov x6, #3
  .b 0x000000c#26,                            -- 36  b L11
  .subsImmW false 0x00a#12 0x0b#5 0x1f#5,     -- 37  L7: cmp w11, #10
  .bCond 0x00005#19 0x1#4,                    -- 38  b.ne L8
  .subsImmW false 0x001#12 0x06#5 0x1f#5,     -- 39  cmp w6, #1
  .bCond 0x00005#19 0x0#4,                    -- 40  b.eq L9
  .subsImmW false 0x003#12 0x06#5 0x1f#5,     -- 41  cmp w6, #3
  .bCond 0x00005#19 0x0#4,                    -- 42  b.eq L10
  .movz true 0x0#2 0x0000#16 0x06#5,          -- 43  L8: mov x6, #0
  .b 0x0000004#26,                            -- 44  b L11
  .movz true 0x0#2 0x0002#16 0x06#5,          -- 45  L9: mov x6, #2
  .b 0x0000002#26,                            -- 46  b L11
  .movz true 0x0#2 0x0004#16 0x06#5,          -- 47  L10: mov x6, #4
  .addImm false 0x001#12 0x07#5 0x07#5,       -- 48  L11: add x7, x7, #1
  .b 0x3ffffd5#26,                            -- 49  b L1
  .orrShift 0x06#5 0x08#6 0x05#5 0x04#5,      -- 50  L12: orr x4, x5, x6, lsl #8
  .orrShift 0x07#5 0x10#6 0x04#5 0x04#5,      -- 51  orr x4, x4, x7, lsl #16
  .strW 0x1f#5 false 0x00#5 0x04#5,           -- 52  str w4, [x0, xzr]
  .movz true 0x0#2 0x0003#16 0x08#5,          -- 53  mov x8, #3
  .subsImmW false 0x005#12 0x06#5 0x1f#5,     -- 54  cmp w6, #5
  .bCond 0x0000c#19 0x0#4,                    -- 55  b.eq L14
  .subsImmW false 0x004#12 0x06#5 0x1f#5,     -- 56  cmp w6, #4
  .bCond 0x00006#19 0x1#4,                    -- 57  b.ne L13
  .movz true 0x0#2 0x0001#16 0x08#5,          -- 58  mov x8, #1
  .subsImmW false 0x010#12 0x05#5 0x1f#5,     -- 59  cmp w5, #16
  .bCond 0x00007#19 0x0#4,                    -- 60  b.eq L14
  .movz true 0x0#2 0x0002#16 0x08#5,          -- 61  mov x8, #2
  .b 0x0000005#26,                            -- 62  b L14
  .movz true 0x0#2 0x0002#16 0x08#5,          -- 63  L13: mov x8, #2
  .subsImmW true 0x004#12 0x07#5 0x1f#5,      -- 64  cmp w7, #4, lsl #12
  .bCond 0x00002#19 0x2#4,                    -- 65  b.cs L14
  .movz true 0x0#2 0x0000#16 0x08#5,          -- 66  mov x8, #0
  .strW 0x1f#5 false 0x01#5 0x08#5,           -- 67  L14: str w8, [x1, xzr]
  .ret 0x1e#5                                 -- 68  ret
]

theorem insts_ok : (Cell.TickParseAarch64.words.take 69).map decode = insts := rfl

-- The instructions alone, and the whole cell as the law writes it.
abbrev codeAt (base : BitVec 64) : Env :=
  { base := base, code := Cell.TickParseAarch64.words.take 69, allow := allowAll }

abbrev cellAt (base : BitVec 64) : Env :=
  { base := base, code := Cell.TickParseAarch64.words, allow := allowAll }

theorem instAt_code (base k : BitVec 64) :
    instAt (codeAt base) (base + k) = if k.toNat % 4 = 0 then insts[k.toNat / 4]? else none := by
  simp only [← insts_ok]
  refine instAt_base_add base _ _ k

-- The three bit-field immediates of the entry: `and #0xff`, `ubfx #8, #8`, `lsr #16`.
theorem mask_ff : decodeBitMasks true 0x07#6 0x00#6 true = some (0xff#64, 0xff#64) := rfl
theorem mask_ubfx : decodeBitMasks true 0x0f#6 0x08#6 false = some (0xff000000000000ff#64, 0xff#64) := rfl
theorem mask_lsr : decodeBitMasks true 0x3f#6 0x10#6 false = some (0xffffffffffffffff#64, 0x0000ffffffffffff#64) := rfl

theorem bits_w8 : ∀ i, i < 8 → (0xff000000000000ff#64).getLsbD i = true := of_decide_eq_true rfl

/-- Byte i of the cell's table (words 69 to 72): `Tick.reqLine`. -/
def rl : Nat → BitVec 8
  | 0 => 0x47#8 | 1 => 0x45#8 | 2 => 0x54#8 | 3 => 0x20#8 | 4 => 0x2f#8 | 5 => 0x20#8 | 6 => 0x48#8 | 7 => 0x54#8
  | 8 => 0x54#8 | 9 => 0x50#8 | 10 => 0x2f#8 | 11 => 0x31#8 | 12 => 0x2e#8 | 13 => 0x31#8 | 14 => 0x0d#8 | 15 => 0x0a#8
  | _ => 0#8

theorem rl_ok : ∀ i, i < 16 →
    (Cell.TickParseAarch64.words.getD (69 + i / 4) 0).extractLsb' (8 * (i % 4)) 8 = rl i := by decide +kernel

theorem rl_req : ∀ k, k < 16 → reqLine.getD k 0 = UInt8.ofBitVec (rl k) := by decide +kernel

/-! ## The law's side: `step`, `scan` and `verdict`, one case at a time -/

/-- The k of `Tick.step`, where the byte counts. -/
def kNew (k : Nat) (b : UInt8) : Nat :=
  if k < 16 ∧ reqLine.getD k 0 = b then k + 1 else if k = 16 then 16 else 17

theorem lf_ne_cr : ¬ (lf = cr) := by decide

theorem ofBitVec_cr {b : BitVec 8} (h : b = 13#8) : UInt8.ofBitVec b = cr := congrArg UInt8.ofBitVec h
theorem ofBitVec_ncr {b : BitVec 8} (h : ¬ b = 13#8) : ¬ UInt8.ofBitVec b = cr :=
  fun e ↦ h (congrArg UInt8.toBitVec e)
theorem ofBitVec_lf {b : BitVec 8} (h : b = 10#8) : UInt8.ofBitVec b = lf := congrArg UInt8.ofBitVec h
theorem ofBitVec_nlf {b : BitVec 8} (h : ¬ b = 10#8) : ¬ UInt8.ofBitVec b = lf :=
  fun e ↦ h (congrArg UInt8.toBitVec e)

theorem step_h4_16 {k h n : Nat} (b : UInt8) (hh : h = 4) (hk : k = 16) : Tick.step (k, h, n) b = (k, 5, n) := by
  simp only [Tick.step, hh, hk, ↓reduceIte]

theorem step_h4_ne {k h n : Nat} (b : UInt8) (hh : h = 4) (hk : ¬ k = 16) : Tick.step (k, h, n) b = (k, h, n) := by
  simp only [Tick.step, hh, hk, ↓reduceIte]

theorem step_h5 {k h n : Nat} (b : UInt8) (hh4 : ¬ h = 4) (hh : h = 5) : Tick.step (k, h, n) b = (k, h, n) := by
  simp only [Tick.step, hh4, hh, Nat.reduceEqDiff, ↓reduceIte, true_or]

theorem step_full {k h n : Nat} (b : UInt8) (hh4 : ¬ h = 4) (hn : 16384 ≤ n) :
    Tick.step (k, h, n) b = (k, h, n) := by
  simp only [Tick.step, R, hh4, hn, ↓reduceIte, or_true]

theorem step_act {k h n : Nat} (b : UInt8) (hh4 : ¬ h = 4) (hh5 : ¬ h = 5) (hn : ¬ (16384 ≤ n)) :
    Tick.step (k, h, n) b = (kNew k b, scan h b, n + 1) := by
  simp only [Tick.step, R, kNew, hh4, hh5, hn, ↓reduceIte, or_self]

theorem kNew_match {k : Nat} {b : UInt8} (hk : k < 16) (hm : reqLine.getD k 0 = b) : kNew k b = k + 1 := by
  simp only [kNew, hk, hm, and_self, ↓reduceIte]

theorem kNew_miss {k : Nat} {b : UInt8} (hk : k < 16) (hm : ¬ reqLine.getD k 0 = b) : kNew k b = 17 := by
  have h16 : ¬ k = 16 := by omega
  simp only [kNew, hk, hm, h16, and_false, ↓reduceIte]

theorem kNew_16 {k : Nat} (b : UInt8) (hk : k = 16) : kNew k b = k := by
  simp only [kNew, hk, Nat.lt_irrefl, false_and, ↓reduceIte]

theorem kNew_gt {k : Nat} (b : UInt8) (hk : 16 ≤ k) (hk' : ¬ k = 16) : kNew k b = 17 := by
  have hlt : ¬ k < 16 := by omega
  simp only [kNew, hlt, hk', false_and, ↓reduceIte]

theorem scan_cr2 {h : Nat} {b : UInt8} (hb : b = cr) (hh : h = 2) : scan h b = 3 := by
  simp only [scan, hb, hh, ↓reduceIte]

theorem scan_cr {h : Nat} {b : UInt8} (hb : b = cr) (hh : ¬ h = 2) : scan h b = 1 := by
  simp only [scan, hb, hh, ↓reduceIte]

theorem scan_lf1 {h : Nat} {b : UInt8} (hb : b = lf) (hh : h = 1) : scan h b = 2 := by
  simp only [scan, hb, hh, lf_ne_cr, and_self, ↓reduceIte]

theorem scan_lf3 {h : Nat} {b : UInt8} (hb : b = lf) (hh1 : ¬ h = 1) (hh : h = 3) : scan h b = 4 := by
  have h31 : ¬ (3 = 1) := by omega
  simp only [scan, hb, hh, lf_ne_cr, h31, and_false, and_self, ↓reduceIte]

theorem scan_lf0 {h : Nat} {b : UInt8} (hb : b = lf) (hh1 : ¬ h = 1) (hh3 : ¬ h = 3) : scan h b = 0 := by
  simp only [scan, hb, hh1, hh3, lf_ne_cr, and_false, ↓reduceIte]

theorem scan_other {h : Nat} {b : UInt8} (hb : ¬ b = cr) (hl : ¬ b = lf) : scan h b = 0 := by
  simp only [scan, hb, hl, false_and, ↓reduceIte]

theorem verdict_drop {k h n : Nat} (hh : h = 5) : verdict (k, h, n) = 3 := by
  simp only [verdict, drop, hh, ↓reduceIte]

theorem verdict_serve {k h n : Nat} (hh : h = 4) (hk : k = 16) : verdict (k, h, n) = 1 := by
  have h45 : ¬ (4 = 5) := by omega
  simp only [verdict, serve, hh, hk, h45, ↓reduceIte]

theorem verdict_nf4 {k h n : Nat} (hh : h = 4) (hk : ¬ k = 16) : verdict (k, h, n) = 2 := by
  have h45 : ¬ (4 = 5) := by omega
  simp only [verdict, notFound, hh, hk, h45, ↓reduceIte]

theorem verdict_nfR {k h n : Nat} (hh5 : ¬ h = 5) (hh4 : ¬ h = 4) (hn : 16384 ≤ n) : verdict (k, h, n) = 2 := by
  simp only [verdict, notFound, R, hh5, hh4, hn, ↓reduceIte]

theorem verdict_pend {k h n : Nat} (hh5 : ¬ h = 5) (hh4 : ¬ h = 4) (hn : ¬ (16384 ≤ n)) :
    verdict (k, h, n) = 0 := by
  simp only [verdict, pending, R, hh5, hh4, hn, ↓reduceIte]

/-! ## What every access must satisfy, and the invariants -/

-- A load inside the state word, the buffer or the table; a store inside the state word or the verdict word.
def okAccess (stA vA buf len tbl : Nat) (acc : Access) : Prop :=
  (acc.store = false ∧ acc.inside stA 4) ∨ (acc.store = false ∧ acc.inside buf len) ∨
  (acc.store = false ∧ acc.inside tbl 16) ∨ (acc.store = true ∧ acc.inside stA 4) ∨
  (acc.store = true ∧ acc.inside vA 4)

-- INVARIANT (through the loop): memory is the entry memory, the arguments are in their registers, x9 points at the
-- table, SP has not moved, x30 is the return address.
def Args (ra : BitVec 64) (stA vA buf len tbl sp : Nat) (m₀ : Mem) (s : State) : Prop :=
  s.mem = m₀ ∧ (s.getX 0#5).toNat = stA ∧ (s.getX 1#5).toNat = vA ∧ (s.getX 2#5).toNat = buf ∧
  (s.getX 3#5).toNat = len ∧ (s.getX 9#5).toNat = tbl ∧ s.sp.toNat = sp ∧ s.getX 30#5 = ra

-- The parse state in its registers, each field within its size.
def St (k h n : Nat) (s : State) : Prop :=
  (s.getX 5#5).toNat = k ∧ (s.getX 6#5).toNat = h ∧ (s.getX 7#5).toNat = n ∧ k < 256 ∧ h < 256 ∧ n < 65536

-- INVARIANT at word 6 (`L1`), `AtLoop i k h n`: i bytes done (x10), the state after them in x5, x6, x7.
def AtLoop (base ra : BitVec 64) (stA vA buf len tbl sp : Nat) (m₀ : Mem) (i k h n : Nat) (s : State) : Prop :=
  Args ra stA vA buf len tbl sp m₀ s ∧ St k h n s ∧ s.pc = base + 24#64 ∧ (s.getX 10#5).toNat = i ∧ i ≤ len

-- INVARIANT at word 20, `AtK`: byte i is in x11 (zero-extended) and counts; k, h, n are still the old ones.
def AtK (base ra : BitVec 64) (stA vA buf len tbl sp : Nat) (m₀ : Mem) (i k h n : Nat) (bb : BitVec 8)
    (s : State) : Prop :=
  Args ra stA vA buf len tbl sp m₀ s ∧ St k h n s ∧ s.pc = base + 80#64 ∧ (s.getX 10#5).toNat = i + 1 ∧
  i < len ∧ s.getX 11#5 = BitVec.setWidth 64 (BitVec.setWidth 32 bb)

-- INVARIANT at word 29 (`L5`), `AtH`: the same with the new k in x5.
def AtH (base ra : BitVec 64) (stA vA buf len tbl sp : Nat) (m₀ : Mem) (i k h n : Nat) (bb : BitVec 8)
    (s : State) : Prop :=
  Args ra stA vA buf len tbl sp m₀ s ∧ St k h n s ∧ s.pc = base + 116#64 ∧ (s.getX 10#5).toNat = i + 1 ∧
  i < len ∧ s.getX 11#5 = BitVec.setWidth 64 (BitVec.setWidth 32 bb)

-- INVARIANT at word 48 (`L11`), `AtN`: the new k and h are in x5 and x6, n is still the old one.
def AtN (base ra : BitVec 64) (stA vA buf len tbl sp : Nat) (m₀ : Mem) (i k h n : Nat) (s : State) : Prop :=
  Args ra stA vA buf len tbl sp m₀ s ∧ St k h n s ∧ s.pc = base + 192#64 ∧ (s.getX 10#5).toNat = i + 1 ∧ i < len

-- INVARIANT at word 53, `AtV`: the state word is stored (memory `m₁`), the final state is still in x5, x6, x7.
def AtV (base ra : BitVec 64) (vA sp : Nat) (m₁ : Mem) (k h n : Nat) (s : State) : Prop :=
  s.mem = m₁ ∧ (s.getX 1#5).toNat = vA ∧ s.sp.toNat = sp ∧ s.getX 30#5 = ra ∧ St k h n s ∧ s.pc = base + 212#64

/-! ## Entry: words 0–5 -/

-- The state word W is loaded and taken apart into x5, x6, x7; x9 points at the table; no byte is done.
theorem entry {base ra : BitVec 64} {stA vA buf len tbl sp : Nat} {W : BitVec 32} {s : State}
    (qs : stA + 4 ≤ 2 ^ 64) (qt : tbl + 16 ≤ 2 ^ 64) (htbl : tbl = base.toNat + 276)
    (h0 : (s.getX 0#5).toNat = stA) (h1 : (s.getX 1#5).toNat = vA) (h2 : (s.getX 2#5).toNat = buf)
    (h3 : (s.getX 3#5).toNat = len) (hsp : s.sp.toNat = sp) (h30 : s.getX 30#5 = ra) (hpc : s.pc = base + 0#64)
    (hW : read32 s.mem (s.getX 0#5 + 0#64) = W) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 6 s
      (AtLoop base ra stA vA buf len tbl sp s.mem 0 (W.toNat % 256) (W.toNat / 256 % 256) (W.toNat / 65536)) := by
  have hW32 := W.isLt
  have ek : (BitVec.setWidth 64 W &&& 0xff#64).toNat = W.toNat % 256 := by
    simp only [and_low_bits _ _ 8 (by omega) (by omega) bits_lo8, BitVec.toNat_ushiftRight, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.shiftRight_eq_div_pow,
      BitVec.toNat_setWidth, Nat.reduceSub, Nat.reducePow]
    omega
  have eh : ((BitVec.setWidth 64 W).rotateRight 8 &&& 0xff000000000000ff#64 &&& 0xff#64).toNat =
      W.toNat / 256 % 256 := by
    simp only [ubfm_shr _ _ _ 8 8 (by omega) (by omega) bits_w8 bits_lo8,
      and_low_bits _ _ 8 (by omega) (by omega) bits_lo8, BitVec.toNat_ushiftRight, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.shiftRight_eq_div_pow,
      BitVec.toNat_setWidth, Nat.reduceSub, Nat.reducePow]
    omega
  have en : ((BitVec.setWidth 64 W).rotateRight 16 &&& 0xffffffffffffffff#64 &&& 0x0000ffffffffffff#64).toNat =
      W.toNat / 65536 := by
    simp only [ubfm_shr _ _ _ 16 48 (by omega) (by omega) (fun i hi ↦ bits_ones i (by omega)) bits_lo48,
      and_low_bits _ _ 48 (by omega) (by omega) bits_lo48, BitVec.toNat_ushiftRight, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.shiftRight_eq_div_pow,
      BitVec.toNat_setWidth, Nat.reduceSub, Nat.reducePow]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    mask_ff, mask_ubfx, mask_lsr, hW, h0, h1, h2, h3, hsp, h30, ek, eh, en, AtLoop, Args, St]
  refine ⟨Or.inl ⟨rfl, ?_, ?_⟩, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, hsp, h30, htbl, and_true, true_and] <;>
    and_intros <;> omega

/-! ## One byte: the head of the loop (words 6–19) -/


-- The request has ended (h = 4) and will not be served (k ≠ 16): the byte changes nothing. Words 6–13.
theorem head_h4_ne {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qb : buf + len ≤ 2 ^ 64) (hi : i < len) (hbb : m₀ (BitVec.ofNat 64 (buf + i)) = bb)
    (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hh : h = 4) (hk : ¬ k = 16) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 8 s (AtLoop base ra stA vA buf len tbl sp m₀ (i + 1) k h n) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  have e2 : s.getX 2#5 + s.getX 10#5 = BitVec.ofNat 64 (buf + i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h2, h10]
    omega)
  have hlen : ¬ (len ≤ i) := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, hh, hk, e2, hbb, hlen,
    AtLoop, AtK, AtH, AtN, Args, St]
  refine ⟨Or.inr (Or.inl ⟨rfl, ?_, ?_⟩), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- The request has ended and will be served (h = 4, k = 16): a byte after it marks h = 5. Words 6–15.
theorem head_h4_16 {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qb : buf + len ≤ 2 ^ 64) (hi : i < len) (hbb : m₀ (BitVec.ofNat 64 (buf + i)) = bb)
    (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hh : h = 4) (hk : k = 16) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 10 s (AtLoop base ra stA vA buf len tbl sp m₀ (i + 1) k 5 n) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  have e2 : s.getX 2#5 + s.getX 10#5 = BitVec.ofNat 64 (buf + i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h2, h10]
    omega)
  have hlen : ¬ (len ≤ i) := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, hh, hk, e2, hbb, hlen,
    AtLoop, AtK, AtH, AtN, Args, St]
  refine ⟨Or.inr (Or.inl ⟨rfl, ?_, ?_⟩), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- Already marked (h = 5): nothing changes. Words 6–11, 16–17.
theorem head_h5 {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qb : buf + len ≤ 2 ^ 64) (hi : i < len) (hbb : m₀ (BitVec.ofNat 64 (buf + i)) = bb)
    (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hh4 : ¬ h = 4) (hh : h = 5) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 8 s (AtLoop base ra stA vA buf len tbl sp m₀ (i + 1) k h n) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  have e2 : s.getX 2#5 + s.getX 10#5 = BitVec.ofNat 64 (buf + i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h2, h10]
    omega)
  have hlen : ¬ (len ≤ i) := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, hh4, hh, e2, hbb, hlen,
    AtLoop, AtK, AtH, AtN, Args, St]
  refine ⟨Or.inr (Or.inl ⟨rfl, ?_, ?_⟩), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- The limit is reached (R ≤ n): nothing changes. Words 6–11, 16–19.
theorem head_full {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qb : buf + len ≤ 2 ^ 64) (hi : i < len) (hbb : m₀ (BitVec.ofNat 64 (buf + i)) = bb)
    (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hh4 : ¬ h = 4) (hh5 : ¬ h = 5) (hn : 16384 ≤ n) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 10 s (AtLoop base ra stA vA buf len tbl sp m₀ (i + 1) k h n) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  have e2 : s.getX 2#5 + s.getX 10#5 = BitVec.ofNat 64 (buf + i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h2, h10]
    omega)
  have hlen : ¬ (len ≤ i) := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, hh4, hh5, hn, e2, hbb, hlen,
    AtLoop, AtK, AtH, AtN, Args, St]
  refine ⟨Or.inr (Or.inl ⟨rfl, ?_, ?_⟩), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- Otherwise the byte counts: on to the request-line match, with the byte in x11. Words 6–11, 16–19.
theorem head_act {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qb : buf + len ≤ 2 ^ 64) (hi : i < len) (hbb : m₀ (BitVec.ofNat 64 (buf + i)) = bb)
    (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hh4 : ¬ h = 4) (hh5 : ¬ h = 5) (hn : ¬ (16384 ≤ n)) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 10 s (AtK base ra stA vA buf len tbl sp m₀ i k h n bb) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  have e2 : s.getX 2#5 + s.getX 10#5 = BitVec.ofNat 64 (buf + i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h2, h10]
    omega)
  have hlen : ¬ (len ≤ i) := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, hh4, hh5, hn, e2, hbb, hlen,
    AtLoop, AtK, AtH, AtN, Args, St]
  refine ⟨Or.inr (Or.inl ⟨rfl, ?_, ?_⟩), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))

/-! ## The request line: k (words 20–28) -/


-- k < 16 and the byte is the request line's next one: k + 1. Words 20–26.
theorem k_match {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qt : tbl + 16 ≤ 2 ^ 64) (ht : m₀ (BitVec.ofNat 64 (tbl + k)) = rl k)
    (ha : AtK base ra stA vA buf len tbl sp m₀ i k h n bb s) (hk : k < 16) (hmt : rl k = bb) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 7 s (AtH base ra stA vA buf len tbl sp m₀ i (k + 1) h n bb) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  have e9 : s.getX 9#5 + s.getX 5#5 = BitVec.ofNat 64 (tbl + k) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h9, h5]
    omega)
  have hnl : ¬ (16 ≤ k) := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hk, hmt, e9, ht, hnl,
    AtLoop, AtK, AtH, AtN, Args, St]
  refine ⟨Or.inr (Or.inr (Or.inl ⟨rfl, ?_, ?_⟩)), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- k < 16 and the byte differs: 17. Words 20–24, 28.
theorem k_miss {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qt : tbl + 16 ≤ 2 ^ 64) (ht : m₀ (BitVec.ofNat 64 (tbl + k)) = rl k)
    (ha : AtK base ra stA vA buf len tbl sp m₀ i k h n bb s) (hk : k < 16) (hmt : ¬ rl k = bb) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 6 s (AtH base ra stA vA buf len tbl sp m₀ i 17 h n bb) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  have e9 : s.getX 9#5 + s.getX 5#5 = BitVec.ofNat 64 (tbl + k) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h9, h5]
    omega)
  have hnl : ¬ (16 ≤ k) := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hk, hmt, e9, ht, hnl,
    AtLoop, AtK, AtH, AtN, Args, St]
  refine ⟨Or.inr (Or.inr (Or.inl ⟨rfl, ?_, ?_⟩)), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- k = 16 stays 16. Words 20–21, 27.
theorem k_16 {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtK base ra stA vA buf len tbl sp m₀ i k h n bb s) (hk : k = 16) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 3 s (AtH base ra stA vA buf len tbl sp m₀ i k h n bb) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hk,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- k > 16 becomes 17. Words 20–21, 27–28.
theorem k_gt {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtK base ra stA vA buf len tbl sp m₀ i k h n bb s) (hk : 16 ≤ k) (hk' : ¬ k = 16) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 4 s (AtH base ra stA vA buf len tbl sp m₀ i 17 h n bb) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hk, hk',
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))

/-! ## The line endings: h (words 29–47) -/


-- CR at the start of a line (h = 2): 3. Words 29–32, 35–36.
theorem h_cr2 {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtH base ra stA vA buf len tbl sp m₀ i k h n bb s) (hb : bb = 13#8) (hh : h = 2) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 6 s (AtN base ra stA vA buf len tbl sp m₀ i k 3 n) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hb, hh,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- CR elsewhere: 1. Words 29–34.
theorem h_cr {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtH base ra stA vA buf len tbl sp m₀ i k h n bb s) (hb : bb = 13#8) (hh : ¬ h = 2) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 6 s (AtN base ra stA vA buf len tbl sp m₀ i k 1 n) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hb, hh,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- LF after CR (h = 1): 2. Words 29–30, 37–40, 45–46.
theorem h_lf1 {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtH base ra stA vA buf len tbl sp m₀ i k h n bb s) (hb : ¬ bb = 13#8) (hl : bb = 10#8) (hh : h = 1) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 8 s (AtN base ra stA vA buf len tbl sp m₀ i k 2 n) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hb, hl, hh,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- LF after CR at the start of a line (h = 3): 4, the empty line. Words 29–30, 37–42, 47.
theorem h_lf3 {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtH base ra stA vA buf len tbl sp m₀ i k h n bb s) (hb : ¬ bb = 13#8) (hl : bb = 10#8) (hh1 : ¬ h = 1) (hh : h = 3) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 9 s (AtN base ra stA vA buf len tbl sp m₀ i k 4 n) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hb, hl, hh1, hh,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- A bare LF: 0. Words 29–30, 37–44.
theorem h_lf0 {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtH base ra stA vA buf len tbl sp m₀ i k h n bb s) (hb : ¬ bb = 13#8) (hl : bb = 10#8) (hh1 : ¬ h = 1) (hh3 : ¬ h = 3) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 10 s (AtN base ra stA vA buf len tbl sp m₀ i k 0 n) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hb, hl, hh1, hh3,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))


-- Any other byte: 0. Words 29–30, 37–38, 43–44.
theorem h_other {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} 
    (ha : AtH base ra stA vA buf len tbl sp m₀ i k h n bb s) (hb : ¬ bb = 13#8) (hl : ¬ bb = 10#8) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 6 s (AtN base ra stA vA buf len tbl sp m₀ i k 0 n) := by
  have ⟨hf, hst, hpc, h10, hil, h11⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  have cb13 := b8_eq bb 13 (by omega)
  have cb10 := b8_eq bb 10 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, cb13, cb10, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, h11, hb, hl,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))

/-! ## The count: n (words 48–49) -/


-- n + 1, and back to the loop head.
theorem n_step {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {s : State} 
    (ha : AtN base ra stA vA buf len tbl sp m₀ i k h n s) (hn : n < 16384) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 2 s (AtLoop base ra stA vA buf len tbl sp m₀ (i + 1) k h (n + 1)) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, hn,
    AtLoop, AtK, AtH, AtN, Args, St]
  <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and] <;> and_intros <;> omega))

/-! ## The end of the loop: words 6–7, 50–52 -/

-- No byte left (i = len): pack the state into its word and store it.
theorem exit_block {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {s : State} (qs : stA + 4 ≤ 2 ^ 64)
    (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hi : i = len) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 5 s (AtV base ra vA sp (write32 m₀ (s.getX 0#5 + 0#64)
      (BitVec.setWidth 32 (s.getX 5#5 ||| s.getX 6#5 <<< 8 ||| s.getX 7#5 <<< 16))) k h n) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have hge : len ≤ i := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    hm, h1, h3, h5, h6, h7, h10, hsp, h30, hge, AtV, St]
  refine ⟨Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_, ?_⟩))), ?_⟩ <;> and_intros <;>
    (first | omega | (simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h0, h1, h5, h6, h7, hsp, h30, and_true, true_and] <;> and_intros <;> omega))

/-! ## The verdict: words 53–68 -/

-- h = 5: drop (3). Words 53–55, 67–68.
theorem v_drop {base ra : BitVec 64} {m₁ : Mem} {stA vA buf len tbl sp k h n : Nat} {s : State}
    (qv : vA + 4 ≤ 2 ^ 64) (ha : AtV base ra vA sp m₁ k h n s) (hh : h = 5) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 5 s (fun s' ↦
      s'.mem = write32 m₁ (s.getX 1#5 + 0#64) 3#32 ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨hm, h1, hsp, h30, hst, hpc⟩ := ha
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, hm, h1, h5, h6, h7, hsp, h30, hh]
  refine Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_, ?_⟩))) <;>
    simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h1] <;> omega

-- h = 4 and k = 16: serve (1). Words 53–60, 67–68.
theorem v_serve {base ra : BitVec 64} {m₁ : Mem} {stA vA buf len tbl sp k h n : Nat} {s : State}
    (qv : vA + 4 ≤ 2 ^ 64) (ha : AtV base ra vA sp m₁ k h n s) (hh5 : ¬ h = 5) (hh : h = 4) (hk : k = 16) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 10 s (fun s' ↦
      s'.mem = write32 m₁ (s.getX 1#5 + 0#64) 1#32 ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨hm, h1, hsp, h30, hst, hpc⟩ := ha
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, hm, h1, h5, h6, h7, hsp, h30, hh5, hh, hk]
  refine Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_, ?_⟩))) <;>
    simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h1] <;> omega

-- h = 4 and k ≠ 16: not found (2). Words 53–62, 67–68.
theorem v_nf4 {base ra : BitVec 64} {m₁ : Mem} {stA vA buf len tbl sp k h n : Nat} {s : State}
    (qv : vA + 4 ≤ 2 ^ 64) (ha : AtV base ra vA sp m₁ k h n s) (hh5 : ¬ h = 5) (hh : h = 4) (hk : ¬ k = 16) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 12 s (fun s' ↦
      s'.mem = write32 m₁ (s.getX 1#5 + 0#64) 2#32 ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨hm, h1, hsp, h30, hst, hpc⟩ := ha
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, hm, h1, h5, h6, h7, hsp, h30, hh5, hh, hk]
  refine Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_, ?_⟩))) <;>
    simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h1] <;> omega

-- Not ended, R ≤ n: not found (2). Words 53–57, 63–65, 67–68.
theorem v_nfR {base ra : BitVec 64} {m₁ : Mem} {stA vA buf len tbl sp k h n : Nat} {s : State}
    (qv : vA + 4 ≤ 2 ^ 64) (ha : AtV base ra vA sp m₁ k h n s) (hh5 : ¬ h = 5) (hh4 : ¬ h = 4) (hn : 16384 ≤ n) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 10 s (fun s' ↦
      s'.mem = write32 m₁ (s.getX 1#5 + 0#64) 2#32 ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨hm, h1, hsp, h30, hst, hpc⟩ := ha
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, hm, h1, h5, h6, h7, hsp, h30, hh5, hh4, hn]
  refine Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_, ?_⟩))) <;>
    simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h1] <;> omega

-- Not ended, n < R: pending (0). Words 53–57, 63–68.
theorem v_pend {base ra : BitVec 64} {m₁ : Mem} {stA vA buf len tbl sp k h n : Nat} {s : State}
    (qv : vA + 4 ≤ 2 ^ 64) (ha : AtV base ra vA sp m₁ k h n s) (hh5 : ¬ h = 5) (hh4 : ¬ h = 4) (hn : ¬ (16384 ≤ n)) :
    Runs (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) 11 s (fun s' ↦
      s'.mem = write32 m₁ (s.getX 1#5 + 0#64) 0#32 ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨hm, h1, hsp, h30, hst, hpc⟩ := ha
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
  simp only [runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret,
    c5e, c5l, c61, c62, c63, c64, c65, c7, hm, h1, h5, h6, h7, hsp, h30, hh5, hh4, hn]
  refine Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_, ?_⟩))) <;>
    simp only [BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, h1] <;> omega

theorem v_phase {base ra : BitVec 64} {m₁ : Mem} {stA vA buf len tbl sp k h n : Nat} {s : State}
    (qv : vA + 4 ≤ 2 ^ 64) (ha : AtV base ra vA sp m₁ k h n s) :
    Reaches (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) s (fun s' ↦
      s'.mem = write32 m₁ (s.getX 1#5 + 0#64) (BitVec.ofNat 32 (verdict (k, h, n))) ∧ s'.pc = ra ∧
      s'.sp.toNat = sp) := by
  refine (Decidable.em (h = 5)).elim (fun hh5 ↦ ?_) (fun hh5 ↦ (Decidable.em (h = 4)).elim (fun hh4 ↦
    (Decidable.em (k = 16)).elim (fun hk ↦ ?_) (fun hk ↦ ?_)) (fun hh4 ↦
    (Decidable.em (16384 ≤ n)).elim (fun hn ↦ ?_) (fun hn ↦ ?_)))
  · simp only [verdict_drop hh5]
    refine reaches_runs (v_drop qv ha hh5) (fun s' h' ↦ reaches_here h')
  · simp only [verdict_serve hh4 hk]
    refine reaches_runs (v_serve qv ha hh5 hh4 hk) (fun s' h' ↦ reaches_here h')
  · simp only [verdict_nf4 hh4 hk]
    refine reaches_runs (v_nf4 qv ha hh5 hh4 hk) (fun s' h' ↦ reaches_here h')
  · simp only [verdict_nfR hh5 hh4 hn]
    refine reaches_runs (v_nfR qv ha hh5 hh4 hn) (fun s' h' ↦ reaches_here h')
  · simp only [verdict_pend hh5 hh4 hn]
    refine reaches_runs (v_pend qv ha hh5 hh4 hn) (fun s' h' ↦ reaches_here h')

/-! ## One byte is `Tick.step` -/

theorem k_phase {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qt : tbl + 16 ≤ 2 ^ 64)
    (htb : ∀ j, j < 16 → m₀ (BitVec.ofNat 64 (tbl + j)) = rl j) (ha : AtK base ra stA vA buf len tbl sp m₀ i k h n bb s) :
    Reaches (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) s (AtH base ra stA vA buf len tbl sp m₀ i (kNew k (UInt8.ofBitVec bb)) h n bb) := by
  refine (Decidable.em (k < 16)).elim (fun hk ↦ (Decidable.em (rl k = bb)).elim (fun hm ↦ ?_) (fun hm ↦ ?_))
    (fun hk ↦ (Decidable.em (k = 16)).elim (fun h16 ↦ ?_) (fun h16 ↦ ?_))
  · simp only [kNew_match hk ((rl_req k hk).trans (congrArg UInt8.ofBitVec hm))]
    refine reaches_runs (k_match qt (htb k hk) ha hk hm) (fun s' h' ↦ reaches_here h')
  · simp only [kNew_miss hk (fun c ↦ hm (congrArg UInt8.toBitVec ((rl_req k hk).symm.trans c)))]
    refine reaches_runs (k_miss qt (htb k hk) ha hk hm) (fun s' h' ↦ reaches_here h')
  · simp only [kNew_16 (UInt8.ofBitVec bb) h16]
    refine reaches_runs (k_16 ha h16) (fun s' h' ↦ reaches_here h')
  · simp only [kNew_gt (UInt8.ofBitVec bb) (by omega) h16]
    refine reaches_runs (k_gt ha (by omega) h16) (fun s' h' ↦ reaches_here h')

theorem h_phase {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State}
    (ha : AtH base ra stA vA buf len tbl sp m₀ i k h n bb s) :
    Reaches (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) s (AtN base ra stA vA buf len tbl sp m₀ i k (scan h (UInt8.ofBitVec bb)) n) := by
  refine (Decidable.em (bb = 13#8)).elim (fun hb ↦ (Decidable.em (h = 2)).elim (fun hh ↦ ?_) (fun hh ↦ ?_))
    (fun hb ↦ (Decidable.em (bb = 10#8)).elim (fun hl ↦ (Decidable.em (h = 1)).elim (fun hh1 ↦ ?_) (fun hh1 ↦
      (Decidable.em (h = 3)).elim (fun hh3 ↦ ?_) (fun hh3 ↦ ?_))) (fun hl ↦ ?_))
  · simp only [scan_cr2 (ofBitVec_cr hb) hh]
    refine reaches_runs (h_cr2 ha hb hh) (fun s' h' ↦ reaches_here h')
  · simp only [scan_cr (ofBitVec_cr hb) hh]
    refine reaches_runs (h_cr ha hb hh) (fun s' h' ↦ reaches_here h')
  · simp only [scan_lf1 (ofBitVec_lf hl) hh1]
    refine reaches_runs (h_lf1 ha hb hl hh1) (fun s' h' ↦ reaches_here h')
  · simp only [scan_lf3 (ofBitVec_lf hl) hh1 hh3]
    refine reaches_runs (h_lf3 ha hb hl hh1 hh3) (fun s' h' ↦ reaches_here h')
  · simp only [scan_lf0 (ofBitVec_lf hl) hh1 hh3]
    refine reaches_runs (h_lf0 ha hb hl hh1 hh3) (fun s' h' ↦ reaches_here h')
  · simp only [scan_other (ofBitVec_ncr hb) (ofBitVec_nlf hl)]
    refine reaches_runs (h_other ha hb hl) (fun s' h' ↦ reaches_here h')

-- One byte: from the loop head back to the loop head, with the state `Tick.step` gives.
theorem iter {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State} (qb : buf + len ≤ 2 ^ 64) (qt : tbl + 16 ≤ 2 ^ 64)
    (htb : ∀ j, j < 16 → m₀ (BitVec.ofNat 64 (tbl + j)) = rl j) (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hi : i < len)
    (hbb : m₀ (BitVec.ofNat 64 (buf + i)) = bb) :
    Reaches (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) s (AtLoop base ra stA vA buf len tbl sp m₀ (i + 1)
      (Tick.step (k, h, n) (UInt8.ofBitVec bb)).1 (Tick.step (k, h, n) (UInt8.ofBitVec bb)).2.1
      (Tick.step (k, h, n) (UInt8.ofBitVec bb)).2.2) := by
  refine (Decidable.em (h = 4)).elim (fun hh4 ↦ (Decidable.em (k = 16)).elim (fun hk ↦ ?_) (fun hk ↦ ?_))
    (fun hh4 ↦ (Decidable.em (h = 5)).elim (fun hh5 ↦ ?_) (fun hh5 ↦
      (Decidable.em (16384 ≤ n)).elim (fun hn ↦ ?_) (fun hn ↦ ?_)))
  · simp only [step_h4_16 (UInt8.ofBitVec bb) hh4 hk]
    refine reaches_runs (head_h4_16 qb hi hbb ha hh4 hk) (fun s' h' ↦ reaches_here h')
  · simp only [step_h4_ne (UInt8.ofBitVec bb) hh4 hk]
    refine reaches_runs (head_h4_ne qb hi hbb ha hh4 hk) (fun s' h' ↦ reaches_here h')
  · simp only [step_h5 (UInt8.ofBitVec bb) hh4 hh5]
    refine reaches_runs (head_h5 qb hi hbb ha hh4 hh5) (fun s' h' ↦ reaches_here h')
  · simp only [step_full (UInt8.ofBitVec bb) hh4 hn]
    refine reaches_runs (head_full qb hi hbb ha hh4 hh5 hn) (fun s' h' ↦ reaches_here h')
  · simp only [step_act (UInt8.ofBitVec bb) hh4 hh5 hn]
    refine reaches_runs (head_act qb hi hbb ha hh4 hh5 hn) (fun s₁ a₁ ↦
      reaches_trans (k_phase qt htb a₁) (fun s₂ a₂ ↦ reaches_trans (h_phase a₂) (fun s₃ a₃ ↦
        reaches_runs (n_step a₃ (by omega)) (fun s₄ a₄ ↦ reaches_here a₄))))

/-! ## All the bytes are `Tick.feed` -/

/-- `Tick.step` folded over the first i bytes at `buf`, in the entry memory. -/
def fd (m₀ : Mem) (buf : Nat) (st : Nat × Nat × Nat) : Nat → Nat × Nat × Nat
  | 0 => st
  | i + 1 => Tick.step (fd m₀ buf st i) (UInt8.ofBitVec (m₀ (BitVec.ofNat 64 (buf + i))))

theorem loop {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp : Nat} (qb : buf + len ≤ 2 ^ 64)
    (qt : tbl + 16 ≤ 2 ^ 64) (htb : ∀ j, j < 16 → m₀ (BitVec.ofNat 64 (tbl + j)) = rl j) (st : Nat × Nat × Nat) :
    ∀ (steps i : Nat) (s : State), i + steps = len →
      AtLoop base ra stA vA buf len tbl sp m₀ i (fd m₀ buf st i).1 (fd m₀ buf st i).2.1 (fd m₀ buf st i).2.2 s →
      Reaches (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) s
        (AtLoop base ra stA vA buf len tbl sp m₀ len (fd m₀ buf st len).1 (fd m₀ buf st len).2.1 (fd m₀ buf st len).2.2)
  | 0, i, s, hs, ha => by
    have e : i = len := by omega
    cases e
    refine reaches_here ha
  | steps + 1, i, s, hs, ha =>
    reaches_trans (iter qb qt htb ha (by omega) rfl) (fun s' h' ↦ loop qb qt htb st steps (i + 1) s' (by omega) h')

theorem fd_spec (s₀ : State) (buf len : Nat) (st : Nat × Nat × Nat) (qb : buf + len ≤ 2 ^ 64) :
    ∀ i, i ≤ len → fd s₀.mem buf st i = feed st (bytesAt s₀.byteAt buf i)
  | 0, _ => rfl
  | i + 1, hi => by
    have ih := fd_spec s₀ buf len st qb i (by omega)
    have hb := byteAt_eq s₀ (buf + i) (by omega)
    simp only [fd, ih, bytesAt, feed, List.range_succ, List.map_append, List.map_cons, List.map_nil,
      List.foldl_append, List.foldl_cons, List.foldl_nil, hb]

-- A state word unpacks to the fields that were packed into it.
theorem stOf_eq {w : BitVec 32} {k h n : Nat} (hw : w.toNat = k + 256 * h + 65536 * n) (hk : k < 256)
    (hh : h < 256) : stOf w = (k, h, n) := by
  have e1 : (k + 256 * h + 65536 * n) % 256 = k := by omega
  have e2 : (k + 256 * h + 65536 * n) / 256 % 256 = h := by omega
  have e3 : (k + 256 * h + 65536 * n) / 65536 = n := by omega
  simp only [stOf, hw, e1, e2, e3]

-- What the call leaves: the packed state in the state word, its verdict in the other, back at the return address.
def Final (ra : BitVec 64) (stA vA sp k h n : Nat) (s : State) : Prop :=
  (read32 s.mem (BitVec.ofNat 64 stA)).toNat = k + 256 * h + 65536 * n ∧
  read32 s.mem (BitVec.ofNat 64 vA) = BitVec.ofNat 32 (verdict (k, h, n)) ∧ k < 256 ∧ h < 256 ∧ n < 65536 ∧
  s.pc = ra ∧ s.sp.toNat = sp

theorem finish {base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {s : State} (qs : stA + 4 ≤ 2 ^ 64) (qv : vA + 4 ≤ 2 ^ 64) (hd : stA + 4 ≤ vA ∨ vA + 4 ≤ stA)
    (ha : AtLoop base ra stA vA buf len tbl sp m₀ i k h n s) (hi : i = len) :
    Reaches (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) s (Final ra stA vA sp k h n) := by
  have ⟨hf, hst, hpc, h10, hil⟩ := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
  have a0 : (s.getX 0#5 + 0#64).toNat = stA := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, h0]
    omega
  refine reaches_runs (exit_block qs ha hi) (fun s₁ a₁ ↦ ?_)
  have a1 : (s₁.getX 1#5 + 0#64).toNat = vA := by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, a₁.2.1]
    omega
  refine reaches_trans (v_phase qv a₁) (fun s₂ a₂ ↦ reaches_here ⟨?_, ?_, hk8, hh8, hn16, a₂.2.1, a₂.2.2⟩)
  · simp only [a₂.1]
    refine (congrArg BitVec.toNat ((read32_write32_off _ _ _ stA (by omega) (by omega)
      (hd.elim (fun c ↦ Or.inl (by omega)) (fun c ↦ Or.inr (by omega)))).trans
      (read32_write32_at _ _ _ stA a0))).trans (pack3 h5 h6 h7 hk8 hh8 hn16)
  · simp only [a₂.1]
    refine read32_write32_at _ _ _ vA a1

/-! ## From `okAccess` to the law's footprint and the stack clause -/

theorem ok_load {stA vA buf len tbl : Nat} {acc : Access} {a : Nat} (hok : okAccess stA vA buf len tbl acc)
    (hst : acc.store = false) (qs : stA + 4 ≤ 2 ^ 64) (qb : buf + len ≤ 2 ^ 64) (qt : tbl + 16 ≤ 2 ^ 64)
    (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) :
    within a stA 4 ∨ within a buf len ∨ within a tbl 16 :=
  hok.elim (fun h ↦ Or.inl (touches_inside h.2 qs ha ht)) (fun h ↦ h.elim
    (fun h ↦ Or.inr (Or.inl (touches_inside h.2 qb ha ht))) (fun h ↦ h.elim
    (fun h ↦ Or.inr (Or.inr (touches_inside h.2 qt ha ht))) (fun h ↦ h.elim
    (fun h ↦ absurd (hst.symm.trans h.1) (fun c ↦ nomatch c))
    (fun h ↦ absurd (hst.symm.trans h.1) (fun c ↦ nomatch c)))))

theorem ok_store {stA vA buf len tbl : Nat} {acc : Access} {a : Nat} (hok : okAccess stA vA buf len tbl acc)
    (hst : acc.store = true) (qs : stA + 4 ≤ 2 ^ 64) (qv : vA + 4 ≤ 2 ^ 64) (ha : a < 2 ^ 64)
    (ht : acc.touches (BitVec.ofNat 64 a)) : within a stA 4 ∨ within a vA 4 :=
  hok.elim (fun h ↦ absurd (h.1.symm.trans hst) (fun c ↦ nomatch c)) (fun h ↦ h.elim
    (fun h ↦ absurd (h.1.symm.trans hst) (fun c ↦ nomatch c)) (fun h ↦ h.elim
    (fun h ↦ absurd (h.1.symm.trans hst) (fun c ↦ nomatch c)) (fun h ↦ h.elim
    (fun h ↦ Or.inl (touches_inside h.2 qs ha ht)) (fun h ↦ Or.inr (touches_inside h.2 qv ha ht)))))

theorem ok_above {stA vA buf len tbl sp limit : Nat} {acc : Access} {a : Nat}
    (hok : okAccess stA vA buf len tbl acc) (qs : stA + 4 ≤ 2 ^ 64) (qv : vA + 4 ≤ 2 ^ 64)
    (qb : buf + len ≤ 2 ^ 64) (qt : tbl + 16 ≤ 2 ^ 64) (hos : outsideStack limit sp stA 4)
    (hov : outsideStack limit sp vA 4) (hob : outsideStack limit sp buf len)
    (hot : outsideStack limit sp tbl 16) (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a))
    (hla : limit ≤ a) : sp ≤ a :=
  hok.elim (fun h ↦ inside_above h.2 qs hos ha ht hla) (fun h ↦ h.elim
    (fun h ↦ inside_above h.2 qb hob ha ht hla) (fun h ↦ h.elim
    (fun h ↦ inside_above h.2 qt hot ha ht hla) (fun h ↦ h.elim
    (fun h ↦ inside_above h.2 qs hos ha ht hla) (fun h ↦ inside_above h.2 qv hov ha ht hla))))

-- No instruction of the cell (its 69 instructions: the data words never run) has x18–x30 or v8–v15 as a destination.
theorem keeps_x : ∀ r, r < 31 → 18 ≤ r → keepsX ((Cell.TickParseAarch64.words.take 69).map decode) r = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 31 → 18 ≤ r → keepsX insts r = true)

theorem keeps_v :
    ∀ r, r < 16 → 8 ≤ r → keepsV ((Cell.TickParseAarch64.words.take 69).map decode) (BitVec.ofNat 5 r) = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 16 → 8 ≤ r → keepsV insts (BitVec.ofNat 5 r) = true)

/-! ## The law -/

theorem parse_call (base : BitVec 64) (s₀ : State) (limit stA vA buf len sp tbl : Nat)
    (h0 : (s₀.xn 0).toNat = stA) (h1 : (s₀.xn 1).toNat = vA) (h2 : (s₀.xn 2).toNat = buf)
    (h3 : (s₀.xn 3).toNat = len) (hsp : s₀.sp.toNat = sp) (htbl : tbl = base.toNat + 276)
    (hpre : pre stA vA buf len tbl)
    (hmap : ∀ i, i < 16 → s₀.byteAt (tbl + i) =
      (Cell.TickParseAarch64.words.getD (69 + i / 4) 0).extractLsb' (8 * (i % 4)) 8)
    (hpc : s₀.pc = base) (hout : 4 * Cell.TickParseAarch64.words.length ≤ (s₀.xn 30 - base).toNat)
    (hos : outsideStack limit sp stA 4) (hov : outsideStack limit sp vA 4)
    (hob : outsideStack limit sp buf len) (hot : outsideStack limit sp tbl 16) :
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns (cellAt base) s₀ k s₁ log ∧
      footprint stA vA buf len tbl (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional stA vA buf len s₀.wordAt s₁.wordAt s₀.byteAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events (cellAt base) k s₀) := by
  have ⟨qs, qv, qb, qt, hd⟩ := hpre
  have htb : ∀ j, j < 16 → s₀.mem (BitVec.ofNat 64 (tbl + j)) = rl j := fun j hj ↦
    ((byteAt_eq s₀ (tbl + j) (by omega)).symm.trans (hmap j hj)).trans (rl_ok j hj)
  have a0 : s₀.getX 0#5 + 0#64 = BitVec.ofNat 64 stA := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, getX_eq_xn, h0]
    omega)
  have hW : read32 s₀.mem (s₀.getX 0#5 + 0#64) = s₀.wordAt stA := by
    simp only [a0, wordAt_eq s₀ stA qs]
  have hpc0 : s₀.pc = base + 0#64 := by
    simp only [BitVec.add_zero]
    refine hpc
  have hreach : Reaches (codeAt base) (frameEvent sp (okAccess stA vA buf len tbl)) s₀
      (Final (s₀.getX 30#5) stA vA sp (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).1
        (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.1 (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.2) :=
    reaches_runs (entry qs qt htbl h0 h1 h2 h3 hsp rfl hpc0 hW) (fun s₁ a₁ ↦
      reaches_trans (loop qb qt htb (stOf (s₀.wordAt stA)) len 0 s₁ (by omega) a₁) (fun s₂ a₂ ↦
        finish qs qv hd a₂ rfl))
  have ⟨k, s₁, log, hrunP, hev, hfin⟩ := hreach
  have ⟨hst1, hv1, hk8, hh8, hn16, hret, hsp1⟩ := hfin
  -- the run of the 69 instructions is a run of the whole cell
  have hrun : run (cellAt base) k s₀ = .ok (s₁, log) := by
    have h := run_prefix (post := Cell.TickParseAarch64.words.drop 69) k s₀ s₁ log hrunP
    simp only [List.take_append_drop] at h
    refine h
  have hevs : events (cellAt base) k s₀ = events (codeAt base) k s₀ := by
    have h := events_prefix (post := Cell.TickParseAarch64.words.drop 69) k s₀ s₁ log hrunP
    simp only [List.take_append_drop] at h
    refine h
  have hG : ∀ a, a ∈ log → okAccess stA vA buf len tbl a := fun a ha ↦ by
    have ⟨e, he, hacc⟩ := log_events _ s₀ s₁ _ hrunP a ha
    refine (hev e he).2.2 a hacc
  have hstack : respectsStack limit (events (codeAt base) k s₀) :=
    respectsStack_of_fixed (fun e he ↦ ⟨(hev e he).1, (hev e he).2.1, fun acc hacc a ha ht hla ↦
      ok_above ((hev e he).2.2 acc hacc) qs qv qb qt hos hov hob hot ha ht hla⟩)
  have hRet : Returns (cellAt base) s₀ k s₁ log := returns_of_run hpc hrun hret (fetch_none_of_far hout)
  -- the functional law: the state word unpacks to `fd`, which is the law's `feed`; the verdict word is its verdict
  have hF := fd_spec s₀ buf len (stOf (s₀.wordAt stA)) qb len (Nat.le_refl len)
  have est : stOf (s₁.wordAt stA) = ((fd s₀.mem buf (stOf (s₀.wordAt stA)) len).1, (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.1, (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.2) :=
    stOf_eq ((congrArg BitVec.toNat (wordAt_eq s₁ stA qs)).trans hst1) hk8 hh8
  have hF' : ((fd s₀.mem buf (stOf (s₀.wordAt stA)) len).1, (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.1, (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.2) = feed (stOf (s₀.wordAt stA)) (bytesAt s₀.byteAt buf len) := hF
  have hvr : verdict ((fd s₀.mem buf (stOf (s₀.wordAt stA)) len).1, (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.1, (fd s₀.mem buf (stOf (s₀.wordAt stA)) len).2.2) ≤ 3 := verdict_range_proof _
  have hfun : functional stA vA buf len s₀.wordAt s₁.wordAt s₀.byteAt := by
    refine ⟨est.trans hF', ?_⟩
    simp only [est, wordAt_eq s₁ vA qv, hv1, BitVec.toNat_ofNat]
    omega
  refine ⟨k, s₁, log, hRet, ⟨fun a hl ↦ ?_, fun a hl ↦ ?_, fun a hn1 hn2 ↦ ?_⟩, hfun,
    returnsAapcs64_of_run hrunP hret hsp1 keeps_x keeps_v, hevs ▸ hstack⟩
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_load (hG acc hmem) hst qs qb qt ha ht
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_store (hG acc hmem) hst qs qv ha ht
  · refine (Decidable.em (a < 2 ^ 64)).elim (fun ha ↦ ?_) (fun ha ↦ ?_)
    · simp only [byteAt_eq _ _ ha, byteAt_eq _ _ ha]
      refine run_mem _ _ s₀ s₁ _ hrun (fun ac hac hst ht ↦
        (ok_store (hG ac hac) hst qs qv ha ht).elim hn1 hn2)
    · simp only [State.byteAt, ha, ↓reduceIte]

theorem law_aarch64_proof : law_aarch64 :=
  fun base s₀ limit hpre hmap hpc hout _ hos hov hob hot _ _ _ _ ↦
    parse_call base s₀ limit _ _ _ _ _ _ rfl rfl rfl rfl rfl rfl hpre hmap hpc hout hos hov hob hot

/-! ## The closed law `feed_small`: what the state can hold -/

theorem kNew_le {k : Nat} (b : UInt8) (hk : k ≤ 17) : kNew k b ≤ 17 := by
  simp only [kNew]
  repeat (first | omega | split)

theorem scan_le (h : Nat) (b : UInt8) : scan h b ≤ 5 := by
  simp only [scan]
  repeat (first | omega | split)

theorem step_small (k h n : Nat) (b : UInt8) (hk : k ≤ 17) (hh : h ≤ 5) (hn : n ≤ R) :
    ∃ k' h' n', Tick.step (k, h, n) b = (k', h', n') ∧ k' ≤ 17 ∧ h' ≤ 5 ∧ n' ≤ R := by
  have hR : R = 16384 := rfl
  refine (Decidable.em (h = 4)).elim (fun hh4 ↦ (Decidable.em (k = 16)).elim
    (fun hk16 ↦ ⟨k, 5, n, step_h4_16 b hh4 hk16, hk, Nat.le_refl 5, hn⟩)
    (fun hk16 ↦ ⟨k, h, n, step_h4_ne b hh4 hk16, hk, hh, hn⟩))
    (fun hh4 ↦ (Decidable.em (h = 5)).elim (fun hh5 ↦ ⟨k, h, n, step_h5 b hh4 hh5, hk, hh, hn⟩) (fun hh5 ↦
      (Decidable.em (16384 ≤ n)).elim (fun hn' ↦ ⟨k, h, n, step_full b hh4 hn', hk, hh, hn⟩)
        (fun hn' ↦ ⟨kNew k b, scan h b, n + 1, step_act b hh4 hh5 hn', kNew_le b hk, scan_le h b, by omega⟩)))

theorem feed_small_aux : ∀ (bs : Bytes) (k h n : Nat), k ≤ 17 → h ≤ 5 → n ≤ R →
    (feed (k, h, n) bs).1 ≤ 17 ∧ (feed (k, h, n) bs).2.1 ≤ 5 ∧ (feed (k, h, n) bs).2.2 ≤ R
  | [], k, h, n, hk, hh, hn => ⟨hk, hh, hn⟩
  | b :: bs, k, h, n, hk, hh, hn => by
    have ⟨k', h', n', e, hk', hh', hn'⟩ := step_small k h n b hk hh hn
    have ih := feed_small_aux bs k' h' n' hk' hh' hn'
    simp only [feed, List.foldl_cons, e]
    refine ih

theorem feed_small_proof : feed_small := feed_small_aux
