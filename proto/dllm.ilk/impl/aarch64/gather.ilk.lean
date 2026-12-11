/-! # PLACEHOLDER: there is no proof of `dllm:gather/aarch64` yet

This file proves only the law's `worked_example`, which says nothing about the cell. It exists so that `ilk prove`
type-checks the two law files. `ilk prove` must FAIL on it and say `earns: nothing`, and the only thing it may miss is
`law_aarch64_proof`. Any other error is a fault in the law. The proof replaces this file (task-lawdd-gather-proof). -/

theorem worked_example_proof : worked_example := ⟨rfl, rfl⟩
