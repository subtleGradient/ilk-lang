"""Unroll the two eight-iteration setup loops. The simulated values below
are proof hints only: Lean replays every word and checks every ABI argument.
"""
from loop_words import SOURCE, elf

BASE = 0x10000000
CALLS = {11: 4, 26: 3, 39: 5, 47: 5, 61: 3, 66: 2, 73: 1, 80: 2,
         86: 2, 109: 4, 119: 4, 128: 4}
INPUTS = {11: (1184, 4), 39: (1168, 1), 47: (1172, 1), 61: (1152, 4),
          109: (1200, 8), 119: (1232, 4), 128: (1232, 4)}


def path():
    yield from range(21)
    for n in range(8):
        yield from range(21, 29)
        if not n:
            yield 29
        yield from range(30, 71)
    yield from range(71, 122)
    for _ in range(8):
        yield from range(122, 133)
    yield from range(133, 138)


def bv(v):
    return f"{v}#64" if isinstance(v, int) else v


def instruction(i, w):
    d, n, m = w & 31, (w >> 5) & 31, (w >> 16) & 31
    op = w >> 24
    def x(r):
        return f"(s.getX {r}#5)"
    a, b = x(n), x(m)
    acc, proof = "none", "rfl"
    if op == 0xd2:
        exp = str(((w >> 5) & 65535) << (16*((w >> 21) & 3)))
    elif op == 0x91:
        exp = f"{a} + {((w >> 10) & 4095) << (12 if w & (1 << 22) else 0)}"
        proof = f"exec_addImm {'true' if w & (1<<22) else 'false'} {(w>>10)&4095}#12 {n}#5 {d}#5 s"
    elif op == 0x8b:
        exp = f"{a} + ({b} <<< 0)"
        proof = f"exec_addShift {m}#5 0#6 {n}#5 {d}#5 s"
    elif op == 0xaa:
        exp = f"{a} ||| ({b} <<< {(w >> 10) & 63})"
    elif op == 0xb2:
        exp = f"{a} ||| 524288"
    elif op == 0xcb:
        exp = f"{a} - {b}"
    elif op == 0xf2:
        exp = f"{x(d)}.extractLsb' 32 32 ++ {(w >> 5) & 65535}#16 ++ {x(d)}.extractLsb' 0 16"
    elif op == 0xd3:
        exp = f"(({a}.rotateRight 8 &&& 0xffffffffffffffff) &&& 0x00ffffffffffffff)"
    elif op == 0x92:
        exp = f"{a} &&& 255"
    elif op in (0xb9, 0xf9):
        size = 4 if op == 0xb9 else 8
        p = f"({a} + {size*((w >> 10) & 4095)})"
        load = bool(w & (1 << 22))
        acc = f"some ⟨{'false' if load else 'true'},{p},{size}⟩"
        if not load:
            store = f"putPair s.mem {p} {x(d)}" if size == 8 else f"write32 s.mem {p} ({x(d)}.setWidth 32)"
            return f"(s.setMem ({store})).next", acc, proof
        exp = f"read32 s.mem ({p}+4) ++ read32 s.mem {p}"
    elif op in (0x71, 0xeb):
        args = f"(s.getW {n}#5) (~~~8#32)" if op == 0x71 else f"{a} (~~~({b} <<< 0))"
        return f"(s.setFlags (addWithCarry {args} true).2).next", acc, proof
    elif op in (0xb5, 0xb7, 0x54):
        jump = (w >> 5) & (0x3fff if op == 0xb7 else 0x7ffff)
        dest = f"s.setPC (s.pc + {(4*jump) % (1 << (16 if op == 0xb7 else 21))}#64)"
        if op == 0xb5:
            return f"if {x(d)} = 0 then s.next else {dest}", acc, proof
        cond = f"{x(d)}.getLsbD 63" if op == 0xb7 else f"conditionHolds {w & 15}#4 s.nzcv"
        if op == 0x54:
            signed = (jump ^ 0x40000) - 0x40000
            dest = f"s.setPC (s.pc + {(4*signed) % 2**64}#64)"
            proof = f"exec_bCond {jump}#19 {w & 15}#4 s"
        return f"if {cond} then {dest} else s.next", acc, proof
    else:
        raise ValueError(i)
    return f"(s.setX {d}#5 ({exp})).next", acc, proof


def instructions(words):
    for i,w in enumerate(words):
        if i in CALLS:
            continue
        t, acc, proof = instruction(i,w)
        if w >> 24 == 0x91:
            proof = (f"by\n  have e := {proof}\n"
                     "  simp only [setXSP_eq,getXSP_eq,BitVec.reduceEq,↓reduceIte,Bool.false_eq_true,"
                     "BitVec.reduceSetWidth,BitVec.reduceHShiftLeft] at e\n  refine e")
        yield f"theorem bootInst{i} (s : State) : setupExec {w:#x} s = .ok ({t},{acc}) := {proof}"


def replay(words):
    regs = {31: 0}
    calls = mem = 0
    rows = []
    for i in path():
        reads = set()
        writes = set()
        rows.append((i, calls, mem, regs.copy(), reads, writes))
        if i == 137:
            reads.update([19,20,21,24,25,26,27])
            break
        w = words[i]
        d, n, m, op = w & 31, (w >> 5) & 31, (w >> 16) & 31, w >> 24

        def read(r):
            if r != 31:
                reads.add(r)
            return regs[r]

        def write(r, val):
            writes.add(r)
            regs[r] = val

        if i in CALLS:
            reads.update([8,*range(CALLS[i])])
            write(0, 3 + regs[28] if i == 26 else {73: 11, 80: 12}.get(i, 0))
            calls += 1
            if i == 86:
                mem += 1
        elif op == 0xd2:
            write(d, ((w>>5)&65535) << (16*((w>>21)&3)))
        elif op == 0x91:
            write(d, read(n) + (((w>>10)&4095) << (12 if w & (1<<22) else 0)))
        elif op == 0x8b:
            a,b = read(n),read(m)
            write(d, "(nanosLeft ns)" if i == 93 else a+b)
        elif op == 0xaa:
            write(d, read(n) | (read(m) << ((w>>10)&63)))
        elif op == 0xb2:
            write(d, read(n) | 524288)
        elif op == 0xf2:
            write(d, read(d) | (((w>>5)&65535)<<16))
        elif op == 0xd3:
            write(d, read(n)>>8)
        elif op == 0x92:
            write(d, read(n)&255)
        elif op == 0xcb:
            read(n), read(m)
            write(d, "(1000000000#64 - ns)" if i == 92 else "(armNs ns)")
        elif op in (0xb9,0xf9):
            read(n)
            if i == 87:
                write(d,"ns")
            else:
                read(d)
                mem += 1
        elif op in (0xb5,0xb7):
            read(d)
        elif op in (0x71,0xeb):
            a = read(n)
            b = read(m) if op == 0xeb else 8
            bits = 32 if op == 0x71 else 64
            val = a if isinstance(a,str) else f"{a}#{bits}"
            write(32, f"(addWithCarry {val} (~~~{b}#{bits}) true).2")
        elif op == 0x54:
            read(32)
            if i == 96:
                read(12)
        else:
            raise ValueError(i)
        if i == 98:
            write(12, "(armSec ns)")
    # Carry only facts the suffix will actually read. Register 32 represents NZCV.
    live = set()
    for i, k, mem, regs, reads, writes in reversed(rows):
        live.difference_update(writes)
        live.update(reads)
        for r in list(regs):
            if r not in live:
                del regs[r]
    return rows


def memory(rows,words):
    yield "def initial0 (m : Mem) (_sec _ns : BitVec 64) := loadedMem m"
    yield "theorem kept0 (m : Mem) (sec ns : BitVec 64) : bootClean (initial0 m sec ns) := freshClean m"
    for j,(i,_,v,regs,_,_) in enumerate(rows[:-1]):
        if rows[j+1][2] == v:
            continue
        prev = f"(initial{v} m sec ns)"
        if i == 86:
            term = f"bootClock {prev} sec ns"
            proof = f"pairClean (pairClean (kept{v} m sec ns) (by decide +kernel) (by decide +kernel))"
        else:
            w = words[i]
            size = 4 if w>>24 == 0xb9 else 8
            addr = BASE + size * ((w>>10)&4095)
            val = bv(regs.get(w&31,0))
            term = f"putPair {prev} {addr}#64 {val}" if size == 8 else f"write32 {prev} {addr}#64 (({val}).setWidth 32)"
            proof = ("pairClean" if size == 8 else "storeClean")+f" (kept{v} m sec ns)"
        yield f"def initial{v+1} (m : Mem) (sec ns : BitVec 64) := {term}"
        yield f"theorem kept{v+1} (m : Mem) (sec ns : BitVec 64) : bootClean (initial{v+1} m sec ns) := by"
        yield f"  simp only [initial{v+1}]"
        yield f"  refine {proof} (by decide +kernel) (by decide +kernel)"


def reg(r):
    return "s.nzcv" if r == 32 else f"s.getX {r}#5"


def memory_rules(v):
    return ",".join([*(f"initial{n}" for n in range(v,0,-1)),
        "bootClock","putPair","BitVec.reduceAdd","BitVec.reduceOfNat",
        "read32_write32_same","read32_write32_far","initial0","initialZero"])


def row(rows, j, words):
    i,k,v,regs,reads,writes = rows[j]
    yield f"theorem build{j} (m : Mem) (sec ns : BitVec 64) (hi : ns.toNat < 1000000000)"
    yield f"    (s : State) (pc : s.pc = pcAt {i}) (sp : 269496320 ≤ s.sp.toNat) (mem : s.mem = initial{v} m sec ns)"
    for r,val in regs.items():
        yield f"    (r{r} : {reg(r)} = {bv(val)})"
    if i in (97,98):
        yield "    (late : ¬ clockTest ns = true)"
    yield f"    : builds sec ns {600-j} {k} s := by"
    if i == 137:
        yield "  have ok : bootClean s.mem := by simp only [mem]; refine kept29 m sec ns"
        yield "  have ⟨pa,re,hd,nf,zero⟩ := bootPreserved ok"
        yield "  have lit : literals s := by"
        yield "    refine ⟨pa,re,?_,?_,?_⟩ <;> simp (disch := decide +kernel) only [wordAt_eq,mem,"+memory_rules(v)+"] <;> refine rfl"
        yield "  have ready' : ready s := ⟨pc,r25,r26,r27,sp,lit⟩"
        yield "  have start : traceStart bootListeners 11 12 s := by"
        yield "    refine ⟨⟨⟨ready',r24,zero⟩,?_,hd⟩,by decide +kernel,?_,?_,?_,nf⟩"
        yield "    · simp only [r20]; refine rfl"
        yield "    · simp only [r19]; refine rfl"
        yield "    · simp only [r21]; refine rfl"
        yield "    · have all : (bootListeners ++ [11,12]).all (fun f ↦ decide (f < 43064)) = true := by decide +kernel"
        yield "      refine fun f h ↦ of_decide_eq_true (List.all_eq_true.mp all f h)"
        yield "  refine ⟨0,Nat.zero_le _,?_⟩"
        yield "  simp only [bootTree]; refine ⟨rfl,rfl,rfl,start⟩"
        return

    def next_row(index):
        args = []
        for r in rows[index][3]:
            if r in writes or i == 96 and index == j+3 and r in (10,12):
                if i == 95 and r == 32:
                    arg = "eq"
                elif i == 96 and index == j+3:
                    arg = f"(r{r}.trans early.{'1' if r == 10 else '2'})"
                elif i in (97,98):
                    arg = f"((splitClock ns hi).2 late).{'1' if i == 97 else '2'}"
                else:
                    arg = "rfl"
            else:
                arg = f"r{r}"
            args.append(arg)
        if rows[index][0] in (97,98):
            args.append("late")
        memory_eq = "rfl" if v != rows[index][2] else "mem"
        if i == 86:
            memory_eq = "(congrArg (fun b ↦ bootClock b sec ns) mem)"
        state = "(s.setFlags f).next" if i == 95 else "_"
        return f"build{index} m sec ns hi {state} ?_ sp {memory_eq} " + " ".join(args)

    if i in CALLS:
        yield f"  refine bootOS ⟨{i},by decide +kernel,pc,rfl⟩ ?_ ?_ ?_"
        yield f"  · have ab : (s.getX 8).toNat = (bootCall ns.toNat {k}).1 := by"
        yield "      simp only [show s.getX 8 = _ from r8]; refine rfl"
        count = CALLS[i]
        yield f"    have args : argWords s {count} = (bootCall ns.toNat {k}).2.1 := by"
        yield "      have eq : argWords s "+str(count)+" = ["+",".join(f"(s.getX {r}#5).toNat" for r in range(count))+"] := rfl"
        yield "      simp only [eq,"+",".join(f"r{r}" for r in range(count))+"]; refine rfl"
        yield f"    have len : (bootPlan ns.toNat).length = 54 := rfl"
        yield "    refine ⟨by simp only [len]; decide +kernel,ab,args,?_,?_⟩"
        off, num = INPUTS.get(i, (0, 0))
        yield f"    · have size : (bootCall ns.toNat {k}).2.2.1 + 4*(bootCall ns.toNat {k}).2.2.2.1.length = {off+4*num} := rfl"
        yield "      refine Nat.le_trans (Nat.le_of_eq size) (by decide +kernel)"
        if i == 109:
            yield "    · refine armInput m sec ns hi s mem"
        elif num:
            vals = ",".join(f"(read32 s.mem {BASE+off+4*q}#64).toNat" for q in range(num))
            yield f"    · have vals : inputWords s {off} {num} = [{vals}] := rfl"
            yield f"      refine vals.trans ?_"
            yield "      simp (disch := decide +kernel) only [mem,"+memory_rules(v)+"]"
            yield "      refine rfl"
        else:
            yield "    · refine rfl"
        if i == 86:
            yield "  · refine fun ne ↦ False.elim (ne rfl)"
        else:
            yield f"  · refine fun _ ↦ fail{i} s pc"
        yield "  · refine "+next_row(j+1)
        yield "    simp only [bootReturn,resume,pc_set,pc]; refine rfl"
        return
    if i == 95:
        yield "  refine compareDelay pc r10 r9 ?_"
        yield "  refine fun f eq ↦ ?_"
        yield "  refine "+next_row(j+1)
        yield "  simp only [pc_set,pc]; refine rfl"
        return
    yield f"  have step' := bootInst{i} s"
    rules = [f"r{r}" for r in sorted(reads)]
    op = words[i] >> 24
    if op == 0xaa and (words[i] >> 5) & 31 == 31:
        rules.append("show s.getX 31#5 = 0#64 from rfl")
    if op in (0xb9, 0xf9):
        rules.append("mem")
    if i in (28,32,70,132):
        rules.append("pc")
    if i == 87:
        rules.extend(["initial14","BitVec.reduceAdd","readNanos"])
    if i in (69,131):
        rules.insert(0,"getW_eq")
    if op in (0x8b, 0xeb) or (op == 0xaa and (words[i] >> 10) & 63 == 0):
        rules.append("BitVec.shiftLeft_zero")
    if rules:
        yield "  simp only ["+",".join(rules)+"] at step'"
    if i == 96:
        yield "  refine (Decidable.em (clockTest ns = true)).elim (fun yes ↦ ?_) (fun late ↦ ?_)"
        yield "  · have early := (splitClock ns hi).1 yes"
        yield "    simp only [clockTest] at yes"
        yield "    simp only [yes,↓reduceIte] at step'"
        yield "    have tail : builds sec ns "+str(600-j-3)+" 44 (s.setPC (s.pc+12)) := by"
        yield "      refine "+next_row(j+3)
        yield "      simp only [pc_set,pc]; refine rfl"
        yield f"    refine bootPure ⟨{i},_,none,by decide +kernel,pc,rfl,step',True.intro⟩ ?_"
        yield "    have ⟨n,b,tree⟩ := tail"
        yield "    refine ⟨n,Nat.le_trans b (by decide +kernel),tree⟩"
        yield "  have no := late"
        yield "  simp only [clockTest] at no"
        yield "  simp only [ite_eq_right no] at step'"
    if i in (12,27,28,32,40,48,62,67,70,74,81,110,120,129,132):
        taken = (i == 28 and regs[28] == 0 or i in (12,40,48,62,67,110,120,129)
                 or i in (70,132) and rows[j+1][0] < i)
        yield "  have branch : "+("" if taken else "¬ ")+condition(i,regs)+" := by decide +kernel"
        yield "  simp only ["+("ite_eq_left" if taken else "ite_eq_right")+" branch] at step'"
        if i in (70,132) and taken:
            target = rows[j+1][0]
            yield f"  have dest : pcAt {i} + {2**64+4*(target-i)}#64 = pcAt {target} := by"
            yield "    refine BitVec.eq_of_toNat_eq ?_"
            yield "    simp only [BitVec.toNat_add,pcAt,BitVec.toNat_ofNat] <;> decide +kernel"
            yield "  simp only [dest] at step'"
    acc = "by simp only [bootAccess]; decide +kernel" if "mem" in rules else "True.intro"
    yield f"  refine bootPure ⟨{i},_,_,by decide +kernel,pc,rfl,step',{acc}⟩ ?_"
    yield "  refine "+next_row(j+1)
    yield "  simp only [pc_set,pc] <;> refine rfl"


def condition(i,regs):
    if i in (32,70,132):
        return f"(conditionHolds 1#4 {regs[32]} = true)"
    if i in (27,74,81):
        return f"(({regs[0]}#64).getLsbD 63 = true)"
    return f"({regs[28] if i == 28 else regs[0]}#64 = 0)"


def failure(i):
    yield f"theorem fail{i} (s : State) (pc : s.pc = pcAt {i}) :"
    yield "    ∀ err : BitVec 64, err.getLsbD 63 = true → bootFailure (resume s err s.mem) := by"
    yield "  refine fun err neg ↦ ?_"
    yield f"  have step' := bootInst{i+1} (resume s err s.mem)"
    yield "  simp only [resume,getX_set,pc_set,pc,BitVec.reduceEq,↓reduceIte,neg,bootNegative neg] at step'"
    yield f"  refine exitPath ⟨{i+1},_,none,by decide +kernel,?_,rfl,step',True.intro⟩ ?_ <;>"
    yield "    simp only [resume,pc_set,pc] <;> refine rfl"


def timer_input():
    vals = ",".join(f"(read32 s.mem {BASE+1200+4*q}#64).toNat" for q in range(8))
    return f"""theorem armInput (m : Mem) (sec ns : BitVec 64) (hi : ns.toNat < 1000000000)
    (s : State) (mem : s.mem = initial18 m sec ns) :
    inputWords s 1200 8 = (bootCall ns.toNat 44).2.2.2.1 := by
  have vals : inputWords s 1200 8 = [{vals}] := rfl
  have a := timerParts (if 1001000000 - ns.toNat < 1000000000 then 0 else 1) (by split <;> omega)
  have b := timerParts (if 1001000000 - ns.toNat < 1000000000 then 1001000000 - ns.toNat
    else 1001000000 - ns.toNat - 1000000000) (by split <;> omega)
  refine vals.trans ?_
  simp (disch := decide +kernel) only [mem,{memory_rules(18)},armSec,armNs,a.1,a.2,b.1,b.2]
  refine rfl"""


def generate():
    words = elf.check(SOURCE)[0].words[:137]
    rows = replay(words)
    out = [*instructions(words),*memory(rows,words),timer_input()]
    out.append("""theorem compareDelay {s : State} {a b sec ns n k} (pc : s.pc = pcAt 95)
    (x : s.getX 10#5 = a) (y : s.getX 9#5 = b)
    (tail : ∀ f, f = (addWithCarry a (~~~b) true).2 → builds sec ns n k (s.setFlags f).next) :
    builds sec ns (n+1) k s := by
  have e := bootInst95 s
  simp only [x,y,BitVec.shiftLeft_zero] at e
  refine bootPure ⟨95,_,none,by decide +kernel,pc,rfl,e,True.intro⟩ (tail _ rfl)""")
    for i in CALLS:
        if i != 86:
            out.extend(failure(i))
    for j in reversed(range(len(rows))):
        out.extend(row(rows,j,words))
    out.append("""theorem setupBound_proof : setupBound := by
  refine ⟨loaderBound_proof,fun s h sec ns hi ↦ ?_⟩
  have ⟨pc,sp,m,mem⟩ := h
  refine build0 m sec ns hi s pc sp mem""")
    return "\n".join(out)
