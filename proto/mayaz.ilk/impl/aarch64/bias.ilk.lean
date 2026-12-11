/-! # Proof: `mayaz:bias/aarch64` obeys `law_aarch64` (it returns; footprint, functional law, return, stack)

AI-owned. The statement is `law_aarch64` in `laws/bias.aarch64.ilk.lean`; `ilk prove` pins this proof to it.
Everything here is checked by Lean's kernel against the model (`ilk/lean/IlkLean/A64`) and the cell's words.

How it goes (the pattern for the next cell):

1. `insts` is the cell decoded, checked by `rfl` against the words (`insts_ok`).
2. The run is cut at six places (`AtCopy`, `AtLatch`, `AtRow`, `AtCol`, `AtColLatch`, `AtRowLatch`). Each is an
   invariant: what the registers and memory hold when the PC stands there. They are this file's obligations, not
   facts: every block lemma re-proves the next one from the previous one. They move into the listing
   (`<ilk-inv>`) when the loader binds annotations.
3. An invariant has three parts. Registers (`Frame` and the loop counters and pointers): enough for the footprint.
   Vector registers (`VConst`, `RowV`): each kept as four lanes. Memory (`CopyM`, `RowM`): what the scratch and the
   two matrices hold so far, in terms of the memory at entry `m₀`.
4. A block lemma runs the straight-line code between two cuts by rewriting (`simp only` with the library's rules:
   one `exec_*` lemma per encoding), then closes the arithmetic that is left with `omega`. `okAccess` is checked
   on every load and store on the way. Where a block stores, the new memory is handed to a lemma about memory alone
   (`copied_step`, `cells_step`), which needs no symbolic execution.
5. A loop lemma is a recursive theorem over the iterations left.
6. The cell's own arithmetic ends at `gcell` and `lcell`: the stored word as the instructions compute it from one
   lane. `gcell_spec` and `lcell_spec` prove those are the law's `maskWord (sees …)` and `maskWord (near …)`.
7. The run is three stretches: words 0–4 make no access (`prologue_a`, `quietEvent`); from word 5 to word 76 SP
   is at the bottom of the frame before and after every instruction (`bias_frame`, `frameEvent`); words 77–78 make
   no access (`epilogue`). The library turns that shape into the law's two stack clauses for any cell
   (`respectsStack_of_phases`, `holdsFrame_of_phases`).
8. `bias_call` puts the stretches together, turns "every access is `okAccess`" into the law's `footprint`, the
   final `RowM` into `functional`, and reads `returns` off the decoded destinations (`keepsX`, `keepsV`). -/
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
  simp only [← insts_ok]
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

-- The facts of `pre` and `pre_aarch64` that the proof needs, with two consequences of its products (`4 · ld ≤ Lq · ld` and
-- `Lq < 2^32`) made facts so that the rest is linear arithmetic.
def Sizes (bg bl posA segA L Lq ld sp : Nat) : Prop :=
  Lq % 4 = 0 ∧ 4 ≤ Lq ∧ L ≤ Lq ∧ Lq ≤ ld ∧ bg + 4 * (Lq * ld) ≤ 2 ^ 64 ∧ bl + 4 * (Lq * ld) ≤ 2 ^ 64 ∧
  posA + 4 * L ≤ 2 ^ 64 ∧ segA + 4 * L ≤ 2 ^ 64 ∧ 8 * Lq ≤ sp ∧ sp < 2 ^ 64 ∧ 4 * ld ≤ Lq * ld ∧ Lq < 2 ^ 32

-- What `pre` says about overlap, as far as the cell needs it: bg and bl apart, and the scratch apart from all four.
-- (`pre` also keeps bg and bl apart from pos and seg. The cell does not need that: it has copied both before its
-- first store outside the scratch.) Kept out of `Sizes`: five disjunctions in scope make every `omega` slower.
def Apart (bg bl posA segA L Lq ld sp : Nat) : Prop :=
  (bg + 4 * (Lq * ld) ≤ bl ∨ bl + 4 * (Lq * ld) ≤ bg) ∧ (sp ≤ bg ∨ bg + 4 * (Lq * ld) ≤ sp - 8 * Lq) ∧
  (sp ≤ bl ∨ bl + 4 * (Lq * ld) ≤ sp - 8 * Lq) ∧ (sp ≤ posA ∨ posA + 4 * L ≤ sp - 8 * Lq) ∧
  (sp ≤ segA ∨ segA + 4 * L ≤ sp - 8 * Lq)

-- An input word (k < L of an array at `a`, apart from the scratch) is clear of both stores of slot i.
theorem input_far {sp Lq L a k i : Nat} (hq : 8 * Lq ≤ sp) (hd : sp ≤ a ∨ a + 4 * L ≤ sp - 8 * Lq) (hk : k < L)
    (hi : i < Lq) :
    (a + 4 * k + 4 ≤ sp - 8 * Lq + 4 * i ∨ sp - 8 * Lq + 4 * i + 4 ≤ a + 4 * k) ∧
    (a + 4 * k + 4 ≤ sp - 4 * Lq + 4 * i ∨ sp - 4 * Lq + 4 * i + 4 ≤ a + 4 * k) :=
  hd.elim (fun h ↦ ⟨Or.inr (by omega), Or.inr (by omega)⟩) (fun h ↦ ⟨Or.inl (by omega), Or.inl (by omega)⟩)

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
  simp only [Nat.mul_succ, Nat.mul_comm ld Lq] at h
  refine h

theorem row_bytes (m ld : Nat) : m * (4 * ld) = 4 * (ld * m) :=
  (Nat.mul_left_comm m 4 ld).trans (congrArg (4 * ·) (Nat.mul_comm m ld))

/-! ## Values: the padded copies

`m₀` is the memory at entry. The cell copies `pos` and `seg` to its scratch, padded to `Lq` slots with 0 and -1.
`Copied … n mem`: the first n slots of both copies hold that. `Inputs`: `pos[0:L]` and `seg[0:L]` still read as at
entry (needed only while copying: nothing reads them afterwards). -/

def padP (m₀ : Mem) (posA L k : Nat) : BitVec 32 :=
  if k < L then read32 m₀ (BitVec.ofNat 64 (posA + 4 * k)) else 0#32

def padS (m₀ : Mem) (segA L k : Nat) : BitVec 32 :=
  if k < L then read32 m₀ (BitVec.ofNat 64 (segA + 4 * k)) else 0xFFFFFFFF#32

def Copied (m₀ : Mem) (posA segA L Lq sp n : Nat) (mem : Mem) : Prop :=
  ∀ k, k < n → read32 mem (BitVec.ofNat 64 (sp - 8 * Lq + 4 * k)) = padP m₀ posA L k ∧
    read32 mem (BitVec.ofNat 64 (sp - 4 * Lq + 4 * k)) = padS m₀ segA L k

def Inputs (m₀ : Mem) (posA segA L : Nat) (mem : Mem) : Prop :=
  ∀ k, k < L → read32 mem (BitVec.ofNat 64 (posA + 4 * k)) = read32 m₀ (BitVec.ofNat 64 (posA + 4 * k)) ∧
    read32 mem (BitVec.ofNat 64 (segA + 4 * k)) = read32 m₀ (BitVec.ofNat 64 (segA + 4 * k))

def CopyM (m₀ : Mem) (posA segA L Lq sp n : Nat) (mem : Mem) : Prop :=
  Copied m₀ posA segA L Lq sp n mem ∧ Inputs m₀ posA segA L mem

-- One slot more: after the two stores of slot i, i + 1 slots are copied and the inputs are untouched.
theorem copied_step {m₀ : Mem} {bg bl posA segA L Lq ld sp i : Nat} {mem : Mem} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp) (hi : i < Lq)
    (hc : CopyM m₀ posA segA L Lq sp i mem) (a1 a2 : BitVec 64) (wp ws : BitVec 32)
    (h1 : a1.toNat = sp - 8 * Lq + 4 * i) (h2 : a2.toNat = sp - 4 * Lq + 4 * i)
    (hp : wp = padP m₀ posA L i) (hsg : ws = padS m₀ segA L i) :
    CopyM m₀ posA segA L Lq sp (i + 1) (write32 (write32 mem a1 wp) a2 ws) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨_, _, _, dsp, dss⟩ := hap
  have ⟨hcop, hin⟩ := hc
  have far : ∀ n, n + 4 ≤ 2 ^ 64 → (n + 4 ≤ sp - 8 * Lq + 4 * i ∨ sp - 8 * Lq + 4 * i + 4 ≤ n) →
      (n + 4 ≤ sp - 4 * Lq + 4 * i ∨ sp - 4 * Lq + 4 * i + 4 ≤ n) →
      read32 (write32 (write32 mem a1 wp) a2 ws) (BitVec.ofNat 64 n) = read32 mem (BitVec.ofNat 64 n) :=
    fun n hn f1 f2 ↦ (read32_write32_off _ a2 ws n (by omega) hn (by omega)).trans
      (read32_write32_off _ a1 wp n (by omega) hn (by omega))
  refine ⟨fun k hk ↦ ?_, fun k hk ↦ ?_⟩
  · refine (Decidable.em (k < i)).elim (fun hlt ↦ ?_) (fun hlt ↦ ?_)
    · have r1 := far (sp - 8 * Lq + 4 * k) (by omega) (by omega) (by omega)
      have r2 := far (sp - 4 * Lq + 4 * k) (by omega) (by omega) (by omega)
      simp only [r1, r2]
      refine hcop k hlt
    · have e : k = i := by omega
      have r1 := (read32_write32_off (write32 mem a1 wp) a2 ws (sp - 8 * Lq + 4 * i) (by omega) (by omega)
        (by omega)).trans (read32_write32_at mem a1 wp (sp - 8 * Lq + 4 * i) h1)
      have r2 := read32_write32_at (write32 mem a1 wp) a2 ws (sp - 4 * Lq + 4 * i) h2
      simp only [e, r1, r2]
      refine ⟨hp, hsg⟩
  · have fp := input_far qsp dsp hk hi
    have fs := input_far qsp dss hk hi
    have r1 := far (posA + 4 * k) (by omega) fp.1 fp.2
    have r2 := far (segA + 4 * k) (by omega) fs.1 fs.2
    simp only [r1, r2]
    refine hin k hk

/-! ## Prologue: words 0–7

Cut at word 5, where SP has just been lowered. Words 0–4 make no access (`quietEvent`). From word 5 to word 76
every instruction has SP at the bottom of the frame before and after it (`frameEvent`): that is the stack clause. -/

-- INVARIANT at word 5, `Lowered`: the arguments are in their registers, x6 is the frame size, x11 the row stride,
-- and SP is down by the frame.
def Lowered (ra : BitVec 64) (bg bl posA segA L Lq ld sp : Nat) (s : State) : Prop :=
  (s.getX 0#5).toNat = bg ∧ (s.getX 1#5).toNat = bl ∧ (s.getX 2#5).toNat = posA ∧ (s.getX 3#5).toNat = segA ∧
  (s.getX 4#5).toNat = L ∧ (s.getX 5#5).toNat = Lq ∧ (s.getX 6#5).toNat = 8 * Lq ∧
  (s.getX 11#5).toNat = 4 * ld ∧ s.sp.toNat = sp - 8 * Lq ∧ s.getX 30#5 = ra

-- Words 0–4: the frame size, and SP down by it. No access.
theorem prologue_a {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {s : State}
    (hs : Sizes bg bl posA segA L Lq ld sp) (hpc : s.pc = base + 0#64)
    (h0 : (s.getX 0#5).toNat = bg) (h1 : (s.getX 1#5).toNat = bl) (h2 : (s.getX 2#5).toNat = posA)
    (h3 : (s.getX 3#5).toNat = segA) (h4 : (s.getX 4#5).toNat = L) (h5 : (s.getX 5#5).toNat = Lq)
    (h6 : (s.getX 6#5).toNat = ld) (hsp : s.sp.toNat = sp) (h30 : s.getX 30#5 = ra) :
    Runs (cellAt base) quietEvent 5 s (fun s' ↦
      s'.mem = s.mem ∧ Lowered ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 20#64) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_ubfm, exec_addImm, exec_andImm, exec_subExt,
    mask_lsl2, mask_lsl3, mask_and16, lsl2, lsl3, Lowered]
  simp only [toNat_and_not15, BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, hsp, h30, and_true, true_and]
  and_intros <;> omega

-- Words 5–7: x7 and x8 point at the two copies, x9 = 0.
theorem prologue_b {base ra : BitVec 64} {bg bl posA segA L Lq ld sp : Nat} {s : State}
    (hs : Sizes bg bl posA segA L Lq ld sp) (hl : Lowered ra bg bl posA segA L Lq ld sp s) (hpc : s.pc = base + 20#64) :
    Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 3 s (fun s' ↦
      s'.mem = s.mem ∧ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 32#64 ∧ (s'.getX 9#5).toNat = 0) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h11, hsp, h30⟩ := hl
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_addImm, exec_addShift, exec_movz, Frame]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

/-! ## The copy loop: words 8–20

INVARIANT at word 8 (`1:`), `AtCopy i`: x9 = i, i < Lq, and slots 0 ..< i of both copies are written. At word 18
(`3:`), `AtLatch i`: the same, with slot i written too. -/

def AtCopy (base ra : BitVec 64) (m₀ : Mem) (bg bl posA segA L Lq ld sp i : Nat) (s : State) : Prop :=
  CopyM m₀ posA segA L Lq sp i s.mem ∧ Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 32#64 ∧ (s.getX 9#5).toNat = i ∧ i < Lq

def AtLatch (base ra : BitVec 64) (m₀ : Mem) (bg bl posA segA L Lq ld sp i : Nat) (s : State) : Prop :=
  CopyM m₀ posA segA L Lq sp (i + 1) s.mem ∧ Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 72#64 ∧ (s.getX 9#5).toNat = i ∧ i < Lq

-- A real token (i < L): copy pos[i] and seg[i]. Words 8–14.
theorem copy_real {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp)
    (ha : AtCopy base ra m₀ bg bl posA segA L Lq ld sp i s) (hi : i < L) :
    Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 7 s (AtLatch base ra m₀ bg bl posA segA L Lq ld sp i) := by
  have ⟨hcm, hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hc : ¬ ((s.getX 4#5).toInt ≤ (s.getX 9#5).toInt) := by
    simp only [toInt_of_lt (s.getX 4#5) (by omega), toInt_of_lt (s.getX 9#5) (by omega)]
    omega
  -- the four addresses, and what the two loads read
  have e2 : s.getX 2#5 + s.getX 9#5 <<< 2 = BitVec.ofNat 64 (posA + 4 * i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h2, h9]
    omega)
  have e3 : s.getX 3#5 + s.getX 9#5 <<< 2 = BitVec.ofNat 64 (segA + 4 * i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h3, h9]
    omega)
  have e7 : (s.getX 7#5 + s.getX 9#5 <<< 2).toNat = sp - 8 * Lq + 4 * i := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h7, h9]
    omega
  have e8 : (s.getX 8#5 + s.getX 9#5 <<< 2).toNat = sp - 4 * Lq + 4 * i := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h8, h9]
    omega
  have hp : read32 s.mem (BitVec.ofNat 64 (posA + 4 * i)) = padP m₀ posA L i := by
    simp only [padP, hi, ↓reduceIte]
    refine (hcm.2 i hi).1
  have hsg : ∀ w, read32 (write32 s.mem (s.getX 7#5 + s.getX 9#5 <<< 2) w) (BitVec.ofNat 64 (segA + 4 * i)) =
      padS m₀ segA L i := by
    refine fun w ↦ ?_
    have fs := input_far qsp hap.2.2.2.2 hi hiq
    simp only [read32_write32_off s.mem (s.getX 7#5 + s.getX 9#5 <<< 2) w (segA + 4 * i) (by omega) (by omega)
      (by omega), padS, hi, ↓reduceIte]
    refine (hcm.2 i hi).2
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_subsShift, exec_bCond, exec_ldrW, exec_strW, exec_b, hc, e2, e3, AtLatch, Frame]
  refine ⟨ok_pos ?_ ?_ qpos, ok_scratch ?_ ?_ qsp64, ok_seg ?_ ?_ qseg, ok_scratch ?_ ?_ qsp64,
    copied_step hs hap hiq hcm _ _ _ _ e7 e8 hp (hsg _), ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, and_true, true_and] <;> and_intros <;> omega

-- A padding slot (L ≤ i): store 0 and -1. Words 8, 9, 15–17.
theorem copy_pad {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp)
    (ha : AtCopy base ra m₀ bg bl posA segA L Lq ld sp i s) (hi : L ≤ i) :
    Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 5 s (AtLatch base ra m₀ bg bl posA segA L Lq ld sp i) := by
  have ⟨hcm, hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hc : (s.getX 4#5).toInt ≤ (s.getX 9#5).toInt := by
    simp only [toInt_of_lt (s.getX 4#5) (by omega), toInt_of_lt (s.getX 9#5) (by omega)]
    omega
  have e7 : (s.getX 7#5 + s.getX 9#5 <<< 2).toNat = sp - 8 * Lq + 4 * i := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h7, h9]
    omega
  have e8 : (s.getX 8#5 + s.getX 9#5 <<< 2).toNat = sp - 4 * Lq + 4 * i := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h8, h9]
    omega
  have hnl : ¬ (i < L) := by omega
  have hp : 0#32 = padP m₀ posA L i := by simp only [padP, hnl, ↓reduceIte]
  have hsg : 0xFFFFFFFF#32 = padS m₀ segA L i := by simp only [padS, hnl, ↓reduceIte]
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_subsShift, exec_bCond, exec_strW, exec_movnW, hc, AtLatch, Frame]
  refine ⟨ok_scratch ?_ ?_ qsp64, ok_scratch ?_ ?_ qsp64, copied_step hs hap hiq hcm _ _ _ _ e7 e8 hp hsg, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, and_true, true_and] <;> and_intros <;> omega

-- Words 18–20, with slots left: back to word 8.
theorem copy_latch_more {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtLatch base ra m₀ bg bl posA segA L Lq ld sp i s)
    (hi : i + 1 < Lq) : Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 3 s (AtCopy base ra m₀ bg bl posA segA L Lq ld sp (i + 1)) := by
  have ⟨hcm, hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = i + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : (s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt := by
    simp only [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_addImm, exec_subsShift, exec_bCond, hc, hcm, AtCopy, Frame]
  simp only [e9, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

-- Words 18–20, after the last slot: on to word 21.
theorem copy_latch_done {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {i : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtLatch base ra m₀ bg bl posA segA L Lq ld sp i s)
    (hi : i + 1 = Lq) : Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 3 s (fun s' ↦
      Copied m₀ posA segA L Lq sp Lq s'.mem ∧ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 84#64) := by
  have ⟨hcm, hf, hpc, h9, hiq⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = i + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : ¬ ((s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt) := by
    simp only [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  have hcop : Copied m₀ posA segA L Lq sp Lq s.mem := hi ▸ hcm.1
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_addImm, exec_subsShift, exec_bCond, hc, hcop, Frame]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]

theorem copy_loop {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp) : ∀ (k i : Nat) (s : State), i + k = Lq → AtCopy base ra m₀ bg bl posA segA L Lq ld sp i s →
    Reaches (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) s (fun s' ↦ Copied m₀ posA segA L Lq sp Lq s'.mem ∧ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 84#64)
  | 0, i, s, hk, ha => by
    have ⟨_, _, _, _, hiq⟩ := ha
    refine absurd hiq (by omega)
  | k + 1, i, s, hk, ha => by
    have ⟨_, _, _, _, hiq⟩ := ha
    have body : Reaches (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) s (AtLatch base ra m₀ bg bl posA segA L Lq ld sp i) := by
      refine (Decidable.em (i < L)).elim (fun hi ↦ ?_) (fun hi ↦ ?_)
      · refine ⟨7, copy_real hs hap ha hi⟩
      · refine ⟨5, copy_pad hs hap ha (by omega)⟩
    refine reaches_trans body (fun s' hl ↦ ?_)
    refine (Decidable.em (i + 1 < Lq)).elim (fun hm ↦ ?_) (fun hm ↦ ?_)
    · refine reaches_runs (copy_latch_more hs hl hm) (fun s'' ha' ↦ copy_loop hs hap k (i + 1) s'' (by omega) ha')
    · refine reaches_runs (copy_latch_done hs hl (by omega)) (fun s'' h ↦ reaches_here h)

/-! ## Values: what the cell stores

`gcell` and `lcell` are the words the cell stores in `bg[m, j]` and `bl[m, j]`, written as the instructions compute
them from one lane: `sm`, `sj` are the padded segments of row and column, `pm`, `pj` the padded positions, `jw`, `mw`
the column and row numbers as 32-bit lanes. They are the machine's side; `gcell_sees` and `lcell_near` further down
prove they are the law's `maskBias`. -/

def gmask (sm sj jw mw : BitVec 32) : BitVec 32 :=
  ((((mask32 (decide (sj.toInt = 0)) ||| mask32 (decide (sj = sm))) |||
        (if ¬sm = 0#32 then 0#32 else 0xFFFFFFFF#32)) &&& mask32 (decide (sj.toInt ≥ 0))) &&&
      (if sm.toInt < 0 then 0#32 else 0xFFFFFFFF#32)) ||| mask32 (decide (jw = mw))

def gcell (sm sj jw mw : BitVec 32) : BitVec 32 :=
  0xFF800000#32 &&& ~~~gmask sm sj jw mw

def lcell (sm sj pm pj jw mw : BitVec 32) : BitVec 32 :=
  0xFF800000#32 &&& ~~~((mask32 (decide ((64#32).toInt ≥ (BitVec.ofNat 32 (pj - pm).toInt.natAbs).toInt)) |||
    mask32 (decide (jw = mw))) &&& gmask sm sj jw mw)

-- `Cells … m j mem`: every cell before (m, j) in row order holds its value: all of rows 0 ..< m, and columns
-- 0 ..< j of row m.
def Cells (m₀ : Mem) (bg bl posA segA L Lq ld m j : Nat) (mem : Mem) : Prop :=
  ∀ m' j', m' < Lq → j' < Lq → (m' < m ∨ (m' = m ∧ j' < j)) →
    read32 mem (BitVec.ofNat 64 (bg + 4 * (ld * m' + j'))) =
      gcell (padS m₀ segA L m') (padS m₀ segA L j') (BitVec.ofNat 32 j') (BitVec.ofNat 32 m') ∧
    read32 mem (BitVec.ofNat 64 (bl + 4 * (ld * m' + j'))) =
      lcell (padS m₀ segA L m') (padS m₀ segA L j') (padP m₀ posA L m') (padP m₀ posA L j')
        (BitVec.ofNat 32 j') (BitVec.ofNat 32 m')

-- The memory invariant of the row loop: both copies complete, and the cells so far.
def RowM (m₀ : Mem) (bg bl posA segA L Lq ld sp m j : Nat) (mem : Mem) : Prop :=
  Copied m₀ posA segA L Lq sp Lq mem ∧ Cells m₀ bg bl posA segA L Lq ld m j mem

theorem rowM_next {m₀ : Mem} {bg bl posA segA L Lq ld sp m : Nat} {mem : Mem} (h : RowM m₀ bg bl posA segA L Lq ld sp m Lq mem) : RowM m₀ bg bl posA segA L Lq ld sp (m + 1) 0 mem :=
  ⟨h.1, fun m' j' hm' hj' hc ↦ h.2 m' j' hm' hj' (hc.elim
    (fun h1 ↦ (Nat.lt_succ_iff_lt_or_eq.mp h1).elim Or.inl (fun e ↦ Or.inr ⟨e, hj'⟩))
    (fun h2 ↦ absurd h2.2 (Nat.not_lt_zero _)))⟩

-- A word inside [s0, s1) is clear of a 16-byte store inside [lo, hi) when the two ranges are apart.
theorem region_far {s0 s1 lo hi n X : Nat} (hd : s1 ≤ lo ∨ hi ≤ s0) (hn0 : s0 ≤ n) (hn1 : n + 4 ≤ s1)
    (hX0 : lo ≤ X) (hX1 : X + 16 ≤ hi) : n + 4 ≤ X ∨ X + 16 ≤ n :=
  hd.elim (fun h ↦ Or.inl (by omega)) (fun h ↦ Or.inr (by omega))

-- An earlier cell of the same matrix is below the four cells being stored.
theorem cell_far {b ld Lq m j m' j' : Nat} (hld : Lq ≤ ld) (hj' : j' < Lq)
    (hc : m' < m ∨ (m' = m ∧ j' < j)) : b + 4 * (ld * m' + j') + 4 ≤ b + 4 * (ld * m) + 4 * j :=
  hc.elim (fun h ↦ by
    have hmul : ld * (m' + 1) ≤ ld * m := Nat.mul_le_mul_left ld h
    simp only [Nat.mul_succ] at hmul
    omega) (fun h ↦ by
    have e : m' = m := h.1
    have hlt : j' < j := h.2
    simp only [e]
    omega)

-- The eight loads of one step read slots j ..< j + 4 of the two copies.
theorem copied_S {m₀ : Mem} {posA segA L Lq sp j : Nat} {mem : Mem} (hc : Copied m₀ posA segA L Lq sp Lq mem) (x : BitVec 64)
    (hx : x.toNat = sp - 4 * Lq + 4 * j) (hj : j + 4 ≤ Lq) (hq : 8 * Lq ≤ sp) (h64 : sp < 2 ^ 64) :
    read32 mem x = padS m₀ segA L j ∧ read32 mem (x + 4) = padS m₀ segA L (j + 1) ∧
    read32 mem (x + 8) = padS m₀ segA L (j + 2) ∧ read32 mem (x + 12) = padS m₀ segA L (j + 3) := by
  have e0 : x = BitVec.ofNat 64 (sp - 4 * Lq + 4 * j) := eq_ofNat_of_toNat hx
  have e1 : x + 4 = BitVec.ofNat 64 (sp - 4 * Lq + 4 * (j + 1)) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, hx]
    omega)
  have e2 : x + 8 = BitVec.ofNat 64 (sp - 4 * Lq + 4 * (j + 2)) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, hx]
    omega)
  have e3 : x + 12 = BitVec.ofNat 64 (sp - 4 * Lq + 4 * (j + 3)) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, hx]
    omega)
  refine ⟨(congrArg (read32 mem) e0).trans (hc j (by omega)).2, (congrArg (read32 mem) e1).trans (hc (j + 1) (by omega)).2,
    (congrArg (read32 mem) e2).trans (hc (j + 2) (by omega)).2, (congrArg (read32 mem) e3).trans (hc (j + 3) (by omega)).2⟩

theorem copied_P {m₀ : Mem} {posA segA L Lq sp j : Nat} {mem : Mem} (hc : Copied m₀ posA segA L Lq sp Lq mem) (x : BitVec 64)
    (hx : x.toNat = sp - 8 * Lq + 4 * j) (hj : j + 4 ≤ Lq) (hq : 8 * Lq ≤ sp) (h64 : sp < 2 ^ 64) :
    read32 mem x = padP m₀ posA L j ∧ read32 mem (x + 4) = padP m₀ posA L (j + 1) ∧
    read32 mem (x + 8) = padP m₀ posA L (j + 2) ∧ read32 mem (x + 12) = padP m₀ posA L (j + 3) := by
  have e0 : x = BitVec.ofNat 64 (sp - 8 * Lq + 4 * j) := eq_ofNat_of_toNat hx
  have e1 : x + 4 = BitVec.ofNat 64 (sp - 8 * Lq + 4 * (j + 1)) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, hx]
    omega)
  have e2 : x + 8 = BitVec.ofNat 64 (sp - 8 * Lq + 4 * (j + 2)) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, hx]
    omega)
  have e3 : x + 12 = BitVec.ofNat 64 (sp - 8 * Lq + 4 * (j + 3)) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.reduceToNat, hx]
    omega)
  refine ⟨(congrArg (read32 mem) e0).trans (hc j (by omega)).1, (congrArg (read32 mem) e1).trans (hc (j + 1) (by omega)).1,
    (congrArg (read32 mem) e2).trans (hc (j + 2) (by omega)).1, (congrArg (read32 mem) e3).trans (hc (j + 3) (by omega)).1⟩

-- Four columns more: after the two stores of one step, the cells up to (m, j + 4) hold their values, and the
-- copies are untouched.
theorem cells_step {m₀ : Mem} {bg bl posA segA L Lq ld sp m j : Nat} {mem : Mem} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp) (hm : m < Lq)
    (hj : j + 4 ≤ Lq) (hr : RowM m₀ bg bl posA segA L Lq ld sp m j mem) (A B : BitVec 64) (g0 g1 g2 g3 c0 c1 c2 c3 : BitVec 32)
    (hA : A.toNat = bg + 4 * (ld * m) + 4 * j) (hB : B.toNat = bl + 4 * (ld * m) + 4 * j)
    (hg0 : g0 = gcell (padS m₀ segA L m) (padS m₀ segA L j) (BitVec.ofNat 32 j) (BitVec.ofNat 32 m))
    (hg1 : g1 = gcell (padS m₀ segA L m) (padS m₀ segA L (j + 1)) (BitVec.ofNat 32 (j + 1)) (BitVec.ofNat 32 m))
    (hg2 : g2 = gcell (padS m₀ segA L m) (padS m₀ segA L (j + 2)) (BitVec.ofNat 32 (j + 2)) (BitVec.ofNat 32 m))
    (hg3 : g3 = gcell (padS m₀ segA L m) (padS m₀ segA L (j + 3)) (BitVec.ofNat 32 (j + 3)) (BitVec.ofNat 32 m))
    (hc0 : c0 = lcell (padS m₀ segA L m) (padS m₀ segA L j) (padP m₀ posA L m) (padP m₀ posA L j)
      (BitVec.ofNat 32 j) (BitVec.ofNat 32 m))
    (hc1 : c1 = lcell (padS m₀ segA L m) (padS m₀ segA L (j + 1)) (padP m₀ posA L m) (padP m₀ posA L (j + 1))
      (BitVec.ofNat 32 (j + 1)) (BitVec.ofNat 32 m))
    (hc2 : c2 = lcell (padS m₀ segA L m) (padS m₀ segA L (j + 2)) (padP m₀ posA L m) (padP m₀ posA L (j + 2))
      (BitVec.ofNat 32 (j + 2)) (BitVec.ofNat 32 m))
    (hc3 : c3 = lcell (padS m₀ segA L m) (padS m₀ segA L (j + 3)) (padP m₀ posA L m) (padP m₀ posA L (j + 3))
      (BitVec.ofNat 32 (j + 3)) (BitVec.ofNat 32 m)) :
    RowM m₀ bg bl posA segA L Lq ld sp m (j + 4) (store4 (store4 mem A (ofLanes g0 g1 g2 g3)) B (ofLanes c0 c1 c2 c3)) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨dgl, dsg, dsl, _, _⟩ := hap
  have ⟨hcop, hcells⟩ := hr
  have hrow := row_bound (ld := ld) hm
  have hA16 : A.toNat + 16 ≤ 2 ^ 64 := by omega
  have hB16 : B.toNat + 16 ≤ 2 ^ 64 := by omega
  -- a word clear of both stores reads as before
  have far : ∀ n, n + 4 ≤ 2 ^ 64 →
      (n + 4 ≤ bg + 4 * (ld * m) + 4 * j ∨ bg + 4 * (ld * m) + 4 * j + 16 ≤ n) →
      (n + 4 ≤ bl + 4 * (ld * m) + 4 * j ∨ bl + 4 * (ld * m) + 4 * j + 16 ≤ n) →
      read32 (store4 (store4 mem A (ofLanes g0 g1 g2 g3)) B (ofLanes c0 c1 c2 c3)) (BitVec.ofNat 64 n) =
        read32 mem (BitVec.ofNat 64 n) :=
    fun n hn f1 f2 ↦ (read32_store4_off _ B _ n hB16 hn (by omega)).trans
      (read32_store4_off _ A _ n hA16 hn (by omega))
  -- the eight words just stored
  have rg : ∀ l, l < 4 → read32 (store4 (store4 mem A (ofLanes g0 g1 g2 g3)) B (ofLanes c0 c1 c2 c3))
      (BitVec.ofNat 64 (bg + 4 * (ld * m + (j + l)))) = lane (ofLanes g0 g1 g2 g3) l :=
    fun l hl ↦ (read32_store4_off _ B _ _ hB16 (by omega)
      (region_far dgl (Nat.le_add_right bg _) (by omega) (by omega) (by omega))).trans
      (read32_store4_at mem A _ _ l hA16 hl (by omega))
  have rl : ∀ l, l < 4 → read32 (store4 (store4 mem A (ofLanes g0 g1 g2 g3)) B (ofLanes c0 c1 c2 c3))
      (BitVec.ofNat 64 (bl + 4 * (ld * m + (j + l)))) = lane (ofLanes c0 c1 c2 c3) l :=
    fun l hl ↦ read32_store4_at _ B _ _ l hB16 hl (by omega)
  refine ⟨fun k hk ↦ ?_, fun m' j' hm' hj' hc ↦ ?_⟩
  · have r1 := far (sp - 8 * Lq + 4 * k) (by omega)
      (region_far dsg (by omega) (by omega) (by omega) (by omega))
      (region_far dsl (by omega) (by omega) (by omega) (by omega))
    have r2 := far (sp - 4 * Lq + 4 * k) (by omega)
      (region_far dsg (by omega) (by omega) (by omega) (by omega))
      (region_far dsl (by omega) (by omega) (by omega) (by omega))
    simp only [r1, r2]
    refine hcop k hk
  · refine (Decidable.em (m' = m ∧ j ≤ j')).elim (fun hnew ↦ ?_) (fun hold ↦ ?_)
    · have e : m' = m := hnew.1
      have hlo : j ≤ j' := hnew.2
      have hhi : j' < j + 4 := hc.elim (fun h ↦ absurd e (by omega)) (fun h ↦ h.2)
      simp only [e]
      refine (Decidable.em (j' = j)).elim (fun c0' ↦ ?_) (fun c0' ↦ ?_)
      · simp only [c0']
        refine ⟨(rg 0 (by omega)).trans ((lane0 _ _ _ _).trans hg0), (rl 0 (by omega)).trans ((lane0 _ _ _ _).trans hc0)⟩
      · refine (Decidable.em (j' = j + 1)).elim (fun c1' ↦ ?_) (fun c1' ↦ ?_)
        · simp only [c1']
          refine ⟨(rg 1 (by omega)).trans ((lane1 _ _ _ _).trans hg1),
            (rl 1 (by omega)).trans ((lane1 _ _ _ _).trans hc1)⟩
        · refine (Decidable.em (j' = j + 2)).elim (fun c2' ↦ ?_) (fun c2' ↦ ?_)
          · simp only [c2']
            refine ⟨(rg 2 (by omega)).trans ((lane2 _ _ _ _).trans hg2),
              (rl 2 (by omega)).trans ((lane2 _ _ _ _).trans hc2)⟩
          · have c3' : j' = j + 3 := by omega
            simp only [c3']
            refine ⟨(rg 3 (by omega)).trans ((lane3 _ _ _ _).trans hg3),
              (rl 3 (by omega)).trans ((lane3 _ _ _ _).trans hc3)⟩
    · have hc' : m' < m ∨ (m' = m ∧ j' < j) := hc.elim Or.inl (fun h ↦ Or.inr ⟨h.1,
        Decidable.byContradiction (fun hn ↦ hold ⟨h.1, by omega⟩)⟩)
      have hrow' := row_bound (ld := ld) hm'
      have fg := cell_far (b := bg) (m := m) (j := j) qld hj' hc'
      have fl := cell_far (b := bl) (m := m) (j := j) qld hj' hc'
      have r1 := far (bg + 4 * (ld * m' + j')) (by omega) (Or.inl fg)
        (region_far dgl (Nat.le_add_right bg _) (by omega) (by omega) (by omega))
      have r2 := far (bl + 4 * (ld * m' + j')) (by omega)
        (region_far dgl.symm (Nat.le_add_right bl _) (by omega) (by omega) (by omega)) (Or.inl fl)
      simp only [r1, r2]
      refine hcells m' j' hm' hj' hc'

/-! ## The constants: words 21–32 -/

-- INVARIANT (from word 33 on), `VConst`: v31 is -inf, v30 the window, v29 the lane numbers, v28 the step.
def VConst (s : State) : Prop :=
  s.getV 31#5 = ofLanes 0xFF800000#32 0xFF800000#32 0xFF800000#32 0xFF800000#32 ∧
  s.getV 30#5 = ofLanes 64#32 64#32 64#32 64#32 ∧ s.getV 29#5 = ofLanes 0#32 1#32 2#32 3#32 ∧
  s.getV 28#5 = ofLanes 4#32 4#32 4#32 4#32

-- INVARIANT at word 33 (`4:`), `AtRow m`: x9 = m, the row being written, m < Lq, and rows 0 ..< m are written.
def AtRow (base ra : BitVec 64) (m₀ : Mem) (bg bl posA segA L Lq ld sp m : Nat) (s : State) : Prop :=
  RowM m₀ bg bl posA segA L Lq ld sp m 0 s.mem ∧ Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 132#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq ∧ VConst s

theorem constants {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hcop : Copied m₀ posA segA L Lq sp Lq s.mem) (hf : Frame ra bg bl posA segA L Lq ld sp s)
    (hpc : s.pc = base + 84#64) : Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 12 s (AtRow base ra m₀ bg bl posA segA L Lq ld sp 0) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hrm : RowM m₀ bg bl posA segA L Lq ld sp 0 0 s.mem := ⟨hcop, fun m' j' _ _ h ↦
    h.elim (fun a ↦ absurd a (Nat.not_lt_zero _)) (fun a ↦ absurd a.2 (Nat.not_lt_zero _))⟩
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_movz, exec_dup4s, exec_movi4s, exec_insS, hrm, AtRow, Frame, VConst]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

/-! ## One row: words 33–76

INVARIANTS. `AtCol m j` at word 50 (`5:`): x17 = j, the first of the four columns about to be written, a multiple
of 4 below Lq; x13 and x14 point at `bg[m, j]` and `bl[m, j]`; x15 and x16 point at slot j of the two copies; the
row's values are in v0–v3, v16, v17 (`RowV`); every cell before (m, j) is written.
`AtColLatch m j` at word 72: the same after the step, so j may equal Lq. There x13 and x14 are stated modulo 2^64:
after the last column of the last row they are one past the matrix, which is address 0 when the matrix ends at
2^64 (the law allows that, and nothing is accessed there). `AtRowLatch m` at word 74: row m is complete. -/

-- INVARIANT inside a row, `RowV m j`: v0 = seg_m, v16 = (seg_m ≥ 0), v17 = (seg_m = 0), v1 = pos_m, v2 = m, in
-- every lane; v3 = the four column numbers j ..< j + 4.
def RowV (m₀ : Mem) (posA segA L m j : Nat) (s : State) : Prop :=
  s.getV 0#5 = ofLanes (padS m₀ segA L m) (padS m₀ segA L m) (padS m₀ segA L m) (padS m₀ segA L m) ∧
  s.getV 16#5 = ofLanes (if (padS m₀ segA L m).toInt < 0 then 0#32 else 0xFFFFFFFF#32)
    (if (padS m₀ segA L m).toInt < 0 then 0#32 else 0xFFFFFFFF#32)
    (if (padS m₀ segA L m).toInt < 0 then 0#32 else 0xFFFFFFFF#32)
    (if (padS m₀ segA L m).toInt < 0 then 0#32 else 0xFFFFFFFF#32) ∧
  s.getV 17#5 = ofLanes (if ¬padS m₀ segA L m = 0#32 then 0#32 else 0xFFFFFFFF#32)
    (if ¬padS m₀ segA L m = 0#32 then 0#32 else 0xFFFFFFFF#32)
    (if ¬padS m₀ segA L m = 0#32 then 0#32 else 0xFFFFFFFF#32)
    (if ¬padS m₀ segA L m = 0#32 then 0#32 else 0xFFFFFFFF#32) ∧
  s.getV 1#5 = ofLanes (padP m₀ posA L m) (padP m₀ posA L m) (padP m₀ posA L m) (padP m₀ posA L m) ∧
  s.getV 2#5 = ofLanes (BitVec.ofNat 32 m) (BitVec.ofNat 32 m) (BitVec.ofNat 32 m) (BitVec.ofNat 32 m) ∧
  s.getV 3#5 = ofLanes (BitVec.ofNat 32 j) (BitVec.ofNat 32 (j + 1)) (BitVec.ofNat 32 (j + 2))
    (BitVec.ofNat 32 (j + 3))

def AtCol (base ra : BitVec 64) (m₀ : Mem) (bg bl posA segA L Lq ld sp m j : Nat) (s : State) : Prop :=
  RowM m₀ bg bl posA segA L Lq ld sp m j s.mem ∧ Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 200#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq ∧
  (s.getX 17#5).toNat = j ∧ j < Lq ∧ j % 4 = 0 ∧
  (s.getX 13#5).toNat = bg + 4 * (ld * m) + 4 * j ∧ (s.getX 14#5).toNat = bl + 4 * (ld * m) + 4 * j ∧
  (s.getX 15#5).toNat = sp - 8 * Lq + 4 * j ∧ (s.getX 16#5).toNat = sp - 4 * Lq + 4 * j ∧
  VConst s ∧ RowV m₀ posA segA L m j s

def AtColLatch (base ra : BitVec 64) (m₀ : Mem) (bg bl posA segA L Lq ld sp m j : Nat) (s : State) : Prop :=
  RowM m₀ bg bl posA segA L Lq ld sp m j s.mem ∧ Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 288#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq ∧
  (s.getX 17#5).toNat = j ∧ j ≤ Lq ∧ j % 4 = 0 ∧
  (s.getX 13#5).toNat = (bg + 4 * (ld * m) + 4 * j) % 2 ^ 64 ∧
  (s.getX 14#5).toNat = (bl + 4 * (ld * m) + 4 * j) % 2 ^ 64 ∧
  (s.getX 15#5).toNat = sp - 8 * Lq + 4 * j ∧ (s.getX 16#5).toNat = sp - 4 * Lq + 4 * j ∧
  VConst s ∧ RowV m₀ posA segA L m j s

def AtRowLatch (base ra : BitVec 64) (m₀ : Mem) (bg bl posA segA L Lq ld sp m : Nat) (s : State) : Prop :=
  RowM m₀ bg bl posA segA L Lq ld sp (m + 1) 0 s.mem ∧ Frame ra bg bl posA segA L Lq ld sp s ∧ s.pc = base + 296#64 ∧ (s.getX 9#5).toNat = m ∧ m < Lq ∧
  VConst s

-- Words 33–49: load seg_m and pos_m from the copies, point x13–x16 at the row and the copies.
theorem row_head {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtRow base ra m₀ bg bl posA segA L Lq ld sp m s) :
    Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 17 s (AtCol base ra m₀ bg bl posA segA L Lq ld sp m 0) := by
  have ⟨hrm, hf, hpc, h9, hm, hvc⟩ := ha
  have ⟨hv31, hv30, hv29, hv28⟩ := hvc
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hrow := row_bound (ld := ld) hm
  -- the two loads read slot m of the copies
  have e8 : s.getX 8#5 + s.getX 9#5 <<< 2 = BitVec.ofNat 64 (sp - 4 * Lq + 4 * m) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h8, h9]
    omega)
  have e7 : s.getX 7#5 + s.getX 9#5 <<< 2 = BitVec.ofNat 64 (sp - 8 * Lq + 4 * m) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h7, h9]
    omega)
  have hS := (hrm.1 m hm).2
  have hP := (hrm.1 m hm).1
  have e9 : BitVec.setWidth 32 (s.getX 9#5) = BitVec.ofNat 32 m := setWidth32_of_toNat h9
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_ldrW, exec_dup4s, exec_subsImmW, exec_csinvW, exec_orrV, exec_madd, exec_addShift,
    exec_orrShift, exec_movz, e7, e8, hS, hP, e9, hrm, hv31, hv30, hv29, hv28, AtCol, Frame, VConst, RowV]
  refine ⟨ok_scratch ?_ ?_ qsp64, ok_scratch ?_ ?_ qsp64, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, row_bytes, and_true, true_and] <;> and_intros <;> omega

-- Words 50–71: four columns of row m. Two loads from the copies, two stores into the row.
theorem col_body {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {m j : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp)
    (ha : AtCol base ra m₀ bg bl posA segA L Lq ld sp m j s) : Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 22 s (AtColLatch base ra m₀ bg bl posA segA L Lq ld sp m (j + 4)) := by
  have ⟨hrm, hf, hpc, h9, hm, h17, hj, hj4, h13, h14, h15, h16, hvc, hrv⟩ := ha
  have ⟨hv31, hv30, hv29, hv28⟩ := hvc
  have ⟨hv0, hv16, hv17, hv1, hv2, hv3⟩ := hrv
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hrow := row_bound (ld := ld) hm
  have hj44 : j + 4 ≤ Lq := by omega
  have ⟨lS0, lS1, lS2, lS3⟩ := copied_S hrm.1 (s.getX 16#5) h16 hj44 qsp qsp64
  have ⟨lP0, lP1, lP2, lP3⟩ := copied_P hrm.1 (s.getX 15#5) h15 hj44 qsp qsp64
  have ev0 : BitVec.ofNat 32 j + 4#32 = BitVec.ofNat 32 (j + 4) := (BitVec.ofNat_add j 4).symm
  have ev1 : BitVec.ofNat 32 (j + 1) + 4#32 = BitVec.ofNat 32 (j + 4 + 1) :=
    (BitVec.ofNat_add (j + 1) 4).symm.trans (congrArg (BitVec.ofNat 32) (by omega))
  have ev2 : BitVec.ofNat 32 (j + 2) + 4#32 = BitVec.ofNat 32 (j + 4 + 2) :=
    (BitVec.ofNat_add (j + 2) 4).symm.trans (congrArg (BitVec.ofNat 32) (by omega))
  have ev3 : BitVec.ofNat 32 (j + 3) + 4#32 = BitVec.ofNat 32 (j + 4 + 3) :=
    (BitVec.ofNat_add (j + 3) 4).symm.trans (congrArg (BitVec.ofNat 32) (by omega))
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_ld1Post4s, exec_st1Post4s, exec_cmeqZ4s, exec_cmeq4s, exec_orrV, exec_cmgeZ4s,
    exec_andV, exec_sub4s, exec_abs4s, exec_cmge4s, exec_bicV, exec_add4s, exec_addImm, hv31, hv30, hv29, hv28, hv0, hv16, hv17, hv1, hv2, hv3,
    lS0, lS1, lS2, lS3, lP0, lP1, lP2, lP3, ev0, ev1, ev2, ev3, AtColLatch, Frame, VConst, RowV]
  refine ⟨ok_scratch ?_ ?_ qsp64, ok_scratch ?_ ?_ qsp64, ok_bg m hm ?_ ?_ ?_, ok_bl m hm ?_ ?_ ?_,
    cells_step hs hap hm hj44 hrm _ _ _ _ _ _ _ _ _ _ h13 h14 rfl rfl rfl rfl rfl rfl rfl rfl, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, h13, h14, h15, h16, h17, and_true, true_and] <;> and_intros <;> omega

-- Words 72–73, with columns left: back to word 50.
theorem col_latch_more {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {m j : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp)
    (ha : AtColLatch base ra m₀ bg bl posA segA L Lq ld sp m j s) (hlt : j < Lq) :
    Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 2 s (AtCol base ra m₀ bg bl posA segA L Lq ld sp m j) := by
  have ⟨hrm, hf, hpc, h9, hm, h17, hj, hj4, h13, h14, h15, h16, hvc, hrv⟩ := ha
  have ⟨hv31, hv30, hv29, hv28⟩ := hvc
  have ⟨hv0, hv16, hv17, hv1, hv2, hv3⟩ := hrv
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hrow := row_bound (ld := ld) hm
  have hc : (s.getX 17#5).toInt < (s.getX 5#5).toInt := by
    simp only [toInt_of_lt (s.getX 17#5) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_subsShift, exec_bCond, hc, hrm, hv31, hv30, hv29, hv28, hv0, hv16, hv17, hv1, hv2, hv3, AtCol, Frame, VConst, RowV]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, h13, h14, h15, h16, h17, and_true, true_and]
  and_intros <;> omega

-- Words 72–73, after the last column: on to word 74.
theorem col_latch_done {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {m j : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp)
    (ha : AtColLatch base ra m₀ bg bl posA segA L Lq ld sp m j s) (hge : j = Lq) :
    Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 2 s (AtRowLatch base ra m₀ bg bl posA segA L Lq ld sp m) := by
  have ⟨hrm, hf, hpc, h9, hm, h17, hj, hj4, h13, h14, h15, h16, hvc, hrv⟩ := ha
  have ⟨hv31, hv30, hv29, hv28⟩ := hvc
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have hc : ¬ ((s.getX 17#5).toInt < (s.getX 5#5).toInt) := by
    simp only [toInt_of_lt (s.getX 17#5) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  have hrm' : RowM m₀ bg bl posA segA L Lq ld sp (m + 1) 0 s.mem := rowM_next (hge ▸ hrm)
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_subsShift, exec_bCond, hc, hrm', hv31, hv30, hv29, hv28, AtRowLatch, Frame, VConst]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, h9, and_true, true_and]
  and_intros <;> omega

theorem col_loop {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp) : ∀ (k j : Nat) (s : State),
    j + 4 * k = Lq → AtCol base ra m₀ bg bl posA segA L Lq ld sp m j s → Reaches (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) s (AtRowLatch base ra m₀ bg bl posA segA L Lq ld sp m)
  | 0, j, s, hk, ha => by
    have ⟨_, _, _, _, _, _, hj, _⟩ := ha
    refine absurd hj (by omega)
  | k + 1, j, s, hk, ha => by
    refine reaches_runs (col_body hs hap ha) (fun s' hl ↦ ?_)
    refine (Decidable.em (j + 4 < Lq)).elim (fun hlt ↦ ?_) (fun hlt ↦ ?_)
    · refine reaches_runs (col_latch_more hs hl hlt) (fun s'' ha' ↦ col_loop hs hap k (j + 4) s'' (by omega) ha')
    · refine reaches_runs (col_latch_done hs hl (by omega)) (fun s'' h ↦ reaches_here h)

-- Words 74–76, with rows left: back to word 33.
theorem row_latch_more {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtRowLatch base ra m₀ bg bl posA segA L Lq ld sp m s)
    (hlt : m + 1 < Lq) : Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 3 s (AtRow base ra m₀ bg bl posA segA L Lq ld sp (m + 1)) := by
  have ⟨hrm, hf, hpc, h9, hm, hvc⟩ := ha
  have ⟨hv31, hv30, hv29, hv28⟩ := hvc
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = m + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : (s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt := by
    simp only [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_addImm, exec_subsShift, exec_bCond, hc, hrm, hv31, hv30, hv29, hv28, AtRow, Frame, VConst]
  simp only [e9, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

-- Words 74–76, after the last row: on to word 77.
theorem row_latch_done {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {m : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (ha : AtRowLatch base ra m₀ bg bl posA segA L Lq ld sp m s)
    (hge : m + 1 = Lq) : Runs (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) 3 s (fun s' ↦
      RowM m₀ bg bl posA segA L Lq ld sp Lq 0 s'.mem ∧ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 308#64) := by
  have ⟨hrm, hf, hpc, h9, hm, hvc⟩ := ha
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  have e9 : (s.getX 9#5 + 1#64).toNat = m + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9]
    omega
  have hc : ¬ ((s.getX 9#5 + 1#64).toInt < (s.getX 5#5).toInt) := by
    simp only [toInt_of_lt (s.getX 9#5 + 1#64) (by omega), toInt_of_lt (s.getX 5#5) (by omega)]
    omega
  have hrm' : RowM m₀ bg bl posA segA L Lq ld sp Lq 0 s.mem := hge ▸ hrm
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_addImm, exec_subsShift, exec_bCond, hc, hrm', Frame]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]

theorem row_loop {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp) : ∀ (k m : Nat) (s : State), m + k = Lq →
    AtRow base ra m₀ bg bl posA segA L Lq ld sp m s →
    Reaches (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) s (fun s' ↦ RowM m₀ bg bl posA segA L Lq ld sp Lq 0 s'.mem ∧ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 308#64)
  | 0, m, s, hk, ha => by
    have ⟨_, _, _, _, hm, _⟩ := ha
    refine absurd hm (by omega)
  | k + 1, m, s, hk, ha => by
    have ⟨_, _, _, _, hm, _⟩ := ha
    have ⟨q4, _⟩ := hs
    refine reaches_runs (row_head hs ha) (fun s₁ hc ↦ ?_)
    refine reaches_trans (col_loop hs hap (Lq / 4) 0 s₁ (by omega) hc) (fun s₂ hl ↦ ?_)
    refine (Decidable.em (m + 1 < Lq)).elim (fun hlt ↦ ?_) (fun hlt ↦ ?_)
    · refine reaches_runs (row_latch_more hs hl hlt) (fun s₃ ha' ↦ row_loop hs hap k (m + 1) s₃ (by omega) ha')
    · refine reaches_runs (row_latch_done hs hl (by omega)) (fun s₃ h ↦ reaches_here h)

/-! ## Epilogue: words 77–78 -/

theorem epilogue {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hrm : RowM m₀ bg bl posA segA L Lq ld sp Lq 0 s.mem) (hf : Frame ra bg bl posA segA L Lq ld sp s)
    (hpc : s.pc = base + 308#64) :
    Runs (cellAt base) quietEvent 2 s (fun s' ↦ RowM m₀ bg bl posA segA L Lq ld sp Lq 0 s'.mem ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30⟩ := hf
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set, getV_set, vec_rules, getW_eq, getWSP_eq, setWidth_32_64_32, cmpw0_lt, cmpw0_ne,
    BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd, exec_addExt, exec_ret, hrm]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat,      Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4, h5, h6, h7, h8, h11, hsp, h30, and_true, true_and]
  and_intros <;> omega

/-! ## The frame's lifetime: words 5–76 -/

-- From word 5, with SP down, the run reaches word 77 with every cell of both matrices holding its value
-- (`RowM … Lq 0`, in terms of the memory `m₀` at entry). Every instruction on the way has SP at the bottom of the
-- frame before and after it, and every access is `okAccess`.
theorem bias_frame {base ra : BitVec 64} {m₀ : Mem} {bg bl posA segA L Lq ld sp : Nat} {s : State} (hs : Sizes bg bl posA segA L Lq ld sp) (hap : Apart bg bl posA segA L Lq ld sp) (hl : Lowered ra bg bl posA segA L Lq ld sp s)
    (hpc : s.pc = base + 20#64) (hmem : s.mem = m₀) :
    Reaches (cellAt base) (frameEvent (sp - 8 * Lq) (okAccess bg bl posA segA L Lq ld sp)) s (fun s' ↦ RowM m₀ bg bl posA segA L Lq ld sp Lq 0 s'.mem ∧ Frame ra bg bl posA segA L Lq ld sp s' ∧ s'.pc = base + 308#64) := by
  have ⟨q4, q4le, _⟩ := hs
  refine reaches_runs (prologue_b hs hl hpc) (fun s₁ h₁ ↦ ?_)
  have e : s₁.mem = m₀ := h₁.1.trans hmem
  have hcm : CopyM m₀ posA segA L Lq sp 0 s₁.mem :=
    ⟨fun k hk ↦ absurd hk (Nat.not_lt_zero k), fun k _ ↦
      ⟨congrArg (fun m ↦ read32 m _) e, congrArg (fun m ↦ read32 m _) e⟩⟩
  refine reaches_trans (copy_loop hs hap Lq 0 s₁ (by omega) ⟨hcm, h₁.2.1, h₁.2.2.1, h₁.2.2.2, by omega⟩)
    (fun s₂ h₂ ↦ ?_)
  refine reaches_runs (constants hs h₂.1 h₂.2.1 h₂.2.2) (fun s₃ h₃ ↦ row_loop hs hap Lq 0 s₃ (by omega) h₃)

/-! ## The values are the law's

`gcell` and `lcell` are masks combined with AND, OR and BIC. As one mask each they are a Boolean, and that Boolean
is the law's `sees` and `near` of the padded inputs read as signed numbers. -/

theorem gmask_eq (sm sj jw mw : BitVec 32) :
    gmask sm sj jw mw = mask32 ((((decide (sj.toInt = 0) || decide (sj = sm)) || decide (sm = 0#32)) &&
      decide (sj.toInt ≥ 0) && !decide (sm.toInt < 0)) || decide (jw = mw)) := by
  simp only [gmask, ite_mask, mask32_or, mask32_and, decide_not, Bool.not_not]

theorem gcell_eq (sm sj jw mw : BitVec 32) :
    gcell sm sj jw mw = if ((((decide (sj.toInt = 0) || decide (sj = sm)) || decide (sm = 0#32)) &&
      decide (sj.toInt ≥ 0) && !decide (sm.toInt < 0)) || decide (jw = mw)) = true then 0#32 else 0xFF800000#32 := by
  simp only [gcell, gmask_eq, bic_mask]

theorem lcell_eq (sm sj pm pj jw mw : BitVec 32) :
    lcell sm sj pm pj jw mw =
      if ((decide ((64#32).toInt ≥ (BitVec.ofNat 32 (pj - pm).toInt.natAbs).toInt) || decide (jw = mw)) &&
        ((((decide (sj.toInt = 0) || decide (sj = sm)) || decide (sm = 0#32)) && decide (sj.toInt ≥ 0) &&
          !decide (sm.toInt < 0)) || decide (jw = mw))) = true then 0#32 else 0xFF800000#32 := by
  simp only [lcell, gmask_eq, mask32_or, mask32_and, bic_mask]

-- The shape of `sees`, with the machine's order of tests on the left.
theorem sees_shape {a b c d e f : Prop} : ((((a ∨ c) ∨ b) ∧ d) ∧ e) ∨ f ↔ f ∨ (e ∧ d ∧ (b ∨ a ∨ c)) :=
  ⟨fun h ↦ h.elim (fun h1 ↦ Or.inr ⟨h1.2, h1.1.2, h1.1.1.elim
      (fun h2 ↦ h2.elim (fun ha ↦ Or.inr (Or.inl ha)) (fun hc ↦ Or.inr (Or.inr hc))) Or.inl⟩) Or.inl,
    fun h ↦ h.elim Or.inr (fun h1 ↦ Or.inl ⟨⟨h1.2.2.elim (fun hb ↦ Or.inr hb)
      (fun h2 ↦ Or.inl (h2.elim Or.inl Or.inr)), h1.2.1⟩, h1.1⟩)⟩

-- Two lane numbers below 2^32 are equal exactly when the numbers are.
theorem lane_eq_iff {m j : Nat} (hm : m < 2 ^ 32) (hj : j < 2 ^ 32) :
    (BitVec.ofNat 32 j = BitVec.ofNat 32 m) = (m = j) := by
  refine propext ⟨fun h ↦ ?_, fun h ↦ h ▸ rfl⟩
  have h' := congrArg BitVec.toNat h
  simp only [BitVec.toNat_ofNat] at h'
  omega

-- Global mask: the machine's Boolean is `sees`.
theorem gbool_iff (sm sj : BitVec 32) (m j : Nat) (hm : m < 2 ^ 32) (hj : j < 2 ^ 32) (S : Nat → Int)
    (hSm : S m = sm.toInt) (hSj : S j = sj.toInt) :
    (((((decide (sj.toInt = 0) || decide (sj = sm)) || decide (sm = 0#32)) && decide (sj.toInt ≥ 0) &&
      !decide (sm.toInt < 0)) || decide (BitVec.ofNat 32 j = BitVec.ofNat 32 m)) = true) = sees S m j := by
  have a1 : (sj = sm) = (sm.toInt = sj.toInt) :=
    propext ⟨fun h ↦ h ▸ rfl, fun h ↦ (BitVec.toInt_inj.mp h).symm⟩
  have a2 : (sm = 0#32) = (sm.toInt = 0) := propext ⟨fun h ↦ h ▸ rfl, fun h ↦ BitVec.toInt_inj.mp h⟩
  simp only [Bool.or_eq_true, Bool.and_eq_true, Bool.not_eq_true', decide_eq_true_eq, decide_eq_false_iff_not,
    a1, a2, lane_eq_iff hm hj, ge_iff_le, Int.not_lt, ← hSm, ← hSj]
  refine propext sees_shape

-- Window: 64 ≥ |pos_j - pos_m| in 32-bit lanes is the law's |pos_m - pos_j| ≤ 64, for positions below 2^30.
theorem wbool_iff (pm pj : BitVec 32) (hm0 : 0 ≤ pm.toInt) (hm1 : pm.toInt < 2 ^ 30) (hj0 : 0 ≤ pj.toInt)
    (hj1 : pj.toInt < 2 ^ 30) :
    (decide ((64#32).toInt ≥ (BitVec.ofNat 32 (pj - pm).toInt.natAbs).toInt) = true) =
      ((pm.toInt - pj.toInt).natAbs ≤ 64) := by
  have c1 := toInt_cases32 pm
  have c2 := toInt_cases32 pj
  have c3 := toInt_cases32 (pj - pm)
  have c4 := toInt_cases32 (BitVec.ofNat 32 (pj - pm).toInt.natAbs)
  have b1 := pm.isLt
  have b2 := pj.isLt
  have h64 : (64#32).toInt = 64 := rfl
  simp only [BitVec.toNat_sub, BitVec.toNat_ofNat] at c3 c4
  simp only [decide_eq_true_eq, h64, ge_iff_le]
  refine propext ⟨fun h ↦ ?_, fun h ↦ ?_⟩
  · omega
  · omega

-- Local mask: the machine's Boolean is `near`.
theorem lbool_iff (sm sj pm pj : BitVec 32) (m j : Nat) (hm : m < 2 ^ 32) (hj : j < 2 ^ 32) (S P : Nat → Int)
    (hSm : S m = sm.toInt) (hSj : S j = sj.toInt) (hPm : P m = pm.toInt) (hPj : P j = pj.toInt)
    (hm0 : 0 ≤ pm.toInt) (hm1 : pm.toInt < 2 ^ 30) (hj0 : 0 ≤ pj.toInt) (hj1 : pj.toInt < 2 ^ 30) :
    (((decide ((64#32).toInt ≥ (BitVec.ofNat 32 (pj - pm).toInt.natAbs).toInt) ||
        decide (BitVec.ofNat 32 j = BitVec.ofNat 32 m)) &&
      ((((decide (sj.toInt = 0) || decide (sj = sm)) || decide (sm = 0#32)) && decide (sj.toInt ≥ 0) &&
        !decide (sm.toInt < 0)) || decide (BitVec.ofNat 32 j = BitVec.ofNat 32 m))) = true) = near P S m j := by
  have hB := gbool_iff sm sj m j hm hj S hSm hSj
  have hW := wbool_iff pm pj hm0 hm1 hj0 hj1
  have hE : (decide (BitVec.ofNat 32 j = BitVec.ofNat 32 m) = true) = (m = j) :=
    (decide_eq_true_eq).trans (lane_eq_iff hm hj)
  simp only [near, win, hPm, hPj]
  refine (Bool.and_eq_true _ _).trans ?_
  refine (congr (congrArg And ((Bool.or_eq_true _ _).trans (congr (congrArg Or hW) hE))) hB).trans
    (propext and_comm)

theorem gcell_spec (sm sj : BitVec 32) (m j : Nat) (hm : m < 2 ^ 32) (hj : j < 2 ^ 32) (S : Nat → Int)
    (hSm : S m = sm.toInt) (hSj : S j = sj.toInt) :
    gcell sm sj (BitVec.ofNat 32 j) (BitVec.ofNat 32 m) = maskWord (sees S m j) := by
  simp only [gcell_eq, gbool_iff sm sj m j hm hj S hSm hSj, maskWord, zero32, negInf32]

theorem lcell_spec (sm sj pm pj : BitVec 32) (m j : Nat) (hm : m < 2 ^ 32) (hj : j < 2 ^ 32) (S P : Nat → Int)
    (hSm : S m = sm.toInt) (hSj : S j = sj.toInt) (hPm : P m = pm.toInt) (hPj : P j = pj.toInt)
    (hm0 : 0 ≤ pm.toInt) (hm1 : pm.toInt < 2 ^ 30) (hj0 : 0 ≤ pj.toInt) (hj1 : pj.toInt < 2 ^ 30) :
    lcell sm sj pm pj (BitVec.ofNat 32 j) (BitVec.ofNat 32 m) = maskWord (near P S m j) := by
  simp only [lcell_eq, lbool_iff sm sj pm pj m j hm hj S P hSm hSj hPm hPj hm0 hm1 hj0 hj1, maskWord, zero32,
    negInf32]

-- The padded copies, read as signed numbers, are the law's padded inputs.
theorem padS_toInt (s₀ : State) (segA L k : Nat) (seg : Nat → Int)
    (hsg : ∀ i, seg i = (s₀.wordAt (segA + 4 * i)).toInt) (hb : segA + 4 * L ≤ 2 ^ 64) :
    padSeg seg L k = (padS s₀.mem segA L k).toInt := by
  refine (Decidable.em (k < L)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [padS, padSeg, h, ↓reduceIte, hsg k, wordAt_eq s₀ (segA + 4 * k) (by omega)]
  · simp only [padS, padSeg, h, ↓reduceIte]
    refine rfl

theorem padP_toInt (s₀ : State) (posA L k : Nat) (pos : Nat → Int)
    (hps : ∀ i, pos i = (s₀.wordAt (posA + 4 * i)).toInt) (hb : posA + 4 * L ≤ 2 ^ 64) :
    padPos pos L k = (padP s₀.mem posA L k).toInt := by
  refine (Decidable.em (k < L)).elim (fun h ↦ ?_) (fun h ↦ ?_)
  · simp only [padP, padPos, h, ↓reduceIte, hps k, wordAt_eq s₀ (posA + 4 * k) (by omega)]
  · simp only [padP, padPos, h, ↓reduceIte]
    refine rfl

theorem padPos_bound {pos : Nat → Int} {L : Nat} (h : ∀ i, i < L → 0 ≤ pos i ∧ pos i < 1073741824) (k : Nat) :
    0 ≤ padPos pos L k ∧ padPos pos L k < 2 ^ 30 := by
  refine (Decidable.em (k < L)).elim (fun hk ↦ ?_) (fun hk ↦ ?_)
  · have hb := h k hk
    simp only [padPos, hk, ↓reduceIte]
    refine ⟨hb.1, by omega⟩
  · simp only [padPos, hk, ↓reduceIte]
    refine ⟨by omega, by omega⟩

/-! ## From `okAccess` to the law's footprint -/

theorem ok_load {bg bl posA segA L Lq ld sp : Nat} {acc : Access} {a : Nat} (hok : okAccess bg bl posA segA L Lq ld sp acc) (hst : acc.store = false)
    (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) (hq : 8 * Lq ≤ sp) :
    within a posA (4 * L) ∨ within a segA (4 * L) ∨ inScratch a sp (8 * Lq) := by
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
        | inl h => simp only [hst] at h; cases h.1
        | inr h => simp only [hst] at h; cases h.1

theorem ok_store {bg bl posA segA L Lq ld sp : Nat} {acc : Access} {a : Nat} (hok : okAccess bg bl posA segA L Lq ld sp acc) (hst : acc.store = true)
    (ha : a < 2 ^ 64) (ht : acc.touches (BitVec.ofNat 64 a)) (hq : 8 * Lq ≤ sp) :
    inCells a bg Lq ld ∨ inCells a bl Lq ld ∨ inScratch a sp (8 * Lq) := by
  have ⟨hw, hk⟩ := hok
  have ⟨r1, r2⟩ := touches_range ha hw ht
  cases hk with
  | inl h =>
    have hin : sp - 8 * Lq ≤ a ∧ a < sp - 8 * Lq + 8 * Lq := ⟨by omega, by omega⟩
    refine Or.inr (Or.inr hin)
  | inr h =>
    cases h with
    | inl h => simp only [hst] at h; cases h.1
    | inr h =>
      cases h with
      | inl h => simp only [hst] at h; cases h.1
      | inr h =>
        cases h with
        | inl h =>
          have ⟨_, m, hm, hlo, hhi⟩ := h
          refine Or.inl ⟨m, hm, Nat.le_trans hlo r1, Nat.lt_of_lt_of_le r2 hhi⟩
        | inr h =>
          have ⟨_, m, hm, hlo, hhi⟩ := h
          refine Or.inr (Or.inl ⟨m, hm, Nat.le_trans hlo r1, Nat.lt_of_lt_of_le r2 hhi⟩)

/-! ## From `okAccess` to the stack clauses -/

theorem row_end {Lq ld m : Nat} (hm : m < Lq) (hld : Lq ≤ ld) (b : Nat) :
    b + 4 * (ld * m) + 4 * Lq ≤ b + 4 * (Lq * ld) := by
  have h := row_bound (ld := ld) hm
  omega

-- A byte of a buffer that is outside the inactive stack, at or above the limit, is at or above everything below
-- the entry SP.
theorem region_above {limit sp lo len a F : Nat} (ho : outsideStack limit sp lo len) (h0 : lo ≤ a)
    (h1 : a < lo + len) (hla : limit ≤ a) (hF : F ≤ sp) : F ≤ a :=
  ho.elim (fun c ↦ absurd hla (by omega)) (fun c ↦ by omega)

-- Every byte the cell accesses at or above the stack limit is at or above the bottom of its frame.
theorem ok_above {bg bl posA segA L Lq ld sp limit : Nat} {acc : Access} {a : Nat} (hok : okAccess bg bl posA segA L Lq ld sp acc) (ha : a < 2 ^ 64)
    (ht : acc.touches (BitVec.ofNat 64 a)) (hla : limit ≤ a) (hld : Lq ≤ ld)
    (hobg : outsideStack limit sp bg (4 * (Lq * ld))) (hobl : outsideStack limit sp bl (4 * (Lq * ld)))
    (hopos : outsideStack limit sp posA (4 * L)) (hoseg : outsideStack limit sp segA (4 * L)) :
    sp - 8 * Lq ≤ a := by
  have ⟨hw, hk⟩ := hok
  have ⟨r1, r2⟩ := touches_range ha hw ht
  have hF : sp - 8 * Lq ≤ sp := Nat.sub_le _ _
  cases hk with
  | inl h => refine Nat.le_trans h.1 r1
  | inr h =>
    cases h with
    | inl h => refine region_above hopos (Nat.le_trans h.2.1 r1) (Nat.lt_of_lt_of_le r2 h.2.2) hla hF
    | inr h =>
      cases h with
      | inl h => refine region_above hoseg (Nat.le_trans h.2.1 r1) (Nat.lt_of_lt_of_le r2 h.2.2) hla hF
      | inr h =>
        cases h with
        | inl h =>
          have ⟨_, m, hm, hlo, hhi⟩ := h
          refine region_above hobg (Nat.le_trans (Nat.le_trans (Nat.le_add_right _ _) hlo) r1)
            (Nat.lt_of_lt_of_le r2 (Nat.le_trans hhi (row_end hm hld bg))) hla hF
        | inr h =>
          have ⟨_, m, hm, hlo, hhi⟩ := h
          refine region_above hobl (Nat.le_trans (Nat.le_trans (Nat.le_add_right _ _) hlo) r1)
            (Nat.lt_of_lt_of_le r2 (Nat.le_trans hhi (row_end hm hld bl))) hla hF

/-! ## The return law's registers: read off the decoded destinations

No instruction of the cell has x18–x30 or v8–v15 as a destination (`keepsX`, `keepsV` in the library, whose
`exec_x` and `exec_v` prove that an instruction writes nothing else). -/

theorem keeps_x : ∀ r, r < 31 → 18 ≤ r → keepsX (Cell.MayazBiasAarch64.words.map decode) r = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 31 → 18 ≤ r → keepsX insts r = true)

theorem keeps_v : ∀ r, r < 16 → 8 ≤ r → keepsV (Cell.MayazBiasAarch64.words.map decode) (BitVec.ofNat 5 r) = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 16 → 8 ≤ r → keepsV insts (BitVec.ofNat 5 r) = true)

/-! ## The law -/

theorem bias_call (base : BitVec 64) (s₀ : State) (limit bg bl posA segA L Lq ld sp : Nat) (pos seg : Nat → Int)
    (h0 : (s₀.xn 0).toNat = bg) (h1 : (s₀.xn 1).toNat = bl) (h2 : (s₀.xn 2).toNat = posA)
    (h3 : (s₀.xn 3).toNat = segA) (h4 : (s₀.xn 4).toNat = L) (h5 : (s₀.xn 5).toNat = Lq)
    (h6 : (s₀.xn 6).toNat = ld) (hsp : s₀.sp.toNat = sp)
    (hps : ∀ i, pos i = (s₀.wordAt (posA + 4 * i)).toInt) (hsg : ∀ i, seg i = (s₀.wordAt (segA + 4 * i)).toInt)
    (hpc : s₀.pc = base) (hpre : pre bg bl posA segA L Lq ld pos) (hpreT : pre_aarch64 bg bl posA segA L Lq ld sp)
    (hout : 4 * Cell.MayazBiasAarch64.words.length ≤ (s₀.xn 30 - base).toNat)
    (hobg : outsideStack limit sp bg (4 * (Lq * ld))) (hobl : outsideStack limit sp bl (4 * (Lq * ld)))
    (hopos : outsideStack limit sp posA (4 * L)) (hoseg : outsideStack limit sp segA (4 * L)) :
    ∃ (n : Nat) (s₁ : State) (log : List Access),
      Returns (cellAt base) s₀ n s₁ log ∧
      footprint bg bl posA segA L Lq ld sp (8 * Lq) (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional bg bl L Lq ld pos seg s₁.wordAt ∧
      returns s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events (cellAt base) n s₀) ∧
      holdsFrame (sp - 8 * Lq) sp (events (cellAt base) n s₀) := by
  have ⟨qposb, qL, qld, _, _, _, _, qbg, qbl, qpos, qseg, dgl, _⟩ := hpre
  have ⟨q4, q4le, _, qsp, dsg, dsl, dsp, dss⟩ := hpreT
  have qsp64 : sp < 2 ^ 64 := hsp ▸ s₀.sp.isLt
  have qmul : 4 * ld ≤ Lq * ld := Nat.mul_le_mul_right ld q4le
  have q32 : Lq < 2 ^ 32 := Decidable.byContradiction (fun hn ↦ by
    have hsq : 2 ^ 32 * 2 ^ 32 ≤ Lq * ld := Nat.mul_le_mul (by omega) (by omega)
    omega)
  have hs : Sizes bg bl posA segA L Lq ld sp := ⟨q4, q4le, qL, qld, qbg, qbl, qpos, qseg, qsp, qsp64, qmul, q32⟩
  have hap : Apart bg bl posA segA L Lq ld sp := ⟨dgl, dsg.elim (fun h ↦ Or.inl (by omega)) Or.inr,
    dsl.elim (fun h ↦ Or.inl (by omega)) Or.inr, dsp.elim (fun h ↦ Or.inl (by omega)) Or.inr,
    dss.elim (fun h ↦ Or.inl (by omega)) Or.inr⟩
  have hpc0 : s₀.pc = base + 0#64 := by
    simp only [BitVec.add_zero]
    refine hpc
  -- the three stretches: words 0–4 (no access), words 5–76 (SP at the bottom of the frame), words 77–78 (no access)
  have ⟨sa, la, hra, hea, hma, hlow, hpca⟩ := prologue_a (ra := s₀.getX 30#5) hs hpc0 h0 h1 h2 h3 h4 h5 h6 hsp rfl
  have ⟨nb, sb, lb, hrb, heb, hrowb, hfb, hpcb⟩ := bias_frame hs hap hlow hpca hma
  have ⟨s₁, lc, hrc, hec, hrowm, hret, hsp1⟩ := epilogue hs hrowb hfb hpcb
  have hrun : run (cellAt base) (5 + (nb + 2)) s₀ = .ok (s₁, la ++ (lb ++ lc)) :=
    run_add_of 5 (nb + 2) s₀ sa s₁ la (lb ++ lc) hra (run_add_of nb 2 sa sb s₁ lb lc hrb hrc)
  have hev : events (cellAt base) (5 + (nb + 2)) s₀ =
      events (cellAt base) 5 s₀ ++ (events (cellAt base) nb sa ++ events (cellAt base) 2 sb) := by
    simp only [events_add 5 (nb + 2) s₀ sa la hra, events_add nb 2 sa sb lb hrb]
  have hG : ∀ x, x ∈ la ++ (lb ++ lc) → okAccess bg bl posA segA L Lq ld sp x := fun x hx ↦ by
    have ⟨e, he, hacc⟩ := log_events _ s₀ s₁ _ hrun x hx
    simp only [hev] at he
    cases List.mem_append.mp he with
    | inl h => refine absurd ((hea e h).symm.trans hacc) (fun c ↦ nomatch c)
    | inr h =>
      cases List.mem_append.mp h with
      | inl h' => refine (heb e h').2.2 x hacc
      | inr h' => refine absurd ((hec e h').symm.trans hacc) (fun c ↦ nomatch c)
  have hstack : respectsStack limit (events (cellAt base) (5 + (nb + 2)) s₀) := by
    simp only [hev]
    refine respectsStack_of_phases hea hec (fun e he ↦ ⟨(heb e he).1, (heb e he).2.1, fun acc hacc a ha ht hla ↦
      ok_above ((heb e he).2.2 acc hacc) ha ht hla qld hobg hobl hopos hoseg⟩)
  have hheld : holdsFrame (sp - 8 * Lq) sp (events (cellAt base) (5 + (nb + 2)) s₀) := by
    simp only [hev]
    refine holdsFrame_of_phases hea hec (fun e he ↦ Nat.le_of_eq (heb e he).1)
  have hRet : Returns (cellAt base) s₀ (5 + (nb + 2)) s₁ (la ++ (lb ++ lc)) :=
    returns_of_run hpc hrun hret (fetch_none_of_far hout)
  -- the functional law: each cell is `gcell`/`lcell` of the padded copies, and those are `maskBias`
  have hfun : functional bg bl L Lq ld pos seg s₁.wordAt := fun m j hm hj ↦ by
    have hc := hrowm.2 m j hm hj (Or.inl hm)
    have hrow := row_bound (ld := ld) hm
    have hSm := padS_toInt s₀ segA L m seg hsg qseg
    have hSj := padS_toInt s₀ segA L j seg hsg qseg
    have hPm := padP_toInt s₀ posA L m pos hps qpos
    have hPj := padP_toInt s₀ posA L j pos hps qpos
    have bm := padPos_bound qposb m
    have bj := padPos_bound qposb j
    refine ⟨(wordAt_eq s₁ _ (by omega)).trans (hc.1.trans
        (gcell_spec _ _ m j (by omega) (by omega) (padSeg seg L) hSm hSj)),
      (wordAt_eq s₁ _ (by omega)).trans (hc.2.trans
        (lcell_spec _ _ _ _ m j (by omega) (by omega) (padSeg seg L) (padPos pos L) hSm hSj hPm hPj
          (hPm ▸ bm.1) (hPm ▸ bm.2) (hPj ▸ bj.1) (hPj ▸ bj.2)))⟩
  refine ⟨_, s₁, _, hRet, ⟨fun a hl ↦ ?_, fun a hl ↦ ?_, fun a hn ↦ ?_⟩, hfun, ⟨congrArg BitVec.toNat hret, hsp1,
    fun r h18 h30 ↦ ?_, fun r h8 h15 ↦ congrArg (BitVec.setWidth 64) (run_keepsV (keeps_v r (by omega) h8) hrun)⟩,
    hstack, hheld⟩
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_load (hG acc hmem) hst ha ht qsp
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_store (hG acc hmem) hst ha ht qsp
  · refine (Decidable.em (a < 2 ^ 64)).elim (fun ha ↦ ?_) (fun ha ↦ ?_)
    · simp only [byteAt_eq _ _ ha, byteAt_eq _ _ ha]
      refine run_mem _ _ s₀ s₁ _ hrun (fun ac hac hst ht ↦ hn (ok_store (hG ac hac) hst ha ht qsp))
    · simp only [State.byteAt, ha, ↓reduceIte]
  · have hr : r < 31 := by omega
    simp only [xn_eq _ _ hr, xn_eq _ _ hr]
    refine run_keepsX hr (keeps_x r hr h18) hrun

theorem law_aarch64_proof : law_aarch64 :=
  fun base s₀ limit hpc hpre hpreT hout _ hobg hobl hopos hoseg _ _ _ _ _ ↦
    bias_call base s₀ limit _ _ _ _ _ _ _ _ _ _ rfl rfl rfl rfl rfl rfl rfl rfl (fun _ ↦ rfl) (fun _ ↦ rfl) hpc hpre
      hpreT hout hobg hobl hopos hoseg
