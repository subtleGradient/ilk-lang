"""Check the independently specified rank against both edges of every decoded word."""
import loop_index
import loop_state


def weight(i):
    if 149 <= i < 172 or 224 <= i < 236 or 270 <= i < 275:
        offset = 170 if i < 155 else 220 if i < 172 else 260 if i < 236 else 310
        return f"64 * (64 - (s.getX 23#5).toNat) + {offset-i}"
    if i >= 291:
        return f"40 * (43064 - (s.getX 15#5).toNat) + {(5100 if i < 296 else 5140)-i}"
    return str((144 if i < 145 else 5000 if i < 149 else 6000 if i < 281 else 2000000)-i)


def edge(i, j, jump):
    yield f"refine ⟨{j},by decide +kernel,?_,?_⟩"
    yield "· simp only [pc_set,setW_eq,pc]; refine rfl"
    yield f"simp only [weight{i},weight{j},setW_eq,getX_set,BitVec.reduceEq,↓reduceIte,"
    yield "  BitVec.reduceSetWidth,BitVec.toNat_add,BitVec.reduceToNat] <;> omega"


def generate(words, decode):
    yield """
def RankRow (i : Nat) : Prop :=
  ∀ s, s.pc = pcAt i → contextAt s → grid i s →
    ∀ t, internalStep s t → Located (fun j u => rankAt j u < rankAt i s) t

theorem trapStill {s t} (trap : atTrap s) (move : internalStep s t) : False := by
  cases move with
  | inl cpu =>
    have ⟨_,st⟩ := cpu
    simp only [IlkLean.A64.step,show fetch loopEnv s.pc = some 0xd4000001 from trap] at st
    cases st
  | inr ext =>
    have ⟨_,hv,b⟩ := ext
    have e := Option.some.inj (hv.symm.trans trap)
    cases e
    cases b
"""
    for i in range(137, 324):
        yield f"theorem weight{i} (s : State) : rankAt {i} s = {weight(i)} := rfl"
    for i, w in enumerate(words, 137):
        yield f"theorem descent{i} : RankRow {i} := by"
        yield "  refine fun s pc ctx inv ↦ ?_"
        if w == 0xd4000001:
            yield "  refine fun t move ↦ False.elim (trapStill (by simp only [atTrap,pc]; decide +kernel) move)"
            continue
        if i in (154, 295):
            yield f"  simp only [card{i}] at inv"
        if i in (293, 295):
            yield "  have water := ctx.2.2.2.2.1"
            yield "  have hi := water.1"
        if i in (183, 284, 286, 289):
            yield f"  have f : fetch loopEnv s.pc = some {w:#x} := by simp only [pc]; decide +kernel"
            yield "  refine (hopBL (R := fun _ j u => rankAt j u < rankAt " + str(i) + " s)"
            yield "    (h := []) f rfl (by decide +kernel) ?_).1"
            yield "  refine fun t b ↦ ?_"
            yield f"  refine ⟨{i+1},by decide +kernel,?_,?_⟩"
            if i == 286:
                yield "  · simp only [boundary] at b; cases b; simp only [pc_set,pc]; refine rfl"
            else:
                yield "  · refine (bodyPC b).trans ?_; simp only [pc]; refine rfl"
            yield f"  simp only [weight{i},weight{i+1}] <;> omega"
            continue
        d = ".movnW 0#2 0#16 3#5" if w == 0x12800003 else decode(w)
        yield from loop_index.execute(i, w, d, book_edge=edge, rank=True)
        if not d.startswith(".b "):
            yield from ("  " + line for line in edge(i, i+1, False))
    yield from loop_state.intervals(137, 324, "descent", "descent", "RankRow")
