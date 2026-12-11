---
id: task-lawdd-aarch64-abi-gaps
level: low
status: pending
blocked_by: ["task-lawdd-bias-functional"]
---

# State the ABI rules `law_aarch64` leaves out

Writing [the AAPCS64 checklist](../ilk/lean/anchors/aapcs64.toml) showed what
[`law_aarch64`](../proto/mayaz.ilk/laws/bias.aarch64.ilk.lean) does not say. `bias.s` complies with each where it
applies, but the law would also accept a cell that does not:

1. **Memory below SP:** a cell that writes its scratch without first lowering SP passes the law. A signal handler could
   then overwrite it. This one matters; state that every access to the scratch happens with SP at or below it.
2. **Stack limit:** `pre_aarch64` asks only `8·Lq ≤ sp`, not that the scratch stays above the thread's stack limit.
3. **FPCR and streaming mode:** the model has neither, so the law should name them as assumptions.
4. **Tagged pointers:** two pointers with different top bytes can name the same memory. Assume untagged pointers, named.

Wait for the functional proof, which is editing the same statement, then add each as a clause or a named assumption and
re-prove. Every later AArch64 cell inherits the result, so put the shared part where the next cell can reuse it.

Done when 1 is proved for `bias`, a mutant that writes below SP is rejected, and 2 to 4 are clauses or named assumptions
anchored to the checklist.
