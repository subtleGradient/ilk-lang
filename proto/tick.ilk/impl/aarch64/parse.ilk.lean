/-! Proofs of the closed laws of `tick:parse`. They are facts about the law's own definitions, by evaluation and by
`List.foldl_append`; none is about machine words, so the cell earns nothing from them (no listing exists yet). -/

theorem split_any_way_proof : split_any_way := fun _ _ _ => List.foldl_append

theorem verdict_range_proof : verdict_range := by
  refine fun ⟨k, h, n⟩ => ?_
  simp only [verdict, drop, serve, notFound, pending]
  repeat (first | omega | split)

theorem ex_served_proof : ex_served := rfl
theorem ex_served_bare_proof : ex_served_bare := rfl
theorem ex_bare_cr_proof : ex_bare_cr := rfl
theorem ex_unfinished_proof : ex_unfinished := rfl
theorem ex_bare_lf_proof : ex_bare_lf := rfl
theorem ex_other_target_proof : ex_other_target := rfl
theorem ex_http10_proof : ex_http10 := rfl
theorem ex_lower_method_proof : ex_lower_method := rfl
theorem ex_query_proof : ex_query := rfl
theorem ex_empty_lines_proof : ex_empty_lines := rfl
theorem ex_pipelined_proof : ex_pipelined := rfl
theorem ex_after_404_proof : ex_after_404 := rfl
theorem ex_nothing_proof : ex_nothing := rfl
theorem ex_binary_proof : ex_binary := rfl
theorem ex_limit_proof : ex_limit := ⟨rfl, rfl, rfl⟩
theorem ex_flood_proof : ex_flood := ⟨rfl, rfl⟩
