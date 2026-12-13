namespace Next
open IlkLean.Wasm
def pad (log : List Store) : Nat → List Store
  | 0 => log
  | n + 1 => pad log n ++ []

theorem unpad (log : List Store) (n : Nat) : pad log n = log :=
  Nat.rec (motive := fun k => pad log k = log) rfl
    (fun k h => Eq.trans (List.append_nil (pad log k)) h) n

end Next

namespace Flat
open IlkLean.Wasm Next
-- A segment is valid with any remaining fuel and prior store history.
def Steps (M : Module) (n : Nat) (s t : State) (writes : List Store := []) : Prop :=
  ∀ f log, runGo M (f + n) s log = runGo M f t (log ++ writes)

theorem quiet (M : Module) (n : Nat) (s t : State)
    (h : ∀ f log, runGo M (f + n) s log = runGo M f t (pad log n)) : Steps M n s t := by
  refine fun f log => ?_
  simp only [h, unpad, List.append_nil]

theorem chain {M : Module} {n r : Nat} {s t u : State} {a b : List Store}
    (x : Steps M n s t a) (y : Steps M r t u b) : Steps M (r + n) s u (a ++ b) := by
  refine fun f log => ?_
  simp only [← Nat.add_assoc]
  refine Eq.trans (x (f+r) log) (Eq.trans (y f (log ++ a)) ?_)
  simp only [List.append_assoc]

theorem single {M : Module} {s t : State} {a : List Store}
    (h : step M s = .next t a) : Steps M 1 s t a := by
  refine fun f log => ?_
  simp only [runGo, h]

open Lit
abbrev Row := IlkLean.Linux.Bytes

def Span (mem : Mem) (p q : Nat) (bs : Row) :=
  p + bs.length = q ∧ holds mem p bs

theorem joinSpan {mem : Mem} {p q r : Nat} {a b : Row}
    (x : Span mem p q a) (y : Span mem q r b) : Span mem p r (a ++ b) := by
  have ⟨ha,xa⟩ := x
  have ⟨hb,xb⟩ := y
  refine ⟨by simp only [List.length_append]; omega, fun j hj => ?_⟩
  simp only [List.length_append] at hj
  cases Nat.lt_or_ge j a.length with
  | inl lt =>
    simp only [Flight.byteAt,List.getD,List.getElem?_append_left lt]
    refine xa j lt
  | inr ge =>
    have e : p+j = q+(j-a.length) := by omega
    simp only [Flight.byteAt,List.getD,List.getElem?_append_right ge,e]
    refine xb _ (by omega)

theorem singleton {mem : Mem} {p : Nat} (b : UInt8) (h : (mem p).toNat = b.toNat) :
    Span mem p (p+1) [b] := by
  refine ⟨rfl,fun j hj => ?_⟩
  have eq : j = 0 := Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hj)
  cases eq
  refine h

theorem transfer {old new : Mem} {p q : Nat} {a : Row} (h : Span old p q a)
    (keep : ∀ x, p ≤ x → x < q → new x = old x) : Span new p q a := by
  have ⟨len,bs⟩ := h
  refine ⟨len,fun j hj => ?_⟩
  simp only [keep (p+j) (by omega) (by omega)]
  refine bs j hj

end Flat
