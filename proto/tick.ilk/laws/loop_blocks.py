"""Regenerate the symbolic execution steps of the loop proofs. Untrusted: Lean checks
every fetch against the actual decoder and every block against its independent law."""
import sys

from loop_words import PKG, ROOT, elf, extract

sys.path.insert(0, str(ROOT / "ilk/lean/test"))
import a64_insts
import loop_history
import loop_boot
import loop_index
import loop_rank
import loop_route
import loop_state
import loop_trace
import loop_wake

PROOF = PKG / "impl/aarch64/loop.ilk.lean"
MARK = "-- Generated below by laws/loop_blocks.py."
MEMORY = ["oneWord", "getW_eq", "getWSP_eq", "setW_eq", "BitVec.reduceHShiftLeft",
          "spMisaligned_eq", "decide_false", "Bool.false_and", "loopEnv_allow",
          "true_or", "or_true", "BitVec.add_zero", "addWithCarry_sub32"]
BLOCKS = {
    "ageBlock": (302, 307, MEMORY + ["index", "BitVec.reduceNot"]),
    "verdictPath": (184, 191, MEMORY + ["dispatch", "pending", "serve", "notFound", "addr",
                                        "load", "fd", "BitVec.reduceNot"]),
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
    "closeClientArgs": (217, 220, ["closeArgs"]),
    "closeTickArgs": (318, 321, ["closeArgs"]),
    "acceptIndex": (229, 233, []),
    "addIndex": (244, 246, []),
    "renderIndex": (287, 288, []),
    "headPath": (191, 201, ["sendArgs", "closeArgs", "resume", "cond_ne_mk", "decide_eq_false_iff_not", "not_true_eq_false", "not_false_eq_true"]),
    "notFoundPath": (206, 215, ["sendArgs", "closeArgs", "resume"]),
    "chunkPath": (308, 321, ["sendArgs", "closeArgs", "resume", "cond_eq_mk", "decide_eq_true_eq"]),
}

TRAPS = {
    "waitArgs": "_, nr, _, ptr, size, _, mask, _, _",
    "readArgs": "_, nr, _, ptr, size, _",
    "headPath": "⟨_, nr, _, ptr, size, _, z4, z5⟩, _",
    "notFoundPath": "⟨_, nr, _, ptr, size, _, z4, z5⟩, _",
    "closeClientArgs": "_, nr, _",
    "acceptArgs": "_, nr, _, ptr, size, _",
    "addArgs": "_, nr, _, _, _, ptr, _",
    "overflowClose": "⟨_, nr, _⟩, _",
    "timerArgs": "_, nr, _, ptr, size, _",
    "clockArgs": "_, nr, _, ptr, _",
    "chunkPath": "⟨_, nr, _, ptr, size, _, z4, z5⟩, _",
    "closeTickArgs": "_, nr, _",
}


def buffers(shape=False):
    # List order is checked against trapBlocks. Lean verifies the actual block
    # depth, PC arithmetic, and that no edge can bypass argument setup.
    if shape:
        yield "theorem classifyTrap : ∀ t, shapeAt t := by"
        yield "  refine fun t trail water arena lit trap ↦ ?_"
        yield "  have ⟨_, _, flags, mask, high⟩ := lit"
    else:
        yield "theorem kernelBuffers_proof : kernelBuffers := by"
        yield "  refine fun ep n fs ws s tr t start base h trap ↦ ?_"
        yield "  have trail := trailInv _ t (projectPrefix ep n fs ws s tr t 0 start h).2"
        yield "  have arena := (prefixBases_proof ep n fs ws s tr t h).2.trans base"
    yield "  have sites := (checkedFetch trap).1.1"
    yield "  simp only [trailCheck, Bool.and_eq_true] at sites"
    yield "  have atSite := sites.2"
    yield "  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl"
    yield "  simp only [test, Bool.not_true, Bool.false_or, trapBlocks, List.any_cons,"
    yield "    List.any_nil, Bool.or_false, Bool.or_eq_true, beq_iff_eq] at atSite"
    for i, (name, fields) in enumerate(TRAPS.items()):
        if shape:
            fields = {"waitArgs": "_, nr, _, ptr, size, timeout, z4, sig, _",
                      "acceptArgs": "_, nr, _, ptr, size, mode, mem",
                      "addArgs": "_, nr, _, op, arg, ptr, fd, mem",
                      "clockArgs": "_, nr, clock, ptr, _"}.get(name, fields.replace("_, z4", "fl, z4"))
        start, end, _ = BLOCKS[name]
        stop = {"headPath": 198, "chunkPath": 315, "notFoundPath": 213, "overflowClose": 268}.get(name, end-1)
        if i < len(TRAPS)-1:
            yield "  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)"
        else:
            yield "  have pc := atSite"
        yield f"  · have ⟨x, bx, _, {fields}⟩ := blockAt (start := {start}) (n := {stop-start}) trail pc"
        yield f"      (by decide +kernel) (by decide +kernel) {name}_proof"
        if shape:
            num = {"waitArgs": 22, "readArgs": 63, "timerArgs": 63, "clockArgs": 113,
                   "acceptArgs": 242, "addArgs": 21}.get(name, 206 if "ptr" in fields else 57)
            yield f"    have tag : (t.getX 8).toNat = {num} := (congrArg BitVec.toNat nr).trans rfl"
            if num == 21:
                yield "    simp only [bx, arena] at ptr mem"
                yield "    have d : (t.getX 3).toNat = 268436688 := (congrArg BitVec.toNat ptr).trans rfl"
                yield "    have data := addData water pc fd arg mem"
                yield "    have one : (t.getX 1).toNat = 1 := (congrArg BitVec.toNat op).trans rfl"
                yield "    simp only [request, tag, one, d, Nat.reduceAdd, mask, high, data, and_true, ↓reduceIte, osShape]"
            elif num == 242:
                yield "    simp only [bx, arena, ← mem] at mode"
                yield "    have f : read32 t.mem (268435456 + 1176) = 526336 := (wordAt_eq t 268436632 (by decide +kernel)).symm.trans flags"
                yield "    have m : (t.getX 3).toNat = 526336 := (congrArg BitVec.toNat (mode.trans (congrArg (BitVec.setWidth 64) f))).trans rfl"
                yield "    have p : (t.getX 1).toNat = 0 := (congrArg BitVec.toNat ptr).trans rfl"
                yield "    have n : (t.getX 2).toNat = 0 := (congrArg BitVec.toNat size).trans rfl"
                yield "    simp only [request, tag, p, n, m, and_true, ↓reduceIte, osShape]"
            elif num == 22:
                yield "    have d : (t.getX 3).toNat = 4294967295 := (congrArg BitVec.toNat timeout).trans rfl"
                yield "    simp only [request, tag, d, z4, sig, and_true, ↓reduceIte, osShape, ptr, size, bx, arena]"
                yield "    refine ⟨rfl,rfl⟩"
            elif num == 206:
                yield "    have d : (t.getX 3).toNat = 16448 := (congrArg BitVec.toNat fl).trans rfl"
                yield "    simp only [request, tag, d, z4, z5, and_true, ↓reduceIte, osShape]"
            elif num == 113:
                yield "    have z : (t.getX 0).toNat = 0 := (congrArg BitVec.toNat clock).trans rfl"
                yield "    simp only [request, tag, z, ↓reduceIte, osShape, ptr, bx, arena]"
                yield "    refine rfl"
            elif num == 63:
                yield "    simp only [request, tag, ptr, size, bx, arena, osShape]"
                yield "    decide +kernel"
            else:
                yield "    simp only [request, tag, osShape]"
        elif "ptr" not in fields:
            yield "    have num : t.getX 8 = 57 := nr"
            yield "    simp only [userBuffers, num]"
            yield "    refine True.intro"
        else:
            num = {"waitArgs": 22, "readArgs": 63, "timerArgs": 63, "clockArgs": 113,
                   "acceptArgs": 242, "addArgs": 21}.get(name, 206)
            names = [v for v in ("ptr", "size", "mask", "z4", "z5") if v in fields]
            yield f"    have tag : (t.getX 8).toNat = {num} := (congrArg BitVec.toNat nr).trans rfl"
            yield f"    simp only [userBuffers, tag, {', '.join(names)}, bx, arena]"
            yield "    decide +kernel"


def proof(words):
    out = [MARK, ""]
    emitted = set()
    entries = set()
    for name, (start, end, extras) in BLOCKS.items():
        rules = ["quietTo", "runs_rules", "stepAt", "stepInst", "getX_set", "pc_set", "nzcv_set",
                 "mem_set", "getXSP_eq", "setXSP_eq", "getX_31", "BitVec.reduceAdd", "BitVec.reduceEq",
                 "BitVec.reduceToNat", "BitVec.reduceSetWidth", "BitVec.reduceAppend", "BitVec.reduceSignExtend",
                 "BitVec.shiftLeft_zero", "BitVec.zero_or", "Nat.reduceMul", "↓reduceIte", "eq_self",
                 "true_and", "and_true", "Bool.false_eq_true", "atTrap", "loopFlags", *extras]
        indices = list(range(start, end))
        if name == "verdictPath":
            indices.extend([204, 205])
        if name in ("headPath", "notFoundPath"):
            indices.extend(range(217, 220))
        if name == "capFull":
            indices.extend([267, 268])
        for i in indices:
            w = words[i-137]
            addr = f"0x{elf.ENTRY + 4*i:x}#64"
            if i == start:
                if i not in entries:
                    out.append(f"theorem entry{i} : pcAt {i} = {addr} := rfl")
                    entries.add(i)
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
        if name == "ageBlock":
            out.append("  refine fun index small ↦ ?_")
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
        if name == "verdictPath":
            out.extend(["  refine fun f v small fd table code bound ↦ ?_",
                        "  have addr : s.getX 26#5 + (s.getX 28#5 <<< 4) + 8#64 =",
                        "      BitVec.ofNat 64 (268443648 + 16*f + 8) := by",
                        "    refine eq_ofNat_of_toNat ?_",
                        "    simp only [table,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,",
                        "      Nat.reducePow,BitVec.reduceToNat,fd]; omega",
                        "  have casesV : v = 0 ∨ v = 1 ∨ v = 2 ∨ v = 3 := by omega"])
            for v in range(4):
                if v < 3:
                    out.append("  refine casesV.elim (fun e ↦ ?_) (fun casesV ↦ ?_)")
                else:
                    out.append("  have e := casesV")
                tests = [f"show ¬ ({v} : Nat) = {k} by decide +kernel" for k in range(min(v, 3))]
                for k in range(min(v+1, 3)):
                    take = (v == k) if k == 0 else (v != k)
                    tests.append(f"show conditionHolds {int(k != 0)}#4 (addWithCarry {v}#32 "
                                 f"{0xffffffff-k}#32 true).2 = {str(take).lower()} by decide +kernel")
                out.extend([f"  · have load : read32 s.mem (BitVec.ofNat 64 (268443648 + 16*f + 8)) = {v}#32 :=",
                            "      BitVec.eq_of_toNat_eq (code.trans e)",
                            "    simp only [e, " + ",\n      ".join(tests) + f", {text}]", "    refine rfl"])
            out.append("")
            continue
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
        if name == "ageBlock":
            w = "(read32 s.mem (s.getX 12#5 + 12#64))"
            out.append("  simp only [A] at small")
            out.append("  have possible : " + " ∨ ".join(f"{w}.toNat = {v}" for v in range(5)) + " := by omega")
            for v in range(5):
                if v < 4:
                    out.append("  refine possible.elim (fun e ↦ ?_) (fun possible ↦ ?_)")
                else:
                    out.append("  have e := possible")
                out.extend([f"  · have load : {w} = {v}#32 := BitVec.eq_of_toNat_eq e",
                            (f"    have test : conditionHolds 3#4 (addWithCarry {v+1}#32 0xfffffffa#32 true).2 = "
                             f"{str(v < 4).lower()} := by decide +kernel"),
                            f"    simp only [load,test,{text}]", "    refine rfl"])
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
    out.append("theorem reachableCount_proof : reachableCount := countBridge countArgs_proof")
    out.append("theorem reachableAllocation_proof : reachableAllocation := allocationBridge allocSlot_proof")
    out.append("theorem firstWait_proof : firstWait := entryWait waitArgs_proof\n")
    out.extend(buffers())
    out.append("")
    out.extend(buffers(True))
    out.append("theorem replyFrame_proof : replyFrame := frameBridge classifyTrap")
    out.extend(["", "theorem fixedAccess_proof : fixedAccess := by",
                "  refine fun ep n fs ws s tr t start base h ↦ ?_",
                "  have trail := trailInv _ t (projectPrefix ep n fs ws s tr t 0 start h).2",
                "  have arena : t.getX 27#5 = 0x10000000#64 := (prefixBases_proof ep n fs ws s tr t h).2.trans base",
                "  refine ⟨fun pc ↦ ?_, fun pc ↦ ?_, fun pc ↦ ?_⟩"])
    for name in ("acceptIndex", "addIndex", "renderIndex"):
        start, stop, _ = BLOCKS[name]
        addr = elf.ENTRY + 4 * stop
        out.extend([f"  · have ⟨_, _, _, idx⟩ := blockAt (start := {start}) (n := {stop-start}) trail pc",
                    f"      (by decide +kernel) (by decide +kernel) {name}_proof",
                    f"    have here : t.pc = {addr:#x}#64 := pc",
                    "    refine ⟨fun i hi ↦ ⟨by omega, by omega⟩, ?_⟩",
                    f"    simp only [step_eq, here, word{stop}, stepAt, stepInst, exec_ldrW, exec_strW,",
                    "      spMisaligned_eq, BitVec.reduceEq, Bool.false_and, Bool.false_eq_true, ↓reduceIte,",
                    "      getXSP_eq, arena, idx, loopEnv_allow]",
                    "    refine ⟨_, rfl⟩"])
    out.extend(loop_index.index(words, a64_insts.decode))
    out.extend(loop_state.generate(words, a64_insts.decode))
    out.extend(loop_state.excess())
    out.append("\ntheorem parseTransfer_proof : parseTransfer := transferFromAccess reachableParse_proof")
    out.append("theorem parseDispatch_proof : parseDispatch := dispatchFrom parseTransfer_proof verdictPath_proof reachableParse_proof")
    out.append("theorem headerAtSend_proof : headerAtSend := headerFrom indexedAccess_proof headPath_proof")
    out.append("theorem ageTransition_proof : ageTransition := ageFrom ageBlock_proof")
    out.extend(loop_route.generate(words, a64_insts.decode))
    out.append("\n-- History rows")
    out.append((PKG / "laws/loop_history.lean").read_text().rstrip())
    out.extend(loop_history.generate(words, a64_insts.decode))
    out.append("\n-- Trace refinement")
    out.append((PKG / "laws/loop_trace.lean").read_text().rstrip())
    out.extend(loop_trace.generate(words, a64_insts.decode))
    out.append((PKG / "laws/loop_duties.lean").read_text().rstrip())
    out.append((PKG / "laws/loop_wire.lean").read_text().rstrip())
    out.append((PKG / "laws/loop_order.lean").read_text().rstrip())
    out.append((PKG / "laws/loop_close.lean").read_text().rstrip())
    out.extend(loop_trace.order_rows(words, a64_insts.decode))
    out.append((PKG / "laws/loop_follow.lean").read_text().rstrip())
    out.append("\n-- Wake accounting")
    out.append((PKG / "laws/loop_wake.lean").read_text().rstrip())
    out.extend(loop_wake.generate(words, a64_insts.decode))
    out.append((PKG / "laws/loop_exact.lean").read_text().rstrip())
    out.append("\n-- Total loop")
    out.append((PKG / "laws/loop_progress.lean").read_text().rstrip())
    out.append((PKG / "laws/loop_frame.lean").read_text().rstrip())
    out.append((PKG / "laws/loop_witness.lean").read_text().rstrip())
    out.extend(loop_rank.generate(words, a64_insts.decode))
    out.append((PKG / "laws/loop_bound.lean").read_text().rstrip())
    out.append((PKG / "laws/loop_productive.lean").read_text().rstrip())
    out.append((PKG / "laws/loop_boot.lean").read_text().rstrip())
    out.append(loop_boot.generate())
    out.append("theorem setupWitness_proof : setupWitness := launch setupBound_proof postSetupLoop_proof")
    out.append("""
theorem wholeProgram_proof : TickLinuxA64V1 :=
  ⟨loaderBound_proof, setupBound_proof, setupWitness_proof, postSetupLoop_proof,
   loopProgress_proof, loopFootprint_proof, noExit_proof, exactLoop_proof,
   slowDrop_proof, trapBound_proof, nextWaitBound_proof⟩""")
    out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    prefix = PROOF.read_text().split(MARK)[0]
    PROOF.write_text(prefix + proof(extract()[0]))
