/-! # Proof: `dllm:gather/aarch64` obeys `law_aarch64` (it returns; footprint, functional law, return, stack)

AI-owned. The statement is `law_aarch64` in `laws/gather.aarch64.ilk.lean`; `ilk prove` pins this proof to it.
Everything here is checked by Lean's kernel against the model (`ilk/lean/IlkLean/A64`) and the cell's words.
It follows [the `bias` proof](../../../mayaz.ilk/impl/aarch64/bias.ilk.lean), the second cell proved this way.

How it goes:

1. `insts` is the cell decoded, checked by `rfl` against the words (`insts_ok`).
2. The run is cut at five places: `AtRow` (L1, word 3), `AtCopy` (L2, word 8), `AtPad` (L3, word 15), `AtLatch`
   (L4, word 20) and `AtEnd` (L5, word 23). Each is an invariant: what the registers and memory hold when the PC
   stands there. They are this file's obligations, not facts: every block lemma re-proves the next from the last.
3. An invariant has two parts. Registers: the seven arguments, SP and x30 where the caller put them (`Args`), the
   row number and the two row pointers (`RowPtrs`), the column counter. Memory (`RowM`): every word of `cols` and
   of `x` still reads as it did at entry (`Inputs`), and every cell of `y` before the current one in row order
   holds its value `gword` (`Cells`), all in terms of the memory at entry `m₀`.
4. The load from `x[r, cols t]` is the new part: its address comes from memory. `Inputs` says the index the cell
   loads is the one that was there at entry, `pre` bounds that index (`hcols`), so the second load is inside row r
   of `x`, and `Inputs` again says what it reads. A store into `y` keeps `Inputs` because `y` is apart from both
   (`cells_step`, which needs no symbolic execution).
5. A block lemma runs the straight-line code between two cuts by rewriting (`simp only` with the library's rules),
   then closes the arithmetic that is left with `omega`. A loop lemma is a recursive theorem over the iterations left.
6. The cell has no frame: SP never moves, so the whole run is one stretch of `frameEvent sp okAccess`, and the stack
   clause is the library's `respectsStack_of_fixed`.
7. The loop compares are signed. `gather_reaches` splits on R: for R = 0, or R ≥ 2^63 (which `pre` allows only when
   `ldy = 0`), the cell returns at once and the law asks nothing of `y`; otherwise R, n, ldx and ldy are all below
   2^63 and the signed compares are the unsigned ones (`Sizes`).
8. `gather_call` turns "every access is `okAccess`" into the law's `footprint`, the final `Cells` into `functional`
   (`gword_spec`: the stored word is the law's `gathered`), and reads `returnsAapcs64` off the decoded destinations. -/
open IlkLean.A64

theorem worked_example_proof : worked_example := ⟨rfl, rfl⟩

/-! ## The cell, decoded -/

def insts : List Inst := [
  .movz true 0x0#2 0x0000#16 0x07#5,        --  0  mov x7, #0
  .subsShift 0x03#5 0x00#6 0x07#5 0x1f#5,   --  1  cmp x7, x3
  .bCond 0x00015#19 0xa#4,                  --  2  b.ge L5
  .madd 0x06#5 0x1f#5 0x07#5 0x08#5,        --  3  L1: mul x8, x7, x6
  .addShift 0x08#5 0x02#6 0x00#5 0x09#5,    --  4  add x9, x0, x8, lsl #2
  .madd 0x05#5 0x1f#5 0x07#5 0x08#5,        --  5  mul x8, x7, x5
  .addShift 0x08#5 0x02#6 0x01#5 0x0a#5,    --  6  add x10, x1, x8, lsl #2
  .movz true 0x0#2 0x0000#16 0x0b#5,        --  7  mov x11, #0
  .subsShift 0x04#5 0x00#6 0x0b#5 0x1f#5,   --  8  L2: cmp x11, x4
  .bCond 0x00006#19 0xa#4,                  --  9  b.ge L3
  .ldrW 0x0b#5 true 0x02#5 0x0c#5,          -- 10  ldr w12, [x2, x11, lsl #2]
  .ldrW 0x0c#5 true 0x0a#5 0x0c#5,          -- 11  ldr w12, [x10, x12, lsl #2]
  .strW 0x0b#5 true 0x09#5 0x0c#5,          -- 12  str w12, [x9, x11, lsl #2]
  .addImm false 0x001#12 0x0b#5 0x0b#5,     -- 13  add x11, x11, #1
  .b 0x3fffffa#26,                          -- 14  b L2
  .subsShift 0x06#5 0x00#6 0x0b#5 0x1f#5,   -- 15  L3: cmp x11, x6
  .bCond 0x00004#19 0xa#4,                  -- 16  b.ge L4
  .strW 0x0b#5 true 0x09#5 0x1f#5,          -- 17  str wzr, [x9, x11, lsl #2]
  .addImm false 0x001#12 0x0b#5 0x0b#5,     -- 18  add x11, x11, #1
  .b 0x3fffffc#26,                          -- 19  b L3
  .addImm false 0x001#12 0x07#5 0x07#5,     -- 20  L4: add x7, x7, #1
  .subsShift 0x03#5 0x00#6 0x07#5 0x1f#5,   -- 21  cmp x7, x3
  .bCond 0x7ffed#19 0xb#4,                  -- 22  b.lt L1
  .ret 0x1e#5                               -- 23  L5: ret
]

theorem insts_ok : Cell.DllmGatherAarch64.words.map decode = insts := rfl

-- The cell at `base`, as the law writes it.
abbrev cellAt (base : BitVec 64) : Env :=
  { base := base, code := Cell.DllmGatherAarch64.words, allow := allowAll }

theorem instAt_cell (base k : BitVec 64) :
    instAt (cellAt base) (base + k) = if k.toNat % 4 = 0 then insts[k.toNat / 4]? else none := by
  simp only [← insts_ok]
  refine instAt_base_add base _ _ k

/-! ## What every access must satisfy, and what stays fixed

`okAccess` is the law's footprint for one access: a load inside `cols[0:n]` or inside `x[0:R, 0:ldx]`, or a store
inside `y[0:R, 0:ldy]`. -/

def okAccess (y x colsA R n ldx ldy : Nat) (acc : Access) : Prop :=
  (acc.store = false ∧ acc.inside colsA (4 * n)) ∨ (acc.store = false ∧ acc.inside x (4 * (R * ldx))) ∨
  (acc.store = true ∧ acc.inside y (4 * (R * ldy)))

-- `okAccess`, one kind at a time.
theorem ok_cols {y x colsA R n ldx ldy : Nat} {addr : BitVec 64} {b : Nat} (h1 : colsA ≤ addr.toNat)
    (h2 : addr.toNat + b ≤ colsA + 4 * n) :
    okAccess y x colsA R n ldx ldy { store := false, addr := addr, bytes := b } :=
  Or.inl ⟨rfl, h1, h2⟩

theorem ok_x {y x colsA R n ldx ldy : Nat} {addr : BitVec 64} {b : Nat} (h1 : x ≤ addr.toNat)
    (h2 : addr.toNat + b ≤ x + 4 * (R * ldx)) :
    okAccess y x colsA R n ldx ldy { store := false, addr := addr, bytes := b } :=
  Or.inr (Or.inl ⟨rfl, h1, h2⟩)

theorem ok_y {y x colsA R n ldx ldy : Nat} {addr : BitVec 64} {b : Nat} (h1 : y ≤ addr.toNat)
    (h2 : addr.toNat + b ≤ y + 4 * (R * ldy)) :
    okAccess y x colsA R n ldx ldy { store := true, addr := addr, bytes := b } :=
  Or.inr (Or.inr ⟨rfl, h1, h2⟩)

-- The facts of `pre` that the loops need, for a call that enters the row loop (0 < R as a signed number). With them
-- every size is below 2^63, so the cell's signed compares are unsigned ones. Two consequences of the products
-- (`ldy ≤ R · ldy`, `ldx ≤ R · ldx`) are made facts so that the rest is linear arithmetic.
def Sizes (y x colsA R n ldx ldy : Nat) : Prop :=
  0 < R ∧ R < 2 ^ 63 ∧ n ≤ ldy ∧ y + 4 * (R * ldy) ≤ 2 ^ 64 ∧ x + 4 * (R * ldx) ≤ 2 ^ 64 ∧
  colsA + 4 * n ≤ 2 ^ 64 ∧ ldy ≤ R * ldy ∧ ldx ≤ R * ldx

-- What `pre` says about overlap: y apart from x, and y apart from cols. Kept out of `Sizes`: a disjunction in
-- scope makes every `omega` slower.
def Apart (y x colsA R n ldx ldy : Nat) : Prop :=
  (y + 4 * (R * ldy) ≤ x ∨ x + 4 * (R * ldx) ≤ y) ∧ (y + 4 * (R * ldy) ≤ colsA ∨ colsA + 4 * n ≤ y)

-- INVARIANT (everywhere): the arguments are still in their registers, SP has not moved, x30 is the return address.
def Args (ra : BitVec 64) (y x colsA R n ldx ldy sp : Nat) (s : State) : Prop :=
  (s.getX 0#5).toNat = y ∧ (s.getX 1#5).toNat = x ∧ (s.getX 2#5).toNat = colsA ∧ (s.getX 3#5).toNat = R ∧
  (s.getX 4#5).toNat = n ∧ (s.getX 5#5).toNat = ldx ∧ (s.getX 6#5).toNat = ldy ∧ s.sp.toNat = sp ∧
  s.getX 30#5 = ra

-- INVARIANT (inside a row): x7 is the row number, x9 and x10 point at row r of y and of x.
def RowPtrs (y x ldx ldy r : Nat) (s : State) : Prop :=
  (s.getX 7#5).toNat = r ∧ (s.getX 9#5).toNat = y + 4 * (ldy * r) ∧ (s.getX 10#5).toNat = x + 4 * (ldx * r)

/-! ## Values: what the cell stores, and what it must still be able to read

`m₀` is the memory at entry. `gword … r t` is the word the cell stores in `y[r, t]`, as the instructions compute it:
the word of row r of `x` at the column that `cols[t]` holds, the index read as an unsigned number; `+0.0` from
column n on. `gword_spec` further down proves it is the law's `gathered`. -/

def gword (m₀ : Mem) (x colsA n ldx r t : Nat) : BitVec 32 :=
  if t < n then
    read32 m₀ (BitVec.ofNat 64 (x + 4 * (ldx * r + (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * t))).toNat)))
  else 0#32

-- Every word of `cols[0:n]` and of `x[0:R, 0:ldx]` reads as it did at entry.
def Inputs (m₀ : Mem) (x colsA R n ldx : Nat) (mem : Mem) : Prop :=
  (∀ k, k < n → read32 mem (BitVec.ofNat 64 (colsA + 4 * k)) = read32 m₀ (BitVec.ofNat 64 (colsA + 4 * k))) ∧
  (∀ k, k < R * ldx → read32 mem (BitVec.ofNat 64 (x + 4 * k)) = read32 m₀ (BitVec.ofNat 64 (x + 4 * k)))

-- Every cell of `y` before (r, t) in row order holds its value: all of rows 0 ..< r, and columns 0 ..< t of row r.
def Cells (m₀ : Mem) (y x colsA R n ldx ldy r t : Nat) (mem : Mem) : Prop :=
  ∀ r' t', r' < R → t' < ldy → (r' < r ∨ (r' = r ∧ t' < t)) →
    read32 mem (BitVec.ofNat 64 (y + 4 * (ldy * r' + t'))) = gword m₀ x colsA n ldx r' t'

-- The memory invariant: the inputs as at entry, and the cells so far.
def RowM (m₀ : Mem) (y x colsA R n ldx ldy r t : Nat) (mem : Mem) : Prop :=
  Inputs m₀ x colsA R n ldx mem ∧ Cells m₀ y x colsA R n ldx ldy r t mem

-- One cell more: after the store of `gword … r t` at `y[r, t]`, the cells before (r, t + 1) hold their values, and
-- the inputs are untouched because `y` is apart from both.
theorem cells_step {m₀ : Mem} {y x colsA R n ldx ldy r t : Nat} {mem : Mem} (hs : Sizes y x colsA R n ldx ldy)
    (hap : Apart y x colsA R n ldx ldy) (hr : r < R) (ht : t < ldy) (h : RowM m₀ y x colsA R n ldx ldy r t mem)
    (a : BitVec 64) (w : BitVec 32) (ha : a.toNat = y + 4 * (ldy * r + t)) (hw : w = gword m₀ x colsA n ldx r t) :
    RowM m₀ y x colsA R n ldx ldy r (t + 1) (write32 mem a w) := by
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨dx, dc⟩ := hap
  have ⟨⟨hic, hix⟩, hcells⟩ := h
  have hrow := row_fits (ld := ldy) hr
  have a0 : y ≤ a.toNat := by omega
  have a1 : a.toNat + 4 ≤ y + 4 * (R * ldy) := by omega
  refine ⟨⟨fun k hk ↦ ?_, fun k hk ↦ ?_⟩, fun r' t' hr' ht' hc ↦ ?_⟩
  · refine (read32_write32_apart mem a w (colsA + 4 * k) y (4 * (R * ldy)) colsA (4 * n) a0 a1 qy (by omega)
      (by omega) qc dc).trans (hic k hk)
  · refine (read32_write32_apart mem a w (x + 4 * k) y (4 * (R * ldy)) x (4 * (R * ldx)) a0 a1 qy (by omega)
      (by omega) qx dx).trans (hix k hk)
  · refine (before_succ hc).elim (fun hb ↦ ?_) (fun he ↦ ?_)
    · have hlt := cell_before ht' hb
      refine (read32_write32_off mem a w (y + 4 * (ldy * r' + t')) (by omega) (by omega)
        (Or.inl (by omega))).trans (hcells r' t' hr' ht' hb)
    · have e1 : r' = r := he.1
      have e2 : t' = t := he.2
      simp only [e1, e2]
      refine (read32_write32_at mem a w _ ha).trans hw

-- A full row is everything before the next row.
theorem rowM_next {m₀ : Mem} {y x colsA R n ldx ldy r : Nat} {mem : Mem}
    (h : RowM m₀ y x colsA R n ldx ldy r ldy mem) : RowM m₀ y x colsA R n ldx ldy (r + 1) 0 mem :=
  ⟨h.1, fun r' t' hr' ht' hc ↦ h.2 r' t' hr' ht' (before_next_row ht' hc)⟩

/-! ## The invariants at the five cuts -/

-- INVARIANT at word 3 (`L1`), `AtRow r`: x7 = r, r < R, and rows 0 ..< r of y are written.
def AtRow (base ra : BitVec 64) (m₀ : Mem) (y x colsA R n ldx ldy sp r : Nat) (s : State) : Prop :=
  RowM m₀ y x colsA R n ldx ldy r 0 s.mem ∧ Args ra y x colsA R n ldx ldy sp s ∧ s.pc = base + 12#64 ∧
  (s.getX 7#5).toNat = r ∧ r < R

-- INVARIANT at word 8 (`L2`), `AtCopy r t`: in row r, x11 = t ≤ n, and columns 0 ..< t of the row are written.
def AtCopy (base ra : BitVec 64) (m₀ : Mem) (y x colsA R n ldx ldy sp r t : Nat) (s : State) : Prop :=
  RowM m₀ y x colsA R n ldx ldy r t s.mem ∧ Args ra y x colsA R n ldx ldy sp s ∧ s.pc = base + 32#64 ∧
  RowPtrs y x ldx ldy r s ∧ r < R ∧ (s.getX 11#5).toNat = t ∧ t ≤ n

-- INVARIANT at word 15 (`L3`), `AtPad r t`: the same with n ≤ t ≤ ldy: the copies are done, the zeros go up to t.
def AtPad (base ra : BitVec 64) (m₀ : Mem) (y x colsA R n ldx ldy sp r t : Nat) (s : State) : Prop :=
  RowM m₀ y x colsA R n ldx ldy r t s.mem ∧ Args ra y x colsA R n ldx ldy sp s ∧ s.pc = base + 60#64 ∧
  RowPtrs y x ldx ldy r s ∧ r < R ∧ (s.getX 11#5).toNat = t ∧ n ≤ t ∧ t ≤ ldy

-- INVARIANT at word 20 (`L4`), `AtLatch r`: x7 = r, r < R, and rows 0 ..< r + 1 are written.
def AtLatch (base ra : BitVec 64) (m₀ : Mem) (y x colsA R n ldx ldy sp r : Nat) (s : State) : Prop :=
  RowM m₀ y x colsA R n ldx ldy (r + 1) 0 s.mem ∧ Args ra y x colsA R n ldx ldy sp s ∧ s.pc = base + 80#64 ∧
  (s.getX 7#5).toNat = r ∧ r < R

-- INVARIANT at word 23 (`L5`), `AtEnd`, when the row loop ran: all R rows are written.
def AtEnd (base ra : BitVec 64) (m₀ : Mem) (y x colsA R n ldx ldy sp : Nat) (s : State) : Prop :=
  RowM m₀ y x colsA R n ldx ldy R 0 s.mem ∧ Args ra y x colsA R n ldx ldy sp s ∧ s.pc = base + 92#64

/-! ## Entry: words 0–2 -/

-- No row to write: R = 0, or R is negative as a signed number. Straight to word 23, memory untouched.
theorem entry_skip {base ra : BitVec 64} {y x colsA R n ldx ldy sp : Nat} {s : State}
    (hf : Args ra y x colsA R n ldx ldy sp s) (hpc : s.pc = base + 0#64) (hR : R = 0 ∨ 2 ^ 63 ≤ R) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 3 s (fun s' ↦
      s'.mem = s.mem ∧ Args ra y x colsA R n ldx ldy sp s' ∧ s'.pc = base + 92#64) := by
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have z : (0#64).toInt = 0 := rfl
  have hc : (s.getX 3#5).toInt ≤ (0#64).toInt := by
    have c := toInt_cases (s.getX 3#5)
    simp only [z]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_movz, exec_subsShift, exec_bCond, hc, Args]
  simp only [h0, h1, h2, h3, h4, h5, h6, hsp, h30, and_true, true_and]

-- At least one row: on to word 3 with r = 0.
theorem entry_go {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (hf : Args ra y x colsA R n ldx ldy sp s) (hpc : s.pc = base + 0#64)
    (hrm : RowM m₀ y x colsA R n ldx ldy 0 0 s.mem) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 3 s
      (AtRow base ra m₀ y x colsA R n ldx ldy sp 0) := by
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have z : (0#64).toInt = 0 := rfl
  have hc : ¬ ((s.getX 3#5).toInt ≤ (0#64).toInt) := by
    simp only [z, toInt_of_lt (s.getX 3#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_movz, exec_subsShift, exec_bCond, hc, hrm, AtRow, Args]
  simp only [h0, h1, h2, h3, h4, h5, h6, hsp, h30, qR0, and_true, true_and]

/-! ## The head of a row: words 3–7 -/

-- x9 and x10 become the row's two pointers, x11 = 0.
theorem row_head {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (ha : AtRow base ra m₀ y x colsA R n ldx ldy sp r s) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 5 s
      (AtCopy base ra m₀ y x colsA R n ldx ldy sp r 0) := by
  have ⟨hrm, hf, hpc, h7, hr⟩ := ha
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have hrowy := row_fits (ld := ldy) hr
  have hrowx := row_fits (ld := ldx) hr
  have sy := row_starts (ld := ldy) hr
  have sx := row_starts (ld := ldx) hr
  have ey := Nat.mul_comm r ldy
  have ex := Nat.mul_comm r ldx
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_madd, exec_addShift, exec_movz, hrm, AtCopy, Args, RowPtrs]
  simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
    BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3, h4,
    h5, h6, h7, hsp, h30, and_true, true_and]
  and_intros <;> omega

/-! ## The copy loop: words 8–14 -/

-- One chosen column (t < n): load cols[t], load x[r, cols[t]], store it in y[r, t]. Words 8–14.
theorem copy_step {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r t : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (hap : Apart y x colsA R n ldx ldy)
    (hcols : ∀ k, k < n → (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * k))).toNat < ldx)
    (ha : AtCopy base ra m₀ y x colsA R n ldx ldy sp r t s) (ht : t < n) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 7 s
      (AtCopy base ra m₀ y x colsA R n ldx ldy sp r (t + 1)) := by
  have ⟨hrm, hf, hpc, hp, hr, h11, htn⟩ := ha
  have ⟨h7, h9, h10⟩ := hp
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have hrowy := row_fits (ld := ldy) hr
  have hrowx := row_fits (ld := ldx) hr
  have hcl := hcols t ht
  have hc : ¬ ((s.getX 4#5).toInt ≤ (s.getX 11#5).toInt) := by
    simp only [toInt_of_lt (s.getX 4#5) (by omega), toInt_of_lt (s.getX 11#5) (by omega)]
    omega
  -- the first load reads cols[t], as it was at entry
  have e2 : s.getX 2#5 + s.getX 11#5 <<< 2 = BitVec.ofNat 64 (colsA + 4 * t) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h2, h11]
    omega)
  have hcol : read32 s.mem (BitVec.ofNat 64 (colsA + 4 * t)) = read32 m₀ (BitVec.ofNat 64 (colsA + 4 * t)) :=
    hrm.1.1 t ht
  -- so the second load's address is inside row r of x, and it reads what was there at entry
  have e10 : s.getX 10#5 + BitVec.setWidth 64 (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * t))) <<< 2 =
      BitVec.ofNat 64 (x + 4 * (ldx * r + (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * t))).toNat)) :=
    eq_ofNat_of_toNat (by
      simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
        BitVec.toNat_setWidth, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add,
        Nat.add_zero, h10]
      omega)
  have hx : read32 s.mem (BitVec.ofNat 64 (x + 4 * (ldx * r + (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * t))).toNat))) =
      read32 m₀ (BitVec.ofNat 64 (x + 4 * (ldx * r + (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * t))).toNat))) :=
    hrm.1.2 _ (by omega)
  have e9 : (s.getX 9#5 + s.getX 11#5 <<< 2).toNat = y + 4 * (ldy * r + t) := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9, h11]
    omega
  have hw : read32 m₀ (BitVec.ofNat 64 (x + 4 * (ldx * r + (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * t))).toNat))) =
      gword m₀ x colsA n ldx r t := by
    simp only [gword, ht, ↓reduceIte]
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_subsShift, exec_bCond, exec_ldrW, exec_strW, exec_addImm, exec_b, hc, e2, hcol, e10, hx, AtCopy, Args, RowPtrs]
  refine ⟨ok_cols ?_ ?_, ok_x ?_ ?_, ok_y ?_ ?_, cells_step hs hap hr (by omega) hrm _ _ e9 hw, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3,
      h4, h5, h6, h7, h9, h10, h11, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

-- No column left (t = n): on to the padding. Words 8–9.
theorem copy_done {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r t : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (ha : AtCopy base ra m₀ y x colsA R n ldx ldy sp r t s) (ht : n ≤ t) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 2 s
      (AtPad base ra m₀ y x colsA R n ldx ldy sp r t) := by
  have ⟨hrm, hf, hpc, hp, hr, h11, htn⟩ := ha
  have ⟨h7, h9, h10⟩ := hp
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have hc : (s.getX 4#5).toInt ≤ (s.getX 11#5).toInt := by
    simp only [toInt_of_lt (s.getX 4#5) (by omega), toInt_of_lt (s.getX 11#5) (by omega)]
    omega
  have htl : t ≤ ldy := by omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_subsShift, exec_bCond, hc, hrm, AtPad, Args, RowPtrs]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, h9, h10, h11, hsp, h30, hr, ht, htl, and_true, true_and]

theorem copy_loop {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r : Nat}
    (hs : Sizes y x colsA R n ldx ldy) (hap : Apart y x colsA R n ldx ldy)
    (hcols : ∀ k, k < n → (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * k))).toNat < ldx) :
    ∀ (k t : Nat) (s : State), t + k = n → AtCopy base ra m₀ y x colsA R n ldx ldy sp r t s →
      Reaches (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) s
        (AtPad base ra m₀ y x colsA R n ldx ldy sp r n)
  | 0, t, s, hk, ha => by
    have e : t = n := by omega
    cases e
    refine reaches_runs (copy_done hs ha (Nat.le_refl _)) (fun s' h ↦ reaches_here h)
  | k + 1, t, s, hk, ha =>
    reaches_runs (copy_step hs hap hcols ha (by omega)) (fun s' h ↦ copy_loop hs hap hcols k (t + 1) s' (by omega) h)

/-! ## The pad loop: words 15–19 -/

-- One padding column (n ≤ t < ldy): store +0.0 in y[r, t]. Words 15–19.
theorem pad_step {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r t : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (hap : Apart y x colsA R n ldx ldy)
    (ha : AtPad base ra m₀ y x colsA R n ldx ldy sp r t s) (ht : t < ldy) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 5 s
      (AtPad base ra m₀ y x colsA R n ldx ldy sp r (t + 1)) := by
  have ⟨hrm, hf, hpc, hp, hr, h11, hnt, htl⟩ := ha
  have ⟨h7, h9, h10⟩ := hp
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have hrowy := row_fits (ld := ldy) hr
  have hc : ¬ ((s.getX 6#5).toInt ≤ (s.getX 11#5).toInt) := by
    simp only [toInt_of_lt (s.getX 6#5) (by omega), toInt_of_lt (s.getX 11#5) (by omega)]
    omega
  have e9 : (s.getX 9#5 + s.getX 11#5 <<< 2).toNat = y + 4 * (ldy * r + t) := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h9, h11]
    omega
  have hnl : ¬ (t < n) := by omega
  have hw : 0#32 = gword m₀ x colsA n ldx r t := by
    simp only [gword, hnl, ↓reduceIte]
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_subsShift, exec_bCond, exec_strW, exec_addImm, exec_b, hc, AtPad, Args, RowPtrs]
  refine ⟨ok_y ?_ ?_, cells_step hs hap hr ht hrm _ _ e9 hw, ?_⟩ <;>
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h0, h1, h2, h3,
      h4, h5, h6, h7, h9, h10, h11, hsp, h30, and_true, true_and] <;>
    and_intros <;> omega

-- The row is full (t = ldy): on to the latch. Words 15–16.
theorem pad_done {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r t : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (ha : AtPad base ra m₀ y x colsA R n ldx ldy sp r t s) (ht : t = ldy) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 2 s
      (AtLatch base ra m₀ y x colsA R n ldx ldy sp r) := by
  have ⟨hrm, hf, hpc, hp, hr, h11, hnt, htl⟩ := ha
  have ⟨h7, h9, h10⟩ := hp
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have hc : (s.getX 6#5).toInt ≤ (s.getX 11#5).toInt := by
    simp only [toInt_of_lt (s.getX 6#5) (by omega), toInt_of_lt (s.getX 11#5) (by omega)]
    omega
  have hrm' : RowM m₀ y x colsA R n ldx ldy (r + 1) 0 s.mem := rowM_next (ht ▸ hrm)
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_subsShift, exec_bCond, hc, hrm', AtLatch, Args]
  simp only [h0, h1, h2, h3, h4, h5, h6, h7, hsp, h30, hr, and_true, true_and]

theorem pad_loop {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r : Nat}
    (hs : Sizes y x colsA R n ldx ldy) (hap : Apart y x colsA R n ldx ldy) :
    ∀ (k t : Nat) (s : State), t + k = ldy → AtPad base ra m₀ y x colsA R n ldx ldy sp r t s →
      Reaches (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) s
        (AtLatch base ra m₀ y x colsA R n ldx ldy sp r)
  | 0, t, s, hk, ha => reaches_runs (pad_done hs ha (by omega)) (fun s' h ↦ reaches_here h)
  | k + 1, t, s, hk, ha =>
    reaches_runs (pad_step hs hap ha (by omega)) (fun s' h ↦ pad_loop hs hap k (t + 1) s' (by omega) h)

/-! ## The row latch: words 20–22 -/

-- Rows left: back to word 3.
theorem latch_more {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (ha : AtLatch base ra m₀ y x colsA R n ldx ldy sp r s) (hlt : r + 1 < R) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 3 s
      (AtRow base ra m₀ y x colsA R n ldx ldy sp (r + 1)) := by
  have ⟨hrm, hf, hpc, h7, hr⟩ := ha
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have e7 : (s.getX 7#5 + 1#64).toNat = r + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h7]
    omega
  have hc : (s.getX 7#5 + 1#64).toInt < (s.getX 3#5).toInt := by
    simp only [toInt_of_lt (s.getX 7#5 + 1#64) (by omega), toInt_of_lt (s.getX 3#5) (by omega)]
    omega
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_addImm, exec_subsShift, exec_bCond, hc, hrm, AtRow, Args]
  simp only [e7, h0, h1, h2, h3, h4, h5, h6, hsp, h30, hlt, and_true, true_and]

-- After the last row: on to word 23.
theorem latch_done {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp r : Nat} {s : State}
    (hs : Sizes y x colsA R n ldx ldy) (ha : AtLatch base ra m₀ y x colsA R n ldx ldy sp r s) (hge : r + 1 = R) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 3 s
      (AtEnd base ra m₀ y x colsA R n ldx ldy sp) := by
  have ⟨hrm, hf, hpc, h7, hr⟩ := ha
  have ⟨qR0, qR, qn, qy, qx, qc, qmy, qmx⟩ := hs
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  have e7 : (s.getX 7#5 + 1#64).toNat = r + 1 := by
    simp only [BitVec.toNat_add, BitVec.toNat_sub, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, BitVec.toNat_ofNat,
      BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod, Nat.reduceMul, Nat.zero_add, Nat.add_zero, h7]
    omega
  have hc : ¬ ((s.getX 7#5 + 1#64).toInt < (s.getX 3#5).toInt) := by
    simp only [toInt_of_lt (s.getX 7#5 + 1#64) (by omega), toInt_of_lt (s.getX 3#5) (by omega)]
    omega
  have hrm' : RowM m₀ y x colsA R n ldx ldy R 0 s.mem := hge ▸ hrm
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_addImm, exec_subsShift, exec_bCond, hc, hrm', AtEnd, Args]
  simp only [h0, h1, h2, h3, h4, h5, h6, hsp, h30, and_true, true_and]

theorem row_loop {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp : Nat}
    (hs : Sizes y x colsA R n ldx ldy) (hap : Apart y x colsA R n ldx ldy)
    (hcols : ∀ k, k < n → (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * k))).toNat < ldx) :
    ∀ (k r : Nat) (s : State), r + k = R → AtRow base ra m₀ y x colsA R n ldx ldy sp r s →
      Reaches (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) s
        (AtEnd base ra m₀ y x colsA R n ldx ldy sp)
  | 0, r, s, hk, ha => by
    have ⟨_, _, _, _, hr⟩ := ha
    refine absurd hr (by omega)
  | k + 1, r, s, hk, ha => by
    have ⟨_, _, qn, _⟩ := hs
    refine reaches_runs (row_head hs ha) (fun s₁ h₁ ↦ ?_)
    refine reaches_trans (copy_loop hs hap hcols n 0 s₁ (by omega) h₁) (fun s₂ h₂ ↦ ?_)
    refine reaches_trans (pad_loop hs hap (ldy - n) n s₂ (by omega) h₂) (fun s₃ h₃ ↦ ?_)
    refine (Decidable.em (r + 1 < R)).elim (fun hlt ↦ ?_) (fun hlt ↦ ?_)
    · refine reaches_runs (latch_more hs h₃ hlt) (fun s₄ h₄ ↦ row_loop hs hap hcols k (r + 1) s₄ (by omega) h₄)
    · refine reaches_runs (latch_done hs h₃ (by omega)) (fun s₄ h₄ ↦ reaches_here h₄)

/-! ## Return: word 23 -/

theorem ret_block {base ra : BitVec 64} {y x colsA R n ldx ldy sp : Nat} {s : State}
    (hf : Args ra y x colsA R n ldx ldy sp s) (hpc : s.pc = base + 92#64) :
    Runs (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) 1 s (fun s' ↦
      s'.mem = s.mem ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  have ⟨h0, h1, h2, h3, h4, h5, h6, hsp, h30⟩ := hf
  simp only [runs_rules, stepAt, stepInst, instAt_cell, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, cmp_ge, cmp_lt,
    BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat, BitVec.reduceSetWidth,
    BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or, Nat.reducePow, Nat.reduceMod,
    Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ, List.getElem?_cons_zero,
    Bool.false_eq_true, decide_false, Bool.false_and, eq_self, event_rules, hsp, true_and, and_true, and_self, mem_set,
    getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceNot, BitVec.reduceHShiftLeft, BitVec.or_self, Nat.reduceAdd,
    exec_ret, h30]

/-! ## The whole run

From the first word the run reaches the return address with every cell of `y` holding its value (`Cells … R 0`, in
terms of the memory `m₀` at entry). Every instruction on the way has SP where it was at entry, and every access is
`okAccess`. -/

-- R = 0, or R negative as a signed number: three instructions and the return. Then the law asks nothing of `y`:
-- it has no row (R = 0) or no column (`hv`: `pre` allows R ≥ 2^63 only with ldy = 0).
theorem gather_skip {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp : Nat} {s : State}
    (hf : Args ra y x colsA R n ldx ldy sp s) (hpc : s.pc = base + 0#64) (hR : R = 0 ∨ 2 ^ 63 ≤ R)
    (hv : R = 0 ∨ ldy = 0) :
    Reaches (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) s (fun s' ↦
      Cells m₀ y x colsA R n ldx ldy R 0 s'.mem ∧ s'.pc = ra ∧ s'.sp.toNat = sp) :=
  reaches_runs (entry_skip hf hpc hR) (fun s₁ h₁ ↦ reaches_runs (ret_block h₁.2.1 h₁.2.2) (fun s₂ h₂ ↦
    reaches_here ⟨fun r' t' hr' ht' _ ↦ hv.elim (fun e ↦ absurd hr' (by omega)) (fun e ↦ absurd ht' (by omega)),
      h₂.2.1, h₂.2.2⟩))

theorem gather_reaches {base ra : BitVec 64} {m₀ : Mem} {y x colsA R n ldx ldy sp : Nat} {s : State}
    (hf : Args ra y x colsA R n ldx ldy sp s) (hpc : s.pc = base + 0#64) (hmem : s.mem = m₀) (qn : n ≤ ldy)
    (qy : y + 4 * (R * ldy) ≤ 2 ^ 64) (qx : x + 4 * (R * ldx) ≤ 2 ^ 64) (qc : colsA + 4 * n ≤ 2 ^ 64)
    (hap : Apart y x colsA R n ldx ldy)
    (hcols : ∀ k, k < n → (read32 m₀ (BitVec.ofNat 64 (colsA + 4 * k))).toNat < ldx) :
    Reaches (cellAt base) (frameEvent sp (okAccess y x colsA R n ldx ldy)) s (fun s' ↦
      Cells m₀ y x colsA R n ldx ldy R 0 s'.mem ∧ s'.pc = ra ∧ s'.sp.toNat = sp) := by
  refine (Decidable.em (R = 0)).elim (fun hz ↦ gather_skip hf hpc (Or.inl hz) (Or.inl hz)) (fun hz ↦ ?_)
  refine (Decidable.em (R < 2 ^ 63)).elim (fun hlt ↦ ?_) (fun hge ↦ ?_)
  · have hmy : ldy ≤ R * ldy := by
      have h := Nat.mul_le_mul_right ldy (by omega : 1 ≤ R)
      simp only [Nat.one_mul] at h
      refine h
    have hmx : ldx ≤ R * ldx := by
      have h := Nat.mul_le_mul_right ldx (by omega : 1 ≤ R)
      simp only [Nat.one_mul] at h
      refine h
    have hs : Sizes y x colsA R n ldx ldy := ⟨by omega, hlt, qn, qy, qx, qc, hmy, hmx⟩
    have hrm : RowM m₀ y x colsA R n ldx ldy 0 0 s.mem :=
      ⟨⟨fun k _ ↦ congrArg (fun m ↦ read32 m _) hmem, fun k _ ↦ congrArg (fun m ↦ read32 m _) hmem⟩,
        fun r' t' _ _ hc ↦ hc.elim (fun h ↦ absurd h (Nat.not_lt_zero _)) (fun h ↦ absurd h.2 (Nat.not_lt_zero _))⟩
    refine reaches_runs (entry_go hs hf hpc hrm) (fun s₁ h₁ ↦ ?_)
    refine reaches_trans (row_loop hs hap hcols R 0 s₁ (by omega) h₁) (fun s₂ h₂ ↦ ?_)
    refine reaches_runs (ret_block h₂.2.1 h₂.2.2) (fun s₃ h₃ ↦ reaches_here
      ⟨(congrArg (Cells m₀ y x colsA R n ldx ldy R 0) h₃.1).mpr h₂.1.2, h₃.2.1, h₃.2.2⟩)
  · have hv : ldy = 0 := Decidable.byContradiction (fun hn ↦ by
      have h := Nat.mul_le_mul_left R (by omega : 1 ≤ ldy)
      simp only [Nat.mul_one] at h
      omega)
    refine gather_skip hf hpc (Or.inr (by omega)) (Or.inr hv)

/-! ## The values are the law's

`gword` reads the column index as an unsigned number, because the cell zero-extends it; the law reads it as a signed
number and takes `Int.toNat`. `pre` says the index is not negative, so the two agree. -/

theorem gword_spec (s₀ : State) {x colsA R n ldx : Nat} (cols : Nat → Int) (cell : Nat → Nat → BitVec 32)
    (hcs : ∀ i, cols i = (s₀.wordAt (colsA + 4 * i)).toInt)
    (hcl : ∀ r c, cell r c = s₀.wordAt (x + 4 * (ldx * r + c))) (hb : ∀ k, k < n → 0 ≤ cols k ∧ cols k < ldx)
    (qx : x + 4 * (R * ldx) ≤ 2 ^ 64) (qc : colsA + 4 * n ≤ 2 ^ 64) (r t : Nat) (hr : r < R) :
    gword s₀.mem x colsA n ldx r t = gathered cell cols n r t := by
  refine (Decidable.em (t < n)).elim (fun ht ↦ ?_) (fun ht ↦ ?_)
  · have hw := wordAt_eq s₀ (colsA + 4 * t) (by omega)
    have ⟨b0, b1⟩ := hb t ht
    simp only [hcs t, hw] at b0 b1
    have e := toNat_toInt_of_nonneg32 _ b0
    have c := toInt_cases32 (read32 s₀.mem (BitVec.ofNat 64 (colsA + 4 * t)))
    have hrow := row_fits (ld := ldx) hr
    simp only [gword, gathered, ht, ↓reduceIte, hcs t, hcl, hw, e]
    refine (wordAt_eq s₀ _ (by omega)).symm
  · simp only [gword, gathered, ht, ↓reduceIte]
    refine rfl

/-! ## From `okAccess` to the law's footprint and the stack clause -/

theorem ok_load {y x colsA R n ldx ldy : Nat} {acc : Access} {a : Nat} (hok : okAccess y x colsA R n ldx ldy acc)
    (hst : acc.store = false) (qx : x + 4 * (R * ldx) ≤ 2 ^ 64) (qc : colsA + 4 * n ≤ 2 ^ 64) (ha : a < 2 ^ 64)
    (ht : acc.touches (BitVec.ofNat 64 a)) : within a colsA (4 * n) ∨ within a x (4 * (R * ldx)) :=
  Or.elim hok (fun h ↦ Or.inl (touches_inside h.2 qc ha ht)) (fun h ↦ Or.elim h
    (fun h ↦ Or.inr (touches_inside h.2 qx ha ht)) (fun h ↦ absurd (hst.symm.trans h.1) (fun c ↦ nomatch c)))

theorem ok_store {y x colsA R n ldx ldy : Nat} {acc : Access} {a : Nat} (hok : okAccess y x colsA R n ldx ldy acc)
    (hst : acc.store = true) (qy : y + 4 * (R * ldy) ≤ 2 ^ 64) (ha : a < 2 ^ 64)
    (ht : acc.touches (BitVec.ofNat 64 a)) : within a y (4 * (R * ldy)) :=
  Or.elim hok (fun h ↦ absurd (h.1.symm.trans hst) (fun c ↦ nomatch c)) (fun h ↦ Or.elim h
    (fun h ↦ absurd (h.1.symm.trans hst) (fun c ↦ nomatch c)) (fun h ↦ touches_inside h.2 qy ha ht))

-- Every byte the cell accesses at or above the stack limit is at or above SP: no buffer is in the inactive region.
theorem ok_above {y x colsA R n ldx ldy sp limit : Nat} {acc : Access} {a : Nat}
    (hok : okAccess y x colsA R n ldx ldy acc) (qy : y + 4 * (R * ldy) ≤ 2 ^ 64) (qx : x + 4 * (R * ldx) ≤ 2 ^ 64)
    (qc : colsA + 4 * n ≤ 2 ^ 64) (hoy : outsideStack limit sp y (4 * (R * ldy)))
    (hox : outsideStack limit sp x (4 * (R * ldx))) (hoc : outsideStack limit sp colsA (4 * n)) (ha : a < 2 ^ 64)
    (ht : acc.touches (BitVec.ofNat 64 a)) (hla : limit ≤ a) : sp ≤ a :=
  Or.elim hok (fun h ↦ inside_above h.2 qc hoc ha ht hla) (fun h ↦ Or.elim h
    (fun h ↦ inside_above h.2 qx hox ha ht hla) (fun h ↦ inside_above h.2 qy hoy ha ht hla))

/-! ## The return law's registers: read off the decoded destinations

No instruction of the cell has x18–x30 or v8–v15 as a destination (`keepsX`, `keepsV` in the library, whose
`exec_x` and `exec_v` prove that an instruction writes nothing else). -/

theorem keeps_x : ∀ r, r < 31 → 18 ≤ r → keepsX (Cell.DllmGatherAarch64.words.map decode) r = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 31 → 18 ≤ r → keepsX insts r = true)

theorem keeps_v : ∀ r, r < 16 → 8 ≤ r → keepsV (Cell.DllmGatherAarch64.words.map decode) (BitVec.ofNat 5 r) = true :=
  insts_ok ▸ (of_decide_eq_true rfl : ∀ r, r < 16 → 8 ≤ r → keepsV insts (BitVec.ofNat 5 r) = true)

/-! ## The law -/

theorem gather_call (base : BitVec 64) (s₀ : State) (limit y x colsA R n ldx ldy sp : Nat) (cols : Nat → Int)
    (cell : Nat → Nat → BitVec 32) (h0 : (s₀.xn 0).toNat = y) (h1 : (s₀.xn 1).toNat = x)
    (h2 : (s₀.xn 2).toNat = colsA) (h3 : (s₀.xn 3).toNat = R) (h4 : (s₀.xn 4).toNat = n)
    (h5 : (s₀.xn 5).toNat = ldx) (h6 : (s₀.xn 6).toNat = ldy) (hsp : s₀.sp.toNat = sp)
    (hcs : ∀ i, cols i = (s₀.wordAt (colsA + 4 * i)).toInt)
    (hcl : ∀ r c, cell r c = s₀.wordAt (x + 4 * (ldx * r + c))) (hpre : pre y x colsA R n ldx ldy cols)
    (hpc : s₀.pc = base) (hout : 4 * Cell.DllmGatherAarch64.words.length ≤ (s₀.xn 30 - base).toNat)
    (hoy : outsideStack limit sp y (4 * (R * ldy))) (hox : outsideStack limit sp x (4 * (R * ldx)))
    (hoc : outsideStack limit sp colsA (4 * n)) :
    ∃ (k : Nat) (s₁ : State) (log : List Access),
      Returns (cellAt base) s₀ k s₁ log ∧
      footprint y x colsA R n ldx ldy (loaded log) (stored log) s₀.byteAt s₁.byteAt ∧
      functional y R n ldy cell cols s₁.wordAt ∧
      returnsAapcs64 s₀.xn s₁.xn s₀.dn s₁.dn sp s₁.sp.toNat s₁.pc.toNat ∧
      respectsStack limit (events (cellAt base) k s₀) := by
  have ⟨hb, qn, qy, qx, qc, dx, dc⟩ := hpre
  -- the index the cell zero-extends is the law's `cols t`, below ldx
  have hcols : ∀ k, k < n → (read32 s₀.mem (BitVec.ofNat 64 (colsA + 4 * k))).toNat < ldx := fun k hk ↦ by
    have ⟨b0, b1⟩ := hb k hk
    simp only [hcs k, wordAt_eq s₀ (colsA + 4 * k) (by omega)] at b0 b1
    have c := toInt_cases32 (read32 s₀.mem (BitVec.ofNat 64 (colsA + 4 * k)))
    omega
  have hpc0 : s₀.pc = base + 0#64 := by
    simp only [BitVec.add_zero]
    refine hpc
  have ⟨k, s₁, log, hrun, hev, hcells, hret, hsp1⟩ :=
    gather_reaches (ra := s₀.getX 30#5) (m₀ := s₀.mem) ⟨h0, h1, h2, h3, h4, h5, h6, hsp, rfl⟩ hpc0 rfl qn qy qx qc
      ⟨dx, dc⟩ hcols
  have hG : ∀ a, a ∈ log → okAccess y x colsA R n ldx ldy a := fun a ha ↦ by
    have ⟨e, he, hacc⟩ := log_events _ s₀ s₁ _ hrun a ha
    refine (hev e he).2.2 a hacc
  -- no frame: SP is where it was before and after every instruction
  have hstack : respectsStack limit (events (cellAt base) k s₀) :=
    respectsStack_of_fixed (fun e he ↦ ⟨(hev e he).1, (hev e he).2.1, fun acc hacc a ha ht hla ↦
      ok_above ((hev e he).2.2 acc hacc) qy qx qc hoy hox hoc ha ht hla⟩)
  have hRet : Returns (cellAt base) s₀ k s₁ log := returns_of_run hpc hrun hret (fetch_none_of_far hout)
  -- the functional law: each cell is `gword` of the entry memory, and that is `gathered`
  have hfun : functional y R n ldy cell cols s₁.wordAt := fun r t hr ht ↦ by
    have hrow := row_fits (ld := ldy) hr
    refine (wordAt_eq s₁ _ (by omega)).trans ((hcells r t hr ht (Or.inl hr)).trans
      (gword_spec s₀ cols cell hcs hcl hb qx qc r t hr))
  refine ⟨k, s₁, log, hRet, ⟨fun a hl ↦ ?_, fun a hl ↦ ?_, fun a hn ↦ ?_⟩, hfun,
    returnsAapcs64_of_run hrun hret hsp1 keeps_x keeps_v, hstack⟩
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_load (hG acc hmem) hst qx qc ha ht
  · have ⟨ha, acc, hmem, hst, ht⟩ := hl
    refine ok_store (hG acc hmem) hst qy ha ht
  · refine (Decidable.em (a < 2 ^ 64)).elim (fun ha ↦ ?_) (fun ha ↦ ?_)
    · simp only [byteAt_eq _ _ ha, byteAt_eq _ _ ha]
      refine run_mem _ _ s₀ s₁ _ hrun (fun ac hac hst ht ↦ hn (ok_store (hG ac hac) hst qy ha ht))
    · simp only [State.byteAt, ha, ↓reduceIte]

theorem law_aarch64_proof : law_aarch64 :=
  fun base s₀ limit hpre hpc hout _ hoy hox hoc _ _ _ ↦
    gather_call base s₀ limit _ _ _ _ _ _ _ _ _ _ rfl rfl rfl rfl rfl rfl rfl rfl (fun _ ↦ rfl) (fun _ _ ↦ rfl) hpre
      hpc hout hoy hox hoc
