"""Trace provenance at the two BLs. All incoming edges must supply the same tail."""
from loop_index import conjunction, execute, facts, pages
from loop_state import TRAPS, extra, intervals


def advance(i, j, jump=False):
    yield f"refine ⟨{j}, by decide +kernel, ?_, ?_⟩"
    yield "· simp only [pc_set, setW_eq, pc]; refine rfl"
    if 168 <= j <= 183:
        yield f"simp only [tail{j}, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]"
        if i == 178:
            yield "refine prev (read untaken).1 (read untaken).2"
        elif i != 167:
            yield "refine prev"
    elif 236 <= j <= 253:
        yield f"simp only [tail{j}, setW_eq, getX_set, BitVec.reduceEq, ↓reduceIte]"
        yield "refine prev (Int.le_of_not_gt (fun lt ↦ ‹¬ conditionHolds 11#4 s.nzcv = true› (sign.mpr lt)))" if i == 237 else "refine prev"
    elif 281 <= j <= 284:
        yield f"simp only [tail{j}]; refine prev"
    else:
        yield "refine True.intro"



def close_proof():
    yield """
theorem closeLive : closesClient book := by
  refine fun cs s loc trap f call ↦ ?_
  have sites := (checkedFetch trap).1.1
  simp only [trailCheck, Bool.and_eq_true] at sites
  have atSite := sites.2
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [test, Bool.not_true, Bool.false_or, trapBlocks, List.any_cons,
    List.any_nil, Bool.or_false, Bool.or_eq_true, beq_iff_eq] at atSite"""
    for i, nr in TRAPS.items():
        if i == 320:
            yield "  have pc := atSite"
        else:
            yield "  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)"
        yield "  · have a := locate loc pc (by omega)"
        yield f"    simp only [book{i}] at a"
        yield "    have " + conjunction(["b", *extra(i)]) + " := a"
        yield f"    have nr : (s.getX 8).toNat = {nr} := tag"
        yield "    simp only [request,nr] at call"
        if nr == 57:
            yield "    cases call"
            if i == 268:
                yield "    have ⟨_,e,_⟩ := b"
                yield "    simp only [e]; refine List.mem_cons_self"
            else:
                yield f"    have e : s.getX 0 = s.getX {28 if i == 219 else 16}#5 := arg"
                yield "    simp only [e]; refine member"
        elif nr == 63:
            yield "    cases call"
        else:
            yield "    split at call <;> cases call"


def generate(words, decode):
    yield "\n-- Serving rows"
    shapes = {"True": "skipTail", "clockTail tr": "afterClock"}
    forms = {}
    for i in range(137, 324):
        form = "True"
        if 168 <= i <= 171:
            form = "s.getX 0#5 = s.getX 28#5"
        elif 172 <= i <= 183:
            r = 0 if i <= 179 else 3
            form = f"readTail tr s.mem (s.getX 28#5).toNat (s.getX {r}#5).toNat"
            if i <= 178:
                form = "0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → " + form
        elif 236 <= i <= 253:
            guard = "0 ≤ ((s.getX 0#5).setWidth 32).toInt → " if i <= 237 else ""
            form = guard + f"blank tr (s.getX {0 if i <= 244 else 14}#5).toNat"
        elif 281 <= i <= 284:
            form = "clockTail tr"
        forms[i] = form
        shapes.setdefault(form, f"after{i}")
    for form, name in shapes.items():
        yield f"def {name} (tr : Trace) (s : State) : Prop := {form}"
    yield "def tails (tr : Trace) (i : Nat) (s : State) : Prop :="
    yield from pages([shapes[form] for form in forms.values()])
    yield "  page.getD (k % 16) (fun _ _ => False) tr s"
    for i, form in forms.items():
        if form != "True":
            yield f"theorem tail{i} (tr : Trace) (s : State) : tails tr {i} s = ({form}) := rfl"
    for i, w in enumerate(words, 137):
        yield f"\ntheorem via{i} : Stage grid book tails {i} := by"
        yield "  refine fun s cs tr pc ctx inv live old prev ↦ ?_"
        if forms[i] != "True":
            yield f"  simp only [tail{i}] at prev"
        if i in (171, 178, 235, 280, 293):
            yield "  have ⟨table, arena, sp, lit, water, trail⟩ := ctx"
        if i in (171, 235, 237, 252):
            yield f"  simp only [book{i}] at old"
            yield "  have " + conjunction(["b", *extra(i)]) + " := old"
        if i == 178:
            yield f"  simp only [card{i}] at inv"
            yield "  have " + conjunction(list(facts(i))) + " := inv"
        if w == 0xD4000001:
            yield "  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)"
            yield f"  refine ⟨{i+1}, by decide +kernel, ?_, ?_⟩"
            yield "  · refine (congrArg State.pc os.2.2.2).trans ?_"
            yield "    simp only [resume, pc_set, pc]; refine rfl"
            if i == 171:
                yield "  simp only [tail172,svcRegs os 28#5 (by decide +kernel)]"
                yield "  refine fromRead os (live _ member) prev trail pc arena readArgs_proof"
            elif i == 235:
                yield "  refine acceptedBlank os tag (classifyTrap s trail water arena lit os.1) tr"
            elif i == 252:
                yield "  have ⟨_,eq,_⟩ := b"
                yield "  simp only [tail253,svcRegs os 14#5 (by decide +kernel)]"
                yield "  refine addedBlank os tag (live _ ?_) prev"
                yield "  simp only [eq]; refine List.mem_cons_self"
            elif i == 280:
                yield "  refine fromClock os trail pc clockArgs_proof tr"
            else:
                yield "  refine True.intro"
        elif i in (183, 284, 286, 289):
            yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
            yield "  refine hopBL f rfl (by decide +kernel) (fun t call ↦ ?_)"
            yield f"  refine ⟨{i+1}, by decide +kernel, ?_, True.intro⟩"
            yield "  simp only [boundary] at call"
            eq = "show t.pc = s.pc + 4 from (congrArg State.pc call).trans rfl" if i == 286 else "bodyPC call"
            yield f"  refine Eq.trans ({eq}) ?_"
            yield "  simp only [pc]; refine rfl"
        else:
            d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
            yield from execute(i, w, d, book_edge=advance, route=True)
            if not d.startswith(".b "):
                yield from ("  " + line for line in advance(i, i+1))
    yield from intervals(137, 324, "route", "via", "Stage grid book tails")
    yield from close_proof()
    yield """
theorem atService : ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t → Located (tails tr) t ∧
      t.getX 20#5 = s.getX 20#5 ∧ protectedFD (ls ++ [ep,tm]) tr := by
  refine fun ls ep tm n ws s tr t nd setup run' ↦ ?_
  have empty : prefixRun ep 0 (ls ++ [ep,tm]) ws s [] s := ⟨rfl,rfl⟩
  have initial := (startIndex rows137to324 classifyTrap initGrid setup.1 empty).2
  have dest : ∀ u, grid 289 u → (u.xn 0).toNat = 268436544 := by
    refine fun u a ↦ ?_
    simp only [card289] at a
    refine a.2.2
  refine followRoute rows137to324 classifyTrap span137to324 route137to324 closeLive dest ls ep tm n ws s tr t 0 []
    setup.1.1 initial ⟨nd,fun _ bad ↦ False.elim (Bool.false_ne_true bad)⟩
    (atBook ls ep tm 0 ws s [] s nd setup empty).1 ⟨137,by decide +kernel,setup.1.1,True.intro⟩
    (fun _ mem ↦ ⟨mem,rfl⟩) run'

theorem atTails : ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t → Located (tails tr) t :=
  fun ls ep tm n ws s tr t nd setup run' ↦ (atService ls ep tm n ws s tr t nd setup run').1

theorem parseInput_proof : parseInput := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have last := locate (atTails ls ep tm n ws s tr t nd setup run') pc (by omega)
  simp only [tail183] at last
  have ⟨h,bs,e,live,data⟩ := last
  cases e
  have io := (generationIO_proof h _ live).1 4096 bs
  have eq : payload t 268439552 (t.xn 3).toNat = bs := data t rfl
  cases eq
  refine ⟨h,rfl,live,io.1,io.2.1⟩

theorem countClock_proof : countClock := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have last : clockTail tr := locate (atTails ls ep tm n ws s tr t nd setup run') pc (by omega)
  have ⟨h,sec,e⟩ := last
  cases e
  refine ⟨h,sec,rfl,?_,fun f mem ↦ (generationIO_proof h f (List.mem_filter.mp mem).2).2.1 sec⟩
  have same : isConn (h ++ [⟨.clockGettime,.time sec⟩]) = isConn h := by
    refine funext fun f ↦ ?_
    simp only [snocConn,Step.acceptedAs,Step.closes,Bool.not_false,Bool.and_true,Bool.false_or]
  simp only [clients,snocOpen,same,stepOpen]

theorem freshAllocation_proof : freshAllocation := by
  refine fun ls ep tm n ws s tr t nd setup run' pc ↦ ?_
  have fresh : blank tr (t.getX 14#5).toNat :=
    locate (atTails ls ep tm n ws s tr t nd setup run') pc (by omega)
  have here := locate (atBook ls ep tm n ws s tr t nd setup run').1 pc (by omega)
  simp only [book253] at here
  have ⟨old,eq,small,_⟩ := here.1
  have mem : (t.getX 14#5).toNat ∈ clients ls ep tm tr := by
    simp only [eq]; refine List.mem_cons_self
  have base : t.getX 26#5 = 268443648#64 :=
    (prefixBases_proof ep n _ ws s tr t run').1.trans setup.1.2.2.1
  have addr : (t.getX 26#5 + (t.getX 14#5 <<< 4)).toNat =
      268443648 + 16*(t.getX 14#5).toNat := by
    simp only [base,BitVec.toNat_add,BitVec.toNat_shiftLeft,Nat.shiftLeft_eq,Nat.reducePow,BitVec.reduceToNat]
    omega
  have ⟨mode,parser,age',frame⟩ := initFields (m := t.mem) small addr
  have alloc := allocSlot_proof t
  have e : t.setPC (pcAt 253) = t := by simp only [← pc]; refine rfl
  simp only [e] at alloc
  have ⟨u,log,r,safe,next,_,memory⟩ := alloc
  refine ⟨(List.mem_filter.mp mem).2,fresh.1,fresh.2.1,fresh.2.2.1,fresh.2.2.2,u,log,r,safe,next,?_⟩
  simp only [memory]
  refine ⟨mode,?_,frame⟩
  simp only [waitingAt,verdictOf,parser,age',fresh.1,fresh.2.1]
  refine ⟨rfl,rfl,by decide +kernel,rfl⟩

theorem setupSurvives_proof : setupSurvives := by
  refine fun ls ep tm n ws s tr t nd setup run' ↦ ?_
  have ⟨_,reg,still⟩ := atService ls ep tm n ws s tr t nd setup run'
  refine ⟨reg,still,fun init pc ↦ ?_⟩
  have live := (still tm (by simp only [List.mem_append,List.mem_cons]; refine .inr (.inr (.inl True.intro)))).2
  have trail := trailInv _ t (projectPrefix ep n _ ws s tr t 0 setup.1.1 run').2
  have ⟨_,_,_,_,nr,_,_,size,_,fd⟩ :=
    blockAt (start := 270) (n := 4) trail pc (by decide +kernel) (by decide +kernel) timerArgs_proof
  have arg : (t.getX 0).toNat = tm := by
    refine (congrArg BitVec.toNat fd).trans ((congrArg BitVec.toNat reg).trans init)
  refine ⟨?_,fun f mem e ↦ ?_⟩
  · simp only [request,nr,arg,size]; refine rfl
  · cases e
    refine Bool.false_ne_true (live.symm.trans (List.mem_filter.mp mem).2)"""
