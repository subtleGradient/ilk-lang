"""Trace provenance at the two BLs. All incoming edges must supply the same tail."""
from loop_index import conjunction, execute, facts
from loop_state import extra, intervals


def advance(i, j, jump=False):
    yield f"refine ⟨{j}, by decide +kernel, ?_, ?_⟩"
    yield "· simp only [pc_set, setW_eq, pc]; refine rfl"
    if 168 <= j <= 183:
        yield f"simp only [tail{j}, setW_eq, getX_set, mem_set, BitVec.reduceEq, ↓reduceIte]"
        if i == 178:
            yield "refine prev (read untaken).1 (read untaken).2"
        elif i != 167:
            yield "refine prev"
    elif 281 <= j <= 284:
        yield "refine prev"
    else:
        yield "refine True.intro"


def generate(words, decode):
    yield """
-- Serving rows
def tails (tr : Trace) (i : Nat) (s : State) : Prop :=
  if 168 ≤ i ∧ i ≤ 171 then s.getX 0#5 = s.getX 28#5
  else if 172 ≤ i ∧ i ≤ 178 then
    0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 →
      readTail tr s.mem (s.getX 28#5).toNat (s.getX 0#5).toNat
  else if 179 ≤ i ∧ i ≤ 183 then
    readTail tr s.mem (s.getX 28#5).toNat (s.getX (if i = 179 then 0#5 else 3#5)).toNat
  else if 281 ≤ i ∧ i ≤ 284 then clockTail tr else True"""
    for i in range(168, 184):
        form = "s.getX 0#5 = s.getX 28#5"
        if i >= 172:
            r = 0 if i <= 179 else 3
            form = f"readTail tr s.mem (s.getX 28#5).toNat (s.getX {r}#5).toNat"
            if i <= 178:
                form = "0 < (s.getX 0#5).toNat → (s.getX 0#5).toNat ≤ 4096 → " + form
        yield f"theorem tail{i} (tr : Trace) (s : State) : tails tr {i} s = ({form}) := rfl"
    for i, w in enumerate(words, 137):
        yield f"\ntheorem via{i} : Stage grid book tails {i} := by"
        yield "  refine fun s cs tr pc ctx inv live old prev ↦ ?_"
        if 168 <= i <= 183:
            yield f"  simp only [tail{i}] at prev"
        if i in (171, 178, 280, 293):
            yield "  have ⟨table, arena, sp, lit, water, trail⟩ := ctx"
        if i == 178:
            yield f"  simp only [card{i}] at inv"
            yield "  have " + conjunction(list(facts(i))) + " := inv"
        if w == 0xD4000001:
            yield "  refine hopSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)"
            yield f"  refine ⟨{i+1}, by decide +kernel, ?_, ?_⟩"
            yield "  · refine (congrArg State.pc os.2.2.2).trans ?_"
            yield "    simp only [resume, pc_set, pc]; refine rfl"
            if i == 171:
                yield "  simp only [book171] at old"
                yield "  have " + conjunction(["b", *extra(i)]) + " := old"
                yield "  simp only [tail172,svcRegs os 28#5 (by decide +kernel)]"
                yield "  refine fromRead os (live _ member) prev trail pc arena readArgs_proof"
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
    yield """
theorem atTails : ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t → Located (tails tr) t := by
  refine fun ls ep tm n ws s tr t nd setup run' ↦ ?_
  have empty : prefixRun ep 0 (ls ++ [ep,tm]) ws s [] s := ⟨rfl,rfl⟩
  have initial := (startIndex rows137to324 classifyTrap initGrid setup.1 empty).2
  refine followRoute rows137to324 classifyTrap span137to324 route137to324 ls ep tm n ws s tr t 0 []
    setup.1.1 initial ⟨nd,fun _ bad ↦ False.elim (Bool.false_ne_true bad)⟩
    (atBook ls ep tm 0 ws s [] s nd setup empty).1 ⟨137,by decide +kernel,setup.1.1,True.intro⟩ run'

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
  simp only [clients,snocOpen,same,stepOpen]"""
