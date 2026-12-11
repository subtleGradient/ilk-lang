---
id: task-tick-x64-model
level: low
status: paused
blocked_by: ["task-tick-x64", "task-tick-prove-loop"]
---

> Paused (2026-12-11): the user paused all x86 work until it is actually needed. AArch64 on renegade comes first.

# An x86-64 Lean model, and the x86-64 proofs

Decoder and semantics for exactly the instructions `tick`'s x86-64 listings use, hardware diff-tested on tosh with planted bugs, as A-0001 and A-0011
were. Then prove the x86-64 cells and loop against the same laws, reusing the system-call contract.

Done when the x86-64 server is `proved (draft law)` under the same named assumptions.
