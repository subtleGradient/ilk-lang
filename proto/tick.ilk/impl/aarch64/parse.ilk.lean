/-! Proofs of the closed laws of `tick:parse`. They are facts about the law's own definitions, by evaluation and by
`List.foldl_append`; none is about machine words, so the cell earns nothing from them (no listing exists yet). -/

open IlkLean.Linux Tick

theorem split_any_way_proof : split_any_way := fun _ _ _ => List.foldl_append

theorem verdict_range_proof : verdict_range := by
  refine fun ⟨k, h, n⟩ => ?_
  simp only [verdict, drop, serve, notFound, pending]
  repeat (first | omega | split)

theorem ex_served_proof : ex_served := by refine (?_ : _ = _); decide +kernel
theorem ex_served_bare_proof : ex_served_bare := by refine (?_ : _ = _); decide +kernel
theorem ex_bare_cr_proof : ex_bare_cr := by refine (?_ : _ = _); decide +kernel
theorem ex_unfinished_proof : ex_unfinished := by refine (?_ : _ = _); decide +kernel
theorem ex_bare_lf_proof : ex_bare_lf := by refine (?_ : _ = _); decide +kernel
theorem ex_other_target_proof : ex_other_target := by refine (?_ : _ = _); decide +kernel
theorem ex_http10_proof : ex_http10 := by refine (?_ : _ = _); decide +kernel
theorem ex_lower_method_proof : ex_lower_method := by refine (?_ : _ = _); decide +kernel
theorem ex_query_proof : ex_query := by refine (?_ : _ = _); decide +kernel
theorem ex_empty_lines_proof : ex_empty_lines := by refine (?_ : _ = _); decide +kernel
theorem ex_pipelined_proof : ex_pipelined := by refine (?_ : _ = _); decide +kernel
theorem ex_after_404_proof : ex_after_404 := by refine (?_ : _ = _); decide +kernel
theorem ex_nothing_proof : ex_nothing := by refine (?_ : _ = _); decide +kernel
theorem ex_binary_proof : ex_binary := by refine (?_ : _ = _); decide +kernel
