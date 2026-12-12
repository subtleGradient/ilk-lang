"""Generate the second, descriptor-sensitive induction on the checked grid.

bookN checks phase(N) against the law's balance definition by reduction.
censusN proves the transfer for the actual opcode, with the first induction's
register facts as inputs. Neither an expected opcode nor its effects are axioms.
"""

from loop_index import conjunction, execute, facts, pages

TRAPS = {
    144: 22,
    171: 63,
    198: 206,
    213: 206,
    219: 57,
    235: 242,
    252: 21,
    268: 57,
    274: 63,
    280: 113,
    315: 206,
    320: 57,
}


def reg(n):
    return f"(s.getX {n}#5).toNat"


def phase(i):
    x = reg(24)
    if i in (236, 237):
        return f"accepted s.mem {x} cs (s.getX 0#5)"
    if 238 <= i <= 255 or i in (267, 268):
        return f"admitting s.mem {x} cs {reg(14 if 245 <= i <= 255 else 0)}"
    if 256 <= i <= 261:
        return f"settled s.mem ({x}+1) cs"
    if i in (220, 221, 321):
        return f"retiring s.mem {x} cs {reg(16 if i == 321 else 28)}"
    if i in (222, 322):
        return f"clearing s.mem {x} cs"
    return f"settled s.mem {x} cs"


def extra(i):
    # Until the high-water update, only the fresh fd can lie outside [0,x25).
    # At an accept error the exception is empty (a negative W is not an fd).
    d = {}
    if 236 <= i <= 265 or i in (267, 268):
        d["top"] = f"exceptFD cs {reg(25)} {reg(14 if 245 <= i <= 265 else 0)}"
    else:
        d["top"] = f"below cs {reg(25)}"
    if 256 <= i <= 262:
        d["young"] = f"{reg(14)} < 43064"
    if 263 <= i <= 265:
        d["incfd"] = f"{reg(9)} = {reg(14)} + 1"
    if i == 264:
        d["ls"] = f"((conditionHolds 9#4 s.nzcv = true) = ({reg(9)} ≤ {reg(25)}))"
    if i == 265:
        d["more"] = f"{reg(25)} < {reg(9)}"
    if i in TRAPS:
        d["tag"] = f"{reg(8)} = {TRAPS[i]}"
    if i in (218, 219, 319, 320):
        d["arg"] = f"s.getX 0#5 = s.getX {28 if i < 220 else 16}#5"
    # The event may be stale. Prove membership from the loaded mode and
    # guard, never from the watch list or an earlier occurrence of the fd.
    if i in (164, 297, 298, 299):
        d["zero"] = f"({reg(10 if i == 164 else 16)} ∉ cs → (s.getX 13#5).setWidth 32 = 0#32)"
    if i in (165, 298, 300):
        cond = {
            165: "conditionHolds 0#4 s.nzcv = true",
            298: "¬ conditionHolds 0#4 s.nzcv = true",
            300: "conditionHolds 1#4 s.nzcv = true",
        }[i]
        d["test"] = f"({reg(10 if i == 165 else 16)} ∉ cs → {cond})"
    if 166 <= i <= 219 or 301 <= i <= 320:
        d["member"] = f"{reg(10 if i == 166 else 28 if i < 220 else 16)} ∈ cs"
    if i in (202, 255):
        d["mode"] = f"s.getW 9#5 = {2 if i == 202 else 1}#32"
    if i == 237:
        d["sign"] = "((conditionHolds 11#4 s.nzcv = true) = (((s.getX 0#5).setWidth 32).toInt < 0))"
    if i == 239:
        d["cap"] = f"{reg(17)} = 43000"
    if i == 240:
        d["test"] = f"((conditionHolds 2#4 s.nzcv = true) = (43000 ≤ {reg(24)}))"
    if 241 <= i <= 255:
        d["room"] = f"{reg(24)} < 43000"
    if 254 <= i <= 260 or 294 <= i <= 321:
        r = 14 if i < 290 else 15 if i == 294 else 16
        d["ptr"] = f"{reg(12)} = 268443648 + 16 * {reg(r)}"
    if 294 <= i <= 296:
        d["small"] = f"{reg(15 if i == 294 else 16)} < 43064"
    return d


def advance_book(i, j, jump=False):
    terms = {"b": "b", **{k: k for k in extra(j)}}
    before, after = [], []
    if j in TRAPS:
        terms["tag"] = "rfl"
    if i in (217, 318) and "arg" in terms:
        terms["arg"] = "True.intro"
    if i in (163, 296):
        terms["zero"] = "emptyRead b client slot" if i == 163 else "emptyRead b small ptr"
    if i in (164, 297, 299):
        terms["test"] = "?_"
        after += ["refine fun miss ↦ ?_", "simp only [zero miss]; decide +kernel"]
    if i in (165, 298, 300) and "member" in terms:
        terms["member"] = "memberByGuard test " + ("(fun no ↦ no ‹_›)" if jump else "‹_›")
    if i in (201, 254):
        terms["mode"] = "rfl"
    if i == 202:
        terms["b"] = "markServing b member slot"
    if i in (221, 321):
        terms["b"] = "releaseSlot b " + ("slot" if i == 221 else "ptr")
    if i in (222, 322):
        before += ["have dec := decLive (s.getX 24#5) b.1 b.2.1"]
        terms["b"] = "b.2.2"
    if i == 236:
        terms["sign"] = "cmpw0_lt _"
    if i == 237:
        terms["b"] = "(admitBranch b sign)." + ("1" if jump else "2") + " ‹_›"
        if jump:
            terms["top"] = "refusedUpper top b (sign.mp ‹_›)"
    if i == 238:
        terms["cap"] = "rfl"
    if i == 239:
        terms["test"] = "?_"
        after += ["simp only [BitVec.reduceToNat, BitVec.shiftLeft_zero, cmp_cs, cap]"]
    if i == 240 and not jump:
        terms["room"] = "Nat.lt_of_not_ge (fun ge ↦ ‹¬ conditionHolds 2#4 s.nzcv = true› (test.mpr ge))"
    if i in (253, 293):
        terms["ptr"] = "?_"
        if i == 253:
            before += [
                "have small : (s.getX 14#5).toNat < 43064 := by",
                "  have ⟨_, _, h, _⟩ := b",
                "  refine h",
            ]
        else:
            terms["small"] = "Nat.lt_of_lt_of_le scan water.1"
        after += [
            "simp only [table, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega"
        ]
    if i == 255:
        terms["b"] = "install b room ptr"
        before += ["have young : (s.getX 14#5).toNat < 43064 := by", "  have ⟨_, _, h, _⟩ := b", "  refine h"]
    if i in (246, 256, 258, 260, 304):
        fn = "keepAdmitting" if i == 246 else "keepSettled"
        terms["b"] = fn + " b (offModes (fun f hf ↦ ?_) ?_)"
        if i != 246:
            before += ["have ⟨lo,hi⟩ := " + ("alloc" if i < 290 else "tick")]
        after += [
            "· simp only [arena, BitVec.toNat_add, BitVec.toNat_shiftLeft, Nat.shiftLeft_eq, Nat.reducePow, BitVec.reduceToNat]; omega"
        ] * 2
    if i == 261:
        before += [
            "have cap := b.2.1",
            "have inc : (s.getX 24#5 + 1#64).toNat = (s.getX 24#5).toNat + 1 := by",
            "  simp only [BitVec.toNat_add, BitVec.reduceToNat]; omega",
        ]
    if i == 262:
        terms["incfd"] = "?_"
        after += ["simp only [BitVec.toNat_add, BitVec.reduceSetWidth, BitVec.reduceToNat]; omega"]
    if i == 263:
        terms["ls"] = "?_"
        after += ["simp only [BitVec.reduceToNat, BitVec.shiftLeft_zero, loopLS]"]
    if i == 264:
        if jump:
            before += ["have le := ls.mp ‹_›"]
            terms["top"] = "raised top (Nat.le_refl _) (by omega)"
        else:
            terms["more"] = "Nat.lt_of_not_ge (fun le ↦ ‹¬ conditionHolds 9#4 s.nzcv = true› (ls.mpr le))"
    if i == 265:
        terms["top"] = "raised top (Nat.le_of_lt more) (by omega)"
    yield from before
    yield f"refine ⟨{j}, by decide +kernel, ?_, ?_⟩"
    yield "· simp only [pc_set, setW_eq, pc]; refine rfl"
    rules = ["setW_eq", "getX_set", "mem_set", "BitVec.reduceEq", "↓reduceIte", "and_true"]
    if i in (164, 236, 239, 263, 297, 299):
        rules += ["nzcv_set"]
    if i in (221, 321):
        rules += ["State.getW", "getX_31", "BitVec.reduceSetWidth"]
    if i in (202, 255):
        rules += ["mode"]
    if i in (222, 322):
        rules += ["dec"]
    if i == 261:
        rules += ["BitVec.reduceSetWidth", "inc"]
    yield f"simp only [book{j}, " + ", ".join(rules) + "]"
    yield "refine " + conjunction(list(terms.values()))
    yield from after


def svc(i):
    yield "  refine bookSvc (by simp only [atTrap, pc]; decide +kernel) (fun fs ws ev t os ↦ ?_)"
    yield "  have shape := classifyTrap s trail water arena lit os.1"
    yield f"  refine ⟨{i + 1}, by decide +kernel, ?_, ?_⟩"
    yield "  · refine (congrArg State.pc os.2.2.2).trans ?_"
    yield "    simp only [resume, pc_set, pc]; refine rfl"
    if i == 235:
        yield "  simp only [book236, and_true]"
        yield "  refine ⟨acceptLive os tag shape b, acceptedUpper os top⟩"
        return
    yield "  have frame := (replyUntouched shape os).2"
    regs = [24, 25, 28, 16, 14, 12]
    rules = [f"book{i + 1}", "and_true"] + [f"svcRegs os {r}#5 (by decide +kernel)" for r in regs]
    if TRAPS[i] == 57:
        yield "  have close : stepOpen cs ev = cs.erase (s.getX 0#5).toNat := by"
        yield "    have nr : (s.getX 8).toNat = 57 := tag"
        yield "    simp only [stepOpen, os.2.1, request, nr]; refine rfl"
        if i == 268:
            yield "  have ⟨old, e, _, a⟩ := b"
            yield "  have eq : stepOpen cs ev = old := by simp only [close]; simp only [e, List.erase_cons, selfNat, ↓reduceIte]"
            rules += ["eq"]
            yield "  have lt : below old (s.getX 25#5).toNat := by"
            yield "    refine fun g mem ↦ ?_"
            yield "    have h := List.nodup_cons.mp (show ((s.getX 0#5).toNat :: old).Nodup from e ▸ nd)"
            yield "    refine (top g (by simp only [e]; refine List.mem_cons_of_mem _ mem)).resolve_right ?_"
            yield "    refine fun same ↦ h.1 (same ▸ mem)"
            term = "⟨keepSettled a frame, lt⟩"
        else:
            rules += ["close", "arg"]
            term = conjunction(
                ["⟨cs, nd, member, rfl, keepSettled b frame⟩", "fun g m ↦ top g (List.mem_of_mem_erase m)"]
                + (["ptr"] if i == 320 else [])
            )
    else:
        tag = {
            22: ".inl tag",
            63: ".inr (.inl tag)",
            206: ".inr (.inr (.inl tag))",
            113: ".inr (.inr (.inr (.inl tag)))",
            21: ".inr (.inr (.inr (.inr tag)))",
        }[TRAPS[i]]
        rules += [f"idleFD os ({tag}) cs"]
        term = conjunction(["keepAdmitting b frame" if i == 252 else "keepSettled b frame", *extra(i + 1)])
    yield "  simp only [" + ", ".join(rules) + "]"
    yield "  refine " + term


def generate(words, decode):
    sites = range(137, 324)
    # Share identical register assertions and keep reductions shallow.
    shapes = {}
    names = []
    for i in sites:
        form = " ∧ ".join(extra(i).values())
        if form not in shapes:
            shapes[form] = f"live{i}"
            yield f"\ndef live{i} (cs : List Nat) (s : State) : Prop := {form}"
        names.append(shapes[form])
    yield "\ndef extraLive (cs : List Nat) (i : Nat) (s : State) : Prop :="
    yield from pages(names)
    yield "  page.getD (k % 16) (fun _ _ => False) cs s"
    yield "def book (cs : List Nat) (i : Nat) (s : State) : Prop := balance i s cs ∧ extraLive cs i s"
    for i in sites:
        yield (
            f"theorem book{i} (cs : List Nat) (s : State) : book cs {i} s = ({phase(i)} ∧ "
            + (" ∧ ".join(extra(i).values()) or "True")
            + ") := rfl"
        )
    for i in sites:
        w = words[i - 137]
        yield f"\ntheorem census{i} : Census grid book {i} := by"
        yield "  refine fun s cs pc ctx inv nd old ↦ ?_"
        yield "  have ⟨table, arena, sp, lit, water, trail⟩ := ctx"
        yield f"  simp only [book{i}, and_true] at old"
        yield "  have " + conjunction(["b", *extra(i)]) + " := old"
        if i in (163, 183, 202, 221, 246, 256, 258, 260, 284, 289, 293, 304):
            yield f"  simp only [card{i}] at inv"
            yield "  have " + conjunction(list(facts(i))) + " := inv"
        if w == 0xD4000001:
            yield from svc(i)
        elif i in (183, 284, 286, 289):
            yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
            yield "  refine bookBL f rfl (by decide +kernel) (fun t call ↦ ?_)"
            if i == 286:
                yield "  simp only [boundary] at call"
                yield "  cases call"
                yield from ("  " + line for line in advance_book(i, i + 1))
            else:
                args = {
                    183: "parseReturn pc sp lit client len st val buf",
                    284: "countReturn pc sp tbl out count",
                    289: "renderReturn pc sp lit dest",
                }[i]
                yield f"  have ⟨_, ret, _, _, fd, x, high, frame⟩ := {args} call"
                yield f"  refine ⟨{i + 1}, by decide +kernel, ret, ?_⟩"
                yield f"  simp only [book{i + 1}, x, high, fd, and_true]"
                yield "  refine " + conjunction(["keepSettled b frame", *extra(i + 1)])
        else:
            d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
            yield from execute(i, w, d, book_edge=advance_book)
            if not d.startswith(".b "):
                yield from ("  " + line for line in advance_book(i, i + 1))
    yield from intervals(137, 324)
    yield """
theorem atBook : ∀ ls ep tm n ws s tr t, (ls ++ [ep,tm]).Nodup → vacantStart s →
    prefixRun ep n (ls ++ [ep,tm]) ws s tr t →
    Located (book (clients ls ep tm tr)) t ∧ AtMostN 43000 ls ep tm tr := by
  refine fun ls ep tm n ws s tr t nd setup h ↦ ?_
  have ⟨start,zero,empty⟩ := setup
  have initial := (startIndex rows137to324 classifyTrap initGrid start
    (show prefixRun ep 0 (ls ++ [ep,tm]) ws s [] s from ⟨rfl,rfl⟩)).2
  have none : clients ls ep tm [] = [] := by
    cases e : clients ls ep tm [] with
    | nil => refine rfl
    | cons f xs =>
      have mem : f ∈ clients ls ep tm [] := e.symm ▸ List.mem_cons_self
      refine False.elim (Bool.false_ne_true (List.mem_filter.mp mem).2)
  have init : Located (book (clients ls ep tm [])) s := by
    refine ⟨137, by decide +kernel, start.1, ?_⟩
    simp only [book137, none, and_true]
    have z : (s.getX 24#5).toNat = 0 := (congrArg BitVec.toNat zero).trans rfl
    refine ⟨⟨z, by omega, ⟨fun _ mem ↦ False.elim (List.not_mem_nil mem),
      fun f hf ↦ ⟨fun mem ↦ False.elim (List.not_mem_nil mem), fun _ ↦ empty f hf⟩⟩⟩,
      fun _ mem ↦ False.elim (List.not_mem_nil mem)⟩
  have ⟨last, limit⟩ := walkBook rows137to324 classifyTrap span137to324 (fun _ _ _ a ↦ a.1)
    ls ep tm n ws s tr t 0 [] start.1 initial ⟨nd, fun _ bad ↦ False.elim (Bool.false_ne_true bad)⟩ init h
  refine ⟨last, fun j _ ↦ limit j⟩

theorem liveBalance_proof : liveBalance := by
  refine fun ls ep tm n ws s tr t nd setup h ↦ ?_
  have ⟨last, limit⟩ := atBook ls ep tm n ws s tr t nd setup h
  have ⟨i, _, _, inv⟩ := last
  refine ⟨(capAt inv.1).1, limit, fun j _ hi pc ↦ (locate last pc hi).1⟩

theorem countLive_proof : countLive := by
  refine fun ls ep tm n ws s tr t nd setup h pc ↦ ?_
  have here := locate (atBook ls ep tm n ws s tr t nd setup h).1 pc (by omega)
  simp only [book284] at here
  have ⟨b, top⟩ := here
  have ⟨start, zero, table, arena, sp, _⟩ := setup.1
  have ⟨width, upper, done⟩ := reachableCount_proof ep n _ ws s tr t start zero table arena sp h pc
  simp only [width] at upper
  have k := (projectPrefix ep n _ ws s tr t 0 start h).1
  have uniq := (generations_proof ls ep tm tr 0 nd k).1
  have selected := selectedModes (s := t) uniq b.2.2 upper top
  refine ⟨top, Nat.le_trans (List.Sublist.length_le List.filter_sublist) (Nat.le_of_eq b.1.symm),
    done.1, fun fuel u log ret ↦ ?_⟩
  have ⟨mapped', next, stack, regs, _, result⟩ := done.2 fuel u log ret
  refine ⟨mapped', next, stack, regs, Eq.trans result selected⟩"""


def intervals(lo, hi, name="span", row="census", predicate="Census grid book"):
    mid = (lo + hi) // 2
    if hi - lo > 12:
        yield from intervals(lo, mid, name, row, predicate)
        yield from intervals(mid, hi, name, row, predicate)
        term = f"unionInterval {name}{lo}to{mid} {name}{mid}to{hi}"
    else:
        term = f"unitInterval {row}{hi - 1}"
        for i in reversed(range(lo, hi - 1)):
            term = f"unionInterval (unitInterval {row}{i})\n    ({term})"
    yield f"\ntheorem {name}{lo}to{hi} : interval ({predicate}) {lo} {hi} :=\n  {term}"


def excess():
    yield """
theorem excessClose_proof : excessClose := by
  refine fun ls ep tm n ws s tr t nd setup h trap over ↦ ?_
  have loc := (atBook ls ep tm n ws s tr t nd setup h).1
  have sites := (checkedFetch trap).1.1
  simp only [trailCheck, Bool.and_eq_true] at sites
  have atSite := sites.2
  have test : ((0xd4000001 : BitVec 32) == 0xd4000001) = true := rfl
  simp only [test, Bool.not_true, Bool.false_or, trapBlocks, List.any_cons,
    List.any_nil, Bool.or_false, Bool.or_eq_true, beq_iff_eq] at atSite"""
    for i in TRAPS:
        if i == 320:
            yield "  have pc := atSite"
        else:
            yield "  refine atSite.elim (fun pc ↦ ?_) (fun atSite ↦ ?_)"
        yield "  · have a := locate loc pc (by omega)"
        yield f"    simp only [book{i}] at a"
        if i == 252:
            yield "    have ⟨_, _, _, room⟩ := a"
            yield "    have ⟨old, e, _, size, _⟩ := a.1"
            yield "    simp only [e, List.length_cons] at over"
            yield "    refine False.elim (by omega)"
        elif i == 268:
            yield """    have ⟨old, e, small, size, cap, _, modes⟩ := a.1
    have k := (projectPrefix ep n _ ws s tr t 0 setup.1.1 h).1
    have uniq := (generations_proof ls ep tm tr 0 nd k).1
    simp only [e, List.length_cons] at over
    simp only [e, List.nodup_cons] at uniq
    have tag : (t.getX 8).toNat = 57 := a.2.2
    refine ⟨_, old, e, uniq.1, (modes _ small).2 uniq.1, ?_, pc, ?_⟩
    · have full : (t.getX 24#5).toNat = 43000 := by omega
      refine full
    · simp only [request, tag]; refine rfl"""
        else:
            yield "    have ⟨size, cap, _⟩ := a.1"
            yield "    refine False.elim (by omega)"
