/-! Proofs of the closed laws of `flight:string`: facts about the law's own definitions, not about machine words. -/

open IlkLean.Linux Flight

theorem ex_quote_proof : ex_quote := by refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_text_row_proof : ex_text_row := by refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel
