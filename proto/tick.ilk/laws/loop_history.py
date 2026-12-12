"""One observer per descriptor. An exception belongs only to the fd in flight.

loop_blocks inserts loop_history.lean after the checked grid, census and route
lemmas it uses, then emits these rows. Claim i is an assertion on entry to i;
line i proves it transfers to every successor of the decoded instruction.
"""
from loop_index import conjunction, execute, facts, pages
from loop_state import TRAPS, extra, intervals, reg


def assertion(i):
    # Carry the actual send arguments until the trap, including the 404 path.
    body = phase(i)
    for start, stop, fd, length in [(192, 198, 28, 449), (207, 213, 28, 101), (309, 315, 16, 47)]:
        if start <= i <= stop:
            size = f"{reg(2)} = {length} ∧ " if i >= start + 2 else ""
            return f"{reg(0)} = {reg(fd)} ∧ {size}({body})"
    return body


def phase(i):
    d = "(slot s.mem g)"
    a = "(story tr g)"
    lag = "0"
    if 281 <= i <= 290:
        lag = "1"
    if i >= 291:
        lag = f"(lagAt g {reg(15)})"
    ok = f"valid {d} {a} {lag}"
    focus = 10 if i <= 166 else 28
    if 236 <= i <= 268:
        focus = 14 if 245 <= i <= 260 else 0
    if i >= 295:
        focus = 16
    test = f"{reg(focus)} = g"
    other = f"({test} → False) → {ok}"
    w = "((s.getX 13#5).setWidth 32).toNat"
    mode = "slotMode s.mem g"
    eq = "conditionHolds 0#4 s.nzcv = true"
    ne = "conditionHolds 1#4 s.nzcv = true"

    def select(goal):
        return f"({other}) ∧ ({test} → {goal})"

    if 164 <= i <= 171:
        return f"{ok} ∧ ({test} → {w} = {mode})"
    if 172 <= i <= 178:
        # EAGAIN rejoins unchanged. Only a positive read on a waiting
        # generation must produce the parser input. Other outcomes close.
        again = "(s.getX 0#5 + 11#64).setWidth 32 = 0#32" if i == 172 else "(s.getX 9#5).setWidth 32 = 0#32"
        if i == 176:
            again = eq
        if i >= 177:
            again = "False"
        parse = f"{mode} ≠ 2" if i <= 173 else f"¬ {eq}" if i == 174 else "True"
        aux = f"{w} = {mode} ∧ " if i <= 173 else ""
        return select(f"{aux}readResult {d} {a} tr g s.mem (s.getX 0#5) ({again}) ({parse})")
    if 179 <= i <= 183:
        return select(f"incoming {d} {a} tr g s.mem {reg(0 if i == 179 else 3)}")
    if 184 <= i <= 198:
        v = f"verdict {a}.1"
        cond = f"(field s.mem g 8).toNat = {v}"
        if i in (187, 189):
            cond = f"{w} = {v}"
        if i == 188:
            cond = f"{w} = {v} ∧ ({eq} → {v} = pending)"
        if i == 190:
            cond = f"¬ {ne} → {v} = serve"
        if i >= 191:
            cond = f"{v} = serve"
        return select(f"reading {d} {a} 0 ∧ ({cond})")
    if 199 <= i <= 202:
        guard = f"{reg(0)} = {reg(2)} → " if i == 199 else f"¬ {ne} → " if i == 200 else ""
        return select(f"{guard}activePage {a} = true")
    if i in (215, 216):
        again = "(s.getX 9#5).setWidth 32 = 0#32" if i == 215 else eq
        return select(f"{again} → {ok}")
    if 204 <= i <= 219 or 236 <= i <= 253 or i in (267, 268, 307, 318, 319, 320):
        # No agreement needed for a doomed or not-yet-installed generation.
        # The EAGAIN tests at 215–216 were handled above.
        return other
    if 254 <= i <= 260:
        parts = ["blank tr g"]
        if i >= 256:
            parts.append(f"{mode} = 1")
        if i >= 257:
            parts.append("field s.mem g 4 = 0#32")
        return select(" ∧ ".join(parts))
    if i == 295:
        return f"{ok} ∧ {reg(16)} = {reg(15)}"
    if i == 292:
        return f"{ok} ∧ ({eq} → {reg(15)} = {reg(25)})"
    if 296 <= i <= 304 or 308 <= i <= 315:
        # x15 has advanced. The current x16 still owes its age or chunk;
        # every other waiting slot uses the new cursor.
        parts = [f"valid {d} {a} 1"]
        if i in (297, 298, 299):
            parts.append(f"{w} = {mode}")
        if i == 298:
            parts.append(f"(({eq}) = ({mode} = 2))")
        if i == 299:
            parts.append(f"{mode} ≠ 2")
        if i == 300:
            parts.append(f"{mode} = 1 ∧ ¬ {ne}")
        if 301 <= i <= 304:
            parts.append(f"{mode} = 1")
        if i in (303, 304):
            parts.append(f"{reg(14)} = (field s.mem g 12).toNat + {i-303}")
        if i >= 308:
            parts.append(f"{mode} = 2")
        return select(f"g < {reg(15)} ∧ " + " ∧ ".join(parts))
    if i in (305, 306, 316, 317):
        guard = {305: "((s.getX 14#5).setWidth 32).toNat < 5",
                 306: "conditionHolds 3#4 s.nzcv = true", 316: f"{reg(0)} = {reg(2)}", 317: eq}
        return select(f"{guard[i]} → {ok}")
    return ok


def edge(i, j, jump=False):
    yield f"refine ⟨{j},by decide +kernel,?_,?_⟩"
    yield "· simp only [pc_set,setW_eq,pc]; refine rfl"
    yield f"simp only [claim{j},setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]"
    yield "refine fun live' ↦ ?_"
    yield "have prev := before live'"
    if i in (191,206,308,193,208,310):
        yield "refine ⟨True.intro,prev⟩" if i in (191,206,308) else "refine ⟨prev.1,rfl,prev.2⟩"
    elif i == 163:
        yield "refine ⟨prev,fun e ↦ modeLoaded (ptr.trans (by simp only [e]))⟩"
    elif i == 165 and jump:
        yield "refine prev.1"
    elif i in (174, 175, 176, 177, 178, 188, 190, 200, 215, 216, 237, 253, 292, 295, 298, 300, 306, 317):
        yield from branch(i, jump)
    elif i in (173, 187, 189, 199, 291, 297, 299, 305, 316):
        yield from flags(i)
    elif i == 246:
        yield "have bd : (s.getX 27#5 + (s.getX 9#5 <<< 2)).toNat + 4 ≤ 268443648 := by"
        yield "  simp only [arena,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow,BitVec.reduceToNat]; omega"
        yield "simp only [storeMiss (p := s.getX 27#5 + (s.getX 9#5 <<< 2)) hg (by omega) (by omega)]; refine prev"
    elif i in (202, 221, 255, 256, 258, 260, 304, 321):
        yield from store(i)
    elif i == 186:
        yield "refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,?_⟩⟩"
        yield "refine Eq.trans ?_ (prev.2 e).2"
        yield "have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*g + 8 := by"
        yield "  simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega"
        yield "simp only [readField addr,BitVec.toNat_setWidth]; omega"
    elif i == 290:
        yield "simp only [lagAt,BitVec.reduceToNat,Nat.not_lt_zero,↓reduceIte]; refine prev"
    elif i == 294:
        yield "refine ⟨prev,True.intro⟩"
    elif i == 296:
        yield "refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2,modeLoaded (ptr.trans (by simp only [e]))⟩⟩"
    elif i == 302:
        yield "refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2.1,(prev.2 e).2.2,?_⟩⟩"
        yield "have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*g + 12 := by"
        yield "  simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega"
        yield "simp only [readField addr,BitVec.toNat_setWidth]; omega"
    elif i == 303:
        yield "refine ⟨prev.1,fun e ↦ ?_⟩"
        yield "have ⟨lt,v,m,num⟩ := prev.2 e"
        yield "refine ⟨lt,v,m,?_⟩"
        yield "simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega"
    else:
        yield "refine prev"


def branch(i, jump):
    if i == 174:
        yield "refine ⟨prev.1,fun e ↦ (prev.2 e).1⟩" if jump else "refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,fun _ ↦ (prev.2 e).2 ‹_›⟩⟩"
    elif i in (175,215):
        yield "refine ⟨prev.1,fun e ↦ ?_⟩"
        if i == 175:
            yield "refine ⟨fun h ↦ (prev.2 e).1 ?_,(prev.2 e).2⟩"
        else:
            yield "refine fun h ↦ prev.2 e ?_"
        yield "refine BitVec.eq_of_toNat_eq (Eq.mp (testEQ _ 0#32) h)"
    elif i in (176,216):
        if jump:
            yield "refine (Decidable.em ((s.getX 28#5).toNat = g)).elim (fun e ↦ ?_) prev.1"
            yield "refine (prev.2 e).1 ‹_›" if i == 176 else "refine prev.2 e ‹_›"
        elif i == 176:
            yield "refine ⟨prev.1,fun e ↦ ⟨fun h ↦ False.elim h,(prev.2 e).2⟩⟩"
        else:
            yield "refine prev.1"
    elif i == 178:
        yield "refine prev.1" if jump else "refine ⟨prev.1,fun e ↦ (prev.2 e).2 True.intro (read untaken).1 (read untaken).2⟩"
    elif i == 188:
        if jump:
            yield "refine (Decidable.em ((s.getX 28#5).toNat = g)).elim (fun e ↦ ?_) prev.1"
            yield "refine .inl ⟨(prev.2 e).1,(prev.2 e).2.2 ‹_›⟩"
        else:
            yield "refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2.1⟩⟩"
    elif i in (190,200):
        if jump:
            yield "refine prev.1"
        elif i == 190:
            yield "refine ⟨prev.1,fun e ↦ ⟨(prev.2 e).1,(prev.2 e).2 ‹_›⟩⟩"
        else:
            yield "refine ⟨prev.1,fun e ↦ prev.2 e ‹_›⟩"
    elif i == 237 and jump:
        yield "refine prev (fun e ↦ ?_)"
        yield "have lt := Eq.mp sign ‹_›"
        yield "simp only [BitVec.toInt,BitVec.toNat_setWidth,e] at lt; omega"
    elif i == 253:
        yield "simp only [tail253] at tail"
        yield "refine ⟨prev,fun e ↦ e ▸ tail⟩"
    elif i == 292:
        if jump:
            yield "have e := prev.2 ‹_›"
            yield "have lt := top g (mem.mp live')"
            yield "have ok := prev.1"
            yield "simp only [lagAt,e,lt,↓reduceIte] at ok; refine ok"
        else:
            yield "refine prev.1"
    elif i == 295:
        yield "have n := prev.2"
        yield "have bd := water.1"
        yield "have inc : (s.getX 15#5 + 1#64).toNat = (s.getX 15#5).toNat + 1 := by"
        yield "  simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega"
        yield "simp only [inc]"
        yield "refine ⟨fun miss ↦ ?_,fun hit ↦ ⟨by omega,?_⟩⟩"
        yield "· have diff : g ≠ (s.getX 15#5).toNat := fun e ↦ miss (n.trans e.symm)"
        yield "  simp only [stepLag diff]; refine prev.1"
        yield "· have ok := prev.1"
        yield "  simp only [lagAt,show ¬ g < (s.getX 15#5).toNat from by omega,↓reduceIte] at ok"
        yield "  refine ok"
    elif i == 298:
        yield "refine ⟨prev.1,fun e ↦ ?_⟩"
        yield "have ⟨lt,v,w,test⟩ := prev.2 e"
        if jump:
            yield "refine ⟨lt,v,Eq.mp test ‹_›⟩"
        else:
            yield "refine ⟨lt,v,w,fun two ↦ ‹¬ conditionHolds 0#4 s.nzcv = true› (Eq.mpr test two)⟩"
    elif i in (300, 306, 317):
        if jump:
            yield "refine (Decidable.em ((s.getX 16#5).toNat = g)).elim (fun e ↦ ?_) prev.1"
            yield "refine False.elim ((prev.2 e).2.2.2 ‹_›)" if i == 300 else "refine prev.2 e ‹_›"
        elif i == 300:
            yield "refine ⟨prev.1,fun e ↦ ?_⟩"
            yield "have ⟨lt,v,one,_⟩ := prev.2 e"
            yield "refine ⟨lt,v,one⟩"
        else:
            yield "refine prev.1"
    else:
        yield "refine prev"


def flags(i):
    if i == 173:
        yield "refine ⟨prev.1,fun e ↦ ?_⟩"
        yield "have ⟨w,again,parse⟩ := prev.2 e"
        yield "refine ⟨again,fun no ↦ parse (fun two ↦ no (Eq.mpr (testEQ _ 2#32) (w.trans two)))⟩"
    elif i in (187,189):
        yield "refine ⟨prev.1,fun e ↦ ?_⟩"
        yield "have ⟨wait,w⟩ := prev.2 e"
        if i == 187:
            yield "refine ⟨wait,w,fun h ↦ w.symm.trans (Eq.mp (testEQ _ 0#32) h)⟩"
        else:
            yield "refine ⟨wait,fun h ↦ w.symm.trans ?_⟩"
            yield "refine Decidable.byContradiction (fun no ↦ h (Eq.mpr (testNE _ 1#32) no))"
    elif i == 199:
        yield "refine ⟨prev.1,fun e h ↦ prev.2 e ?_⟩"
        yield "simp only [loopFlags,cond_ne_mk,decide_eq_false_iff_not] at h"
        yield "refine congrArg BitVec.toNat (Decidable.byContradiction h)"
    elif i == 291:
        yield "refine ⟨prev,fun h ↦ ?_⟩"
        yield "simp only [loopFlags,cond_eq_mk,decide_eq_true_eq] at h"
        yield "refine congrArg BitVec.toNat h"
    elif i == 297:
        yield "refine ⟨prev.1,fun e ↦ ?_⟩"
        yield "have ⟨lt,v,w⟩ := prev.2 e"
        yield "refine ⟨lt,v,w,(testEQ _ 2#32).trans ?_⟩"
        yield "simp only [w,BitVec.reduceToNat]"
    elif i == 299:
        yield "refine ⟨prev.1,fun e ↦ ?_⟩"
        yield "have ⟨lt,v,w,no⟩ := prev.2 e"
        yield "have modes := (b.2.2.2 _ hg).1 (mem.mp live')"
        yield "have one := modes.elim (fun h ↦ h) (fun two ↦ False.elim (no two))"
        yield "refine ⟨lt,v,one,fun h ↦ ?_⟩"
        yield "refine (Eq.mp (testNE _ 1#32) h) (w.trans one)"
    elif i == 305:
        yield "refine ⟨prev.1,fun e h ↦ prev.2 e (Eq.mp (testAge _) h)⟩"
    elif i == 316:
        yield "refine ⟨prev.1,fun e h ↦ prev.2 e ?_⟩"
        yield "simp only [loopFlags,cond_eq_mk,decide_eq_true_eq] at h"
        yield "refine congrArg BitVec.toNat h"
    else:
        yield "refine prev"


def store(i):
    if i in (221,321):
        r = 28 if i == 221 else 16
        yield "have ⟨xs,nd,inXs,e,settle⟩ := b"
        yield "have bound := settle.2.2.1 _ inXs"
        yield "have member' := mem.mp live'"
        yield "simp only [e] at member'"
        yield f"have miss : {reg(r)} ≠ g := fun eq ↦ absentErase _ nd (eq.symm ▸ member')"
        yield "simp only [storeMiss (p := s.getX 12#5) hg (by omega) (by omega)]"
        yield "refine prev"
    elif i == 304:
        yield "have bound := b.2.2.1 _ member"
        yield "have addr : (s.getX 12#5 + (s.getX 9#5 <<< 2)).toNat = 268443648 + 16*(s.getX 16#5).toNat + 12 := by"
        yield "  simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega"
        yield "refine ⟨fun miss ↦ ?_,fun hit young ↦ ?_⟩"
        yield "· have diff : (s.getX 16#5).toNat ≠ g := miss"
        yield "  simp only [storeMiss (p := s.getX 12#5 + (s.getX 9#5 <<< 2)) hg (by omega) (by omega)]"
        yield "  refine prev.1 miss"
        yield "· have ⟨lt,v,m,num⟩ := prev.2 hit"
        yield "  simp only [lagAt,lt,↓reduceIte]"
        yield "  refine ageWrite hg (addr.trans (by simp only [hit])) v m ?_ young"
        yield "  have bound' : (field s.mem g 12).toNat < 5 := (validWaiting v m).2.2.1"
        yield "  simp only [getW_eq,BitVec.toNat_setWidth]; omega"
    elif i == 202:
        yield "refine (Decidable.em ((s.getX 28#5).toNat = g)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)"
        yield "· refine .inr ⟨?_,prev.2 hit⟩"
        yield "  refine (updateMode (w := s.getW 9#5) hg (ptr.trans (by simp only [hit]))).1.trans (congrArg BitVec.toNat mode)"
        yield "· simp only [storeMiss (p := s.getX 12#5) hg (by omega) (by omega)]; refine prev.1 miss"
    else:
        off = (i-254)*2 if i != 255 else 0
        p = "s.getX 12#5"
        if i == 255:
            yield "have ⟨_,_,young,_⟩ := b"
        else:
            p += " + (s.getX 9#5 <<< 2)"
            yield f"have addr : ({p}).toNat = 268443648 + 16*(s.getX 14#5).toNat + {off} := by"
            yield "  simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; omega"
        if i == 260:
            yield "refine (Decidable.em ((s.getX 14#5).toNat = g)).elim (fun hit ↦ ?_) (fun miss ↦ ?_)"
        else:
            yield "refine ⟨fun miss ↦ ?_,fun hit ↦ ?_⟩"
        miss = ["· have diff : (s.getX 14#5).toNat ≠ g := miss",
                f"  simp only [storeMiss (p := {p}) hg (by omega) (by omega)]",
                "  refine prev.1 miss"]
        if i != 260:
            yield from miss
        if i == 255:
            yield "· refine ⟨prev.2 hit,?_⟩"
            yield "  refine (updateMode (w := s.getW 9#5) hg (ptr.trans (by simp only [hit]))).1.trans (congrArg BitVec.toNat mode)"
        else:
            yield f"· refine init{off} hg (addr.trans (by simp only [hit])) (prev.2 hit)"
        if i == 260:
            yield from miss


def embedded(i, w):
    yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
    yield "  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)"
    if i == 286:
        yield "  simp only [boundary] at call"
        yield "  cases call"
        yield from ("  " + line for line in edge(i, i+1))
        return
    if i == 183:
        yield """  have ⟨_,ret,_,_,fd,_,_,frame⟩ := parseReturn pc sp lit client len st val buf call
  refine ⟨184,by decide +kernel,ret,?_⟩
  have ⟨ls,ep,tm,n,ws,o,nd,start',run'⟩ := past
  have done := parseTransfer_proof ep n _ ws o tr s start'.1.1 run' pc
  simp only [boundary,bodyRun,pc] at call
  have ⟨k,log,r⟩ := call
  have ⟨_,_,_,_,parser,code,rest⟩ := done.2 k t log r
  have ⟨age',other⟩ := rest g hg
  simp only [claim184,fd]
  refine fun live' ↦ ⟨fun miss ↦ ?_,fun hit ↦ ?_⟩
  · have keep := other (fun e ↦ miss e.symm)
    simp only [slot,age',keep,frame g hg]
    refine (before live').1 miss
  · have ⟨one,young,ageEq,clean',feed',_⟩ := (before live').2 hit
    have eq : (s.xn 28).toNat = g := hit
    simp only [eq] at parser code
    have state := feed' s rfl
    refine ⟨⟨(frame _ hg).trans one,parser.trans state.symm,?_,?_,clean'⟩,code.trans (congrArg verdict state.symm)⟩
    · simp only [slot,age']; refine young
    · simp only [slot,age']; refine ageEq"""
    else:
        progress = "countProgress_proof s sp tbl out count" if i == 284 else "renderProgress_proof s sp lit.2.1 dest"
        cell = "slots" if i == 284 else "render"
        yield f"  have done := {progress}"
        yield "  simp only [boundary,bodyRun,pc] at call"
        yield "  have ⟨k,log,r⟩ := call"
        yield "  have ⟨_,ret,_,_,fp,_⟩ := done.2 k t log r"
        yield f"  refine ⟨{i+1},by decide +kernel,ret,?_⟩"
        yield "  have same : slot t.mem g = slot s.mem g := by"
        yield "    refine slotExt hg fun a lo hi ↦ fp.2.2 a (fun h ↦ ?_)"
        yield f"    simp only [tick.{cell}.within] at h"
        yield "    omega"
        yield f"  simp only [claim{i+1},same]; refine before"


def syscall(i):
    yield f"  have tag : (s.getX 8).toNat = {TRAPS[i]} := tag"
    yield """  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)
  have shape := classifyTrap s trail water arena lit os.1
  have frame := replySlot hg shape os"""
    yield f"  refine ⟨{i+1},by decide +kernel,?_,?_⟩"
    yield "  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl"
    regs = [2, 9, 13, 14, 15, 16, 28]
    keep = ",".join(f"svcRegs os {r}#5 (by decide +kernel)" for r in regs)
    yield f"  simp only [claim{i+1},frame,{keep}]"
    yield "  refine fun after ↦ ?_"
    if i == 280:
        yield """  have ⟨_,_,_,_,nr,clock,_⟩ :=
    blockAt (start := 277) (n := 3) trail pc (by decide +kernel) (by decide +kernel) clockArgs_proof
  have call : request s = .clockGettime := by simp only [request,nr,clock]; refine rfl
  have k := os.2.2.1
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  simp only [snocStory live' ev no]
  cases ev with
  | mk x r =>
    cases c
    cases r <;> simp only [kernelReply,call] at k <;> first | refine tickValid (before live') g _ | cases k.2"""
        return
    if i == 235:
        yield """  refine fun miss ↦ ?_
  have call : request s = .accept4 (s.getX 0).toNat := by
    simp only [request,tag] at shape
    simp only [request,tag]
    split at shape <;> first | simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte] | refine False.elim shape
  have c := os.2.1.trans call
  have k := os.2.2.1
  have x : t.getX 0#5 = resultX ev.ret := (congrArg (fun u : State => u.getX 0#5) os.2.2.2).trans rfl
  have no : ev.acceptedAs g = false := by
    cases r : ev.ret <;> simp only [Step.acceptedAs,c,r]
    simp only [kernelReply,call,r] at k
    simp only [x,r,(smallResult _ k.2.1).2] at miss
    refine neqBool miss
  have ⟨live',same⟩ := sameStory after no (by simp only [received,c]) (by simp only [sent,c])
    (by simp only [ended,c]) (by simp only [ticked,c])
  simp only [same]; refine before live'"""
        return
    if i in (144,252):
        yield """  have c := os.2.1
  simp only [request,tag] at c
  have no : ev.acceptedAs g = false := by split at c <;> simp only [Step.acceptedAs,c]
  have ⟨live',same⟩ := sameStory after no (by split at c <;> simp only [received,c])
    (by split at c <;> simp only [sent,c]) (by split at c <;> simp only [ended,c])
    (by split at c <;> simp only [ticked,c])
  simp only [same]; refine before live'"""
        return
    if i in (219,268,320):
        yield """  have c := os.2.1
  simp only [request,tag] at c
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have miss := (oldLive after no).2
  simp only [Step.closes,c] at miss
  have ⟨live',same⟩ := sameStory after no (by simp only [received,c]) (by simp only [sent,c])
    (by simp only [ended,c]) (by simp only [ticked,c])
  simp only [same]
  refine before live' (fun eq ↦ ?_)"""
        if i != 268:
            yield f"  have a : s.getX 0 = s.getX {28 if i == 219 else 16}#5 := arg"
            yield "  simp only [a] at miss"
        yield "  refine Bool.false_ne_true (miss.symm.trans (beq_iff_eq.mpr eq))"
        return
    if i in (171,274):
        if i == 171:
            yield """  simp only [tail171] at tail
  have arg : s.getX 0 = s.getX 28#5 := tail
  have modeEq : slotMode t.mem g = slotMode s.mem g := congrArg Prod.fst frame
  simp only [modeEq]
  have ⟨x,bx,_,_,nr,_,ptr',size,_⟩ :=
    blockAt (start := 167) (n := 4) trail pc (by decide +kernel) (by decide +kernel) readArgs_proof
  have call : request s = .read (s.getX 28#5).toNat 4096 := by
    simp only [request,nr,size,arg]; refine rfl"""
        else:
            yield """  have ⟨ls,ep,tm,n,ws,o,nd,start',run'⟩ := past
  have ⟨call,disjoint⟩ := (setupSurvives_proof ls ep tm n ws o tr s nd start'.1 run').2.2 start'.2.1 pc"""
        yield """  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1"""
        if i == 171:
            yield """  have prev := before live'
  refine ⟨fun miss ↦ ?_,fun hit ↦ ⟨prev.2 hit,?_⟩⟩
  · refine readOther after c miss prev.1
  · simp only [hit] at call
    refine clientRead os call ?_ live' prev.1
    have base : s.getX 27 = 268435456#64 := arena
    simp only [ptr',bx,base]; refine rfl"""
        else:
            yield """  have k := (prefixSafety_proof ep n _ ws o tr s start'.1.1.1 run').1
  have diff := disjoint g ((generations_proof ls ep tm tr g nd k).2.1.mpr live')
  refine readOther after c (fun e ↦ diff e.symm) (before live')"""
        return
    yield """  have call : request s = .sendto (s.getX 0#5).toNat (payload s (s.getX 1).toNat (s.getX 2).toNat) := by
    simp only [request,tag] at shape
    simp only [request,tag]
    split at shape <;> first | (simp only [‹_ ∧ _ ∧ _›,and_true,↓reduceIte]; refine rfl) | refine False.elim shape
  have c := os.2.1.trans call
  have no : ev.acceptedAs g = false := by simp only [Step.acceptedAs,c]
  have live' := (oldLive after no).1
  have ⟨fd,size,prev⟩ := before live'
  simp only [fd] at c call"""
    if i == 213:
        yield "  refine fun miss ↦ sendOther after c miss (prev miss)"
        return
    yield """  refine ⟨fun miss ↦ sendOther after c miss (prev.1 miss),fun hit full ↦ ?_⟩
  simp only [hit] at call
  have len : (payload s (s.getX 1).toNat (s.getX 2).toNat).length = (s.getX 2#5).toNat := by
    simp only [payload,List.length_map,List.length_range]; refine rfl
  have ret := sendFull os call (by omega) (full.trans len.symm)
  have update := updatedSend os live' call ret"""
    if i == 198:
        yield """  have ⟨ls,ep,tm,n,ws,o,nd,start',run'⟩ := past
  have header := (headerAtSend_proof ep n _ ws o tr s start'.1.1 start'.2.2 run' pc).1
  have eq := (Call.sendto.inj (call.symm.trans header)).2
  simp only [update,eq]
  refine promotePage (prev.2 hit).1 (prev.2 hit).2"""
    else:
        yield """  have ⟨lt,v,two⟩ := prev.2 hit
  simp only [update,lagAt,lt,↓reduceIte]
  refine wholeChunk v two _"""


def generate(words, decode):
    shapes = {}
    names = []
    for i in range(137, 324):
        form = assertion(i)
        names.append(shapes.setdefault(form, f"phaseAt{i}"))
    for form, name in shapes.items():
        yield f"def {name} (g : Nat) (tr : Trace) (s : State) : Prop := isConn tr g = true → {form}"
    yield "def historyAt (g : Nat) (tr : Trace) (i : Nat) (s : State) : Prop :="
    yield from pages(names)
    yield "  page.getD (k % 16) (fun _ _ _ => False) g tr s"
    for i in range(137, 324):
        yield f"theorem claim{i} (g tr s) : historyAt g tr {i} s = (isConn tr g = true → {assertion(i)}) := rfl"
    for i, w in enumerate(words, 137):
        yield f"theorem line{i} : Line historyAt {i} := by"
        yield "  refine fun s g tr pc hg cp before ↦ ?_"
        yield "  have ⟨past,ctx,inv,tail,cs,old,mem⟩ := cp"
        yield "  have ⟨table,arena,sp,lit,water,trail⟩ := ctx"
        yield f"  simp only [claim{i}] at before"
        yield f"  simp only [book{i}] at old"
        yield "  have " + conjunction(["b", *extra(i)]) + " := old"
        if i in TRAPS:
            yield from syscall(i)
            continue
        yield f"  simp only [card{i}] at inv"
        yield "  have " + conjunction([k if k != "slot" else "ptr" for k in facts(i)]) + " := inv"
        if i in (183, 284, 286, 289):
            yield from embedded(i, w)
            continue
        d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
        yield from execute(i, w, d, book_edge=edge, route=True, history=True)
        if not d.startswith(".b "):
            yield from ("  " + line for line in edge(i, i+1))
    yield from intervals(137, 324, "history", "line", "Line historyAt")
    yield """
theorem observed {ls ep tm n ws s tr t} (nd : (ls ++ [ep,tm]).Nodup) (setup : serviceStart s tm)
    (run' : prefixRun ep n (ls ++ [ep,tm]) ws s tr t) {g} (hg : g < 43064) :
    Located (historyAt g tr) t := by
  refine walkHistory history137to324 nd setup hg n 0 [] s tr t ⟨rfl,rfl⟩
    ⟨137,by decide +kernel,setup.1.1.1,?_⟩ run'
  simp only [claim137]
  refine fun bad ↦ False.elim (Bool.false_ne_true bad)

theorem parserHistory_proof : parserHistory := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have here := locate (atBook ls ep tm n ws s tr t nd setup.1 run').1 pc (by omega)
  simp only [book183] at here
  have mem := here.2.2
  have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)
  simp only [claim183] at obs
  have ⟨one,young,_,_,fed,prior⟩ := (obs (List.mem_filter.mp mem).2).2 True.intro
  have ⟨h,last,live,st,v,age'⟩ := prior t rfl
  refine ⟨h,last,live,one,⟨st,v,young,age'.symm⟩,fed t rfl⟩

theorem servingSnapshot_proof : servingSnapshot := by
  refine snapshotFrom (fun ls ep tm n ws s tr t nd setup run' pc g hg live ↦ ?_)
  have obs := locate (observed nd setup run' hg) pc (by omega)
  simp only [claim284] at obs
  refine obs live

theorem waitingFrontier_proof : waitingFrontier := by
  refine fun ls ep tm n ws s tr t nd setup run' g mem one ↦ ?_
  have live := (List.mem_filter.mp mem).2
  have loc := (atBook ls ep tm n ws s tr t nd setup.1 run').1
  refine ⟨fun sites ↦ ?_,fun pc ↦ ?_⟩
  · refine sites.elim (fun pc ↦ ?_) (fun sites ↦ sites.elim (fun pc ↦ ?_) (fun sites ↦ sites.elim (fun pc ↦ ?_) (fun pc ↦ ?_)))"""
    for i in (137, 149, 171, 280, 291):
        pad = "    " if i != 291 else "  "
        yield pad + "· have here := locate loc pc (by omega)"
        yield pad + f"  simp only [book{i}] at here"
        yield pad + "  have obs := locate (observed nd setup run' (here.1.2.2.1 _ mem)) pc (by omega)"
        yield pad + f"  simp only [claim{i}] at obs"
        val = "(obs live).1" if i == 171 else "(obs live)"
        yield pad + f"  refine validWaiting {val} one"
