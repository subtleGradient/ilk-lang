from pathlib import Path
import sys
sys.path[:0] = ['ilk', 'ilk/mc', 'ilk/lean/test']
import mclist, a64_insts
ws = list(mclist.words_of(Path('proto/tick.ilk/impl/aarch64/parse.ilk.a64.htm')))
code, tbl = ws[:69], ws[69:]
src = """ldr w4, [x0, xzr]|and x5, x4, #0xff|ubfx x6, x4, #8, #8|lsr x7, x4, #16|adr x9, L15|mov x10, #0|L1: cmp x10, x3|b.cs L12|ldrb w11, [x2, x10]|add x10, x10, #1|cmp w6, #4|b.ne L2|cmp w5, #16|b.ne L1|mov x6, #5|b L1|L2: cmp w6, #5|b.eq L1|cmp w7, #4, lsl #12|b.cs L1|cmp w5, #16|b.cs L3|ldrb w12, [x9, x5]|cmp x12, x11|b.ne L4|add x5, x5, #1|b L5|L3: b.eq L5|L4: mov x5, #17|L5: cmp w11, #13|b.ne L7|cmp w6, #2|b.eq L6|mov x6, #1|b L11|L6: mov x6, #3|b L11|L7: cmp w11, #10|b.ne L8|cmp w6, #1|b.eq L9|cmp w6, #3|b.eq L10|L8: mov x6, #0|b L11|L9: mov x6, #2|b L11|L10: mov x6, #4|L11: add x7, x7, #1|b L1|L12: orr x4, x5, x6, lsl #8|orr x4, x4, x7, lsl #16|str w4, [x0, xzr]|mov x8, #3|cmp w6, #5|b.eq L14|cmp w6, #4|b.ne L13|mov x8, #1|cmp w5, #16|b.eq L14|mov x8, #2|b L14|L13: mov x8, #2|cmp w7, #4, lsl #12|b.cs L14|mov x8, #0|L14: str w8, [x1, xzr]|ret""".split("|")
assert len(src) == 69
insts = "\n".join(f"  {(a64_insts.decode(w) + (',' if i < 68 else '')):44s}-- {i:2d}  {src[i]}" for i, w in enumerate(code))
bs = b"".join(w.to_bytes(4, "little") for w in tbl)
assert bs == b"GET / HTTP/1.1\r\n"
rl = "\n".join("  " + " ".join(f"| {i} => 0x{bs[i]:02x}#8" for i in range(r, r + 8)) for r in range(0, 16, 8))

RULES = """runs_rules, stepAt, stepInst, instAt_code, insts, hpc, getX_set, sp_set, pc_set, nzcv_set,
    getXSP_eq, setXSP_eq, setW_eq, getX_31, spMisaligned_eq, allowAll_eq, sub_flags32, cond_eq_mk, cond_ne_mk, cond_cs_mk,
    cmp_cs, cmp_ne, zext8_inj, addWithCarry_sub32, BitVec.add_assoc, BitVec.reduceAdd, BitVec.reduceEq, BitVec.reduceToNat,
    BitVec.reduceSetWidth, BitVec.reduceAppend, BitVec.reduceSignExtend, BitVec.shiftLeft_zero, BitVec.zero_or,
    Nat.reducePow, Nat.reduceMod, Nat.reduceDiv, Nat.reduceMul, ↓reduceIte, List.getElem?_cons_succ,
    List.getElem?_cons_zero, Bool.false_eq_true, Bool.true_eq_false, decide_false, decide_true, decide_eq_true_eq,
    decide_eq_false_iff_not, Bool.false_and, eq_self, event_rules, true_and, and_true, and_self, mem_set,
    not_true_eq_false, not_false_eq_true, getW_eq, getWSP_eq, setWidth_32_64_32, BitVec.reduceHShiftLeft,
    BitVec.or_self, Nat.reduceAdd, Nat.reduceEqDiff, Nat.reduceLeDiff,
    exec_ldrW, exec_andImm, exec_ubfm, exec_adr, exec_movz, exec_subsShift, exec_bCond, exec_ldrb, exec_addImm,
    exec_subsImmW, exec_b, exec_orrShift, exec_strW, exec_ret"""
TONAT = """BitVec.toNat_add, BitVec.toNat_setWidth, BitVec.toNat_ofNat, BitVec.reduceToNat, Nat.reducePow, Nat.reduceMod"""
G = "(frameEvent sp (okAccess stA vA buf len tbl))"
IMPL = "{base ra : BitVec 64} {m₀ : Mem} {stA vA buf len tbl sp i k h n : Nat} {bb : BitVec 8} {s : State}"
LOOPARGS = "base ra stA vA buf len tbl sp m₀"
ACC = {"st_load": "Or.inl ⟨rfl, ?_, ?_⟩", "buf": "Or.inr (Or.inl ⟨rfl, ?_, ?_⟩)", "tbl": "Or.inr (Or.inr (Or.inl ⟨rfl, ?_, ?_⟩))",
       "st_store": "Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, ?_, ?_⟩)))", "v": "Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, ?_, ?_⟩)))"}
DESTR = {
  "Loop": "⟨hf, hst, hpc, h10, hil⟩", "K": "⟨hf, hst, hpc, h10, hil, h11⟩", "H": "⟨hf, hst, hpc, h10, hil, h11⟩", "N": "⟨hf, hst, hpc, h10, hil⟩",
}
FACTS = """  have c5e := w32_eq 16 h5 (by omega) (by omega)
  have c5l := w32_le 16 h5 (by omega)
  have c61 := w32_eq 1 h6 (by omega) (by omega)
  have c62 := w32_eq 2 h6 (by omega) (by omega)
  have c63 := w32_eq 3 h6 (by omega) (by omega)
  have c64 := w32_eq 4 h6 (by omega) (by omega)
  have c65 := w32_eq 5 h6 (by omega) (by omega)
  have c7 := w32_le 16384 h7 (by omega)
"""
CF = "c5e, c5l, c61, c62, c63, c64, c65, c7"

def block(name, comment, kind, hyps, n, post, acc=None, pre="", facts="", tail_extra="", bb=True, qs=""):
    """One straight-line block from an invariant of `kind`."""
    use = [h.split(":")[0].strip(" (") for h in hyps]
    hy = " ".join(hyps)
    cb = "  have cb13 := b8_eq bb 13 (by omega)\n  have cb10 := b8_eq bb 10 (by omega)\n" if bb else ""
    cbs = ", cb13, cb10" if bb else ""
    h11 = ", h11" if kind in ("K", "H") else ""
    T2 = f"(first | omega | (simp only [{TONAT}, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30, and_true, true_and{tail_extra}] <;> and_intros <;> omega))"
    TAIL = (f"  refine ⟨{ACC[acc]}, ?_⟩ <;> and_intros <;>\n    {T2}" if acc else f"  <;> and_intros <;>\n    {T2}")
    impl = IMPL if (bb or kind != "N") else IMPL.replace(" {bb : BitVec 8}", "")
    TAIL0 = ("\n" + TAIL) if acc else ("\n  " + TAIL.strip())
    return f'''
-- {comment}
theorem {name} {impl} {qs}
    (ha : At{kind} {LOOPARGS} i k h n{' bb' if kind in ('K', 'H') else ''} s) {hy} :
    Runs (codeAt base) {G} {n} s ({post}) := by
  have {DESTR[kind]} := ha
  have ⟨hm, h0, h1, h2, h3, h9, hsp, h30⟩ := hf
  have ⟨h5, h6, h7, hk8, hh8, hn16⟩ := hst
{FACTS}{cb}{pre}  simp only [{RULES},
    {CF}{cbs}, hm, h0, h1, h2, h3, h5, h6, h7, h9, h10, hsp, h30{h11}{', ' + ', '.join(use) if use else ''}{facts},
    AtLoop, AtK, AtH, AtN, Args, St]{TAIL0}
'''

E2 = """  have e2 : s.getX 2#5 + s.getX 10#5 = BitVec.ofNat 64 (buf + i) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h2, h10]
    omega)
  have hlen : ¬ (len ≤ i) := by omega
"""
HEADQ = "(qb : buf + len ≤ 2 ^ 64) (hi : i < len) (hbb : m₀ (BitVec.ofNat 64 (buf + i)) = bb)"
E9 = """  have e9 : s.getX 9#5 + s.getX 5#5 = BitVec.ofNat 64 (tbl + k) := eq_ofNat_of_toNat (by
    simp only [BitVec.toNat_add, h9, h5]
    omega)
  have hnl : ¬ (16 ≤ k) := by omega
"""
blocks = []
B = blocks.append
# ---- head
B("/-! ## One byte: the head of the loop (words 6–19) -/\n")
B(block("head_h4_ne", "The request has ended (h = 4) and will not be served (k ≠ 16): the byte changes nothing. Words 6–13.", "Loop",
        ["(hh : h = 4)", "(hk : ¬ k = 16)"], 8, f"AtLoop {LOOPARGS} (i + 1) k h n", acc="buf", pre=E2, facts=", e2, hbb, hlen", qs=HEADQ))
B(block("head_h4_16", "The request has ended and will be served (h = 4, k = 16): a byte after it marks h = 5. Words 6–15.", "Loop",
        ["(hh : h = 4)", "(hk : k = 16)"], 10, f"AtLoop {LOOPARGS} (i + 1) k 5 n", acc="buf", pre=E2, facts=", e2, hbb, hlen", qs=HEADQ))
B(block("head_h5", "Already marked (h = 5): nothing changes. Words 6–11, 16–17.", "Loop",
        ["(hh4 : ¬ h = 4)", "(hh : h = 5)"], 8, f"AtLoop {LOOPARGS} (i + 1) k h n", acc="buf", pre=E2, facts=", e2, hbb, hlen", qs=HEADQ))
B(block("head_full", "The limit is reached (R ≤ n): nothing changes. Words 6–11, 16–19.", "Loop",
        ["(hh4 : ¬ h = 4)", "(hh5 : ¬ h = 5)", "(hn : 16384 ≤ n)"], 10, f"AtLoop {LOOPARGS} (i + 1) k h n", acc="buf", pre=E2, facts=", e2, hbb, hlen", qs=HEADQ))
B(block("head_act", "Otherwise the byte counts: on to the request-line match, with the byte in x11. Words 6–11, 16–19.", "Loop",
        ["(hh4 : ¬ h = 4)", "(hh5 : ¬ h = 5)", "(hn : ¬ (16384 ≤ n))"], 10, f"AtK {LOOPARGS} i k h n bb", acc="buf", pre=E2, facts=", e2, hbb, hlen", qs=HEADQ))
# ---- K
B("/-! ## The request line: k (words 20–28) -/\n")
KQ = "(qt : tbl + 16 ≤ 2 ^ 64) (ht : m₀ (BitVec.ofNat 64 (tbl + k)) = rl k)"
B(block("k_match", "k < 16 and the byte is the request line's next one: k + 1. Words 20–26.", "K",
        ["(hk : k < 16)", "(hmt : rl k = bb)"], 7, f"AtH {LOOPARGS} i (k + 1) h n bb", acc="tbl", pre=E9, facts=", e9, ht, hnl", qs=KQ))
B(block("k_miss", "k < 16 and the byte differs: 17. Words 20–24, 28.", "K",
        ["(hk : k < 16)", "(hmt : ¬ rl k = bb)"], 6, f"AtH {LOOPARGS} i 17 h n bb", acc="tbl", pre=E9, facts=", e9, ht, hnl", qs=KQ))
B(block("k_16", "k = 16 stays 16. Words 20–21, 27.", "K",
        ["(hk : k = 16)"], 3, f"AtH {LOOPARGS} i k h n bb"))
B(block("k_gt", "k > 16 becomes 17. Words 20–21, 27–28.", "K",
        ["(hk : 16 ≤ k)", "(hk' : ¬ k = 16)"], 4, f"AtH {LOOPARGS} i 17 h n bb"))
# ---- H
B("/-! ## The line endings: h (words 29–47) -/\n")
B(block("h_cr2", "CR at the start of a line (h = 2): 3. Words 29–32, 35–36.", "H", ["(hb : bb = 13#8)", "(hh : h = 2)"], 6, f"AtN {LOOPARGS} i k 3 n"))
B(block("h_cr", "CR elsewhere: 1. Words 29–34.", "H", ["(hb : bb = 13#8)", "(hh : ¬ h = 2)"], 6, f"AtN {LOOPARGS} i k 1 n"))
B(block("h_lf1", "LF after CR (h = 1): 2. Words 29–30, 37–40, 45–46.", "H", ["(hb : ¬ bb = 13#8)", "(hl : bb = 10#8)", "(hh : h = 1)"], 8, f"AtN {LOOPARGS} i k 2 n"))
B(block("h_lf3", "LF after CR at the start of a line (h = 3): 4, the empty line. Words 29–30, 37–42, 47.", "H",
        ["(hb : ¬ bb = 13#8)", "(hl : bb = 10#8)", "(hh1 : ¬ h = 1)", "(hh : h = 3)"], 9, f"AtN {LOOPARGS} i k 4 n"))
B(block("h_lf0", "A bare LF: 0. Words 29–30, 37–44.", "H",
        ["(hb : ¬ bb = 13#8)", "(hl : bb = 10#8)", "(hh1 : ¬ h = 1)", "(hh3 : ¬ h = 3)"], 10, f"AtN {LOOPARGS} i k 0 n"))
B(block("h_other", "Any other byte: 0. Words 29–30, 37–38, 43–44.", "H", ["(hb : ¬ bb = 13#8)", "(hl : ¬ bb = 10#8)"], 6, f"AtN {LOOPARGS} i k 0 n"))
B("/-! ## The count: n (words 48–49) -/\n")
B(block("n_step", "n + 1, and back to the loop head.", "N", ["(hn : n < 16384)"], 2, f"AtLoop {LOOPARGS} (i + 1) k h (n + 1)", bb=False))
Path('.scratch/parse_blocks.txt').write_text("\n".join(blocks))
Path('.scratch/parse_meta.txt').write_text(repr({"insts": insts, "rl": rl, "RULES": RULES, "TONAT": TONAT, "FACTS": FACTS, "CF": CF}))
print(len("\n".join(blocks).split("\n")))
