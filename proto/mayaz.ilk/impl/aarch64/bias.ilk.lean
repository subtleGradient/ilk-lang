/-! # Proof: `mayaz:bias/aarch64` obeys `law_aarch64` (footprint and return, verdict L1)

AI-owned. The statement is `law_aarch64` in `laws/bias.aarch64.ilk.lean`; `ilk prove` pins this proof to it.
Everything here is checked by Lean's kernel against the model (`ilk/lean/IlkLean/A64`) and the cell's words.

How it goes (the pattern for the next cell):

1. `insts` is the cell decoded, checked by `rfl` against the words (`insts_ok`).
2. The run is cut at seven places (`AtCopy`, `AtLatch`, `AtRow`, `AtCol`, `AtColLatch`, `AtRowLatch`, and the
   `Frame` every one of them contains). Each is an invariant: what the registers hold when the PC stands there.
   They are this file's obligations, not facts: every block lemma re-proves the next one from the previous one.
   They move into the listing (`<ilk-inv>`) when the round-trip tool binds annotations.
3. A block lemma runs the straight-line code between two cuts by rewriting (`simp only` with the library's rules:
   one `exec_*` lemma per encoding), then closes the arithmetic that is left with `omega`. `okAccess` is checked
   on every load and store on the way.
4. A loop lemma is an induction on the iterations left.
5. `bias_reaches` chains them from entry to the return address; `law_aarch64_proof` turns "every access is
   `okAccess`" into the law's `footprint`, and reads `returns` off the decoded destinations (`keepsX`, `keepsV`).

Only register arithmetic is needed: no address the cell uses depends on a value it loaded. -/
open IlkLean.A64

theorem worked_example_proof : worked_example := ⟨rfl, rfl⟩

/-! ## The cell, decoded -/

def insts : List Inst := [
  .ubfm 0x3e#6 0x3d#6 0x06#5 0x0b#5,        --  0  lsl x11, x6, #2
  .ubfm 0x3d#6 0x3c#6 0x05#5 0x06#5,        --  1  lsl x6, x5, #3
  .addImm false 0x00f#12 0x06#5 0x06#5,     --  2  add x6, x6, #15
  .andImm true 0x3c#6 0x3b#6 0x06#5 0x06#5, --  3  and x6, x6, #-16
  .subExt 0x06#5 0x0#3 0x1f#5 0x1f#5,       --  4  sub sp, sp, x6
  .addImm false 0x000#12 0x1f#5 0x07#5,     --  5  mov x7, sp
  .addShift 0x05#5 0x02#6 0x07#5 0x08#5,    --  6  add x8, x7, x5, lsl #2
  .movz true 0x0#2 0x0000#16 0x09#5,        --  7  mov x9, #0
  .subsShift 0x04#5 0x00#6 0x09#5 0x1f#5,   --  8  1: cmp x9, x4
  .bCond 0x00006#19 0xa#4,                  --  9  b.ge 2f
  .ldrW 0x09#5 true 0x02#5 0x0a#5,          -- 10  ldr w10, [x2, x9, lsl #2]
  .strW 0x09#5 true 0x07#5 0x0a#5,          -- 11  str w10, [x7, x9, lsl #2]
  .ldrW 0x09#5 true 0x03#5 0x0a#5,          -- 12  ldr w10, [x3, x9, lsl #2]
  .strW 0x09#5 true 0x08#5 0x0a#5,          -- 13  str w10, [x8, x9, lsl #2]
  .b 0x0000004#26,                          -- 14  b 3f
  .strW 0x09#5 true 0x07#5 0x1f#5,          -- 15  2: str wzr, [x7, x9, lsl #2]
  .movnW 0x0#2 0x0000#16 0x0a#5,            -- 16  mov w10, #-1
  .strW 0x09#5 true 0x08#5 0x0a#5,          -- 17  str w10, [x8, x9, lsl #2]
  .addImm false 0x001#12 0x09#5 0x09#5,     -- 18  3: add x9, x9, #1
  .subsShift 0x05#5 0x00#6 0x09#5 0x1f#5,   -- 19  cmp x9, x5
  .bCond 0x7fff4#19 0xb#4,                  -- 20  b.lt 1b
  .movz false 0x1#2 0xff80#16 0x0a#5,       -- 21  movz w10, #0xFF80, lsl #16
  .dup4s 0x0a#5 0x1f#5,                     -- 22  dup v31.4s, w10
  .movi4s 0x0#2 0x40#8 0x1e#5,              -- 23  movi v30.4s, #64
  .movi4s 0x0#2 0x00#8 0x1d#5,              -- 24  movi v29.4s, #0
  .movz false 0x0#2 0x0001#16 0x0a#5,       -- 25  mov w10, #1
  .insS 0x1#2 0x0a#5 0x1d#5,                -- 26  mov v29.s[1], w10
  .movz false 0x0#2 0x0002#16 0x0a#5,       -- 27  mov w10, #2
  .insS 0x2#2 0x0a#5 0x1d#5,                -- 28  mov v29.s[2], w10
  .movz false 0x0#2 0x0003#16 0x0a#5,       -- 29  mov w10, #3
  .insS 0x3#2 0x0a#5 0x1d#5,                -- 30  mov v29.s[3], w10
  .movi4s 0x0#2 0x04#8 0x1c#5,              -- 31  movi v28.4s, #4
  .movz true 0x0#2 0x0000#16 0x09#5,        -- 32  mov x9, #0
  .ldrW 0x09#5 true 0x08#5 0x0a#5,          -- 33  4: ldr w10, [x8, x9, lsl #2]
  .dup4s 0x0a#5 0x00#5,                     -- 34  dup v0.4s, w10
  .subsImmW false 0x000#12 0x0a#5 0x1f#5,   -- 35  cmp w10, #0
  .csinvW 0x1f#5 0xb#4 0x1f#5 0x0c#5,       -- 36  csetm w12, ge
  .dup4s 0x0c#5 0x10#5,                     -- 37  dup v16.4s, w12
  .csinvW 0x1f#5 0x1#4 0x1f#5 0x0c#5,       -- 38  csetm w12, eq
  .dup4s 0x0c#5 0x11#5,                     -- 39  dup v17.4s, w12
  .ldrW 0x09#5 true 0x07#5 0x0a#5,          -- 40  ldr w10, [x7, x9, lsl #2]
  .dup4s 0x0a#5 0x01#5,                     -- 41  dup v1.4s, w10
  .dup4s 0x09#5 0x02#5,                     -- 42  dup v2.4s, w9
  .orrV 0x1d#5 0x1d#5 0x03#5,               -- 43  mov v3.16b, v29.16b
  .madd 0x0b#5 0x1f#5 0x09#5 0x0c#5,        -- 44  mul x12, x9, x11
  .addShift 0x0c#5 0x00#6 0x00#5 0x0d#5,    -- 45  add x13, x0, x12
  .addShift 0x0c#5 0x00#6 0x01#5 0x0e#5,    -- 46  add x14, x1, x12
  .orrShift 0x07#5 0x00#6 0x1f#5 0x0f#5,    -- 47  mov x15, x7
  .orrShift 0x08#5 0x00#6 0x1f#5 0x10#5,    -- 48  mov x16, x8
  .movz true 0x0#2 0x0000#16 0x11#5,        -- 49  mov x17, #0
  .ld1Post4s 0x10#5 0x04#5,                 -- 50  5: ld1 {v4.4s}, [x16], #16
  .ld1Post4s 0x0f#5 0x05#5,                 -- 51  ld1 {v5.4s}, [x15], #16
  .cmeqZ4s 0x04#5 0x06#5,                   -- 52  cmeq v6.4s, v4.4s, #0
  .cmeq4s 0x00#5 0x04#5 0x07#5,             -- 53  cmeq v7.4s, v4.4s, v0.4s
  .orrV 0x07#5 0x06#5 0x06#5,               -- 54  orr v6.16b, v6.16b, v7.16b
  .orrV 0x11#5 0x06#5 0x06#5,               -- 55  orr v6.16b, v6.16b, v17.16b
  .cmgeZ4s 0x04#5 0x07#5,                   -- 56  cmge v7.4s, v4.4s, #0
  .andV 0x07#5 0x06#5 0x06#5,               -- 57  and v6.16b, v6.16b, v7.16b
  .andV 0x10#5 0x06#5 0x06#5,               -- 58  and v6.16b, v6.16b, v16.16b
  .cmeq4s 0x02#5 0x03#5 0x07#5,             -- 59  cmeq v7.4s, v3.4s, v2.4s
  .orrV 0x07#5 0x06#5 0x06#5,               -- 60  orr v6.16b, v6.16b, v7.16b
  .sub4s 0x01#5 0x05#5 0x05#5,              -- 61  sub v5.4s, v5.4s, v1.4s
  .abs4s 0x05#5 0x05#5,                     -- 62  abs v5.4s, v5.4s
  .cmge4s 0x05#5 0x1e#5 0x05#5,             -- 63  cmge v5.4s, v30.4s, v5.4s
  .orrV 0x07#5 0x05#5 0x05#5,               -- 64  orr v5.16b, v5.16b, v7.16b
  .andV 0x06#5 0x05#5 0x05#5,               -- 65  and v5.16b, v5.16b, v6.16b
  .bicV 0x06#5 0x1f#5 0x06#5,               -- 66  bic v6.16b, v31.16b, v6.16b
  .bicV 0x05#5 0x1f#5 0x05#5,               -- 67  bic v5.16b, v31.16b, v5.16b
  .st1Post4s 0x0d#5 0x06#5,                 -- 68  st1 {v6.4s}, [x13], #16
  .st1Post4s 0x0e#5 0x05#5,                 -- 69  st1 {v5.4s}, [x14], #16
  .add4s 0x1c#5 0x03#5 0x03#5,              -- 70  add v3.4s, v3.4s, v28.4s
  .addImm false 0x004#12 0x11#5 0x11#5,     -- 71  add x17, x17, #4
  .subsShift 0x05#5 0x00#6 0x11#5 0x1f#5,   -- 72  cmp x17, x5
  .bCond 0x7ffe9#19 0xb#4,                  -- 73  b.lt 5b
  .addImm false 0x001#12 0x09#5 0x09#5,     -- 74  add x9, x9, #1
  .subsShift 0x05#5 0x00#6 0x09#5 0x1f#5,   -- 75  cmp x9, x5
  .bCond 0x7ffd5#19 0xb#4,                  -- 76  b.lt 4b
  .addExt 0x06#5 0x0#3 0x1f#5 0x1f#5,       -- 77  add sp, sp, x6
  .ret 0x1e#5                               -- 78  ret
]

theorem insts_ok : Cell.MayazBiasAarch64.words.map decode = insts := rfl

-- The cell at `base`, as the law writes it.
abbrev cellAt (base : BitVec 64) : Env :=
  { base := base, code := Cell.MayazBiasAarch64.words, allow := allowAll }

theorem instAt_cell (base k : BitVec 64) :
    instAt (cellAt base) (base + k) = if k.toNat % 4 = 0 then insts[k.toNat / 4]? else none := by
  rw [← insts_ok]
  refine instAt_base_add base _ _ k

-- The three logical immediates in the cell: `lsl #2`, `lsl #3` (UBFM) and `and #-16`.
theorem mask_lsl2 : decodeBitMasks true 61#6 62#6 false = some (0xfffffffffffffffc#64, 0xffffffffffffffff#64) := rfl
theorem mask_lsl3 : decodeBitMasks true 60#6 61#6 false = some (0xfffffffffffffff8#64, 0xffffffffffffffff#64) := rfl
theorem mask_and16 : decodeBitMasks true 59#6 60#6 true = some (0xfffffffffffffff0#64, 0xffffffffffffffff#64) := rfl

/-! ## What every access must satisfy, and what stays fixed

`okAccess` is the law's footprint for one access, with the row it writes named: an access does not wrap, and it lies
in the scratch, or is a load inside `pos[0:L]` or `seg[0:L]`, or is a store inside the `Lq` columns of one row of
`bg` or `bl`. -/

def okAccess (bg bl posA segA L Lq ld sp : Nat) (acc : Access) : Prop :=
  acc.addr.toNat + acc.bytes ≤ 2 ^ 64 ∧
  ((sp - 8 * Lq ≤ acc.addr.toNat ∧ acc.addr.toNat + acc.bytes ≤ sp) ∨
   (acc.store = false ∧ posA ≤ acc.addr.toNat ∧ acc.addr.toNat + acc.bytes ≤ posA + 4 * L) ∨
   (acc.store = false ∧ segA ≤ acc.addr.toNat ∧ acc.addr.toNat + acc.bytes ≤ segA + 4 * L) ∨
   (acc.store = true ∧ ∃ m, m < Lq ∧ bg + 4 * (ld * m) ≤ acc.addr.toNat ∧
      acc.addr.toNat + acc.bytes ≤ bg + 4 * (ld * m) + 4 * Lq) ∨
   (acc.store = true ∧ ∃ m, m < Lq ∧ bl + 4 * (ld * m) ≤ acc.addr.toNat ∧
      acc.addr.toNat + acc.bytes ≤ bl + 4 * (ld * m) + 4 * Lq))

-- The size facts of `pre` that the footprint needs, with one product bound (`4 ≤ Lq`, times `ld`) made a fact
-- so that the rest is linear arithmetic.
def Sizes (bg bl posA segA L Lq ld sp : Nat) : Prop :=
  Lq % 4 = 0 ∧ 4 ≤ Lq ∧ L ≤ Lq ∧ Lq ≤ ld ∧ bg + 4 * (Lq * ld) ≤ 2 ^ 64 ∧ bl + 4 * (Lq * ld) ≤ 2 ^ 64 ∧
  posA + 4 * L ≤ 2 ^ 64 ∧ segA + 4 * L ≤ 2 ^ 64 ∧ 8 * Lq ≤ sp ∧ sp < 2 ^ 64 ∧ 4 * ld ≤ Lq * ld

-- INVARIANT (everywhere after the prologue): the arguments are still in their registers, x6 is the frame size,
-- x7 and x8 are the padded copies of pos and seg, x11 is the row stride in bytes, SP is the frame, x30 the return.
def Frame (ra : BitVec 64) (bg bl posA segA L Lq ld sp : Nat) (s : State) : Prop :=
  (s.getX 0#5).toNat = bg ∧ (s.getX 1#5).toNat = bl ∧ (s.getX 2#5).toNat = posA ∧ (s.getX 3#5).toNat = segA ∧
  (s.getX 4#5).toNat = L ∧ (s.getX 5#5).toNat = Lq ∧ (s.getX 6#5).toNat = 8 * Lq ∧
  (s.getX 7#5).toNat = sp - 8 * Lq ∧ (s.getX 8#5).toNat = sp - 4 * Lq ∧ (s.getX 11#5).toNat = 4 * ld ∧
  s.sp.toNat = sp - 8 * Lq ∧ s.getX 30#5 = ra

-- `okAccess`, one kind at a time.
theorem ok_scratch {bg bl posA segA L Lq ld sp : Nat} {st : Bool} {addr : BitVec 64} {n : Nat}
    (h1 : sp - 8 * Lq ≤ addr.toNat) (h2 : addr.toNat + n ≤ sp) (h3 : sp < 2 ^ 64) :
    okAccess bg bl posA segA L Lq ld sp { store := st, addr := addr, bytes := n } :=
  ⟨Nat.le_trans h2 (Nat.le_of_lt h3), Or.inl ⟨h1, h2⟩⟩

theorem ok_pos {bg bl posA segA L Lq ld sp : Nat} {addr : BitVec 64} {n : Nat}
    (h1 : posA ≤ addr.toNat) (h2 : addr.toNat + n ≤ posA + 4 * L) (h3 : posA + 4 * L ≤ 2 ^ 64) :
    okAccess bg bl posA segA L Lq ld sp { store := false, addr := addr, bytes := n } :=
  ⟨Nat.le_trans h2 h3, Or.inr (Or.inl ⟨rfl, h1, h2⟩)⟩

theorem ok_seg {bg bl posA segA L Lq ld sp : Nat} {addr : BitVec 64} {n : Nat}
    (h1 : segA ≤ addr.toNat) (h2 : addr.toNat + n ≤ segA + 4 * L) (h3 : segA + 4 * L ≤ 2 ^ 64) :
    okAccess bg bl posA segA L Lq ld sp { store := false, addr := addr, bytes := n } :=
  ⟨Nat.le_trans h2 h3, Or.inr (Or.inr (Or.inl ⟨rfl, h1, h2⟩))⟩

theorem ok_bg {bg bl posA segA L Lq ld sp : Nat} {addr : BitVec 64} {n : Nat} (m : Nat) (hm : m < Lq)
    (h1 : bg + 4 * (ld * m) ≤ addr.toNat) (h2 : addr.toNat + n ≤ bg + 4 * (ld * m) + 4 * Lq)
    (h3 : bg + 4 * (ld * m) + 4 * Lq ≤ 2 ^ 64) : okAccess bg bl posA segA L Lq ld sp { store := true, addr := addr, bytes := n } :=
  ⟨Nat.le_trans h2 h3, Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, m, hm, h1, h2⟩)))⟩

theorem ok_bl {bg bl posA segA L Lq ld sp : Nat} {addr : BitVec 64} {n : Nat} (m : Nat) (hm : m < Lq)
    (h1 : bl + 4 * (ld * m) ≤ addr.toNat) (h2 : addr.toNat + n ≤ bl + 4 * (ld * m) + 4 * Lq)
    (h3 : bl + 4 * (ld * m) + 4 * Lq ≤ 2 ^ 64) : okAccess bg bl posA segA L Lq ld sp { store := true, addr := addr, bytes := n } :=
  ⟨Nat.le_trans h2 h3, Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, m, hm, h1, h2⟩)))⟩

-- Row m of a matrix of Lq rows, ld apart: where it starts, and that it ends inside the matrix.
theorem row_bound {Lq ld m : Nat} (hm : m < Lq) : ld * m + ld ≤ Lq * ld := by
  have h : ld * (m + 1) ≤ ld * Lq := Nat.mul_le_mul_left ld hm
  rw [Nat.mul_succ, Nat.mul_comm ld Lq] at h
  refine h

theorem row_bytes (m ld : Nat) : m * (4 * ld) = 4 * (ld * m) := by
  rw [Nat.mul_left_comm, Nat.mul_comm m ld]

/-! ## Prologue: words 0–7 -/

theorem prologue {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {s : State}
    (hs : Sizes bg bl posA segA L Lq ld sp) (hpc : s.pc = base + 0#64)
    (h0 : (s.getX 0#5).toNat = bg) (h1 : (s.getX 1#5).toNat = bl) (h2 : (s.getX 2#5).toNat = posA)
    (h3 : (s.getX 3#5).toNat = segA) (h4 : (s.getX 4#5).toNat = L) (h5 : (s.getX 5#5).toNat = Lq)
    (h6 : (s.getX 6#5).toNat = ld) (hsp : s.sp.toNat = sp) (h30 : s.getX 30#5 = ra) :
    Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 8 s (fun s' ↦
      Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 32#64 ∧ (s'.getX 9#5).toNat = 0) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_ubfm, exec_addImm, exec_andImm, exec_subExt, exec_addShift, exec_movz,
    mask_lsl2, mask_lsl3, mask_and16, lsl2, lsl3, Frame]
  simp only [toNat_and_not15, BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, hsp, h30, and_true, true_and]
  and_intros <;> omega

/-! ## The copy loop: words 8–20

INVARIANT at word 8 (`1:`), `AtCopy i`: x9 = i, and i < Lq. At word 18 (`3:`), `AtLatch i`: the same; slot i of both
copies has been written. -/

def AtCopy (base ra : BitVec 64) (bg bl posA segA L Lq ld sp i : Nat) (s : State) : Prop :=
  Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 32#64 ∧ (s.getX 9#5).toNat = i ∧ i < Lq

def AtLatch (base ra : BitVec 64) (bg bl posA segA L Lq ld sp i : Nat) (s : State) : Prop :=
  Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 72#64 ∧ (s.getX 9#5).toNat = i ∧ i < Lq

-- A real token (i < L): copy pos[i] and seg[i]. Words 8–14.
theorem copy_real {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtCopy base ra bg bl posA segA L Lq ld sp i s) (hi : i < L) :
    Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 7 s (AtLatch base ra bg bl posA segA L Lq ld sp i) := by
  have ⟨hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hc : ¬ ((s.getX 4#5).toInt ≤ (s.getX 9#5).toInt) := by
    rw [toInt_of_lt (s.getX 4#5) (by omega), toInt_of_lt (s.getX 9#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_subsShift, exec_bCond, exec_ldrW, exec_strW, exec_b, hc, AtLatch, Frame]
  refine ⟨ok_pos ?_ ?_ qpos, ok_scratch ?_ ?_ qsp64, ok_seg ?_ ?_ qseg, ok_scratch ?_ ?_ qsp64, ?_⟩
  all_goals simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, and_true, true_and]
  all_goals and_intros
  all_goals omega

-- A padding slot (L ≤ i): store 0 and -1. Words 8, 9, 15–17.
theorem copy_pad {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtCopy base ra bg bl posA segA L Lq ld sp i s) (hi : L ≤ i) :
    Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 5 s (AtLatch base ra bg bl posA segA L Lq ld sp i) := by
  have ⟨hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hc : (s.getX 4#5).toInt ≤ (s.getX 9#5).toInt := by
    rw [toInt_of_lt (s.getX 4#5) (by omega), toInt_of_lt (s.getX 9#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_subsShift, exec_bCond, exec_strW, exec_movnW, hc, AtLatch, Frame]
  refine ⟨ok_scratch ?_ ?_ qsp64, ok_scratch ?_ ?_ qsp64, ?_⟩
  all_goals simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, and_true, true_and]
  all_goals and_intros
  all_goals omega

-- Words 18–20, with slots left: back to word 8.
theorem copy_latch_more {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtLatch base ra bg bl posA segA L Lq ld sp i s)
    (hi : i + 1 < Lq) : Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 3 s (AtCopy base ra bg bl posA segA L Lq ld sp (i + 1)) := by
  have ⟨hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = i + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : (s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt := by
    rw [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_addImm, exec_subsShift, exec_bCond, hc, AtCopy, Frame]
  simp only [e9, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

-- Words 18–20, after the last slot: on to word 21.
theorem copy_latch_done {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtLatch base ra bg bl posA segA L Lq ld sp i s)
    (hi : i + 1 = Lq) : Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 3 s (fun s' ↦ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 84#64) := by
  have ⟨hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = i + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : ¬ ((s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt) := by
    rw [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_addImm, exec_subsShift, exec_bCond, hc, Frame]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]

theorem copy_loop {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} (hs : Sizes bg bl posA segA L Lq ld sp) : ∀ (k i : Nat) (s : State), i + k = Lq → AtCopy base ra bg bl posA segA L Lq ld sp i s →
    Reaches (cellAt base) (okAccess bg bl posA segA L Lq ld sp) s (fun s' ↦ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 84#64) := by
  refine fun k ↦ ?_
  induction k with
  | zero =>
    refine fun i s hk ha ↦ ?_
    have ⟨_, _, _, hiq⟩ := ha
    refine absurd hiq (by omega)
  | succ k ih =>
    refine fun i s hk ha ↦ ?_
    have ⟨_, _, _, hiq⟩ := ha
    have body : Reaches (cellAt base) (okAccess bg bl posA segA L Lq ld sp) s (AtLatch base ra bg bl posA segA L Lq ld sp i) := by
      refine (Decidable.em (i < L)).elim (fun hi ↦ ?_) (fun hi ↦ ?_)
      · refine ⟨7, copy_real hs ha hi⟩
      · refine ⟨5, copy_pad hs ha (by omega)⟩
    refine reaches_trans body (fun s' hl ↦ ?_)
    refine (Decidable.em (i + 1 < Lq)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · refine reaches_runs (copy_latch_more hs hl hm) (fun s'' ha' ↦ ih (i + 1) s'' (by omega) ha')
    · refine reaches_runs (copy_latch_done hs hl (by omega)) (fun s'' h ↦ reaches_here h)

/-! ## The constants: words 21–32 -/

-- INVARIANT at word 33 (`4:`), `AtRow m`: x9 = m, the row being written, and m < Lq.
def AtRow (base ra : BitVec 64) (bg bl posA segA L Lq ld sp m : Nat) (s : State) : Prop :=
  Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 132#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq

theorem constants {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hf : Frame ra bg bl posA segA L Lq ld sp s) (hpc : s.pc = base + 84#64) :
    Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 12 s (AtRow base ra bg bl posA segA L Lq ld sp 0) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_movz, exec_dup4s, exec_movi4s, exec_insS, AtRow, Frame]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

/-! ## One row: words 33–76

INVARIANTS. `AtCol m j` at word 50 (`5:`): x17 = j, the first of the four columns about to be written, a multiple
of 4 below Lq; x13 and x14 point at `bg[m, j]` and `bl[m, j]`; x15 and x16 point at slot j of the two copies.
`AtColLatch m j` at word 72: the same after the step, so j may equal Lq. There x13 and x14 are stated modulo 2^64:
after the last column of the last row they are one past the matrix, which is address 0 when the matrix ends at
2^64 (the law allows that, and nothing is accessed there). `AtRowLatch m` at word 74. -/

def AtCol (base ra : BitVec 64) (bg bl posA segA L Lq ld sp m j : Nat) (s : State) : Prop :=
  Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 200#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq ∧
  (s.getX 17#5).toNat = j ∧ j < Lq ∧ j % 4 = 0 ∧
  (s.getX 13#5).toNat = bg + 4 * (ld * m) + 4 * j ∧ (s.getX 14#5).toNat = bl + 4 * (ld * m) + 4 * j ∧
  (s.getX 15#5).toNat = sp - 8 * Lq + 4 * j ∧ (s.getX 16#5).toNat = sp - 4 * Lq + 4 * j

def AtColLatch (base ra : BitVec 64) (bg bl posA segA L Lq ld sp m j : Nat) (s : State) : Prop :=
  Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 288#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq ∧
  (s.getX 17#5).toNat = j ∧ j ≤ Lq ∧ j % 4 = 0 ∧
  (s.getX 13#5).toNat = (bg + 4 * (ld * m) + 4 * j) % 2 ^ 64 ∧
  (s.getX 14#5).toNat = (bl + 4 * (ld * m) + 4 * j) % 2 ^ 64 ∧
  (s.getX 15#5).toNat = sp - 8 * Lq + 4 * j ∧ (s.getX 16#5).toNat = sp - 4 * Lq + 4 * j

def AtRowLatch (base ra : BitVec 64) (bg bl posA segA L Lq ld sp m : Nat) (s : State) : Prop :=
  Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 296#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq

-- Words 33–49: load seg_m and pos_m from the copies, point x13–x16 at the row and the copies.
theorem row_head {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtRow base ra bg bl posA segA L Lq ld sp m s) :
    Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 17 s (AtCol base ra bg bl posA segA L Lq ld sp m 0) := by
  have ⟨hf, hpc, h9, hm⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hrow := row_bound (ld := ld) hm
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_ldrW, exec_dup4s, exec_subsImmW, exec_csinvW, exec_orrV, exec_madd, exec_addShift,
    exec_orrShift, exec_movz, AtCol, Frame]
  refine ⟨ok_scratch ?_ ?_ qsp64, ok_scratch ?_ ?_ qsp64, ?_⟩
  all_goals simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, row_bytes, and_true, true_and]
  all_goals and_intros
  all_goals omega

-- Words 50–71: four columns of row m. Two loads from the copies, two stores into the row.
theorem col_body {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {m j : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtCol base ra bg bl posA segA L Lq ld sp m j s) :
    Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 22 s (AtColLatch base ra bg bl posA segA L Lq ld sp m (j + 4)) := by
  have ⟨hf, hpc, h9, hm, h17, hj, hj4, h13, h14, h15, h16⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hrow := row_bound (ld := ld) hm
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_ld1Post4s, exec_st1Post4s, exec_cmeqZ4s, exec_cmeq4s, exec_orrV, exec_cmgeZ4s, exec_andV,
    exec_sub4s, exec_abs4s, exec_cmge4s, exec_bicV, exec_add4s, exec_addImm, AtColLatch, Frame]
  refine ⟨ok_scratch ?_ ?_ qsp64, ok_scratch ?_ ?_ qsp64, ok_bg m hm ?_ ?_ ?_, ok_bl m hm ?_ ?_ ?_, ?_⟩
  all_goals simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, h13, h14, h15, h16, h17, and_true, true_and]
  all_goals and_intros
  all_goals omega

-- Words 72–73, with columns left: back to word 50.
theorem col_latch_more {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {m j : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtColLatch base ra bg bl posA segA L Lq ld sp m j s)
    (hlt : j < Lq) : Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 2 s (AtCol base ra bg bl posA segA L Lq ld sp m j) := by
  have ⟨hf, hpc, h9, hm, h17, hj, hj4, h13, h14, h15, h16⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hrow := row_bound (ld := ld) hm
  have hc : (s.getX 17#5).toInt < (s.getX 5#5).toInt := by
    rw [toInt_of_lt (s.getX 17#5) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_subsShift, exec_bCond, hc, AtCol, Frame]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, h13, h14, h15, h16, h17, and_true, true_and]
  and_intros <;> omega

-- Words 72–73, after the last column: on to word 74.
theorem col_latch_done {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {m j : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtColLatch base ra bg bl posA segA L Lq ld sp m j s)
    (hge : j = Lq) : Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 2 s (AtRowLatch base ra bg bl posA segA L Lq ld sp m) := by
  have ⟨hf, hpc, h9, hm, h17, hj, hj4, h13, h14, h15, h16⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hc : ¬ ((s.getX 17#5).toInt < (s.getX 5#5).toInt) := by
    rw [toInt_of_lt (s.getX 17#5) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_subsShift, exec_bCond, hc, AtRowLatch, Frame]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, and_true, true_and]
  and_intros <;> omega

theorem col_loop {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} (hs : Sizes bg bl posA segA L Lq ld sp) : ∀ (k j : Nat) (s : State), j + 4 * k = Lq →
    AtCol base ra bg bl posA segA L Lq ld sp m j s → Reaches (cellAt base) (okAccess bg bl posA segA L Lq ld sp) s (AtRowLatch base ra bg bl posA segA L Lq ld sp m) := by
  refine fun k ↦ ?_
  induction k with
  | zero =>
    refine fun j s hk ha ↦ ?_
    have ⟨_, _, _, _, _, hj, _⟩ := ha
    refine absurd hj (by omega)
  | succ k ih =>
    refine fun j s hk ha ↦ ?_
    refine reaches_runs (col_body hs ha) (fun s' hl ↦ ?_)
    refine (Decidable.em (j + 4 < Lq)).elim (fun hlt ↦ ?_) (fun hlt ↦ ?_)
    · refine reaches_runs (col_latch_more hs hl hlt) (fun s'' ha' ↦ ih (j + 4) s'' (by omega) ha')
    · refine reaches_runs (col_latch_done hs hl (by omega)) (fun s'' h ↦ reaches_here h)

-- Words 74–76, with rows left: back to word 33.
theorem row_latch_more {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtRowLatch base ra bg bl posA segA L Lq ld sp m s)
    (hlt : m + 1 < Lq) : Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 3 s (AtRow base ra bg bl posA segA L Lq ld sp (m + 1)) := by
  have ⟨hf, hpc, h9, hm⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = m + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : (s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt := by
    rw [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_addImm, exec_subsShift, exec_bCond, hc, AtRow, Frame]
  simp only [e9, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

-- Words 74–76, after the last row: on to word 77.
theorem row_latch_done {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtRowLatch base ra bg bl posA segA L Lq ld sp m s)
    (hge : m + 1 = Lq) : Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 3 s (fun s' ↦ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 308#64) := by
  have ⟨hf, hpc, h9, hm⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = m + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : ¬ ((s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt) := by
    rw [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_addImm, exec_subsShift, exec_bCond, hc, Frame]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]

theorem row_loop {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} (hs : Sizes bg bl posA segA L Lq ld sp) : ∀ (k m : Nat) (s : State), m + k = Lq → AtRow base ra bg bl posA segA L Lq ld sp m s →
    Reaches (cellAt base) (okAccess bg bl posA segA L Lq ld sp) s (fun s' ↦ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 308#64) := by
  refine fun k ↦ ?_
  induction k with
  | zero =>
    refine fun m s hk ha ↦ ?_
    have ⟨_, _, _, hm⟩ := ha
    refine absurd hm (by omega)
  | succ k ih =>
    refine fun m s hk ha ↦ ?_
    have ⟨_, _, _, hm⟩ := ha
    have ⟨q4, _⟩ := hs
    refine reaches_runs (row_head hs ha) (fun s₁ hc ↦ ?_)
    refine reaches_trans (col_loop hs (Lq / 4) 0 s₁ (by omega) hc) (fun s₂ hl ↦ ?_)
    refine (Decidable.em (m + 1 < Lq)).elim (fun hlt ↦ ?_) (fun hlt ↦ ?_)
    · refine reaches_runs (row_latch_more hs hl hlt) (fun s₃ ha' ↦ ih (m + 1) s₃ (by omega) ha')
    · refine reaches_runs (row_latch_done hs hl (by omega)) (fun s₃ h ↦ reaches_here h)

/-! ## Epilogue: words 77–78 -/

theorem epilogue {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hf : Frame ra bg bl posA segA L Lq ld sp s) (hpc : s.pc = base + 308#64) :
    Runs (cellAt base) (okAccess bg bl posA segA L Lq ld sp) 2 s (fun s' ↦ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, exec_addExt, exec_ret]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

/-! ## The whole call -/

-- From the cell's first word the run reaches the return address with SP restored, and every access was `okAccess`.
theorem bias_reaches {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hpc : s.pc = base + 0#64)
    (h0 : (s.getX 0#5).toNat = bg) (h1 : (s.getX 1#5).toNat = bl) (h2 : (s.getX 2#5).toNat = posA)
    (h3 : (s.getX 3#5).toNat = segA) (h4 : (s.getX 4#5).toNat = L) (h5 : (s.getX 5#5).toNat = Lq)
    (h6 : (s.getX 6#5).toNat = ld) (hsp : s.sp.toNat = sp) (h30 : s.getX 30#5 = ra) :
    Reaches (cellAt base) (okAccess bg bl posA segA L Lq ld sp) s (fun s' ↦ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨q4, q4le, _⟩ := hs
  refine reaches_runs (prologue hs hpc h0 h1 h2 h3 h4 h5 h6 hsp h30) (fun s₁ h₁ ↦ ?_)
  refine reaches_trans (copy_loop hs Lq 0 s₁ (by omega) ⟨h₁.1, h₁.2.1, h₁.2.2, by omega⟩) (fun s₂ h₂ ↦ ?_)
  refine reaches_runs (constants hs h₂.1 h₂.2) (fun s₃ h₃ ↦ ?_)
  refine reaches_trans (row_loop hs Lq 0 s₃ (by omega) h₃) (fun s₄ h₄ ↦ ?_)
  refine reaches_runs (epilogue hs h₄.1 h₄.2) (fun s₅ h₅ ↦ reaches_here h₅)

/-! ## From `okAccess` to the law's footprint -/

theorem ok_load {bg bl posA segA L Lq ld sp : Nat} {acc : Access} {a : Nat} (hok : okAccess bg bl posA segA L Lq ld sp acc) (hst : acc.store = false)
    (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) (hq : 8 * Lq ≤ sp) :
    within a posA (4 * L) ∨ within a segA (4 * L) ∨ inScratch a sp Lq := by
  have ⟨hw, hk⟩ := hok
  have ⟨r1, r2⟩ := touches_range ha hw ht
  cases hk with
  | inl h =>
    have hin : sp - 8 * Lq ≤ a ∧ a < sp - 8 * Lq + 8 * Lq := ⟨by omega, by omega⟩
    refine Or.inr (Or.inr hin)
  | inr h =>
    cases h with
    | inl h => refine Or.inl ⟨by omega, by omega⟩
    | inr h =>
      cases h with
      | inl h => refine Or.inr (Or.inl ⟨by omega, by omega⟩)
      | inr h =>
        cases h with
        | inl h => rw [hst] at h; cases h.1
        | inr h => rw [hst] at h; cases h.1

theorem ok_store {bg bl posA segA L Lq ld sp : Nat} {acc : Access} {a : Nat} (hok : okAccess bg bl posA segA L Lq ld sp acc) (hst : acc.store = true)
    (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) (hq : 8 * Lq ≤ sp) :
    inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp Lq := by
  have ⟨hw, hk⟩ := hok
  have ⟨r1, r2⟩ := touches_range ha hw ht
  cases hk with
  | inl h =>
    have hin : sp - 8 * Lq ≤ a ∧ a < sp - 8 * Lq + 8 * Lq := ⟨by omega, by omega⟩
    refine Or.inr (Or.inr hin)
  | inr h =>
    cases h with
    | inl h => rw [hst] at h; cases h.1
    | inr h =>
      cases h with
      | inl h => rw [hst] at h; cases h.1
      | inr h =>
        cases h with
        | inl h =>
          have ⟨_, m, hm, hlo, hhi⟩ := h
          refine Or.inl ⟨m, hm, Nat.le_trans hlo r1, Nat.lt_of_lt_of_le r2 hhi⟩
        | inr h =>
          have ⟨_, m, hm, hlo, hhi⟩ := h
          refine Or.inr (Or.inl ⟨m, hm, Nat.le_trans hlo r1, Nat.lt_of_lt_of_le r2 hhi⟩)

/-! ## The return law's registers: read off the decoded destinations

No instruction of the cell has x18–x30 or v8–v15 as a destination (`keepsX`, `keepsV` in the library, whose
`exec_x` and `exec_v` prove that an instruction writes nothing else). -/

theorem keeps_x : ∀ r, r < 31 → 18 ≤ r → keepsX (Cell.MayazBiasAarch64.words.map decode) r = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 31 → 18 ≤ r → keepsX insts r = true)

theorem keeps_v : ∀ r, r < 16 → 8 ≤ r → keepsV (Cell.MayazBiasAarch64.words.map decode) (BitVec.ofNat 5 r) = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 16 → 8 ≤ r → keepsV insts (BitVec.ofNat 5 r) = true)

/-! ## The law -/

theorem bias_call (base : BitVec 64) (s₀ : State) (bg bl posA segA L Lq ld sp : Nat) (pos : Nat → Int)
    (h0 : (s₀.xn 0).toNat = bg) (h1 : (s₀.xn 1).toNat = bl) (h2 : (s₀.xn 2).toNat = posA)
    (h3 : (s₀.xn 3).toNat = segA) (h4 : (s₀.xn 4).toNat = L) (h5 : (s₀.xn 5).toNat = Lq)
    (h6 : (s₀.xn 6).toNat = ld) (hsp : s₀.sp.toNat = sp) (hpc : s₀.pc = base)
    (hpre : pre bg bl posA segA L Lq ld sp pos)
    (hout : 4 * Cell.MayazBiasAarch64.words.length ≤ (s₀.xn 30 - base).toNat) :
    ∃ (n : Nat) (s₁ : State) (log : List Access),
      Returns (cellAt base) s₀ n s₁ log ∧
      footprint bg bl posA segA L Lq ld sp (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      returns s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat := by
  have ⟨q4, _, q4le, qL, qld, _, _, _, _, _, qbg, qbl, qpos, qseg, qsp, _⟩ := hpre
  have qsp64 : sp < 2 ^ 64 := hsp ▸ s₀.sp.isLt
  have hs : Sizes bg bl posA segA L Lq ld sp := ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, Nat.mul_le_mul_right ld q4le⟩
  have hpc0 : s₀.pc = base + 0#64 := by
    rw [BitVec.add_zero]
    refine hpc
  have ⟨n, s₁, log, hrun, hG, hret, hsp1⟩ := bias_reaches hs hpc0 h0 h1 h2 h3 h4 h5 h6 hsp rfl
  have hRet : Returns (cellAt base) s₀ n s₁ log := returns_of_run hpc hrun hret (fetch_none_of_far hout)
  refine ⟨n, s₁, log, hRet, ⟨fun a hl ↦ ?_, fun a hl ↦ ?_, fun a hn ↦ ?_⟩, ⟨congrArg BitVec.toNat hret, hsp1,
    fun r h18 h30 ↦ ?_, fun r h8 h15 ↦ congrArg (BitVec.setWidth 64) (run_keepsV (keeps_v r (by omega) h8) hrun)⟩⟩
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_load (hG acc hmem) hst ha ht qsp
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_store (hG acc hmem) hst ha ht qsp
  · refine (Decidable.em (a < 2 ^ 64)).elim (fun ha ↦ ?_) (fun ha ↦ ?_)
    · rw [byteAt_eq _ _ ha, byteAt_eq _ _ ha]
      refine run_mem _ n s₀ s₁ log hrun (fun ac hac hst ht ↦ hn (ok_store (hG ac hac) hst ha ht qsp))
    · simp only [State.byteAt, ha, ↓reduceIte]
  · have hr : r < 31 := by omega
    rw [xn_eq _ _ hr, xn_eq _ _ hr]
    refine run_keepsX hr (keeps_x r hr h18) hrun

theorem law_aarch64_proof : law_aarch64 :=
  fun base s₀ hpc hpre hout ↦
    bias_call base s₀ _ _ _ _ _ _ _ _ _ rfl rfl rfl rfl rfl rfl rfl rfl hpc hpre hout
