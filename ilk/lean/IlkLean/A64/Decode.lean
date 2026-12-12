-- The admitted AArch64 instructions and the decoder from a 32-bit word. Definitions only; core Lean only.
--
-- Admitted: exactly the encodings in the assembled cells mayaz:bias/aarch64 (34 of Arm's encoding ids),
-- common:colscale/aarch64 (4 more: FMUL and the four-register LD1 and ST1) and tick:parse and tick:render (5 more:
-- ADR, UDIV, MSUB, and LDRB and STRB with a register offset).
-- Every other word decodes to `unsupported`, and running one is a fault.
--
-- Source: Arm A64 Instruction Set Architecture, release 2026-09 (ISA_A64_xml_A_profile-2026-09, the
-- machine-readable source of the Arm ARM, DDI 0487, sections C6.2 "A64 base instructions" and C7.2
-- "A64 Advanced SIMD and floating-point instructions"). Each entry of `encodings` names Arm's encoding id.
-- Its mask and value are the fixed bits of that encoding's diagram, plus the restriction noted beside it
-- where bias uses only one form (one extend or shift kind, one vector arrangement).
--
-- A constructor's fields are the encoding's fields, in the diagram's order (high bits first). Register
-- fields are the 5-bit numbers; whether 31 means SP or the zero register is decided in Sem.lean.
namespace IlkLean.A64

inductive Inst where
  -- base instructions
  | addImm    (sh : Bool) (imm12 : BitVec 12) (rn rd : BitVec 5)           -- ADD  <Xd|SP>, <Xn|SP>, #imm
  | subsImmW  (sh : Bool) (imm12 : BitVec 12) (rn rd : BitVec 5)           -- SUBS <Wd>, <Wn|WSP>, #imm
  | ubfm      (immr imms : BitVec 6) (rn rd : BitVec 5)                    -- UBFM <Xd>, <Xn>, #immr, #imms
  | andImm    (n : Bool) (immr imms : BitVec 6) (rn rd : BitVec 5)         -- AND  <Xd|SP>, <Xn>, #imm
  | addExt    (rm : BitVec 5) (imm3 : BitVec 3) (rn rd : BitVec 5)         -- ADD  <Xd|SP>, <Xn|SP>, <Xm>, UXTX #imm3
  | subExt    (rm : BitVec 5) (imm3 : BitVec 3) (rn rd : BitVec 5)         -- SUB  <Xd|SP>, <Xn|SP>, <Xm>, UXTX #imm3
  | addShift  (rm : BitVec 5) (imm6 : BitVec 6) (rn rd : BitVec 5)         -- ADD  <Xd>, <Xn>, <Xm>, LSL #imm6
  | subsShift (rm : BitVec 5) (imm6 : BitVec 6) (rn rd : BitVec 5)         -- SUBS <Xd>, <Xn>, <Xm>, LSL #imm6
  | orrShift  (rm : BitVec 5) (imm6 : BitVec 6) (rn rd : BitVec 5)         -- ORR  <Xd>, <Xn>, <Xm>, LSL #imm6
  | movz      (sf : Bool) (hw : BitVec 2) (imm16 : BitVec 16) (rd : BitVec 5)  -- MOVZ <Wd>|<Xd>, #imm16, LSL #(16 hw)
  | movnW     (hw : BitVec 2) (imm16 : BitVec 16) (rd : BitVec 5)          -- MOVN <Wd>, #imm16, LSL #(16 hw)
  | madd      (rm ra rn rd : BitVec 5)                                     -- MADD <Xd>, <Xn>, <Xm>, <Xa>
  | csinvW    (rm : BitVec 5) (cond : BitVec 4) (rn rd : BitVec 5)         -- CSINV <Wd>, <Wn>, <Wm>, cond
  | bCond     (imm19 : BitVec 19) (cond : BitVec 4)                        -- B.cond label
  | b         (imm26 : BitVec 26)                                          -- B label
  | ret       (rn : BitVec 5)                                              -- RET <Xn>
  | ldrW      (rm : BitVec 5) (s : Bool) (rn rt : BitVec 5)                -- LDR <Wt>, [<Xn|SP>, <Xm>, LSL #(2 s)]
  | strW      (rm : BitVec 5) (s : Bool) (rn rt : BitVec 5)                -- STR <Wt>, [<Xn|SP>, <Xm>, LSL #(2 s)]
  | adr       (immlo : BitVec 2) (immhi : BitVec 19) (rd : BitVec 5)       -- ADR  <Xd>, label
  | udiv      (rm rn rd : BitVec 5)                                        -- UDIV <Xd>, <Xn>, <Xm>
  | msub      (rm ra rn rd : BitVec 5)                                     -- MSUB <Xd>, <Xn>, <Xm>, <Xa>
  | ldrb      (rm rn rt : BitVec 5)                                        -- LDRB <Wt>, [<Xn|SP>, <Xm>]
  | strb      (rm rn rt : BitVec 5)                                        -- STRB <Wt>, [<Xn|SP>, <Xm>]
  -- Advanced SIMD, all on 128-bit registers as four 32-bit lanes (or as 128 bits)
  | dup4s     (rn rd : BitVec 5)                                           -- DUP  <Vd>.4S, <Wn>
  | movi4s    (shift : BitVec 2) (imm8 : BitVec 8) (rd : BitVec 5)         -- MOVI <Vd>.4S, #imm8, LSL #(8 shift)
  | insS      (index : BitVec 2) (rn rd : BitVec 5)                        -- INS  <Vd>.S[index], <Wn>
  | orrV      (rm rn rd : BitVec 5)                                        -- ORR  <Vd>.16B, <Vn>.16B, <Vm>.16B
  | andV      (rm rn rd : BitVec 5)                                        -- AND  <Vd>.16B, <Vn>.16B, <Vm>.16B
  | bicV      (rm rn rd : BitVec 5)                                        -- BIC  <Vd>.16B, <Vn>.16B, <Vm>.16B
  | ld1Post4s (rn rt : BitVec 5)                                           -- LD1  {<Vt>.4S}, [<Xn|SP>], #16
  | st1Post4s (rn rt : BitVec 5)                                           -- ST1  {<Vt>.4S}, [<Xn|SP>], #16
  | cmeqZ4s   (rn rd : BitVec 5)                                           -- CMEQ <Vd>.4S, <Vn>.4S, #0
  | cmgeZ4s   (rn rd : BitVec 5)                                           -- CMGE <Vd>.4S, <Vn>.4S, #0
  | cmeq4s    (rm rn rd : BitVec 5)                                        -- CMEQ <Vd>.4S, <Vn>.4S, <Vm>.4S
  | cmge4s    (rm rn rd : BitVec 5)                                        -- CMGE <Vd>.4S, <Vn>.4S, <Vm>.4S
  | sub4s     (rm rn rd : BitVec 5)                                        -- SUB  <Vd>.4S, <Vn>.4S, <Vm>.4S
  | add4s     (rm rn rd : BitVec 5)                                        -- ADD  <Vd>.4S, <Vn>.4S, <Vm>.4S
  | abs4s     (rn rd : BitVec 5)                                           -- ABS  <Vd>.4S, <Vn>.4S
  | fmul4s    (rm rn rd : BitVec 5)                                        -- FMUL <Vd>.4S, <Vn>.4S, <Vm>.4S
  -- four consecutive registers Vt, Vt+1, Vt+2, Vt+3 (numbers wrap at 32), 64 bytes
  | ld1Four4s     (rn rt : BitVec 5)                                       -- LD1  {<Vt>.4S-<Vt+3>.4S}, [<Xn|SP>]
  | ld1FourPost4s (rn rt : BitVec 5)                                       -- LD1  {<Vt>.4S-<Vt+3>.4S}, [<Xn|SP>], #64
  | st1FourPost4s (rn rt : BitVec 5)                                       -- ST1  {<Vt>.4S-<Vt+3>.4S}, [<Xn|SP>], #64
  | unsupported (word : BitVec 32)

-- The highest set bit of immN:NOT(imms), or 0 if none above bit 0 is set (HighestSetBitNZ on 7 bits).
def highestSetBit7 (v : BitVec 7) : Nat :=
  if v.getLsbD 6 then 6 else if v.getLsbD 5 then 5 else if v.getLsbD 4 then 4
  else if v.getLsbD 3 then 3 else if v.getLsbD 2 then 2 else if v.getLsbD 1 then 1 else 0

-- k low ones in 64 bits: ZeroExtend(Ones{k}).
def lowOnes (k : Nat) : BitVec 64 :=
  BitVec.ofNat 64 (2 ^ k - 1)

-- ROR(x, r) for an element of `esize` bits held in the low bits of a 64-bit value; r < esize.
def rorElem (esize : Nat) (x : BitVec 64) (r : Nat) : BitVec 64 :=
  ((x >>> r) ||| (x <<< (esize - r))) &&& lowOnes esize

-- `count` copies of the `esize`-bit element, side by side: Replicate{}.
def replicateElem (esize : Nat) (elem : BitVec 64) : Nat → BitVec 64
  | 0 => 0
  | count + 1 => (replicateElem esize elem count <<< esize) ||| elem

-- DecodeBitMasks{64}(immN, imms, immr, immediate) => (wmask, tmask), from the shared pseudocode
-- (aarch64/functions/bitmasks/DecodeBitMasks, release 2026-09). `none` where Arm's function is Undefined().
def decodeBitMasks (immN : Bool) (imms immr : BitVec 6) (immediate : Bool) :
    Option (BitVec 64 × BitVec 64) :=
  let t : BitVec 7 := BitVec.ofBool immN ++ ~~~imms
  if t.extractLsb' 1 6 = 0 then none else
  let len := highestSetBit7 t
  let levels : BitVec 6 := BitVec.ofNat 6 (2 ^ len - 1)
  if immediate = true ∧ imms &&& levels = levels then none else
  let s := (imms &&& levels).toNat
  let r := (immr &&& levels).toNat
  let esize := 2 ^ len
  let d := (s + esize - r) % esize          -- UInt((s - r)[len-1:0])
  some (replicateElem esize (rorElem esize (lowOnes (s + 1)) r) (64 / esize),
        replicateElem esize (lowOnes (d + 1)) (64 / esize))

-- One admitted encoding: `w` is it when `w &&& mask = value`.
structure Enc where
  id    : String                -- Arm's encoding id
  mask  : BitVec 32
  value : BitVec 32
  build : BitVec 32 → Inst

def fRd (w : BitVec 32) : BitVec 5 := w.extractLsb' 0 5
def fRn (w : BitVec 32) : BitVec 5 := w.extractLsb' 5 5
def fRm (w : BitVec 32) : BitVec 5 := w.extractLsb' 16 5

-- No two entries overlap (test/A64Bias.lean checks every pair), so the order carries no meaning.
-- test/encodings.txt is this table as text; test/a64_encodings.py checks it against Arm's XML.
def encodings : List Enc := [
  -- 31 sf=1 | 30 op=0 | 29 S=0 | 28-23 100010 | 22 sh | 21-10 imm12 | 9-5 Rn | 4-0 Rd
  { id := "ADD_64_addsub_imm", mask := 0xFF800000, value := 0x91000000,
    build := fun w => .addImm (w.getLsbD 22) (w.extractLsb' 10 12) (fRn w) (fRd w) },
  -- 31 sf=0 | 30 op=1 | 29 S=1 | 28-23 100010 | 22 sh | 21-10 imm12 | 9-5 Rn | 4-0 Rd
  { id := "SUBS_32S_addsub_imm", mask := 0xFF800000, value := 0x71000000,
    build := fun w => .subsImmW (w.getLsbD 22) (w.extractLsb' 10 12) (fRn w) (fRd w) },
  -- 31 sf=1 | 30-29 opc=10 | 28-23 100110 | 22 N=1 | 21-16 immr | 15-10 imms | 9-5 Rn | 4-0 Rd
  { id := "UBFM_64M_bitfield", mask := 0xFFC00000, value := 0xD3400000,
    build := fun w => .ubfm (w.extractLsb' 16 6) (w.extractLsb' 10 6) (fRn w) (fRd w) },
  -- 31 sf=1 | 30-29 opc=00 | 28-23 100100 | 22 N | 21-16 immr | 15-10 imms | 9-5 Rn | 4-0 Rd
  -- A reserved immediate (DecodeBitMasks is Undefined) is not an instruction.
  { id := "AND_64_log_imm", mask := 0xFF800000, value := 0x92000000,
    build := fun w =>
      match decodeBitMasks (w.getLsbD 22) (w.extractLsb' 10 6) (w.extractLsb' 16 6) true with
      | some _ => .andImm (w.getLsbD 22) (w.extractLsb' 16 6) (w.extractLsb' 10 6) (fRn w) (fRd w)
      | none => .unsupported w },
  -- 31 sf=1 | 30 op=0 | 29 S=0 | 28-24 01011 | 23-22 00 | 21 1 | 20-16 Rm | 15-13 option | 12-10 imm3 | Rn | Rd
  -- Restriction: option = 011 (UXTX). imm3 above 4 is undefined.
  { id := "ADD_64_addsub_ext", mask := 0xFFE0E000, value := 0x8B206000,
    build := fun w =>
      if (w.extractLsb' 10 3).toNat ≤ 4 then .addExt (fRm w) (w.extractLsb' 10 3) (fRn w) (fRd w)
      else .unsupported w },
  -- as ADD_64_addsub_ext with 30 op=1
  { id := "SUB_64_addsub_ext", mask := 0xFFE0E000, value := 0xCB206000,
    build := fun w =>
      if (w.extractLsb' 10 3).toNat ≤ 4 then .subExt (fRm w) (w.extractLsb' 10 3) (fRn w) (fRd w)
      else .unsupported w },
  -- 31 sf=1 | 30 op=0 | 29 S=0 | 28-24 01011 | 23-22 shift | 21 0 | 20-16 Rm | 15-10 imm6 | 9-5 Rn | 4-0 Rd
  -- Restriction: shift = 00 (LSL).
  { id := "ADD_64_addsub_shift", mask := 0xFFE00000, value := 0x8B000000,
    build := fun w => .addShift (fRm w) (w.extractLsb' 10 6) (fRn w) (fRd w) },
  -- as ADD_64_addsub_shift with 30 op=1, 29 S=1. Restriction: shift = 00 (LSL).
  { id := "SUBS_64_addsub_shift", mask := 0xFFE00000, value := 0xEB000000,
    build := fun w => .subsShift (fRm w) (w.extractLsb' 10 6) (fRn w) (fRd w) },
  -- 31 sf=1 | 30-29 opc=01 | 28-24 01010 | 23-22 shift | 21 N=0 | 20-16 Rm | 15-10 imm6 | 9-5 Rn | 4-0 Rd
  -- Restriction: shift = 00 (LSL).
  { id := "ORR_64_log_shift", mask := 0xFFE00000, value := 0xAA000000,
    build := fun w => .orrShift (fRm w) (w.extractLsb' 10 6) (fRn w) (fRd w) },
  -- 31 sf=0 | 30-29 opc=10 | 28-23 100101 | 22-21 hw=0x | 20-5 imm16 | 4-0 Rd
  { id := "MOVZ_32_movewide", mask := 0xFFC00000, value := 0x52800000,
    build := fun w => .movz false (w.extractLsb' 21 2) (w.extractLsb' 5 16) (fRd w) },
  -- 31 sf=1 | 30-29 opc=10 | 28-23 100101 | 22-21 hw | 20-5 imm16 | 4-0 Rd
  { id := "MOVZ_64_movewide", mask := 0xFF800000, value := 0xD2800000,
    build := fun w => .movz true (w.extractLsb' 21 2) (w.extractLsb' 5 16) (fRd w) },
  -- 31 sf=0 | 30-29 opc=00 | 28-23 100101 | 22-21 hw=0x | 20-5 imm16 | 4-0 Rd
  { id := "MOVN_32_movewide", mask := 0xFFC00000, value := 0x12800000,
    build := fun w => .movnW (w.extractLsb' 21 2) (w.extractLsb' 5 16) (fRd w) },
  -- 31 sf=1 | 30-29 00 | 28-24 11011 | 23-21 000 | 20-16 Rm | 15 o0=0 | 14-10 Ra | 9-5 Rn | 4-0 Rd
  { id := "MADD_64A_dp_3src", mask := 0xFFE08000, value := 0x9B000000,
    build := fun w => .madd (fRm w) (w.extractLsb' 10 5) (fRn w) (fRd w) },
  -- 31 sf=0 | 30 op=1 | 29 S=0 | 28-21 11010100 | 20-16 Rm | 15-12 cond | 11 0 | 10 o2=0 | 9-5 Rn | 4-0 Rd
  { id := "CSINV_32_condsel", mask := 0xFFE00C00, value := 0x5A800000,
    build := fun w => .csinvW (fRm w) (w.extractLsb' 12 4) (fRn w) (fRd w) },
  -- 31-24 01010100 | 23-5 imm19 | 4 o0=0 | 3-0 cond
  { id := "B_only_condbranch", mask := 0xFF000010, value := 0x54000000,
    build := fun w => .bCond (w.extractLsb' 5 19) (w.extractLsb' 0 4) },
  -- 31 op=0 | 30-26 00101 | 25-0 imm26
  { id := "B_only_branch_imm", mask := 0xFC000000, value := 0x14000000,
    build := fun w => .b (w.extractLsb' 0 26) },
  -- 31-10 1101011001011111000000 | 9-5 Rn | 4-0 00000
  { id := "RET_64R_branch_reg", mask := 0xFFFFFC1F, value := 0xD65F0000,
    build := fun w => .ret (fRn w) },
  -- 31-30 size=10 | 29-27 111 | 26 0 | 25-24 00 | 23-22 opc=01 | 21 1 | 20-16 Rm | 15-13 option | 12 S | 11-10 10 | Rn | Rt
  -- Restriction: option = 011 (LSL; an X index).
  { id := "LDR_32_ldst_regoff", mask := 0xFFE0EC00, value := 0xB8606800,
    build := fun w => .ldrW (fRm w) (w.getLsbD 12) (fRn w) (fRd w) },
  -- as LDR_32_ldst_regoff with 23-22 opc=00. Restriction: option = 011.
  { id := "STR_32_ldst_regoff", mask := 0xFFE0EC00, value := 0xB8206800,
    build := fun w => .strW (fRm w) (w.getLsbD 12) (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 op=0 | 28-21 01110000 | 20-16 imm5 | 15 0 | 14-11 imm4=0001 | 10 1 | 9-5 Rn | 4-0 Rd
  -- Restriction: Q = 1 and imm5 = x0100 (32-bit elements; Arm ignores imm5's top bit here).
  { id := "DUP_asimdins_DR_r", mask := 0xFFEFFC00, value := 0x4E040C00,
    build := fun w => .dup4s (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 op | 28-19 0111100000 | 18-16 abc | 15-12 cmode | 11 o2=0 | 10 1 | 9-5 defgh | 4-0 Rd
  -- Restriction: Q = 1. The encoding itself has op = 0 and cmode = 0xx0 (32-bit shifted immediate).
  { id := "MOVI_asimdimm_L_sl", mask := 0xFFF89C00, value := 0x4F000400,
    build := fun w => .movi4s (w.extractLsb' 13 2) (w.extractLsb' 16 3 ++ w.extractLsb' 5 5) (fRd w) },
  -- 31 0 | 30 Q=1 | 29 op=0 | 28-21 01110000 | 20-16 imm5 | 15 0 | 14-11 imm4=0011 | 10 1 | 9-5 Rn | 4-0 Rd
  -- Restriction: imm5 = xx100 (a 32-bit element; index = imm5[4:3]).
  { id := "INS_asimdins_IR_r", mask := 0xFFE7FC00, value := 0x4E041C00,
    build := fun w => .insS (w.extractLsb' 19 2) (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 U=0 | 28-24 01110 | 23-22 size=10 | 21 1 | 20-16 Rm | 15-11 00011 | 10 1 | 9-5 Rn | 4-0 Rd
  -- Restriction for ORR, AND and BIC: Q = 1.
  { id := "ORR_asimdsame_only", mask := 0xFFE0FC00, value := 0x4EA01C00,
    build := fun w => .orrV (fRm w) (fRn w) (fRd w) },
  -- as ORR_asimdsame_only with 23-22 size=00
  { id := "AND_asimdsame_only", mask := 0xFFE0FC00, value := 0x4E201C00,
    build := fun w => .andV (fRm w) (fRn w) (fRd w) },
  -- as ORR_asimdsame_only with 23-22 size=01
  { id := "BIC_asimdsame_only", mask := 0xFFE0FC00, value := 0x4E601C00,
    build := fun w => .bicV (fRm w) (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29-23 0011001 | 22 L=1 | 21 0 | 20-16 Rm=11111 | 15-12 opcode=01x1 | 11-10 size | 9-5 Rn | 4-0 Rt
  -- (with the class's opcode = xx1x that is opcode 0111: one register)
  -- Restriction: Q = 1 and size = 10 (.4S). The post-index immediate is then 16.
  { id := "LD1_asisdlsep_I1_i1", mask := 0xFFFFFC00, value := 0x4CDF7800,
    build := fun w => .ld1Post4s (fRn w) (fRd w) },
  -- as LD1_asisdlsep_I1_i1 with 22 L=0. Same restriction.
  { id := "ST1_asisdlsep_I1_i1", mask := 0xFFFFFC00, value := 0x4C9F7800,
    build := fun w => .st1Post4s (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 U=0 | 28-24 01110 | 23-22 size | 21-17 10000 | 16-13 0100 | 12 op=1 | 11-10 10 | Rn | Rd
  -- Restriction for the seven lane-wise instructions below: Q = 1 and size = 10 (.4S).
  { id := "CMEQ_asimdmisc_Z", mask := 0xFFFFFC00, value := 0x4EA09800,
    build := fun w => .cmeqZ4s (fRn w) (fRd w) },
  -- as CMEQ_asimdmisc_Z with 29 U=1, 12 op=0
  { id := "CMGE_asimdmisc_Z", mask := 0xFFFFFC00, value := 0x6EA08800,
    build := fun w => .cmgeZ4s (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 U=1 | 28-24 01110 | 23-22 size | 21 1 | 20-16 Rm | 15-11 10001 | 10 1 | 9-5 Rn | 4-0 Rd
  { id := "CMEQ_asimdsame_only", mask := 0xFFE0FC00, value := 0x6EA08C00,
    build := fun w => .cmeq4s (fRm w) (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 U=0 | 28-24 01110 | 23-22 size | 21 1 | 20-16 Rm | 15-12 0011 | 11 eq=1 | 10 1 | Rn | Rd
  { id := "CMGE_asimdsame_only", mask := 0xFFE0FC00, value := 0x4EA03C00,
    build := fun w => .cmge4s (fRm w) (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 U=1 | 28-24 01110 | 23-22 size | 21 1 | 20-16 Rm | 15-11 10000 | 10 1 | 9-5 Rn | 4-0 Rd
  { id := "SUB_asimdsame_only", mask := 0xFFE0FC00, value := 0x6EA08400,
    build := fun w => .sub4s (fRm w) (fRn w) (fRd w) },
  -- as SUB_asimdsame_only with 29 U=0
  { id := "ADD_asimdsame_only", mask := 0xFFE0FC00, value := 0x4EA08400,
    build := fun w => .add4s (fRm w) (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 U=0 | 28-24 01110 | 23-22 size | 21-17 10000 | 16-12 01011 | 11-10 10 | 9-5 Rn | 4-0 Rd
  { id := "ABS_asimdmisc_R", mask := 0xFFFFFC00, value := 0x4EA0B800,
    build := fun w => .abs4s (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29 U=1 | 28-24 01110 | 23 0 | 22 sz | 21 1 | 20-16 Rm | 15-11 11011 | 10 1 | 9-5 Rn | 4-0 Rd
  -- Restriction: Q = 1 and sz = 0 (.4S, single precision).
  { id := "FMUL_asimdsame_only", mask := 0xFFE0FC00, value := 0x6E20DC00,
    build := fun w => .fmul4s (fRm w) (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29-23 0011000 | 22 L=1 | 21-16 000000 | 15-12 opcode=0010 | 11-10 size | 9-5 Rn | 4-0 Rt
  -- (opcode 0010: four registers.) Restriction for the three below: Q = 1 and size = 10 (.4S).
  { id := "LD1_asisdlse_R4_4v", mask := 0xFFFFFC00, value := 0x4C402800,
    build := fun w => .ld1Four4s (fRn w) (fRd w) },
  -- 31 0 | 30 Q | 29-23 0011001 | 22 L=1 | 21 0 | 20-16 Rm=11111 | 15-12 opcode=0010 | 11-10 size | Rn | Rt
  -- The post-index immediate is then 64.
  { id := "LD1_asisdlsep_I4_i4", mask := 0xFFFFFC00, value := 0x4CDF2800,
    build := fun w => .ld1FourPost4s (fRn w) (fRd w) },
  -- as LD1_asisdlsep_I4_i4 with 22 L=0
  { id := "ST1_asisdlsep_I4_i4", mask := 0xFFFFFC00, value := 0x4C9F2800,
    build := fun w => .st1FourPost4s (fRn w) (fRd w) },
  -- 31 op=0 | 30-29 immlo | 28-24 10000 | 23-5 immhi | 4-0 Rd
  { id := "ADR_only_pcreladdr", mask := 0x9F000000, value := 0x10000000,
    build := fun w => .adr (w.extractLsb' 29 2) (w.extractLsb' 5 19) (fRd w) },
  -- 31 sf=1 | 30 0 | 29 S=0 | 28-21 11010110 | 20-16 Rm | 15-11 00001 | 10 o1=0 | 9-5 Rn | 4-0 Rd
  { id := "UDIV_64_dp_2src", mask := 0xFFE0FC00, value := 0x9AC00800,
    build := fun w => .udiv (fRm w) (fRn w) (fRd w) },
  -- as MADD_64A_dp_3src with 15 o0=1
  { id := "MSUB_64A_dp_3src", mask := 0xFFE08000, value := 0x9B008000,
    build := fun w => .msub (fRm w) (w.extractLsb' 10 5) (fRn w) (fRd w) },
  -- 31-30 size=00 | 29-27 111 | 26 0 | 25-24 00 | 23-22 opc=01 | 21 1 | 20-16 Rm | 15-13 option=011 | 12 S | 11-10 10 | Rn | Rt
  -- (the shifted-register encoding: an X index.) Restriction: S = 0, the form written without a shift amount.
  -- Arm's shift is 0 whatever S is.
  { id := "LDRB_32BL_ldst_regoff", mask := 0xFFE0FC00, value := 0x38606800,
    build := fun w => .ldrb (fRm w) (fRn w) (fRd w) },
  -- as LDRB_32BL_ldst_regoff with 23-22 opc=00. Same restriction.
  { id := "STRB_32BL_ldst_regoff", mask := 0xFFE0FC00, value := 0x38206800,
    build := fun w => .strb (fRm w) (fRn w) (fRd w) }
]

def decodeWith : List Enc → BitVec 32 → Inst
  | [], w => .unsupported w
  | e :: es, w => if w &&& e.mask = e.value then e.build w else decodeWith es w

def decode (w : BitVec 32) : Inst :=
  decodeWith encodings w

end IlkLean.A64
