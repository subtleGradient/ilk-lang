"""Regenerate the symbolic execution steps of the loop proofs. Untrusted: Lean checks
every fetch against the actual decoder and every block against its independent law."""
import sys
from loop_words import PKG, ROOT, extract, elf

sys.path.insert(0, str(ROOT / "ilk/lean/test"))
import a64_insts

PROOF = PKG / "impl/aarch64/loop.ilk.lean"
MARK = "-- Generated below by laws/loop_blocks.py."
MEMORY = ["oneWord", "getW_eq", "getWSP_eq", "setW_eq", "BitVec.reduceHShiftLeft",
          "spMisaligned_eq", "decide_false", "Bool.false_and", "loopEnv_allow",
          "true_or", "or_true", "BitVec.add_zero", "addWithCarry_sub32"]
BLOCKS = {
    "waitArgs": (137, 145, ["BitVec.reduceNot", "setW_eq"]),
    "readArgs": (167, 172, ["BitVec.reduceHShiftLeft"]),
    "timerArgs": (270, 275, []),
    "clockArgs": (277, 281, []),
    "acceptArgs": (229, 236, MEMORY),
    "addArgs": (244, 253, MEMORY),
    "overflowClose": (267, 270, ["resume", "closeArgs"]),
    "freeTick": (321, 324, MEMORY),
    "freeClient": (220, 224, MEMORY),
    "allocSlot": (253, 262, MEMORY + ["slotWrites", "BitVec.add_assoc"]),
    "countArgs": (281, 284, []),
    "parseArgs": (179, 183, ["BitVec.reduceHShiftLeft"]),
    "promote": (201, 204, MEMORY),
    "renderArgs": (285, 289, MEMORY + ["boundary"]),
    "highWater": (262, 267, ["loopLS"]),
    "capFull": (238, 241, ["cond_cs_mk", "decide_eq_true_eq", "closeArgs", "full"]),
    "capSpace": (238, 244, ["cond_cs_mk", "decide_eq_true_eq", "space", "fits"]),
    "headPath": (191, 201, ["sendArgs", "closeArgs", "resume", "cond_ne_mk", "decide_eq_false_iff_not", "not_true_eq_false", "not_false_eq_true"]),
    "notFoundPath": (206, 215, ["sendArgs", "closeArgs", "resume"]),
    "chunkPath": (308, 321, ["sendArgs", "closeArgs", "resume", "cond_eq_mk", "decide_eq_true_eq"]),
}


def proof(words):
    out = [MARK, ""]
    emitted = set()
    for name, (start, end, extras) in BLOCKS.items():
        rules = ["quietTo", "runs_rules", "stepAt", "stepInst", "getX_set", "pc_set", "nzcv_set",
                 "mem_set", "getXSP_eq", "setXSP_eq", "getX_31", "BitVec.reduceAdd", "BitVec.reduceEq",
                 "BitVec.reduceToNat", "BitVec.reduceSetWidth", "BitVec.reduceAppend", "BitVec.reduceSignExtend",
                 "BitVec.shiftLeft_zero", "BitVec.zero_or", "Nat.reduceMul", "↓reduceIte", "eq_self",
                 "true_and", "and_true", "Bool.false_eq_true", "atTrap", "loopFlags", *extras]
        indices = list(range(start, end))
        if name in ("headPath", "notFoundPath"):
            indices.extend(range(217, 220))
        if name == "capFull":
            indices.extend([267, 268])
        for i in indices:
            w = words[i-137]
            addr = f"0x{elf.ENTRY + 4*i:x}#64"
            if i == start:
                if i not in emitted:
                    out.append(f"theorem entry{i} : pcAt {i} = {addr} := rfl")
                rules.append(f"entry{i}")
            if w in (0xd4000001, 0xf9420b61):
                lemma = f"theorem word{i} : fetch loopEnv {addr} = some {w:#x} := rfl"
            else:
                d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else a64_insts.decode(w)
                lemma = f"theorem word{i} : instAt loopEnv {addr} = some ({d}) := rfl"
                rules.append("exec_" + d.split()[0][1:])
            if i not in emitted:
                out.append(lemma)
                emitted.add(i)
            rules.append(f"word{i}")
        out.extend(["", f"theorem {name}_proof : {name} := by", "  refine fun s ↦ ?_"])
        if name == "capFull":
            out.append("  refine fun full ↦ ?_")
        if name == "capSpace":
            out.extend(["  refine fun hc hf ↦ ?_",
                        "  have space : ¬ 43000 ≤ (s.getX 24#5).toNat := by omega",
                        "  have fits : ¬ 43064 ≤ (s.getX 0#5).toNat := by omega"])
        if name == "highWater":
            rules.remove("loopFlags")
        rules = list(dict.fromkeys(rules))
        text = ",\n    ".join(", ".join(rules[i:i+6]) for i in range(0, len(rules), 6))
        if name == "highWater":
            out.extend(["  refine fun hf hn ↦ ?_",
                        "  have inc : (s.getX 14#5 + 1#64).toNat = (s.getX 14#5).toNat + 1 := by",
                        "    simp only [BitVec.toNat_add, BitVec.reduceToNat]; omega",
                        "  refine (Decidable.em ((s.getX 14#5 + 1#64).toNat ≤ (s.getX 25#5).toNat)).elim",
                        "    (fun h ↦ ⟨3, ?_⟩) (fun h ↦ ⟨5, ?_⟩)"])
            for _ in range(2):
                out.extend([f"  · simp only [h, {text}]", "    refine ⟨rfl, by omega, by omega⟩"])
            out.append("")
            continue
        out.append(f"  simp only [{text}]")
        if name == "notFoundPath":
            out.append("  refine fun _ ↦ True.intro")
        if name == "overflowClose":
            out.append("  refine fun _ ↦ rfl")
        if name == "renderArgs":
            out.extend(["  refine fun v hv ↦ ?_", "  cases hv", f"  simp only [{text}]"])
        if name in ("freeTick", "freeClient", "allocSlot", "countArgs", "capSpace", "parseArgs", "promote", "renderArgs"):
            out.append("  refine rfl")
        if name in ("chunkPath", "headPath"):
            out.extend(["  refine fun r ↦ ⟨fun h ↦ ?_, fun h ↦ ?_⟩",
                        f"  · simp only [h, {text}]", f"  · simp only [h, {text}]", "    refine rfl"])
        out.append("")
    out.append("theorem slowDrop_proof : slowDrop := bridgeSlow chunkPath_proof")
    out.append("theorem firstWait_proof : firstWait := entryWait waitArgs_proof\n")
    return "\n".join(out)


if __name__ == "__main__":
    prefix = PROOF.read_text().split(MARK)[0]
    PROOF.write_text(prefix + proof(extract()[0]))
