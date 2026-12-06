---
id: task-mayaz-apple-silicon-ane-portability
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Share Mayaz Neural Engine support across Apple Silicon

The [`ane` tier](../proto/mayaz.ilk/impl/ane/README.md) has live M4 (`t8132`)
evidence, but the published build that includes it is tied to that CPU tier.
Make the NPU path naturally available on other compatible Apple Silicon Macs,
without cloning the implementation or treating an M4 result as evidence for
another device.

Start by investigating a shared macOS/arm64 build with the portable C99 CPU
base and the existing Core ML graph, alongside any more-specific checked CPU
builds. Determine the actual OS, Core ML, Neural Engine, shape, and precision
requirements and how the runner discovers and self-tests them. Prefer
capability-based selection to a chip allowlist; retain explicit NPU selection,
clear refusal when it is unavailable, and a working CPU fallback. Coordinate
with [capability-based platform support](task-ilk-capability-based-platform-support.md)
and the [engine routing task](task-ilk-engine-routing-pit-of-success.md).

Done when:

- A checked, selectable NPU path using the shared `ane` implementation runs on
  at least one Apple Silicon device other than `t8132`, with live Neural Engine
  profiling or equivalent device evidence—not merely a compute-unit setting or
  successful model load.
- The applicable golden, poisoned-arena and repeated-handle decision checks
  pass at the explicitly labeled NPU tolerance. Record the tested model,
  OS and Core ML versions, build identity, partition, precision, supported
  lengths, and end-to-end and open costs.
- The launcher selects an appropriate checked build on each tested device;
  missing or failing NPU support refuses explicit NPU use without breaking the
  CPU fallback or an independently available GPU path.
- Document which additional devices are expected to be compatible and why,
  separately from devices actually tested. Do not claim unsupported hardware
  as checked; if no second device is reachable, record the blocker and leave
  the task open.
