"""Wake queue, credits for remaining calls and the fd currently in hand."""

from loop_index import conjunction, execute, facts
from loop_state import TRAPS, intervals, reg
from loop_trace import assertions


def form(i):
    if i <= 144:
        return "finished ls tr"
    if i == 145:
        return "returned ls tm tr s.mem (s.getX 0#5)"
    if i == 146:
        return (f"(¬ conditionHolds 13#4 s.nzcv = true → queue ls tm tr s.mem {reg(0)} 0 none 0 0) ∧ "
                "(conditionHolds 13#4 s.nzcv = true → finished ls tr)")
    n = reg(0 if i == 147 else 22)
    cur = "0" if i <= 148 else reg(23)
    hand, c, d, extra = "none", "0", "0", ""
    f, k = reg(10), reg(16)
    if i == 150:
        extra = f" ∧ (conditionHolds 0#4 s.nzcv = true → {cur} = {n})"
    if 154 <= i <= 171:
        hand = f"(some {f if i < 167 else reg(28)})"
        if i == 154:
            cur = f"({cur}+1)"
        c = f"(if {f} = tm then 87000 else 128)" if i <= 156 else "128"
        d = f"(if {f} ∈ ls then 64 else 0)" if i <= 159 else "0"
        if i <= 156:
            extra = f" ∧ {f} < 2^32"
        if i == 156:
            extra += f" ∧ (conditionHolds 0#4 s.nzcv = true ↔ {f} = tm)"
        if 157 <= i <= 165:
            extra = f" ∧ {f} ≠ tm"
        if i == 157:
            extra += f" ∧ {f} < 2^32"
        if i in (158,159):
            test = "((s.getX 11#5).setWidth 32).toNat < 8" if i == 158 else "conditionHolds 3#4 s.nzcv = true"
            extra += f" ∧ ({test} ↔ {f} ∈ ls)"
        if 160 <= i <= 165:
            extra += f" ∧ {f} ∉ ls"
        if i in (161,164,165):
            test = {161:"conditionHolds 2#4 s.nzcv = true",164:"((s.getX 13#5).setWidth 32).toNat = 0",165:"conditionHolds 0#4 s.nzcv = true"}[i]
            extra += f" ∧ ({test} → isConn tr {f} ≠ true)"
    if 172 <= i <= 219:
        c = "2" if i <= 198 or 204 <= i <= 213 or i in (215,216) else "1"
    if 224 <= i <= 269:
        l = reg(10 if i == 224 else 15)
        extra = f" ∧ {l} ∈ ls"
        if i <= 225:
            hand,c,d = f"(some {l})","128","64"
        else:
            extra += f" ∧ {k} ≤ 64"
            if i == 227:
                extra += f" ∧ (conditionHolds 0#4 s.nzcv = true ↔ {k} = 64)"
            if i == 228:
                extra += f" ∧ {k} < 64"
            if 230 <= i <= 235:
                extra += f" ∧ {reg(0)} = {l}"
            if i <= 228:
                hand = f"(if {k} = 0 then some {l} else none)"
            elif i <= 235:
                hand = f"(some {l})"
            d = f"({65 if 229 <= i <= 235 else 64} - {k})"
            spare = 2 if 229 <= i <= 235 else 1 if 236 <= i <= 252 or i in (267,268) else 0
            c = f"(2 * (64 - {k}) + {spare})"
    if i >= 270:
        if i <= 274:
            hand = "(some tm)"
        if i <= 290:
            c = str(87000 if i <= 274 else 86999 if i <= 280 else 86998)
        else:
            spare = 0 if i <= 295 or i >= 321 else 1 if 316 <= i <= 320 else 2
            c = f"(2 * (43064 - {reg(15)}) + {spare})"
    return f"queue ls tm tr s.mem {n} {cur} {hand} {c} {d}{extra}"


def edge(i,j,jump=False):
    yield f"refine ⟨{j},by decide +kernel,?_,?_⟩"
    yield "· simp only [pc_set,setW_eq,pc]; refine rfl"
    if i < 144 or j == 137:
        term = "prev.2 ‹_›" if i == 146 else "prev"
        if i == 150:
            yield "have eq := prev.2 ‹_›"
            yield "have v := prev.1"
            yield "simp only [eq] at v"
            term = "queueEnd v"
        yield f"refine Eq.mpr (wake{j} ls ep tm tr _) ({term})"
        return
    yield f"simp only [wake{j},setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]"
    if i == 145:
        yield "refine ⟨fun h ↦ prev.1 (notLE h),prev.2⟩"
    elif i == 146:
        yield "refine prev.1 untaken"
    elif i == 149:
        yield "refine ⟨prev,fun h ↦ ?_⟩"
        yield "simp only [loopFlags,cond_eq_mk,decide_eq_true_eq] at h"
        yield "refine congrArg BitVec.toNat h"
    elif i == 150:
        yield "refine prev.1"
    elif i == 153:
        yield "have e := eventLoad arena idx"
        yield "simp only [e]"
        yield "refine ⟨queueLoad prev cursor,BitVec.isLt _⟩"
    elif i in (154,228,295):
        r = {154:23,228:16,295:15}[i]
        if i == 228:
            yield "have ⟨v,l,le,lt⟩ := prev"
        if i == 295:
            yield "have hi := water.1"
        yield f"have inc : (s.getX {r}#5 + 1#64).toNat = {reg(r)} + 1 := by simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega"
        yield "simp only [inc]"
        if i == 228:
            yield "refine ⟨?_,l,by omega⟩"
            yield "split at v"
            yield "· refine queuePay v (by omega) (by omega)"
            yield "· refine carryHand (queuePay v (by omega) (by omega))"
        else:
            yield "refine prev" if i == 154 else "refine queuePay prev (by omega) (by omega)"
    elif i == 155:
        yield "have ⟨o,n,start,run'⟩ := past"
        yield "have timer := (setupSurvives_proof ls ep tm n _ o tr s start.2.1 start.1.1 run').1"
        yield "refine ⟨prev.1,prev.2,?_⟩"
        yield "simp only [loopFlags,cond_eq_mk,decide_eq_true_eq,timer,← start.1.2.1]"
        yield "refine ⟨congrArg BitVec.toNat,BitVec.eq_of_toNat_eq⟩"
    elif i == 156:
        yield "have ⟨v,small,h⟩ := prev"
        if jump:
            yield "have e := h.mp ‹_›"
            yield "simp only [e,↓reduceIte] at v"
            yield "refine queuePay v (by omega) (Nat.zero_le _)"
        else:
            yield f"have ne : {reg(10)} ≠ tm := fun e ↦ ‹¬ conditionHolds 0#4 s.nzcv = true› (h.mpr e)"
            yield "simp only [ne,↓reduceIte] at v"
            yield "refine ⟨v,ne,small⟩"
    elif i == 157:
        yield "refine ⟨prev.1,prev.2.1,?_⟩"
        yield "refine listenerTest past prev.2.2"
    elif i == 158:
        yield "refine ⟨prev.1,prev.2.1,?_⟩"
        yield "refine Iff.trans (Iff.of_eq (underEight ((s.getX 11#5).setWidth 32))) prev.2.2"
    elif i == 159:
        yield "have ⟨v,ne,h⟩ := prev"
        if jump:
            yield "have p := h.mp ‹_›"
            yield "simp only [p,↓reduceIte] at v"
            yield "refine ⟨v,p⟩"
        else:
            yield f"have p : {reg(10)} ∉ ls := fun e ↦ ‹¬ conditionHolds 3#4 s.nzcv = true› (h.mpr e)"
            yield "refine ⟨queuePay v (by omega) (Nat.zero_le _),ne,p⟩"
    elif i == 160:
        yield "refine ⟨prev.1,prev.2.1,prev.2.2,fun h live ↦ ?_⟩"
        yield "simp only [cmp_cs] at h"
        yield "refine Nat.not_le_of_lt (old.2 _ ((members _).mpr live)) h"
    elif i in (161,165):
        yield "have ⟨v,ne,p,dead⟩ := prev"
        yield "refine queueSkip v ne p (dead ‹_›)" if jump else ("refine ⟨v,ne,p⟩" if i == 161 else "refine v")
    elif i == 163:
        yield "refine ⟨prev.1,prev.2.1,prev.2.2,fun h live ↦ ?_⟩"
        yield "have mode := (old.1.2.2.2 _ client).1 ((members _).mpr live)"
        yield "have eq := modeLoaded (m := s.mem) ptr"
        yield "omega"
    elif i == 164:
        yield "refine ⟨prev.1,prev.2.1,prev.2.2.1,fun h ↦ prev.2.2.2 (Eq.mp (testEQ _ 0#32) h)⟩"
    elif i == 225:
        yield "refine ⟨prev.1,prev.2,by decide +kernel⟩"
    elif i == 226:
        yield "refine ⟨prev.1,prev.2.1,prev.2.2,?_⟩"
        yield "have le := prev.2.2"
        yield "refine Iff.trans (Iff.of_eq (testEQ ((s.getX 16#5).setWidth 32) 64#32)) ?_"
        yield "simp only [BitVec.toNat_setWidth,BitVec.reduceToNat]"
        yield "refine ⟨fun _ ↦ by omega,fun _ ↦ by omega⟩"
    elif i == 227:
        yield "have ⟨v,l,le,h⟩ := prev"
        if jump:
            yield "have eq := h.mp ‹_›"
            yield "simp only [eq,↓reduceIte,show ¬ (64:Nat) = 0 from by omega] at v"
            yield "refine v"
        else:
            yield f"have ne : {reg(16)} ≠ 64 := fun e ↦ ‹¬ conditionHolds 0#4 s.nzcv = true› (h.mpr e)"
            yield "refine ⟨v,l,le,by omega⟩"
    elif i == 229:
        yield "refine ⟨prev.1,prev.2.1,prev.2.2,True.intro⟩"
    elif j == 226:
        yield "have ⟨v,l,le⟩ := prev"
        yield "refine ⟨?_,l,le⟩"
        yield "split <;> first | refine v | refine carryHand v"
    elif i in (202,221,246,255,256,258,260,304,321):
        if i in (255,256,258,260,304,321):
            yield "have ⟨lo,hi⟩ := " + ("alloc" if i < 290 else "tick")
        if 224 <= i <= 269:
            yield "refine ⟨queueFrame prev.1 ?_,prev.2⟩"
        else:
            yield "refine queueFrame prev ?_"
        if i in (202,221,255,321):
            yield "refine eventStore (by omega) (by omega)"
        else:
            yield "refine eventStore ?_ ?_ <;> simp only [arena,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,BitVec.reduceToNat,Nat.reducePow] <;> omega"
    elif i in (147,148,166,224):
        yield "refine prev"
    elif j == 149 or form(i) != form(j):
        yield "refine queuePay prev.1 (Nat.zero_le _) (Nat.zero_le _)" if i == 237 else "refine queuePay prev (by omega) (by omega)"
    else:
        yield "refine prev"


def body(i,w):
    yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
    yield "  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)"
    if i == 286:
        yield "  simp only [boundary] at call"
        yield "  cases call"
        yield from ("  "+line for line in edge(i,i+1))
        return
    kind,args = {183:("parse","_ sp lit.1 client st val buf len"),284:("slots","sp tbl out count"),
                 289:("render","sp lit.2.1 dest")}[i]
    name = "count" if i == 284 else kind
    yield f"  have done := {name}Progress_proof s {args}"
    yield "  simp only [boundary,bodyRun,pc] at call"
    yield "  have ⟨k,log,r⟩ := call"
    yield "  have ⟨_,ret,_,regs,fp,_⟩ := done.2 k t log r"
    yield f"  refine ⟨{i+1},by decide +kernel,ret,?_⟩"
    for r in (22,23):
        yield f"  have x{r} : t.getX {r}#5 = s.getX {r}#5 := regs {r} (by omega) (by omega)"
    yield f"  simp only [wake{i+1},x22,x23]"
    yield "  refine queueFrame prev (eventBytes fun a lo hi ↦ ?_)"
    yield "  refine fp.2.2 a ?_" + (" ?_" if i == 183 else "")
    if i == 183:
        yield "    <;> simp only [State.xn,tick.parse.within] <;> omega"
    else:
        yield f"  simp only [tick.{kind}.within]; omega"


def syscall(i):
    yield "  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)"
    yield f"  refine ⟨{i+1},by decide +kernel,?_,?_⟩"
    yield "  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl"
    yield "  have shape := classifyTrap s trail water arena lit os.1"
    regs = [22,23] + ([15,16] if 224 <= i <= 269 else [15] if i >= 315 else [])
    yield f"  simp only [wake{i+1},"+",".join(f"svcRegs os {r}#5 (by decide +kernel)" for r in regs)+"]"
    yield "  have c := os.2.1"
    yield f"  have nr : (s.getX 8).toNat = {TRAPS[i]} := old.2.2" + (".1" if i in (171,198,213,219,315,320,252) else "")
    yield "  simp only [request,nr] at c"
    yield "  have ne : notWait ev := by"
    yield "    refine fun e n ↦ ?_"
    yield "    simp only [c]"
    yield "    " + ("split <;> " if i not in (171,219,268,274,320) else "") + "refine fun x ↦ by cases x"
    if i == 235:
        yield "  have ⟨v,l,le,fd⟩ := prev"
        yield "  refine ⟨queueStep os shape ne v ?_ (by omega) (by split <;> omega),l,le⟩"
        yield "  refine fun g h ↦ ?_"
        yield "  cases Option.some.inj h"
        yield "  have call := acceptCall past pc os.1"
        yield "  have fd' : (s.getX 0).toNat = (s.getX 15#5).toNat := fd"
        yield "  simp only [touches,os.2.1,call,fd',selfNat,List.contains_iff_mem,l,Bool.true_and]"
        return
    yield "  have no : accepts ev = false := by"
    if i not in (171,219,268,274,320):
        yield "    split at c <;> simp only [accepts,c]"
    else:
        yield "    simp only [accepts,c]"
    if i in (252,268):
        yield "  refine ⟨queueStep os shape ne prev.1 (fun _ h ↦ by cases h) (by omega) ?_,prev.2⟩"
    elif i in (171,274):
        yield "  refine queueStep os shape ne prev ?_ (by omega) ?_"
        yield "  · refine fun g h ↦ ?_"
        yield "    cases Option.some.inj h"
        yield "    have ⟨o,n,start,run'⟩ := past"
        call = "(clientDuties_proof ls ep tm o n tr s start run').2.1 pc" if i == 171 else "(immediateDuties_proof ls ep tm o n tr s start run' os.1).2.1 pc"
        yield f"    have call := ({call}).1"
        yield "    simp only [touches,os.2.1,call,selfNat]"
    else:
        yield "  refine queueStep os shape ne prev (fun _ h ↦ by cases h) (by omega) ?_"
    yield "  simp only [no,Bool.false_eq_true,↓reduceIte]; omega"


def generate(words,decode):
    yield from assertions({i:form(i) for i in range(137,324)},"wake")
    yield "def WakeRow (i : Nat) : Prop := i ≠ 144 → Audit wakeInv i"
    for i,w in enumerate(words,137):
        yield f"theorem visit{i} : WakeRow {i} := by"
        if i == 144:
            yield "  refine fun ne ↦ False.elim (ne rfl)"
            continue
        yield "  refine fun _ ls ep tm tr s pc cp prev ↦ ?_"
        yield f"  simp only [wake{i}] at prev"
        if i in TRAPS or i in (153,154,155,157,160,163,183,202,221,246,255,256,258,260,284,289,293,295,304,321):
            yield "  have ⟨past,ctx,inv,old,hist,members⟩ := cp"
            yield "  have ⟨table,arena,sp,lit,water,trail⟩ := ctx"
            yield f"  simp only [book{i}] at old"
            if i not in TRAPS:
                yield f"  simp only [card{i}] at inv"
                yield "  have "+conjunction(["ptr" if k=="slot" else k for k in facts(i)])+" := inv"
        if i in TRAPS:
            yield from syscall(i)
        elif i in (183,284,286,289):
            yield from body(i,w)
        else:
            d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
            yield from execute(i,w,d,book_edge=edge,route=True,wake=True)
            if not d.startswith(".b "):
                yield from ("  "+line for line in edge(i,i+1))
    yield from intervals(137,324,"visits","visit","WakeRow")
    yield """
theorem wakeReady {ls ep tm tr s ev} (seen : Past ls ep tm tr s)
    (loc : Located (wakeInv ls ep tm tr) s) (trap : atTrap s) (call : ev.call = request s) :
    (s.pc ≠ pcAt 144 → sinceWait tr < 100000 ∧ notWait ev) ∧
    wakeCheck ls ep tm tr ev = true := by
  have sites := (checkedFetch trap).1.1
  simp only [trailCheck,Bool.and_eq_true] at sites
  have atSite := sites.2
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [test,Bool.not_true,Bool.false_or,trapBlocks,List.any_cons,List.any_nil,
    Bool.or_false,Bool.or_eq_true,beq_iff_eq] at atSite
  simp only [wakeCheck]"""
    for i,nr in TRAPS.items():
        if i != 320:
            yield "  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)"
        else:
            yield "  have pc := atSite"
        yield "  · have v := locate loc pc (by omega)"
        yield f"    simp only [wake{i}] at v"
        if i == 144:
            yield "    refine ⟨fun ne ↦ False.elim (ne pc),?_⟩"
            yield "    split"
            yield "    · refine rfl"
            yield "    have ⟨o,n,start,run'⟩ := seen"
            yield "    have c := ((immediateDuties_proof ls ep tm o n tr s start run' trap).1 pc).1"
            yield "    simp only [call,c,wakeLimit v.2,v.1,Bool.true_and]"
            continue
        yield "    have ⟨q,_,_,_,_,_,cost,quota⟩ := v"+(".1" if 224 <= i <= 269 else "")
        yield "    have limit := wakeLimit (ls := ls) (tr := tr) (by omega)"
        if i == 235:
            yield "    refine ⟨fun _ ↦ ⟨by omega,fun e n eq ↦ ?_⟩,?_⟩"
            yield "    · simp only [call,acceptCall seen pc trap] at eq; cases eq"
            yield "    split"
            yield "    · refine rfl"
            yield "    have fd : (s.getX 0).toNat = (s.getX 15#5).toNat := v.2.2.2"
            yield "    have le := v.2.2.1"
            yield "    have lt : acceptsSinceWait tr < B * ls.length := by simp only [B]; omega"
            yield "    simp only [limit,call,acceptCall seen pc trap,fd,List.contains_iff_mem,v.2.1,decide_eq_true lt,Bool.true_and,Bool.and_true]"
        else:
            yield "    have old := (recover seen pc (by omega)).2.2.2.1"
            yield f"    simp only [book{i}] at old"
            yield f"    have nr : (s.getX 8).toNat = {nr} := old.2.2" + (".1" if i in (171,198,213,219,315,320,252) else "")
            yield "    simp only [request,nr] at call"
            yield "    refine ⟨fun _ ↦ ⟨by omega,fun e n eq ↦ ?_⟩,?_⟩"
            if i not in (171,219,268,274,320):
                yield "    · split at call <;> simp only [call] at eq <;> cases eq"
            else:
                yield "    · simp only [call] at eq; cases eq"
            yield "    split"
            yield "    · refine rfl"
            if i not in (171,219,268,274,320):
                yield "    split at call <;> simp only [limit,call,Bool.true_and]"
            else:
                yield "    simp only [limit,call,Bool.true_and]"
