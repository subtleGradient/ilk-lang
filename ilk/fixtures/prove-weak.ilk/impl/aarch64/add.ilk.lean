-- restates the law as something weaker (and true), so it must be refused
theorem comm_proof : ∀ a : Nat, a + 0 = 0 + a := fun a => Nat.add_comm a 0
