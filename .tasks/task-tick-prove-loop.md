---
id: task-tick-prove-loop
level: low
status: pending
blocked_by: ["task-tick-prove-cells"]
---

# Prove the AArch64 event loop under the system-call contract

Add `svc` to the Lean model as a call to the assumed contract, and prove the loop's laws: arena-only buffers, bounded clients, the count invariant,
no blocking on one client, never exiting. List the contract in the trusted base.

Done when the whole server is `proved (draft law)` under named assumptions, and a mutant that waits on a slow client is rejected.
