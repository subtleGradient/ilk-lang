-- What each admitted instruction does to the machine state, and the step function.
-- Definitions only; core Lean only.
--
-- Each case of `exec` follows the decode and execute pseudocode of the instruction's page in the Arm A64
-- Instruction Set Architecture, release 2026-09 (ISA_A64_xml_A_profile-2026-09), the machine-readable
-- source of the Arm ARM (DDI 0487): section C6.2 for the base instructions, C7.2 for Advanced SIMD, and
-- the shared pseudocode (appendix J1) for the functions named here. The comment on each case gives the
-- page title, the XML file and the encoding id. Subsection numbers inside C6.2 and C7.2 change between
-- issues of DDI 0487, so the page title is the stable reference.
--
-- Assumed, not modelled: AArch64 user mode (EL0), little-endian data, Advanced SIMD implemented and
-- enabled (AArch64_CheckFPAdvSIMDEnabled passes), the SP alignment check on (SCTLR_EL1.SA0 = 1, as Linux
-- and macOS set it), no memory tagging, no guarded control stack, no branch-target identification, no
-- interrupts or debug events. Floating-point arithmetic is defined for FPCR = 0 only, and faults otherwise
-- (Float.lean says what that fixes); FPSR is not modelled. There is no data abort: every address has a byte, and what a cell may
-- touch is the policy `Env.allow` (State.lean), applied in `step` to the access each instruction reports.
import IlkLean.A64.State
import IlkLean.A64.Decode
import IlkLean.A64.Float

namespace IlkLean.A64

-- AddWithCarry{N}(x, y, carry_in) => (result, nzcv). shared/functions/integer/AddWithCarry.
def addWithCarry {w : Nat} (x y : BitVec w) (carryIn : Bool) : BitVec w × Flags :=
  let unsignedSum : Nat := x.toNat + y.toNat + carryIn.toNat
  let signedSum : Int := x.toInt + y.toInt + Int.ofNat carryIn.toNat
  let result : BitVec w := BitVec.ofNat w unsignedSum
  (result, { n := result.msb, z := decide (result = 0), c := decide (result.toNat ≠ unsignedSum),
             v := decide (result.toInt ≠ signedSum) })

-- ConditionHolds(cond). shared/functions/system/ConditionHolds.
def conditionHolds (cond : BitVec 4) (f : Flags) : Bool :=
  let c := cond.extractLsb' 1 3
  let result : Bool :=
    if c = 0 then f.z                              -- EQ or NE
    else if c = 1 then f.c                         -- CS or CC
    else if c = 2 then f.n                         -- MI or PL
    else if c = 3 then f.v                         -- VS or VC
    else if c = 4 then f.c && !f.z                 -- HI or LS
    else if c = 5 then f.n == f.v                  -- GE or LT
    else if c = 6 then (f.n == f.v) && !f.z        -- GT or LE
    else true                                      -- AL
  if cond.getLsbD 0 = true ∧ cond ≠ 15 then !result else result

-- CheckSPAlignment(), when register number `rn` as a base means SP.
def spMisaligned (s : State) (rn : BitVec 5) : Bool :=
  decide (rn = 31) && decide (s.sp.toNat % 16 ≠ 0)

def ones32 : BitVec 32 := 0xFFFFFFFF

-- "if <test> then Ones{32} else Zeros{32}"
def mask32 (b : Bool) : BitVec 32 :=
  if b then ones32 else 0

-- A step that touches no memory, and the two that do.
def pureStep (s : State) : Except Fault (State × Option Access) :=
  .ok (s, none)

def loadStep (addr : BitVec 64) (bytes : Nat) (s : State) : Except Fault (State × Option Access) :=
  .ok (s, some { store := false, addr := addr, bytes := bytes })

def storeStep (addr : BitVec 64) (bytes : Nat) (s : State) : Except Fault (State × Option Access) :=
  .ok (s, some { store := true, addr := addr, bytes := bytes })

-- The instruction's effect on the state, and the data access it makes (none for most). The address a
-- memory instruction reports is the one it uses: each such case computes `addr` once.
def exec (i : Inst) (s : State) : Except Fault (State × Option Access) :=
  match i with
  -- ADD (immediate), add_addsub_imm.xml, ADD_64_addsub_imm
  | .addImm sh imm12 rn rd =>
    let imm : BitVec 64 := if sh then imm12.setWidth 64 <<< 12 else imm12.setWidth 64
    pureStep (s.setXSP rd (addWithCarry (s.getXSP rn) imm false).1).next
  -- SUBS (immediate), subs_addsub_imm.xml, SUBS_32S_addsub_imm (CMP is its alias with Rd = 31)
  | .subsImmW sh imm12 rn rd =>
    let imm : BitVec 32 := if sh then imm12.setWidth 32 <<< 12 else imm12.setWidth 32
    let r := addWithCarry (s.getWSP rn) (~~~imm) true
    pureStep { s.setW rd r.1 with nzcv := r.2 }.next
  -- UBFM, ubfm.xml, UBFM_64M_bitfield (LSL #n is its alias). With N = 1 the masks are always defined,
  -- so the `none` case is never reached.
  | .ubfm immr imms rn rd =>
    match decodeBitMasks true imms immr false with
    | some (wmask, tmask) => pureStep (s.setX rd (((s.getX rn).rotateRight immr.toNat &&& wmask) &&& tmask)).next
    | none => .error (.reserved s.pc)
  -- AND (immediate), and_log_imm.xml, AND_64_log_imm. The decoder refuses a reserved immediate, so the
  -- `none` case is reached only by an instruction that did not come from the decoder.
  | .andImm n immr imms rn rd =>
    match decodeBitMasks n imms immr true with
    | some (imm, _) => pureStep (s.setXSP rd (s.getX rn &&& imm)).next
    | none => .error (.reserved s.pc)
  -- ADD (extended register), add_addsub_ext.xml, ADD_64_addsub_ext, extend UXTX:
  -- ExtendReg{64}(m, UXTX, shift) = LSL(X(m), shift)
  | .addExt rm imm3 rn rd =>
    pureStep (s.setXSP rd (addWithCarry (s.getXSP rn) (s.getX rm <<< imm3.toNat) false).1).next
  -- SUB (extended register), sub_addsub_ext.xml, SUB_64_addsub_ext, extend UXTX
  | .subExt rm imm3 rn rd =>
    pureStep (s.setXSP rd (addWithCarry (s.getXSP rn) (~~~(s.getX rm <<< imm3.toNat)) true).1).next
  -- ADD (shifted register), add_addsub_shift.xml, ADD_64_addsub_shift, shift LSL
  | .addShift rm imm6 rn rd =>
    pureStep (s.setX rd (addWithCarry (s.getX rn) (s.getX rm <<< imm6.toNat) false).1).next
  -- SUBS (shifted register), subs_addsub_shift.xml, SUBS_64_addsub_shift, shift LSL (CMP is its alias)
  | .subsShift rm imm6 rn rd =>
    let r := addWithCarry (s.getX rn) (~~~(s.getX rm <<< imm6.toNat)) true
    pureStep { s.setX rd r.1 with nzcv := r.2 }.next
  -- ORR (shifted register), orr_log_shift.xml, ORR_64_log_shift, shift LSL (MOV Xd, Xm is its alias)
  | .orrShift rm imm6 rn rd =>
    pureStep (s.setX rd (s.getX rn ||| (s.getX rm <<< imm6.toNat))).next
  -- MOVZ, movz.xml, MOVZ_32_movewide and MOVZ_64_movewide (MOV Rd, #imm is its alias)
  | .movz sf hw imm16 rd =>
    if sf then pureStep (s.setX rd (imm16.setWidth 64 <<< (16 * hw.toNat))).next
    else pureStep (s.setW rd (imm16.setWidth 32 <<< (16 * hw.toNat))).next
  -- MOVN, movn.xml, MOVN_32_movewide
  | .movnW hw imm16 rd =>
    pureStep (s.setW rd (~~~(imm16.setWidth 32 <<< (16 * hw.toNat)))).next
  -- MADD, madd.xml, MADD_64A_dp_3src (MUL is its alias with Ra = 31)
  | .madd rm ra rn rd =>
    pureStep (s.setX rd (BitVec.ofNat 64 ((s.getX ra).toNat + (s.getX rn).toNat * (s.getX rm).toNat))).next
  -- CSINV, csinv.xml, CSINV_32_condsel (CSETM is its alias with Rn = Rm = 31)
  | .csinvW rm cond rn rd =>
    pureStep (s.setW rd (if conditionHolds cond s.nzcv then s.getW rn else ~~~(s.getW rm))).next
  -- B.cond, b_cond.xml, B_only_condbranch
  | .bCond imm19 cond =>
    if conditionHolds cond s.nzcv then pureStep { s with pc := s.pc + (imm19 ++ (0 : BitVec 2)).signExtend 64 }
    else pureStep s.next
  -- B, b_uncond.xml, B_only_branch_imm
  | .b imm26 =>
    pureStep { s with pc := s.pc + (imm26 ++ (0 : BitVec 2)).signExtend 64 }
  -- RET, ret.xml, RET_64R_branch_reg
  | .ret rn =>
    pureStep { s with pc := s.getX rn }
  -- LDR (register), ldr_reg_gen.xml, LDR_32_ldst_regoff, option LSL:
  -- offset = ExtendReg{64}(m, UXTX, shift) = LSL(X(m), shift), shift = 2 if S else 0
  | .ldrW rm sc rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn + (s.getX rm <<< (if sc then 2 else 0))
    loadStep addr 4 (s.setW rt (read32 s.mem addr)).next
  -- STR (register), str_reg_gen.xml, STR_32_ldst_regoff, option LSL
  | .strW rm sc rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn + (s.getX rm <<< (if sc then 2 else 0))
    storeStep addr 4 { s with mem := write32 s.mem addr (s.getW rt) }.next
  -- DUP (general), dup_advsimd_gen.xml, DUP_asimdins_DR_r, .4S
  | .dup4s rn rd =>
    pureStep (s.setV rd (ofLanes (s.getW rn) (s.getW rn) (s.getW rn) (s.getW rn))).next
  -- MOVI, movi_advsimd.xml, MOVI_asimdimm_L_sl, .4S:
  -- AdvSIMDExpandImm('0', '0':shift:'0', imm8) puts imm8 << (8 shift) in every 32-bit lane
  | .movi4s shift imm8 rd =>
    let e : BitVec 32 := imm8.setWidth 32 <<< (8 * shift.toNat)
    pureStep (s.setV rd (ofLanes e e e e)).next
  -- INS (general), ins_advsimd_gen.xml, INS_asimdins_IR_r, a 32-bit element (MOV Vd.S[i], Wn is its alias)
  | .insS index rn rd =>
    let v := s.getV rd
    let e := s.getW rn
    pureStep (s.setV rd (ofLanes (if index = 0 then e else lane v 0) (if index = 1 then e else lane v 1)
      (if index = 2 then e else lane v 2) (if index = 3 then e else lane v 3))).next
  -- ORR (vector, register), orr_advsimd_reg.xml, ORR_asimdsame_only, Q = 1 (MOV Vd, Vn is its alias)
  | .orrV rm rn rd =>
    pureStep (s.setV rd (s.getV rn ||| s.getV rm)).next
  -- AND (vector), and_advsimd.xml, AND_asimdsame_only, Q = 1
  | .andV rm rn rd =>
    pureStep (s.setV rd (s.getV rn &&& s.getV rm)).next
  -- BIC (vector, register), bic_advsimd_reg.xml, BIC_asimdsame_only, Q = 1
  | .bicV rm rn rd =>
    pureStep (s.setV rd (s.getV rn &&& ~~~(s.getV rm))).next
  -- LD1 (multiple structures), ld1_advsimd_mult.xml, LD1_asisdlsep_I1_i1, one register, .4S, post-index 16.
  -- Arm reads the four elements one by one at address + 0, 4, 8, 12; here that is one access of 16 bytes.
  | .ld1Post4s rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn
    loadStep addr 16 ((s.setV rt (ofLanes (read32 s.mem addr) (read32 s.mem (addr + 4))
      (read32 s.mem (addr + 8)) (read32 s.mem (addr + 12)))).setXSP rn (addr + 16)).next
  -- ST1 (multiple structures), st1_advsimd_mult.xml, ST1_asisdlsep_I1_i1, one register, .4S, post-index 16
  | .st1Post4s rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn
    let v := s.getV rt
    storeStep addr 16 ({ s with mem := write32 (write32 (write32 (write32 s.mem addr (lane v 0))
      (addr + 4) (lane v 1)) (addr + 8) (lane v 2)) (addr + 12) (lane v 3) }.setXSP rn (addr + 16)).next
  -- CMEQ (zero), cmeq_advsimd_zero.xml, CMEQ_asimdmisc_Z, .4S
  | .cmeqZ4s rn rd =>
    pureStep (s.setV rd (map4 (fun a => mask32 (decide (a.toInt = 0))) (s.getV rn))).next
  -- CMGE (zero), cmge_advsimd_zero.xml, CMGE_asimdmisc_Z, .4S
  | .cmgeZ4s rn rd =>
    pureStep (s.setV rd (map4 (fun a => mask32 (decide (a.toInt ≥ 0))) (s.getV rn))).next
  -- CMEQ (register), cmeq_advsimd_reg.xml, CMEQ_asimdsame_only, .4S
  | .cmeq4s rm rn rd =>
    pureStep (s.setV rd (zip4 (fun a b => mask32 (decide (a = b))) (s.getV rn) (s.getV rm))).next
  -- CMGE (register), cmge_advsimd_reg.xml, CMGE_asimdsame_only, .4S: signed
  | .cmge4s rm rn rd =>
    pureStep (s.setV rd (zip4 (fun a b => mask32 (decide (a.toInt ≥ b.toInt))) (s.getV rn) (s.getV rm))).next
  -- SUB (vector), sub_advsimd.xml, SUB_asimdsame_only, .4S
  | .sub4s rm rn rd =>
    pureStep (s.setV rd (zip4 (fun a b => a - b) (s.getV rn) (s.getV rm))).next
  -- ADD (vector), add_advsimd.xml, ADD_asimdsame_only, .4S
  | .add4s rm rn rd =>
    pureStep (s.setV rd (zip4 (fun a b => a + b) (s.getV rn) (s.getV rm))).next
  -- ABS, abs_advsimd.xml, ABS_asimdmisc_R, .4S: Abs(SInt(element)) truncated to 32 bits, so the most
  -- negative value stays itself
  | .abs4s rn rd =>
    pureStep (s.setV rd (map4 (fun a => BitVec.ofNat 32 a.toInt.natAbs) (s.getV rn))).next
  -- FMUL (vector), fmul_advsimd_vec.xml, FMUL_asimdsame_only, .4S: lane by lane,
  -- result[e*:32] = FPMul{32}(operand1[e*:32], operand2[e*:32], FPCR()). Defined for FPCR = 0 only.
  | .fmul4s rm rn rd =>
    if s.fpcr = 0 then pureStep (s.setV rd (zip4 fpMul32 (s.getV rn) (s.getV rm))).next
    else .error (.fpcr s.pc s.fpcr)
  -- LD1 (multiple structures), ld1_advsimd_mult.xml, LD1_asisdlse_R4_4v, four registers, .4S, no offset.
  -- rpt = 4, selem = 1, elements = 4: register (t + r) MOD 32 gets the four elements at address + 16 r.
  -- Arm reads the sixteen elements one by one; here that is one access of 64 bytes.
  | .ld1Four4s rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn
    loadStep addr 64 ((((s.setV rt (load4 s.mem addr)).setV (rt + 1) (load4 s.mem (addr + 16))).setV (rt + 2)
      (load4 s.mem (addr + 32))).setV (rt + 3) (load4 s.mem (addr + 48))).next
  -- LD1 (multiple structures), ld1_advsimd_mult.xml, LD1_asisdlsep_I4_i4: the same, then post-index 64
  | .ld1FourPost4s rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn
    loadStep addr 64 (((((s.setV rt (load4 s.mem addr)).setV (rt + 1) (load4 s.mem (addr + 16))).setV (rt + 2)
      (load4 s.mem (addr + 32))).setV (rt + 3) (load4 s.mem (addr + 48))).setXSP rn (addr + 64)).next
  -- ST1 (multiple structures), st1_advsimd_mult.xml, ST1_asisdlsep_I4_i4, four registers, .4S, post-index 64
  | .st1FourPost4s rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn
    storeStep addr 64 ({ s with mem := store4 (store4 (store4 (store4 s.mem addr (s.getV rt)) (addr + 16)
      (s.getV (rt + 1))) (addr + 32) (s.getV (rt + 2))) (addr + 48) (s.getV (rt + 3)) }.setXSP rn (addr + 64)).next
  -- ADR, adr.xml, ADR_only_pcreladdr: "let imm : bits(64) = SignExtend{}(immhi::immlo); X{64}(d) = PC64() + imm"
  | .adr immlo immhi rd =>
    pureStep (s.setX rd (s.pc + (immhi ++ immlo).signExtend 64)).next
  -- UDIV, udiv.xml, UDIV_64_dp_2src: "if divisor == 0 then result = 0; else result = dividend DIVRM divisor",
  -- dividend = UInt(X(n)), divisor = UInt(X(m)), X{64}(d) = result[63:0]. DIVRM rounds toward minus infinity;
  -- of two numbers that are not negative that is the natural-number quotient.
  | .udiv rm rn rd =>
    pureStep (s.setX rd (if s.getX rm = 0 then 0
      else BitVec.ofNat 64 ((s.getX rn).toNat / (s.getX rm).toNat))).next
  -- MSUB, msub.xml, MSUB_64A_dp_3src (MNEG is its alias with Ra = 31):
  -- "result = UInt(operand3) - UInt(operand1) * UInt(operand2); X{64}(d) = result[63:0]", operand1 = X(n),
  -- operand2 = X(m), operand3 = X(a). The low 64 bits of that integer are the difference and product modulo 2^64.
  | .msub rm ra rn rd =>
    pureStep (s.setX rd (s.getX ra - s.getX rn * s.getX rm)).next
  -- LDRB (register), ldrb_reg.xml, LDRB_32BL_ldst_regoff (shifted register, option = 011): "shift = 0",
  -- offset = ExtendReg{64}(m, UXTX, 0) = X(m); "X{32}(t) = ZeroExtend{32}(Mem{8}(address))"
  | .ldrb rm rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn + s.getX rm
    loadStep addr 1 (s.setW rt ((s.mem addr).setWidth 32)).next
  -- STRB (register), strb_reg.xml, STRB_32BL_ldst_regoff: "Mem{8}(address) = X{8}(t)", the low byte of X(t)
  | .strb rm rn rt =>
    if spMisaligned s rn then .error (.spAlign s.pc s.sp) else
    let addr := s.getXSP rn + s.getX rm
    storeStep addr 1 { s with mem := write8 s.mem addr ((s.getX rt).setWidth 8) }.next
  | .unsupported w =>
    .error (.unsupported s.pc w)

-- The word at `pc`, if `pc` is aligned and inside the cell.
def fetch (env : Env) (pc : BitVec 64) : Option (BitVec 32) :=
  let off := (pc - env.base).toNat
  if off % 4 = 0 then env.code[off / 4]? else none

-- One instruction: the new state and the data access it made. An access the policy refuses is a fault.
def step (env : Env) (s : State) : Except Fault (State × Option Access) :=
  match fetch env s.pc with
  | none => .error (.fetch s.pc)
  | some w =>
    match exec (decode w) s with
    | .error f => .error f
    | .ok (s', none) => .ok (s', none)
    | .ok (s', some acc) => if env.allow acc then .ok (s', some acc) else .error (.access s.pc acc)

-- Exactly `n` instructions: the state reached and the data accesses made, in the order they happened.
def run (env : Env) : Nat → State → Except Fault (State × List Access)
  | 0, s => .ok (s, [])
  | n + 1, s =>
    match step env s with
    | .error f => .error f
    | .ok (s', acc) =>
      match run env n s' with
      | .error f => .error f
      | .ok (s'', log) => .ok (s'', match acc with | some a => a :: log | none => log)

-- A call of the cell: entered at its first word in state `s₀`, the run reaches the return address (X30 at
-- entry) for the first time after `n` instructions, in state `s₁`, having made the data accesses `log`.
-- A law about a cell is a statement about every `s₀ n s₁ log` this holds for; `loaded log` and
-- `stored log` (State.lean) are the bytes the call read and wrote.
def Returns (env : Env) (s₀ : State) (n : Nat) (s₁ : State) (log : List Access) : Prop :=
  s₀.pc = env.base ∧ run env n s₀ = .ok (s₁, log) ∧ s₁.pc = s₀.getX 30 ∧
  ∀ k s l, k < n → run env k s₀ = .ok (s, l) → s.pc ≠ s₀.getX 30

end IlkLean.A64
