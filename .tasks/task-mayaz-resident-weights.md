---
id: task-mayaz-resident-weights
level: low
status: pending
blocked_by: []
---

# Preload and reuse MayaZ-17M weights

Expose an explicit preload mode that prepares the selected engine before
the first timed decision and keeps its weights ready for subsequent calls.
Start with the existing `mayaz_open` / `mayaz_gpu_open` and Python model
handle lifetimes. Verify that each engine retains and reuses the prepared
weights it needs, including GPU uploads or compiled model state where
applicable. Distinguish that from the OS file cache.

Make reuse available through the normal Mayaz entry points. If it should
span separate CLI invocations, investigate a persistent local worker so
those calls can reach the same loaded model. Preserve ordinary one-shot
operation. Provide explicit unload and a configurable idle timeout, with
an option to keep the model loaded until explicitly closed or shut down.
Never unload within an active call; serialize calls on the same handle or
use separate arenas per concurrent call. A request after eviction should
reload cleanly, and a weights or engine change should not reuse stale state.

Done when repeated calls through the supported interface are shown to
reuse the same prepared model, explicit unload and idle eviction release
its resources, and the next call reloads with correct output. Document what
is retained on each engine, the timeout setting, and the measured one-time
preload cost.
