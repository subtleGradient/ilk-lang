"""Trace monitors over the same decoded words, with the original setup fixed."""

from loop_index import conjunction, execute, facts, pages
from loop_state import TRAPS, extra, intervals, reg


def scan(i):
    if i == 190 or 204 <= i <= 213:
        f = reg(28)
        v = f"verdictOf tr {f}"
        test = f"{v} = notFound"
        if i in (190,204):
            test = f"((s.getX 13#5).setWidth 32).toNat = {v}"
        if i == 205:
            test = f"¬ conditionHolds 1#4 s.nzcv = true → {test}"
        return f"paid tr ∧ clean (story tr {f}) ∧ ({test})"
    if i <= 280:
        return "paid tr"
    if i <= 284:
        return "stamped tr s.mem"
    if i <= 289:
        time = "(timeOf s.mem)" if i < 287 else reg(1)
        count = "(countOf s.mem)" if i < 289 else reg(2)
        return f"counted ls ep tm tr {reg(25)} {time} {count}"
    cur = "0" if i == 290 else reg(16) if 296 <= i <= 298 or 308 <= i <= 315 else reg(15)
    form = f"scanAt ls ep tm tr s.mem {cur} {reg(25)}"
    if i == 292:
        form += f" ∧ (conditionHolds 0#4 s.nzcv = true → {reg(15)} = {reg(25)})"
    if i == 295:
        form += f" ∧ {reg(16)} = {reg(15)}"
    if 296 <= i <= 298 or 308 <= i <= 315:
        form += f" ∧ {reg(15)} = {reg(16)} + 1"
    if 299 <= i <= 307 or 316 <= i <= 320:
        form += f" ∧ {reg(16)} < {reg(15)}"
    return form


def edge(i, j, jump=False):
    yield f"refine ⟨{j},by decide +kernel,?_,?_⟩"
    yield "· simp only [pc_set,setW_eq,pc]; refine rfl"
    if i == 189:
        yield "have ⟨_,_,_,old,hist,members⟩ := cp"
        yield "simp only [book189] at old"
        yield "have member := old.2.2"
        yield "have obs := hist _ (old.1.2.2.1 _ member)"
        yield "simp only [claim189] at obs"
        yield "have data := (obs ((members _).mp member)).2 True.intro"
        yield "simp only [scan190,getX_set]"
        yield "refine ⟨prev,data.1.2.2.2.2,data.2⟩"
    elif i == 190:
        yield "simp only [scan204,getX_set]; refine prev" if jump else "refine Eq.mpr (scan191 ls ep tm tr _) prev.1"
    elif 204 <= i <= 212:
        yield f"simp only [scan{j},getX_set,setW_eq,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.shiftLeft_zero,↓reduceIte]"
        if i == 204:
            yield "refine ⟨prev.1,prev.2.1,fun h ↦ prev.2.2.symm.trans ?_⟩"
            yield "refine Decidable.byContradiction (fun no ↦ h (Eq.mpr (testNE ((s.getX 13#5).setWidth 32) 2#32) no))"
        elif i == 205:
            yield "refine prev.1" if jump else "refine ⟨prev.1,prev.2.1,prev.2.2 ‹_›⟩"
        else:
            yield "refine prev"
    elif i < 280:
        yield f"refine Eq.mpr (scan{j} ls ep tm tr _) prev"
    else:
        yield from scan_edge(i, j, jump)


def scan_edge(i, j, jump):
    yield f"simp only [scan{j},setW_eq,getX_set,mem_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]"
    if i == 286:
        yield "simp only [arena]; refine prev"
    elif i == 288:
        yield "have addr : s.getX 27#5 + (s.getX 9#5 <<< 2) = 268436480#64 := by"
        yield "  refine BitVec.eq_of_toNat_eq ?_"
        yield "  simp only [arena,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow,BitVec.reduceToNat]; omega"
        yield "simp only [addr,BitVec.toNat_setWidth,Nat.mod_eq_of_lt (show (read32 s.mem 268436480#64).toNat < 2^64 by omega)]"
        yield "refine prev"
    elif i == 291:
        yield "refine ⟨prev,fun h ↦ ?_⟩"
        yield "simp only [loopFlags,cond_eq_mk,decide_eq_true_eq] at h"
        yield "refine congrArg BitVec.toNat h"
    elif i == 292:
        if jump:
            yield "have v := prev.1"
            yield "simp only [prev.2 ‹_›] at v"
            yield "refine scanEnd v"
        else:
            yield "refine prev.1"
    elif i == 294:
        yield "refine ⟨prev,True.intro⟩"
    elif i == 295:
        yield "have bound := water.1"
        yield "simp only [prev.2]"
        yield "refine ⟨prev.1,?_⟩"
        yield "simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega"
    elif i == 298 and not jump:
        yield "have next := prev.2"
        yield "refine ⟨?_,by omega⟩"
        yield "simp only [next]"
        yield "refine scanSkip prev.1 fun yes ↦ ?_"
        yield "have live := servedLive yes"
        yield "have obs := hist _ (b.2.2.1 _ ((members _).mpr live))"
        yield "simp only [claim298] at obs"
        yield "have ⟨_,v,_,test⟩ := (obs live).2 True.intro"
        yield "refine ‹¬ conditionHolds 0#4 s.nzcv = true› (Eq.mpr test ((validPage v live).mpr yes))"
    elif i in (304, 321):
        if i == 304:
            yield "refine ⟨scanStore prev.1 ?_ ?_ _,prev.2⟩"
            yield "· simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; have bd := b.2.2.1 _ member; omega"
            yield "· simp only [BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow]; have bd := b.2.2.1 _ member; omega"
        else:
            yield "have ⟨xs,_,inXs,_,settle⟩ := b"
            yield "have bound := settle.2.2.1 _ inXs"
            yield "refine scanStore prev (by omega) (by omega) _"
    elif i in (300,306,317) and jump:
        yield "refine prev.1"
    else:
        yield "refine prev"


def svc(i):
    yield "  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)"
    yield f"  refine ⟨{i+1},by decide +kernel,?_,?_⟩"
    yield "  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl"
    yield f"  simp only [scan{i+1}]"
    if i < 280:
        yield f"  have nr : (s.getX 8).toNat = {TRAPS[i]} := tag"
        yield "  refine paidStep prev.1 ?_" if i == 213 else "  refine paidStep prev ?_"
        yield "  simp only [os.2.1,request,nr]"
        if i not in (171, 219, 268, 274):
            yield "  split <;> refine fun e ↦ by cases e"
        else:
            yield "  refine fun e ↦ by cases e"
    elif i == 280:
        yield "  refine clockStamp os trail pc arena tr"
    elif i == 315:
        yield "  have ⟨bytes,call,_,_,advance⟩ := chunkDue cp pc prev.1"
        yield "  have c := os.2.1.trans call"
        yield "  have same := noSendWrite os call"
        yield "  simp only [same,svcRegs os 15#5 (by decide +kernel),svcRegs os 16#5 (by decide +kernel),svcRegs os 25#5 (by decide +kernel),prev.2]"
        yield "  refine ⟨advance ev c,by omega⟩"
    else:
        yield "  have nr : (s.getX 8).toNat = 57 := tag"
        yield "  have a : s.getX 0 = s.getX 16#5 := arg"
        yield "  have call : request s = .close (s.getX 16#5).toNat := by simp only [request,nr,a]"
        yield "  have same := noCloseWrite os call"
        yield "  simp only [same,svcRegs os 15#5 (by decide +kernel),svcRegs os 25#5 (by decide +kernel)]"
        yield "  refine scanClose prev.1 (os.2.1.trans call) prev.2"


def embedded(i, w):
    yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
    yield "  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)"
    if i == 286:
        yield "  simp only [boundary] at call"
        yield "  cases call"
        yield from ("  " + line for line in edge(i, i+1))
        return
    yield f"  refine ⟨{i+1},by decide +kernel,?_,?_⟩"
    yield "  · simp only [boundary] at call"
    yield "    refine Eq.trans (bodyPC call) ?_; simp only [pc]; refine rfl"
    yield f"  simp only [scan{i+1}]"
    yield {183: "  refine prev", 284: "  refine tickInputs past pc sp tbl out count call prev",
           289: "  refine tickOutput pc sp lit dest call prev"}[i]


def assertions(forms, name):
    unique = {}
    names = [unique.setdefault(form, f"{name}At{i}") for i, form in forms.items()]
    for form, label in unique.items():
        yield f"def {label} (ls : List Nat) (ep tm : Nat) (tr : Trace) (s : State) : Prop := {form}"
    yield f"def {name}Inv (ls : List Nat) (ep tm : Nat) (tr : Trace) (i : Nat) (s : State) : Prop :="
    yield from pages(names)
    yield "  page.getD (k % 16) (fun _ _ _ _ _ => False) ls ep tm tr s"
    for i, form in forms.items():
        yield f"theorem {name}{i} (ls ep tm tr s) : {name}Inv ls ep tm tr {i} s = ({form}) := rfl"


def generate(words, decode):
    yield from assertions({i: scan(i) for i in range(137,324)}, "scan")
    for i, w in enumerate(words,137):
        yield f"theorem sweep{i} : Audit scanInv {i} := by"
        yield "  refine fun ls ep tm tr s pc cp prev ↦ ?_"
        yield f"  simp only [scan{i}] at prev"
        if i in TRAPS or i >= 280:
            yield "  have ⟨past,ctx,inv,old,hist,members⟩ := cp"
            yield "  have ⟨table,arena,sp,lit,water,trail⟩ := ctx"
        if i in TRAPS or i in (298,304,321):
            yield f"  simp only [book{i}] at old"
            yield "  have " + conjunction(["b", *extra(i)]) + " := old"
        if i in (284,288,289,295,304):
            yield f"  simp only [card{i}] at inv"
            yield "  have " + conjunction(facts(i)) + " := inv"
        if i in TRAPS:
            yield from svc(i)
        elif i in (183,284,286,289):
            yield from embedded(i,w)
        else:
            d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
            yield from execute(i,w,d,book_edge=edge,route=True,history=i == 204)
            if not d.startswith(".b "):
                yield from ("  " + line for line in edge(i,i+1))
    yield from intervals(137,324,"sweeps","sweep","Audit scanInv")
    yield """
theorem scanFound {ls ep tm tr s} (seen : Past ls ep tm tr s) : Located (scanInv ls ep tm tr) s := by
  refine audited sweeps137to324 ?_ seen
  refine fun _ _ _ _ _ ↦ ?_
  simp only [scan137]
  refine fun _ _ _ e ↦ by cases e

theorem exactScan_proof : exactScan := by
  refine fun ls ep tm s n tr t start run' ↦ ?_
  have seen : Past ls ep tm tr t := ⟨s,n,start,run'⟩
  have loc := scanFound seen
  refine ⟨fun pc ↦ ?_,fun sites f ↦ ?_⟩
  · have v := locate loc pc (by omega)
    simp only [scan315] at v
    have ⟨b,call,due,bytes,_⟩ := chunkDue (recover seen pc (by omega)) pc v.1
    refine ⟨b,call,due,bytes⟩
  · cases sites with
    | inl pc => refine noDebt (locate loc pc (by omega)) f
    | inr pc => refine noDebt (locate loc pc (by omega)) f"""


def order(i):
    if reason(i):
        return f"freeNext tm tr ∧ ({reason(i)})"
    if 138 <= i <= 144:
        return "freeNext tm tr ∧ s.getX 0#5 = s.getX 19#5"
    if i in (236,237):
        return "acceptedNext tm tr (s.getX 0#5)"
    if 238 <= i <= 252 or i in (267,268):
        arg = reg(14 if 245 <= i <= 252 else 0)
        extra_fact = {
            **{j: " ∧ s.getX 0#5 = s.getX 19#5" for j in range(248,253)},
            **{j: f" ∧ {reg(17)} = 43000" for j in (239,240,241)},
            242: f" ∧ {reg(9)} = 43064",
            243: " ∧ ¬ conditionHolds 2#4 s.nzcv = true",
            267: f" ∧ 43000 ≤ {reg(24)}",
            268: f" ∧ 43000 ≤ {reg(24)}",
        }.get(i, "")
        return f"newFd tm tr {arg}{extra_fact}"
    if i == 275:
        return "timerNext tm tr (s.getX 0#5)"
    if i == 276:
        return "justAccepted tr = none ∧ (ticking tm tr = true ↔ ¬ conditionHolds 1#4 s.nzcv = true)"
    if 277 <= i <= 280:
        return "ticking tm tr = true ∧ justAccepted tr = none"
    return "freeNext tm tr"


def reason(i):
    fd = reg(16 if i >= 300 else 28)
    close = f"mustClose 43000 ls ep tm tr {fd}"
    v = f"verdictOf tr {fd}"
    eq = "conditionHolds 0#4 s.nzcv = true"
    ne = "conditionHolds 1#4 s.nzcv = true"
    again = "(s.getX 9#5).setWidth 32 = 0#32"
    pos = "0 < ((s.getX 0#5).setWidth 32).toInt"
    escape = f"{close} ≠ true → "
    if i in (172,173,174):
        if i == 172:
            again = "(s.getX 0#5 + 11#64).setWidth 32 = 0#32"
        wait = f"¬ {eq}" if i == 174 else "((s.getX 13#5).setWidth 32).toNat ≠ 2"
        return escape + f"{again} ∨ ({wait} ∧ {pos})"
    if i in (175,176):
        return escape + f"{again if i == 175 else eq} ∨ {pos}"
    if i == 177:
        return escape + pos
    if i == 178:
        return escape + "¬ conditionHolds 13#4 s.nzcv = true"
    if i in (215,216):
        return escape + (again if i == 215 else eq)
    if i == 188:
        return f"{v} = pending → {eq}"
    if i == 189:
        return f"{v} ≠ pending"
    if i == 190:
        return f"{v} ≠ pending ∧ ({ne} → {v} ≠ serve)"
    if i == 204:
        return f"{v} ≠ pending ∧ {v} ≠ serve ∧ ((s.getX 13#5).setWidth 32).toNat = {v}"
    if i == 205:
        return f"{ne} → {close} = true"
    if i in (199,316):
        return escape + "s.getX 0#5 = s.getX 2#5"
    if i == 200:
        return escape + f"¬ {ne}"
    if i == 317:
        return escape + eq
    if i == 305:
        return escape + "((s.getX 14#5).setWidth 32).toNat < 5"
    if i == 306:
        return escape + "conditionHolds 3#4 s.nzcv = true"
    if i in (214,217,218,219,307,318,319,320):
        return f"{close} = true"


def reason_edge(i, j, jump):
    if not reason(j):
        yield f"refine Eq.mpr (order{j} ls ep tm tr _) prev.1"
        return
    yield f"simp only [order{j},getX_set,setW_eq,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.shiftLeft_zero,↓reduceIte]"
    if i in (187,189,190):
        yield f"simp only [book{i}] at old"
        yield "have mem := old.2.2"
        yield "have live := (members _).mp mem"
        yield "have obs := hist _ (old.1.2.2.1 _ mem)"
        yield f"simp only [claim{i}] at obs"
        if i != 190:
            yield "have v := ((obs live).2 True.intro).2"
    if i == 173:
        yield "refine ⟨prev.1,fun h ↦ (prev.2 h).elim Or.inl (fun p ↦ .inr ⟨fun eq ↦ p.1 (Eq.mp (testEQ _ 2#32) eq),p.2⟩)⟩"
    elif i == 174:
        if jump:
            yield "refine ⟨prev.1,fun h ↦ (prev.2 h).elim (fun a ↦ a) (fun p ↦ False.elim (p.1 ‹_›))⟩"
        else:
            yield "refine ⟨prev.1,fun h ↦ (prev.2 h).elim Or.inl (fun p ↦ .inr p.2)⟩"
    elif i in (175,215):
        yield "refine ⟨prev.1,fun h ↦ ?_⟩"
        if i == 175:
            yield "refine (prev.2 h).elim (fun a ↦ .inl ?_) Or.inr"
        else:
            yield "have a := prev.2 h"
        yield "refine Eq.mpr (testEQ _ 0#32) (congrArg BitVec.toNat a)"
    elif i == 176:
        yield "refine ⟨prev.1,fun h ↦ (prev.2 h).elim (fun a ↦ False.elim (‹¬ conditionHolds 0#4 s.nzcv = true› a)) (fun p ↦ p)⟩"
    elif i == 177:
        yield "refine ⟨prev.1,fun h ↦ positiveNotLE (prev.2 h)⟩"
    elif i in (178,200,216,306,317):
        yield "refine ⟨prev.1,Decidable.byContradiction fun h ↦ ?_⟩"
        yield "refine (prev.2 h) ‹_›" if jump else "refine ‹¬ _› (prev.2 h)"
    elif i == 187:
        yield "refine ⟨prev,fun a ↦ Eq.mpr (testEQ _ 0#32) (v.trans a)⟩"
    elif i == 188:
        yield "refine ⟨prev.1,fun a ↦ ‹¬ conditionHolds 0#4 s.nzcv = true› (prev.2 a)⟩"
    elif i == 189:
        yield "refine ⟨prev.1,prev.2,fun h e ↦ (Eq.mp (testNE _ 1#32) h) (v.trans e)⟩"
    elif i == 190:
        yield "have data := locate (scanFound past) pc (by omega)"
        yield "simp only [scan190] at data"
        yield "refine ⟨prev.1,prev.2.1,prev.2.2 ‹_›,data.2.2⟩"
    elif i == 204:
        yield "have ⟨_,_,_,old',_,m⟩ := cp"
        yield "simp only [book204] at old'"
        yield "refine ⟨prev.1,fun h ↦ dropReason ((m _).mp old'.2.2) prev.2.1 prev.2.2.1 ?_⟩"
        yield "refine fun e ↦ (Eq.mp (testNE _ 2#32) h) (prev.2.2.2.trans e)"
    elif i == 205:
        yield "refine ⟨prev.1,prev.2 ‹_›⟩"
    elif i in (199,316):
        yield "refine ⟨prev.1,fun h ↦ ?_⟩"
        yield "simp only [loopFlags,cond_ne_mk,cond_eq_mk,prev.2 h,BitVec.reduceToNat,BitVec.shiftLeft_zero,decide_true,Bool.false_eq_true]"
        if i == 199:
            yield "refine fun e ↦ by cases e"
    elif i == 304:
        yield "refine ⟨prev,ageReason cp⟩"
    elif i == 305:
        yield "refine ⟨prev.1,fun h ↦ Eq.mpr (testAge _) (prev.2 h)⟩"
    else:
        yield "refine prev"


def order_edge(i, j, jump=False):
    yield f"refine ⟨{j},by decide +kernel,?_,?_⟩"
    yield "· simp only [pc_set,setW_eq,pc]; refine rfl"
    if reason(j) or reason(i):
        yield from reason_edge(i, j, jump)
        return
    if order(i) == order(j) and "s." not in order(i):
        yield f"refine Eq.mpr (order{j} ls ep tm tr _) prev"
        return
    yield f"simp only [order{j},setW_eq,getX_set,nzcv_set,BitVec.reduceEq,BitVec.reduceSetWidth,BitVec.reduceToNat,BitVec.shiftLeft_zero,↓reduceIte]"
    if i in (137,247):
        yield "refine ⟨prev,True.intro⟩"
    elif i == 237:
        yield "refine prev.1 (Eq.mp test ‹_›)" if jump else "refine prev.2 (Int.le_of_not_gt (fun h ↦ ‹¬ conditionHolds 11#4 s.nzcv = true› (Eq.mpr test h)))"
    elif i == 238:
        yield "refine ⟨prev,rfl⟩"
    elif i == 240:
        yield "refine ⟨prev.1,Eq.mp test ‹_›⟩" if jump else "refine prev"
    elif i == 241:
        yield "refine ⟨prev.1,?_⟩"
        yield "have e := prev.2"
        yield "simp only [BitVec.toNat_add,BitVec.reduceToNat]; omega"
    elif i == 242:
        yield "have ⟨_,_,small,_⟩ := b"
        yield "refine ⟨prev.1,?_⟩"
        yield "simp only [cmp_cs,prev.2]; omega"
    elif i == 243:
        yield "refine False.elim (prev.2 ‹_›)" if jump else "refine prev.1"
    elif i == 275:
        yield "refine clockNext (s := s) prev"
    elif i == 276:
        yield "refine ⟨Bool.eq_false_iff.mpr (fun h ↦ (prev.2.mp h) ‹_›),prev.1⟩" if jump else "refine ⟨prev.2.mpr ‹_›,prev.1⟩"
    else:
        yield "refine prev"


def order_svc(i):
    yield "  refine hopSvc (by simp only [atTrap,pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)"
    yield f"  refine ⟨{i+1},by decide +kernel,?_,?_⟩"
    yield "  · refine (congrArg State.pc os.2.2.2).trans ?_; simp only [resume,pc_set,pc]; refine rfl"
    yield f"  simp only [order{i+1}]"
    if i in (198,213,315):
        fd = 16 if i == 315 else 28
        yield "  have live := (members _).mp member"
        yield "  have obs := hist _ (b.2.2.1 _ member)"
        yield f"  simp only [claim{i}] at obs"
        yield f"  have fd : (s.getX 0).toNat = {reg(fd)} := (obs live).1"
        yield f"  simp only [svcRegs os {fd}#5 (by decide +kernel)]"
        yield "  refine ⟨?_,?_⟩"
        yield "  · have nr : (s.getX 8).toNat = 206 := tag"
        yield "    have c := os.2.1"
        yield "    simp only [request,nr] at c"
        yield "    split at c <;> simp only [freeNext,snocTicking,snocAccepted,c] <;> refine ⟨True.intro,True.intro⟩"
        yield "  have h := sentEscapeAt (ls := ls) (ep := ep) (tm := tm) os tag (classifyTrap s trail water arena lit os.1) fd live"
        if i == 213:
            yield "  have data := locate (scanFound past) pc (by omega)"
            yield "  simp only [scan213] at data"
            yield "  refine Decidable.byContradiction fun no ↦ (h no).2 data.2.2"
        else:
            yield "  refine fun no ↦ (h no).1"
    elif i == 235:
        yield "  refine acceptNext os tag (classifyTrap s trail water arena lit os.1) tm tr"
    elif i in (171,274):
        yield "  have ⟨o,n,start,run'⟩ := past"
        if i == 274:
            yield "  refine timerResult os ((setupSurvives_proof ls ep tm n _ o tr s start.2.1 start.1.1 run').2.2 start.1.2.1 pc).1 tr"
        else:
            yield "  refine ⟨?_,readEscape past pc os⟩"
            yield "  have ⟨call,ne,_⟩ := (clientDuties_proof ls ep tm o n tr s start run').2.1 pc"
            yield "  simp only [freeNext,snocTicking,snocAccepted,os.2.1,call]"
            yield "  cases ev.ret <;> first | refine ⟨rfl,True.intro⟩ | (simp only [neqBool ne,Bool.false_and]; refine ⟨True.intro,True.intro⟩)"
    else:
        yield f"  have nr : (s.getX 8).toNat = {TRAPS[i]} := tag"
        yield "  have c := os.2.1"
        yield "  simp only [request,nr] at c"
        pre = "split at c <;> " if i not in (219,268,320) else ""
        yield f"  {pre}simp only [freeNext,snocTicking,snocAccepted,c] <;> refine ⟨True.intro,True.intro⟩"


def order_rows(words, decode):
    yield from assertions({i: order(i) for i in range(137,324)}, "order")
    for i, w in enumerate(words,137):
        yield f"theorem sequence{i} : Audit orderInv {i} := by"
        yield "  refine fun ls ep tm tr s pc cp prev ↦ ?_"
        yield f"  simp only [order{i}] at prev"
        if i == 293:
            yield "  have water := cp.2.1.2.2.2.2.1"
        if i in (187,189,190):
            yield "  have ⟨past,_,_,old,hist,members⟩ := cp"
        if i in TRAPS or i in (237,240,242):
            yield "  have ⟨past,ctx,inv,old,hist,members⟩ := cp"
            yield "  have ⟨table,arena,sp,lit,water,trail⟩ := ctx"
            yield f"  simp only [book{i}] at old"
            names = ["b","top","test"] if i == 237 else ["b",*extra(i)]
            yield "  have " + conjunction(names) + " := old"
        if i in TRAPS:
            yield from order_svc(i)
        elif i in (183,284,286,289):
            yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
            yield "  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)"
            yield "  simp only [boundary] at call"
            if i == 286:
                yield "  cases call"
                yield from ("  " + line for line in order_edge(i,i+1))
            else:
                yield f"  refine ⟨{i+1},by decide +kernel,?_,Eq.mpr (order{i+1} ls ep tm tr _) prev⟩"
                yield "  refine Eq.trans (bodyPC call) ?_; simp only [pc]; refine rfl"
        else:
            d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
            yield from execute(i,w,d,book_edge=order_edge,route=True,history=True)
            if not d.startswith(".b "):
                yield from ("  " + line for line in order_edge(i,i+1))
    yield from intervals(137,324,"sequences","sequence","Audit orderInv")
    yield """
theorem orderFound {ls ep tm tr s} (seen : Past ls ep tm tr s) : Located (orderInv ls ep tm tr) s :=
  audited sequences137to324 (fun _ _ _ _ _ ↦ by simp only [order137]; refine ⟨rfl,rfl⟩) seen"""
    yield """
theorem immediateDuties_proof : immediateDuties := by
  refine fun ls ep tm s n tr t start run' trap ↦ ?_
  have seen : Past ls ep tm tr t := ⟨s,n,start,run'⟩
  have loc := orderFound seen
  have idle : t.pc ≠ pcAt 280 → t.pc ≠ pcAt 252 → t.pc ≠ pcAt 268 → freeNext tm tr := by
    refine fun nc na no ↦ ?_
    have sites := (checkedFetch trap).1.1
    simp only [trailCheck,Bool.and_eq_true] at sites
    have atSite := sites.2
    have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
    simp only [test,Bool.not_true,Bool.false_or,trapBlocks,List.any_cons,List.any_nil,
      Bool.or_false,Bool.or_eq_true,beq_iff_eq] at atSite"""
    for i in TRAPS:
        if i == 320:
            yield "    have pc := atSite"
        else:
            yield "    refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)"
        if i in (252,268,280):
            ne = {252: "na",268: "no",280: "nc"}[i]
            yield f"    · refine False.elim ({ne} pc)"
        else:
            yield "    · have v := locate loc pc (by omega)"
            yield f"      simp only [order{i}] at v"
            yield "      refine v.1" if i in (144,219,320) else "      refine v"
    yield """
  have a : t.pc = pcAt 252 → newFd tm tr (t.getX 14#5).toNat ∧ t.getX 0#5 = t.getX 19#5 :=
    fun pc ↦ locate loc pc (by omega)
  have b : t.pc = pcAt 268 → newFd tm tr (t.getX 0#5).toNat ∧ 43000 ≤ (t.getX 24#5).toNat :=
    fun pc ↦ locate loc pc (by omega)
  have c : t.pc = pcAt 280 → ticking tm tr = true := fun pc ↦ (locate loc pc (by omega)).1
  have noNew : t.pc = pcAt 280 → justAccepted tr = none := fun pc ↦ (locate loc pc (by omega)).2
  refine ⟨fun pc ↦ ?_,fun pc ↦ ?_,⟨fun tick ↦ ?_,c⟩,⟨fun new ↦ ?_,fun sites ↦ ?_⟩,fun sites ↦ ?_⟩
  · have v := locate loc pc (by omega)
    simp only [order144] at v
    refine readyWait seen pc v.1 v.2
  · refine ⟨((setupSurvives_proof ls ep tm n _ s tr t start.2.1 start.1.1 run').2.2 start.1.2.1 pc).1,
      (exactScan_proof ls ep tm s n tr t start run').2 (.inr pc)⟩
  · refine Decidable.byContradiction fun nc ↦ ?_
    have na : t.pc ≠ pcAt 252 := fun p ↦ by cases tick.symm.trans (a p).1.1
    have no : t.pc ≠ pcAt 268 := fun p ↦ by cases tick.symm.trans (b p).1.1
    cases tick.symm.trans (idle nc na no).1
  · refine Decidable.byContradiction fun neither ↦ ?_
    have nc : t.pc ≠ pcAt 280 := fun p ↦ by simp only [noNew p] at new; cases new
    have free := idle nc (fun p ↦ neither (.inl p)) (fun p ↦ neither (.inr p))
    simp only [free.2] at new; cases new
  · refine sites.elim (fun pc ↦ ?_) (fun pc ↦ ?_)
    · simp only [(a pc).1.2]; refine rfl
    · simp only [(b pc).1.2]; refine rfl
  · refine sites.elim (fun pc ↦ ?_) (fun other ↦ other.elim
      (fun pc ↦ addNow seen pc trap (a pc).1 (a pc).2)
      (fun pc ↦ overflowNow seen pc (b pc).1 (b pc).2))
    have ctx := (recover seen pc (by omega)).2.1
    have ⟨_,_,_,_,nr,clock,_⟩ :=
      blockAt (start := 277) (n := 3) ctx.2.2.2.2.2 pc (by decide +kernel) (by decide +kernel) clockArgs_proof
    have call : request t = .clockGettime := by simp only [request,nr,clock]; refine rfl
    refine fun _ ↦ ?_
    simp only [allowed,c pc,call,↓reduceIte]"""
    yield """
theorem closeDuties_proof : closeDuties := by
  refine fun ls ep tm s n tr t start run' sites ↦ ?_
  have seen : Past ls ep tm tr t := ⟨s,n,start,run'⟩
  have loc := orderFound seen
  cases sites with
    | inl pc =>
      have old := (recover seen pc (by omega)).2.2.2.1
      have v := locate loc pc (by omega)
      simp only [book219] at old
      simp only [order219] at v
      have nr : (t.getX 8).toNat = 57 := old.2.2.1
      have fd : t.getX 0 = t.getX 28#5 := old.2.2.2.1
      simp only [request,nr,fd]
      refine ⟨True.intro,v.2⟩
    | inr pc =>
      have old := (recover seen pc (by omega)).2.2.2.1
      have v := locate loc pc (by omega)
      simp only [book320] at old
      simp only [order320] at v
      have nr : (t.getX 8).toNat = 57 := old.2.2.1
      have fd : t.getX 0 = t.getX 16#5 := old.2.2.2.1
      simp only [request,nr,fd]
      refine ⟨True.intro,v.2⟩"""
