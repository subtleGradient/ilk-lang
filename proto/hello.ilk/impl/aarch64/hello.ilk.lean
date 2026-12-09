/-! Proves only `worked_example`, a fact about the greeting itself. It proves NOTHING about the listing's machine words
(the AArch64 model doesn't admit `adr` or non-post-indexed `ld1`/`st1` yet). The cell's label is `sampled`. -/

theorem worked_example_proof : worked_example := ⟨rfl, rfl, rfl, rfl⟩
