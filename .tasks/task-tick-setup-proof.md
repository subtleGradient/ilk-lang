---
id: task-tick-setup-proof
level: low
status: pending
blocked_by: ["task-tick-loop-trace"]
---

# Derive the tick loop entry conditions from the shipped ELF

Bind the [listing](../proto/tick.ilk/demo/tick.linux.ilk.a64.htm), loader mappings and
setup instructions through word 136, with explicit setup syscall assumptions.
Derive [traceStart](../proto/tick.ilk/laws/loop.aarch64.ilk.lean), open descriptors and
initial watches on success, including response bytes and setup writes. Cover the
failure exit separately and show a successful path exists from process entry.

Done when Lean checks both outcomes, the setup footprint and the success witness,
and rejects a changed initialization or literal. Record any trusted-base additions.
