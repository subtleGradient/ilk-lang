---
id: task-mayaz-web-demo-validation
level: low
status: pending
blocked_by: ["task-mayaz-web-demo-apps", "task-mayaz-web-webgpu"]
---

# Validate browser demos and engine selection

Exercise each demo end to end in available browsers, including loading real
assets, repeated decisions, missing assets, unsupported GPU and fallback.
Compare the available engines on the same inputs and weights; record actual
engine, browser/version, OS, device, initialization and warm timings, and
correctness evidence. Test small screens and keyboard use. Distinguish tested,
unsupported and untested combinations; do not claim unavailable WebGPU or
WebGL paths passed.

Done when reproducible commands and a results matrix accompany the demos,
with blockers and limitations explicit and no native checker PASS represented
as browser evidence.
