/-! PLACEHOLDER. This proves NOTHING about bias.s or its machine words.

`ilk prove` needs a proof file for each closed law (`def NAME : Prop`) in `laws/bias.ilk.lean`. Today the only
closed law is `worked_example`, a statement about the reference function on one small input, which the kernel
checks by evaluation. The footprint, functional and return laws are still shapes waiting for the AArch64 model
(lawdd-a64); the real proof about the cell replaces this file. -/

theorem worked_example_proof : worked_example := ⟨rfl, rfl⟩
