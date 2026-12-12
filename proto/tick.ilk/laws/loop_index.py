"""Untrusted proof generator: live register assertions on entry to each loop word.

The assertions are inferred nowhere in the trusted model. Every successor must
establish its own assertions, and Lean checks the step against the ELF decode.
"""


def facts(i):
    # These names double as local hypothesis names in the transfer proofs.
    d = {}
    if i == 145:
        d["wait"] = "positiveBound (s.getX 0#5) 64"
    if i == 146:
        d["wait"] = "onPositive s 64"
    if i == 147:
        d["len"] = "(s.getX 0#5).toNat ≤ 64"
    if i >= 148:
        d["batch"] = "(s.getX 22#5).toNat ≤ 64"
    if i >= 149:
        rel = "<" if 151 <= i <= 154 else "≤"
        d["cursor"] = f"(s.getX 23#5).toNat {rel} (s.getX 22#5).toNat"
    if i == 150:
        d["cmp"] = "ifDifferent s 23 22"
    if i == 152:
        d["idx"] = "(s.getX 11#5).toNat = 4 * (s.getX 23#5).toNat"
    if i == 153:
        d["idx"] = "(s.getX 11#5).toNat = 4 * (s.getX 23#5).toNat + 2"
    if i == 161:
        d["cmp"] = "ifBelow s"
    if 162 <= i <= 166:
        d["client"] = "(s.getX 10#5).toNat < 43064"
    if 167 <= i <= 221:
        d["client"] = "(s.getX 28#5).toNat < 43064"
    if 163 <= i <= 183 or 185 <= i <= 202 or i == 221:
        r = 10 if i < 167 else 28
        d["slot"] = f"(s.getX 12#5).toNat = 268443648 + 16 * (s.getX {r}#5).toNat"
    if 172 <= i <= 177:
        d["read"] = "positiveBound (s.getX 0#5) 4096"
    if i == 178:
        d["read"] = "onPositive s 4096"
    if 179 <= i <= 183:
        r = 0 if i == 179 else 3
        d["nonempty"] = f"0 < (s.getX {r}#5).toNat"
        d["len"] = f"(s.getX {r}#5).toNat ≤ 4096"
    if 181 <= i <= 183:
        d["st"] = "(s.getX 0#5).toNat = 268443652 + 16 * (s.getX 28#5).toNat"
    if 182 <= i <= 183:
        d["val"] = "(s.getX 1#5).toNat = 268443656 + 16 * (s.getX 28#5).toNat"
    if i == 183:
        d["buf"] = "(s.getX 2#5).toNat = 268439552"
    indices = {186: 2, 233: 294, 246: 310, 255: 1, 256: 1, 258: 2, 260: 3,
               288: 256, 302: 3, 303: 3, 304: 3}
    if i in indices:
        d["idx"] = f"(s.getX 9#5).toNat = {indices[i]}"
    if 254 <= i <= 260:
        d["alloc"] = "slotRange s"
    if 282 <= i <= 284:
        d["tbl"] = "(s.getX 0#5).toNat = 268443648"
    if 283 <= i <= 284:
        d["out"] = "(s.getX 1#5).toNat = 268436480"
    if i == 284:
        d["count"] = "(s.getX 2#5).toNat ≤ 43064"
    if 286 <= i <= 289:
        d["dest"] = "(s.getX 0#5).toNat = 268436544"
    if i >= 291:
        rel = "<" if 293 <= i <= 295 else "≤"
        d["scan"] = f"(s.getX 15#5).toNat {rel} (s.getX 25#5).toNat"
    if i == 292:
        d["cmp"] = "ifDifferent s 15 25"
    if 294 <= i <= 321:
        d["tick"] = "slotRange s"
    return d


def conjunction(xs):
    return "⟨" + ", ".join(xs) + "⟩" if len(xs) > 1 else xs[0] if xs else "True.intro"


def dest(i, jump=False):
    """New assertions on the outgoing edge, beyond register preservation."""
    if jump:
        return {}
    return {
        145: {"wait": "positive"},
        146: {"len": "(wait untaken).2"},
        147: {"batch": "len"},
        148: {"cursor": "Nat.zero_le _"},
        149: {"cmp": "different"},
        150: {"cursor": "strict"},
        151: {"idx": "arith"},
        152: {"idx": "arith"},
        154: {"cursor": "arith"},
        160: {"cmp": "below"},
        161: {"client": "Nat.lt_of_lt_of_le (cmp untaken) water.1"},
        162: {"slot": "arith"},
        177: {"read": "positive"},
        178: {"nonempty": "(read untaken).1", "len": "(read untaken).2"},
        180: {"st": "arith"},
        181: {"val": "arith"},
        182: {"buf": "arith"},
        184: {"slot": "arith"},
        185: {"idx": "rfl"},
        220: {"slot": "arith"},
        232: {"idx": "rfl"},
        245: {"idx": "rfl"},
        253: {"alloc": "arith"},
        254: {"idx": "rfl"},
        257: {"idx": "rfl"},
        259: {"idx": "rfl"},
        281: {"tbl": "arith"},
        282: {"out": "arith"},
        283: {"count": "water.1"},
        285: {"dest": "arith"},
        287: {"idx": "rfl"},
        290: {"scan": "Nat.zero_le _"},
        291: {"cmp": "different"},
        292: {"scan": "strict"},
        293: {"tick": "arith"},
        295: {"scan": "arith"},
        301: {"idx": "rfl"},
    }.get(i, {})


def advance(i, j, jump=False):
    updates = dest(i, jump)
    terms = []
    goals = []
    for label in facts(j):
        val = updates.get(label, label)
        if val in ("positive", "different", "strict", "arith", "below"):
            goals.append(val)
            val = "?_"
        terms.append(val)
    yield f"refine ⟨{j}, by decide +kernel, ?_, ?_⟩"
    yield "· simp only [pc_set, setW_eq, pc]; refine rfl"
    yield f"simp only [card{j}, slotRange, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]"
    if not terms:
        return
    yield f"refine {conjunction(terms)}"
    for kind in goals:
        if kind == "arith":
            yield "· simp only [slotRange, getX_set, getXSP_eq, setXSP_eq, getX_31, BitVec.reduceEq,"
            yield "    ↓reduceIte, BitVec.reduceToNat, BitVec.reduceSetWidth, BitVec.reduceHShiftLeft,"
            yield "    BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow,"
            proof = "refine ⟨by omega, by omega⟩" if i in (253, 293) else "omega"
            yield f"    table, arena, Bool.false_eq_true] <;> {proof}"
        if kind == "positive":
            yield "· simp only [onPositive, nzcv_set, getX_set, setW_eq, BitVec.reduceEq, ↓reduceIte]"
            yield "  refine fun h ↦ ⟨pastZero h, " + ("wait" if i == 145 else "read") + " (notLE h)⟩"
        if kind == "different":
            yield "· refine fun h eq ↦ h ?_"
            yield "  simp only [nzcv_set, BitVec.reduceToNat, BitVec.shiftLeft_zero, cmp_eq]"
            yield "  refine eq"
        if kind == "strict":
            yield "· have ne := cmp untaken"
            yield "  refine Nat.lt_of_le_of_ne " + ("cursor" if i == 150 else "scan") + " (fun e ↦ ne (BitVec.eq_of_toNat_eq e))"
        if kind == "below":
            yield "· refine fun h ↦ ?_"
            yield "  simp only [nzcv_set, BitVec.reduceToNat, BitVec.shiftLeft_zero, cmp_cs] at h"
            yield "  refine Nat.lt_of_not_ge h"


def execute(i, w, d, *, book_edge=None, route=False, history=False, wake=False, rank=False):
    """Share the decoded step across inductions; the caller proves the fall-through edge."""
    book = book_edge is not None
    op = d.split()[0][1:]
    yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
    row = "hopCPU" if route else "bookCPU" if book else "normalRow"
    if rank:
        yield f"  refine (hopCPU (R := fun _ j u => rankAt j u < rankAt {i} s) (h := [])"
        yield f"    (i := {d}) f rfl (by decide +kernel) ?_).1"
    else:
        yield f"  refine {row} (i := {d}) f rfl (by decide +kernel) ?_"
    yield "  refine fun t a h ↦ ?_"
    rules = [f"exec_{op}"]
    flags = (164, 222, 236, 297, 299, 322) if book else (145, 177)
    if history:
        flags += (173, 175, 177, 187, 189, 204, 215, 275, 305)
    if wake:
        flags += (145, 158, 226)
    if i in flags:
        rules.extend(["getWSP_eq", "getXSP_eq", "BitVec.reduceEq", "Bool.false_eq_true",
                      "↓reduceIte", "BitVec.reduceSetWidth", "BitVec.reduceNot"])
    if op in ("strW", "ldrW"):
        rules.extend(["spMisaligned_eq", "BitVec.reduceEq", "decide_false", "Bool.false_and",
                      "Bool.false_eq_true", "getXSP_eq", "↓reduceIte", "getX_31", "BitVec.shiftLeft_zero", "BitVec.add_zero"])
    if op == "movz":
        rules.extend(["BitVec.reduceToNat", "BitVec.shiftLeft_zero", "Bool.false_eq_true", "↓reduceIte"])
    if op == "orrShift":
        rules.extend(["BitVec.reduceToNat", "BitVec.shiftLeft_zero", "getX_31", "BitVec.zero_or"])
    if op == "addImm":
        rules.extend(["getXSP_eq", "setXSP_eq", "BitVec.reduceEq", "Bool.false_eq_true", "↓reduceIte"])
    if op == "ubfm":
        yield "  have masks : decodeBitMasks true 61#6 62#6 false = some (0xfffffffffffffffc#64, 0xffffffffffffffff#64) := rfl"
        rules.extend(["masks", "BitVec.reduceToNat", "lsl2"])
    if i == 253 and not book:
        yield "  have fd := water.2"
        yield "  have ph : phase (pcAt 253) = 14 := by decide +kernel"
        yield "  simp only [pc, ph, live] at fd"
    if i == 293:
        yield "  have bound := water.1"
    if op == "subsImmW" and i not in flags:
        yield "  have ⟨_, _, eq, ac⟩ := cmpOnly h"
        yield "  cases ac"
        yield "  cases eq"
        return
    yield "  simp only [" + ", ".join(rules) + "] at h"
    if op in ("bCond", "b"):
        width = 19 if op == "bCond" else 26
        disp = (w >> (5 if width == 19 else 0)) % (1 << width)
        target = i + (disp ^ (1 << (width - 1))) - (1 << (width - 1))
        if op == "bCond":
            yield "  split at h"
            yield "  · cases h"
            yield from edge(i, target, book_edge, "    ")
            if i in (146, 150, 161, 178, 292):
                yield f"  have untaken : ¬ conditionHolds {w % 16}#4 s.nzcv = true := ‹_›"
        else:
            yield "  cases h"
            yield from edge(i, target, book_edge, "  ")
            return
    yield "  cases h"


def edge(i, j, book_edge, indent):
    if book_edge:
        yield from (indent + line for line in book_edge(i, j, True))
    else:
        yield indent + "refine ⟨True.intro, ?_⟩"
        yield from (indent + line for line in advance(i, j, True))


def cpu(i, w, d):
    yield from execute(i, w, d)
    op = d.split()[0][1:]
    if op == "b":
        return
    if op in ("ldrW", "strW"):
        yield "  refine ⟨?_, ?_⟩"
        if i in (255, 256, 258, 260, 296, 302, 304, 321):
            yield "  · have ⟨lo, hi⟩ := " + ("alloc" if i < 290 else "tick")
        else:
            yield "  · have hi := batch"
        yield "    simp only [permitted, arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq,"
        yield "      Nat.reducePow, BitVec.reduceToNat]"
        yield "    refine ⟨by omega, by omega, fun st ↦ ?_⟩"
        yield "    " + ("cases st" if op == "ldrW" else "refine .inr ⟨by omega, True.intro⟩" if i == 246 else "refine .inl (by omega)")
    else:
        yield "  refine ⟨True.intro, ?_⟩"
    yield from ("  " + line for line in advance(i, i+1))


def pages(names):
    # Two short lookups avoid a deep kernel reduction at the later PCs.
    yield "  let k := i - 137"
    chunks = ["[" + ", ".join(names[j:j+16]) + "]" for j in range(0, len(names), 16)]
    yield "  let page := [" + ",\n    ".join(chunks) + "].getD (k / 16) []"


def index(words, decode):
    sites = range(137, 324)
    shapes = {}
    names = []
    for i in sites:
        f = " ∧ ".join(facts(i).values()) or "True"
        if f not in shapes:
            shapes[f] = f"need{i}"
            yield f"def need{i} (s : State) : Prop := {f}"
        names.append(shapes[f])
    yield "\ndef grid (i : Nat) : State → Prop :="
    yield from pages(names)
    yield "  page.getD (k % 16) (fun _ => False)"
    for i in sites:
        f = " ∧ ".join(facts(i).values()) or "True"
        yield f"theorem card{i} (s : State) : grid {i} s = ({f}) := rfl"
    for i in sites:
        w = words[i-137]
        yield f"\ntheorem row{i} : Row grid {i} := by"
        yield "  refine fun s pc ctx inv ↦ ?_"
        yield "  have ⟨table, arena, sp, lit, water, trail⟩ := ctx"
        if facts(i):
            yield f"  simp only [card{i}] at inv"
            yield f"  have {conjunction(list(facts(i)))} := inv"
        if w == 0xd4000001:
            yield "  refine trapRow (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)"
            if i in (144, 171):
                func = "waitBound" if i == 144 else "readBound"
                arg = "waitArgs" if i == 144 else "readArgs"
                yield f"  have size := {func} os trail pc {arg}_proof"
            yield f"  refine ⟨{i+1}, by decide +kernel, ?_, ?_⟩"
            yield "  · refine (congrArg State.pc os.2.2.2).trans ?_"
            yield "    simp only [resume, pc_set, pc]; refine rfl"
            fields = ["size" if name in ("wait", "read") else name for name in facts(i+1)]
            yield f"  simp only [card{i+1}]"
            if i != 144:
                regs = [22, 23]
                if i in (171, 198, 213, 219):
                    regs.append(28)
                if i in (171, 198, 315, 320):
                    regs.append(12)
                if i in (315, 320):
                    regs.extend([15, 25])
                rules = [f"svcRegs os {r}#5 (by decide +kernel)" for r in regs]
                yield "  simp only [slotRange, " + ", ".join(rules) + "]"
            yield "  refine " + conjunction(fields)
        elif i in (183, 284, 289, 286):
            yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
            yield "  refine externalRow f rfl (by decide +kernel) (fun t call ↦ ?_)"
            yield from ("  " + line for line in external(i))
        else:
            d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
            yield from cpu(i, w, d)
    yield ""
    yield from coverage(137, 324)
    yield """
theorem initGrid (s : State) : grid 137 s := by simp only [card137]

theorem indexedAccess_proof : indexedAccess := by
  refine fun ep n fs ws s tr t setup h ↦ ?_
  have ⟨frame, active⟩ := startIndex rows137to324 classifyTrap initGrid setup h
  refine ⟨frame, active.1.2.2.2.1, fun u a step' i hi ↦ ?_⟩
  have ⟨lo, upper, _⟩ := ((transferAt rows137to324 active).1 u (some a) step').1
  refine ⟨by omega, by omega⟩

theorem reachableParse_proof : reachableParse := by
  refine fun ep n fs ws s tr t setup h pc ↦ ?_
  have ⟨_, ctx, loc⟩ := startIndex rows137to324 classifyTrap initGrid setup h
  have ⟨_, _, sp, lit, _⟩ := ctx
  have inv := locate loc pc (by omega)
  simp only [card183] at inv
  have ⟨_, _, fd, _, nonempty, len, st, val, buf⟩ := inv
  refine ⟨fd, st, val, buf, nonempty, len, parseProgress_proof t (t.xn 28).toNat sp lit.1 fd st val buf len⟩

theorem reachableRender_proof : reachableRender := by
  refine fun ep n fs ws s tr t setup h pc ↦ ?_
  have ⟨_, ctx, loc⟩ := startIndex rows137to324 classifyTrap initGrid setup h
  have ⟨_, _, sp, lit, _⟩ := ctx
  have inv := locate loc pc (by omega)
  simp only [card289] at inv
  refine ⟨inv.2.2, renderProgress_proof t sp lit.2.1 inv.2.2⟩"""


def coverage(lo, hi):
    # Balanced concatenation avoids asking the elaborator to unfold 187 cases
    # at once. Each leaf proves one row; the root covers the whole interval.
    mid = (lo + hi) // 2
    if hi - lo > 12:
        yield from coverage(lo, mid)
        yield from coverage(mid, hi)
        term = f"joinRows rows{lo}to{mid} rows{mid}to{hi}"
    else:
        term = f"singleRow row{hi-1}"
        for i in reversed(range(lo, hi-1)):
            term = f"joinRows (singleRow row{i})\n    ({term})"
    yield f"theorem rows{lo}to{hi} : covers grid {lo} {hi} :=\n  {term}\n"


def external(i):
    if i == 286:
        yield "simp only [boundary] at call"
        yield "cases call"
        yield "refine ⟨sameMemory rfl, ?_⟩"
        yield from advance(i, i+1)
        return
    name = {183: "parseReturn pc sp lit client len st val buf", 284: "countReturn pc sp tbl out count",
            289: "renderReturn pc sp lit dest"}[i]
    yield f"have ⟨frame, ret, regs⟩ := {name} call"
    yield f"refine ⟨frame, {i+1}, by decide +kernel, ret, ?_⟩"
    yield f"simp only [card{i+1}, regs.1, regs.2.1, regs.2.2.1]"
    yield "refine " + conjunction(list(facts(i+1)))
