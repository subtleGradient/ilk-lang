/-! Proof of the closed law of `tick:slots`: a fact about the law's own definitions, not about machine words. -/

open IlkLean.Linux Tick

theorem ex_slots_proof : ex_slots :=
  ⟨(⟨of_decide_eq_true rfl, rfl⟩ : 1 < 3 ∧ [waiting, free, serving].getD 1 free = free),
   rfl,
   (of_decide_eq_true rfl : ∀ i, i < 2 → [waiting, serving].getD i free ≠ free),
   rfl⟩
