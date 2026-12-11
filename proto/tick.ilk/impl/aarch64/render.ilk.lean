/-! Proofs of the closed laws of `tick:render`: facts about the law's own definitions, not about machine words. -/

open IlkLean.Linux Tick

theorem dec_length : ∀ w n, (dec w n).length = w
  | 0, _ => rfl
  | w + 1, n => by simp only [dec, List.length_append, dec_length w (n / 10), List.length_singleton]

theorem update_length (t c : Nat) : (update t c).length = 41 := by
  simp only [update, List.length_append, dec_length]
  refine rfl

theorem render_length_proof : render_length := by
  refine fun t c => ?_
  simp only [render, chunk, List.length_append, update_length]
  refine rfl

theorem render_chunk_proof : render_chunk :=
  fun t c => ⟨update t c, List.ne_nil_of_length_pos (by have h := update_length t c; omega), rfl⟩

theorem ex_render_proof : ex_render := by refine (?_ : _ = _); decide +kernel
theorem ex_render_wide_proof : ex_render_wide := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_hex_proof : ex_hex := by refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_head_proof : ex_head := by refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_not_found_proof : ex_not_found := by refine ⟨?_, ?_⟩ <;> decide +kernel
