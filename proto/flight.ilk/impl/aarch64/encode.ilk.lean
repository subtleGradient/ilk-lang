/-! Proofs of the closed laws of `flight:encode`: facts about the law's own definitions, not about machine words. -/

open IlkLean.Linux Flight

theorem piecesAux_join (P : Nat) (hP : 0 < P) :
    ∀ (fuel : Nat) (bs : Bytes), bs.length ≤ fuel → (piecesAux P fuel bs).flatten = bs
  | 0, [], _ => rfl
  | 0, _ :: _, h => by simp only [List.length_cons] at h; omega
  | _ + 1, [], _ => rfl
  | fuel + 1, b :: bs, h => by
    have ih := piecesAux_join P hP fuel ((b :: bs).drop P)
      (by simp only [List.length_drop, List.length_cons] at h ⊢; omega)
    simp only [piecesAux, List.flatten_cons, ih, List.take_append_drop]

theorem pieces_join_proof : pieces_join := fun P bs hP => piecesAux_join P hP bs.length bs (Nat.le_refl _)

theorem ex_encode_proof : ex_encode := by refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_well_formed_proof : ex_well_formed := by refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_pieces_proof : ex_pieces := by refine ⟨?_, ?_, ?_⟩ <;> decide +kernel
