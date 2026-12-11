-- Single-precision floating-point arithmetic as Arm defines it, in integers. Definitions only; core Lean only.
--
-- Source: the shared pseudocode of the Arm A64 Instruction Set Architecture, release 2026-09
-- (ISA_A64_xml_A_profile-2026-09, shared_pseudocode.xml): FPMul, FPUnpack (FPUnpackBase), FPProcessNaNs,
-- FPProcessNaN, FPDefaultNaN, FPInfinity, FPZero, FPRound (FPRoundBase), FPBits and NormalizeReal. Each
-- definition below quotes the lines of Arm's text it stands for, so it can be checked against them one by one.
--
-- Narrowed to N = 32 and FPCR = 0 (Sem.lean makes any other FPCR a fault). FPCR = 0 fixes:
--   RMode = 00   round to nearest, ties to even (FPRounding_TIEEVEN);
--   FZ = 0, FIZ = 0   a denormal operand is not read as zero, and a tiny result is not flushed to zero;
--   DN = 0   a NaN operand is passed on with its payload, not replaced by the default NaN;
--   AH = 0, NEP = 0   none of FEAT_AFP's alternative behaviour (`altfp` is FALSE throughout);
--   IOE, DZE, OFE, UFE, IXE, IDE = 0   no trapped exception: FPProcessException only sets a flag in FPSR.
-- FPSR is not modelled: the cumulative flags an operation sets (IOC, OFC, UFC, IXC, IDC) are not computed,
-- and FPProcessDenorms does nothing else. No instruction of the model reads FPSR.
--
-- Arm computes with `real`. Every real that occurs here is mant × 2^exp for integers mant and exp, and is
-- held as that pair; a sign is carried beside it.
namespace IlkLean.A64

-- exp32 = fpval[30:23] and frac32 = fpval[22:0] (FPUnpackBase, N = 32, not BFloat16), as numbers.
def fpExp (w : BitVec 32) : Nat := (w.extractLsb' 23 8).toNat
def fpFrac (w : BitVec 32) : Nat := (w.extractLsb' 0 23).toNat

-- sign :: exp :: frac, a result's three fields put together.
def fpPack (sign : Bool) (exp frac : Nat) : BitVec 32 :=
  BitVec.ofBool sign ++ BitVec.ofNat 8 exp ++ BitVec.ofNat 23 frac

-- FPUnpackBase, the type of an operand (with fz and fiz FALSE):
--   if IsZero(exp32) then (if IsZero(frac32) then FPType_Zero else FPType_Denormal)
--   elsif IsOnes(exp32) then
--     (if IsZero(frac32) then FPType_Infinity else if frac32[22] == '1' then FPType_QNaN else FPType_SNaN)
--   else FPType_Nonzero
def fpIsZero (w : BitVec 32) : Bool := fpExp w == 0 && fpFrac w == 0
def fpIsInf (w : BitVec 32) : Bool := fpExp w == 255 && fpFrac w == 0
def fpIsNaN (w : BitVec 32) : Bool := fpExp w == 255 && fpFrac w != 0
def fpIsSNaN (w : BitVec 32) : Bool := fpIsNaN w && !w.getLsbD 22

-- FPUnpackBase, the magnitude of a Denormal or Nonzero operand, as fpMant × 2^fpScale:
--   Denormal: value = 2.0^-126 * (Real(UInt(frac32)) * 2.0^-23)                     = frac32 × 2^-149
--   Nonzero:  value = 2.0^(UInt(exp32)-127) * (1.0 + Real(UInt(frac32)) * 2.0^-23)  = (2^23 + frac32) × 2^(exp32 - 150)
def fpMant (w : BitVec 32) : Nat := if fpExp w = 0 then fpFrac w else 2 ^ 23 + fpFrac w
def fpScale (w : BitVec 32) : Int := if fpExp w = 0 then -149 else Int.ofNat (fpExp w) - 150

-- FPRound{32}(op, fpcr) for op = ± mant × 2^exp with mant > 0: FPRoundBase with rounding = FPRounding_TIEEVEN,
-- isbfloat16 = FALSE and satoflo = FALSE. FPBits gives F = 23 and minimum_exp = -126, and E = 8.
-- Kept apart from the multiply: add, subtract and fused multiply-add end in this same step.
def fpRound32 (sign : Bool) (mant : Nat) (exp : Int) : BitVec 32 :=
  -- (mantissa, exponent) = NormalizeReal(mantissa):  exponent = ILog2(|op|), and 1 ≤ mantissa < 2
  let exponent : Int := Int.ofNat mant.log2 + exp
  -- biased_exp = Max((exponent - minimum_exp) + 1, 0)
  let biasedExp : Nat := (exponent + 127).toNat
  -- if biased_exp == 0 then mantissa = mantissa / 2.0^(minimum_exp - exponent)
  -- After that line mantissa × 2^F = |op| / 2^ulp, where ulp is the exponent of the result's last place:
  -- exponent - F for a normal result, minimum_exp - F for a denormal one.
  let ulp : Int := (if biasedExp = 0 then -126 else exponent) - 23
  -- int_mant = RoundDown(mantissa * 2.0^F);  error = mantissa * 2.0^F - Real(int_mant)
  -- |op| / 2^ulp = mant × 2^(exp - ulp). `below` is how many binary places of mant lie under the last place
  -- (none when exp ≥ ulp); int_mant is mant without them, and error = rest / 2^below.
  let below : Nat := (ulp - exp).toNat
  let intMant : Nat := (mant <<< (exp - ulp).toNat) >>> below
  let rest : Nat := mant % 2 ^ below
  -- when FPRounding_TIEEVEN => round_up = (error > 0.5 || (error == 0.5 && int_mant[0] == '1'))
  let roundUp : Bool := decide (2 * rest > 2 ^ below) || (decide (2 * rest = 2 ^ below) && intMant % 2 == 1)
  -- if round_up then
  --     int_mant = int_mant + 1;
  --     if int_mant == 2^F then biased_exp = 1; end;              (rounded up from denormalized to normalized)
  --     if int_mant == 2^(F+1) then biased_exp = biased_exp + 1; int_mant = int_mant DIV 2; end;
  let intMant1 : Nat := if roundUp then intMant + 1 else intMant
  let biasedExp1 : Nat := if roundUp && intMant1 == 2 ^ 23 then 1 else biasedExp
  let biasedExp2 : Nat := if roundUp && intMant1 == 2 ^ 24 then biasedExp1 + 1 else biasedExp1
  let intMant2 : Nat := if roundUp && intMant1 == 2 ^ 24 then intMant1 / 2 else intMant1
  -- if biased_exp >= 2^E - 1 then result = FPInfinity(sign)       (overflow_to_inf = !satoflo = TRUE)
  -- else result = sign :: biased_exp[E-1:0] :: int_mant[F-1:0]
  if biasedExp2 ≥ 255 then fpPack sign 255 0 else fpPack sign biasedExp2 intMant2

-- FPMul{32}(op1, op2, fpcr).
def fpMul32 (op1 op2 : BitVec 32) : BitVec 32 :=
  let sign : Bool := op1.msb != op2.msb                                          -- sign1 XOR sign2
  -- FPProcessNaNs, in its order: type1 == SNaN, type2 == SNaN, type1 == QNaN, type2 == QNaN.
  -- FPProcessNaN: result = op; if fptype == FPType_SNaN then result[22] = '1'.
  if fpIsSNaN op1 then op1 ||| 0x00400000
  else if fpIsSNaN op2 then op2 ||| 0x00400000
  else if fpIsNaN op1 then op1
  else if fpIsNaN op2 then op2
  -- if (inf1 && zero2) || (zero1 && inf2) then result = FPDefaultNaN()         ('0' :: Ones{8} :: '1' :: Zeros{22})
  else if (fpIsInf op1 && fpIsZero op2) || (fpIsZero op1 && fpIsInf op2) then 0x7FC00000
  -- elsif inf1 || inf2 then result = FPInfinity(sign1 XOR sign2)
  else if fpIsInf op1 || fpIsInf op2 then fpPack sign 255 0
  -- elsif zero1 || zero2 then result = FPZero(sign1 XOR sign2)
  else if fpIsZero op1 || fpIsZero op2 then fpPack sign 0 0
  -- else result = FPRound(value1*value2, fpcr)        (both are non-zero, so the product's sign is `sign`)
  else fpRound32 sign (fpMant op1 * fpMant op2) (fpScale op1 + fpScale op2)

end IlkLean.A64
