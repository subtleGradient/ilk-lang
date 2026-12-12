#!/usr/bin/env python3
"""Check the Lean decoder's table (test/encodings.txt) against Arm's machine-readable A64 instruction set.

    python3 -I ilk/lean/test/a64_encodings.py XML_DIR        (stdlib only; light)

XML_DIR is the unpacked "A64 ISA XML" release from developer.arm.com (Exploration Tools), e.g.
ISA_A64_xml_A_profile-2026-09/. Arm's licence does not let the repository carry it, so this check runs where
the release has been downloaded; the release it last passed on is recorded in the task's Evidence.

For each row `ID MASK VALUE` of encodings.txt (the decoder's table, printed by `run.sh table`; A64Bias.lean
fails if the file is stale), it finds Arm's encoding ID and the bits Arm fixes for it (the instruction class
diagram, then the encoding's own boxes), and requires:
  - the decoder fixes every bit Arm fixes, to the same value;
  - the bits the decoder fixes beyond Arm's are exactly the restriction RESTRICT lists for that ID (bias uses one
    extend or shift kind, one vector arrangement), with exactly that value.
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

# ID -> (file, extra mask, extra value, what the restriction means)
RESTRICT = {
    "ADD_64_addsub_imm": ("add_addsub_imm", 0, 0, ""),
    "SUBS_32S_addsub_imm": ("subs_addsub_imm", 0, 0, ""),
    "UBFM_64M_bitfield": ("ubfm", 0, 0, ""),
    "AND_64_log_imm": ("and_log_imm", 0, 0, ""),
    "ADD_64_addsub_ext": ("add_addsub_ext", 0x0000E000, 0x00006000, "option = 011 (UXTX)"),
    "SUB_64_addsub_ext": ("sub_addsub_ext", 0x0000E000, 0x00006000, "option = 011 (UXTX)"),
    "ADD_64_addsub_shift": ("add_addsub_shift", 0x00C00000, 0, "shift = 00 (LSL)"),
    "SUBS_64_addsub_shift": ("subs_addsub_shift", 0x00C00000, 0, "shift = 00 (LSL)"),
    "ORR_64_log_shift": ("orr_log_shift", 0x00C00000, 0, "shift = 00 (LSL)"),
    "MOVZ_32_movewide": ("movz", 0, 0, ""),
    "MOVZ_64_movewide": ("movz", 0, 0, ""),
    "MOVN_32_movewide": ("movn", 0, 0, ""),
    "MADD_64A_dp_3src": ("madd", 0, 0, ""),
    "CSINV_32_condsel": ("csinv", 0, 0, ""),
    "B_only_condbranch": ("b_cond", 0, 0, ""),
    "B_only_branch_imm": ("b_uncond", 0, 0, ""),
    "RET_64R_branch_reg": ("ret", 0, 0, ""),
    "LDR_32_ldst_regoff": ("ldr_reg_gen", 0x0000E000, 0x00006000, "option = 011 (LSL)"),
    "STR_32_ldst_regoff": ("str_reg_gen", 0x0000E000, 0x00006000, "option = 011 (LSL)"),
    "DUP_asimdins_DR_r": ("dup_advsimd_gen", 0x400F0000, 0x40040000, "Q = 1, imm5 = x0100 (.4S)"),
    "MOVI_asimdimm_L_sl": ("movi_advsimd", 0x40000000, 0x40000000, "Q = 1"),
    "INS_asimdins_IR_r": ("ins_advsimd_gen", 0x00070000, 0x00040000, "imm5 = xx100 (a 32-bit element)"),
    "ORR_asimdsame_only": ("orr_advsimd_reg", 0x40000000, 0x40000000, "Q = 1"),
    "AND_asimdsame_only": ("and_advsimd", 0x40000000, 0x40000000, "Q = 1"),
    "BIC_asimdsame_only": ("bic_advsimd_reg", 0x40000000, 0x40000000, "Q = 1"),
    "LD1_asisdlsep_I1_i1": ("ld1_advsimd_mult", 0x40000C00, 0x40000800, "Q = 1, size = 10 (.4S)"),
    "ST1_asisdlsep_I1_i1": ("st1_advsimd_mult", 0x40000C00, 0x40000800, "Q = 1, size = 10 (.4S)"),
    "CMEQ_asimdmisc_Z": ("cmeq_advsimd_zero", 0x40C00000, 0x40800000, "Q = 1, size = 10 (.4S)"),
    "CMGE_asimdmisc_Z": ("cmge_advsimd_zero", 0x40C00000, 0x40800000, "Q = 1, size = 10 (.4S)"),
    "CMEQ_asimdsame_only": ("cmeq_advsimd_reg", 0x40C00000, 0x40800000, "Q = 1, size = 10 (.4S)"),
    "CMGE_asimdsame_only": ("cmge_advsimd_reg", 0x40C00000, 0x40800000, "Q = 1, size = 10 (.4S)"),
    "SUB_asimdsame_only": ("sub_advsimd", 0x40C00000, 0x40800000, "Q = 1, size = 10 (.4S)"),
    "ADD_asimdsame_only": ("add_advsimd", 0x40C00000, 0x40800000, "Q = 1, size = 10 (.4S)"),
    "ABS_asimdmisc_R": ("abs_advsimd", 0x40C00000, 0x40800000, "Q = 1, size = 10 (.4S)"),
    "FMUL_asimdsame_only": ("fmul_advsimd_vec", 0x40400000, 0x40000000, "Q = 1, sz = 0 (.4S)"),
    "LD1_asisdlse_R4_4v": ("ld1_advsimd_mult", 0x40000C00, 0x40000800, "Q = 1, size = 10 (.4S)"),
    "LD1_asisdlsep_I4_i4": ("ld1_advsimd_mult", 0x40000C00, 0x40000800, "Q = 1, size = 10 (.4S)"),
    "ST1_asisdlsep_I4_i4": ("st1_advsimd_mult", 0x40000C00, 0x40000800, "Q = 1, size = 10 (.4S)"),
    "ADR_only_pcreladdr": ("adr", 0, 0, ""),
    "UDIV_64_dp_2src": ("udiv", 0, 0, ""),
    "MSUB_64A_dp_3src": ("msub", 0, 0, ""),
    "LDRB_32BL_ldst_regoff": ("ldrb_reg", 0x00001000, 0, "S = 0 (no shift amount written)"),
    "STRB_32BL_ldst_regoff": ("strb_reg", 0x00001000, 0, "S = 0 (no shift amount written)"),
}


def fixed(boxes, mask=0, value=0):
    """Fold a diagram's boxes into (mask, value): a cell holding 0 or 1 fixes its bit; anything else leaves it."""
    for box in boxes:
        bit = int(box.get("hibit"))
        for c in box.findall("c"):
            text, span = (c.text or "").strip(), int(c.get("colspan", "1"))
            if span == 1 and text in ("0", "1"):
                mask |= 1 << bit
                value = value & ~(1 << bit) | int(text) << bit
            elif text not in ("", "x") and not (span == 1 and text in ("0", "1")):
                raise SystemExit(f"a64_encodings: a diagram cell `{text}` this check does not read")
            bit -= span
    return mask, value


def arm_bits(xml_dir: Path, file: str, enc_id: str):
    root = ET.parse(xml_dir / f"{file}.xml").getroot()
    for iclass in root.iter("iclass"):
        for enc in iclass.iter("encoding"):
            if enc.get("name") == enc_id:
                mask, value = fixed(iclass.find("regdiagram").findall("box"))
                return fixed(enc.findall("box"), mask, value)
    raise SystemExit(f"a64_encodings: no encoding {enc_id} in {file}.xml")


def main(argv) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    xml_dir = Path(argv[1])
    rows = [ln.split() for ln in (Path(__file__).resolve().parent / "encodings.txt").read_text().splitlines() if ln]
    bad = 0
    if sorted(r[0] for r in rows) != sorted(RESTRICT):
        print("FAIL the table's ids are not the ids this check knows")
        bad += 1
    for enc_id, mask, value in rows:
        mask, value = int(mask, 16), int(value, 16)
        file, xmask, xvalue, what = RESTRICT[enc_id]
        amask, avalue = arm_bits(xml_dir, file, enc_id)
        errs = []
        if mask & amask != amask or value & amask != avalue:
            errs.append(f"Arm fixes {amask:08x}={avalue:08x}")
        if mask & ~amask != xmask or value & ~amask != xvalue:
            errs.append(f"beyond Arm's bits it fixes {mask & ~amask:08x}={value & ~amask:08x}, expected {xmask:08x}={xvalue:08x}")
        bad += bool(errs)
        print(f"{'FAIL' if errs else 'ok  '} {enc_id:22s} {file + '.xml':22s} mask {mask:08x} value {value:08x}"
              + (f"  restricted: {what}" if what else "") + ("  " + "; ".join(errs) if errs else ""))
    print(f"{'FAIL' if bad else 'PASS'} {len(rows)} encodings against {xml_dir.name}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
