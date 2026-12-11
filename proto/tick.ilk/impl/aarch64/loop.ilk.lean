/-! Proofs of the closed laws of `tick:loop`: the worked traces, by evaluation. They show the loop law accepts a real
exchange and rejects an echo, a skipped chunk, a wrong count, a kept slow client, a misplaced page, a close without a
reason and a foreign system call. Nothing here is about machine words. -/

open IlkLean.Linux Tick

theorem ex_loop_proof : ex_loop := by refine ⟨?_, ?_, ?_⟩ <;> decide +kernel
theorem ex_echo_rejected_proof : ex_echo_rejected := by refine (?_ : _ = _); decide +kernel
theorem ex_wait_owing_rejected_proof : ex_wait_owing_rejected := by refine (?_ : _ = _); decide +kernel
theorem ex_count_rejected_proof : ex_count_rejected := by refine (?_ : _ = _); decide +kernel
theorem ex_slow_dropped_proof : ex_slow_dropped := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_not_found_proof : ex_not_found := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_no_reason_rejected_proof : ex_no_reason_rejected := by refine ⟨?_, ?_⟩ <;> decide +kernel
theorem ex_among_proof : ex_among := by refine ⟨?_, ?_⟩ <;> decide +kernel
