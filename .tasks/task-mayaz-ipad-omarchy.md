---
id: task-mayaz-ipad-omarchy
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Run Mayaz on the iPad's Omarchy setup

Identify the iPad model and where its Omarchy session actually executes:
native Linux on the device, a local guest or emulator, or a remote host.
Record the execution host's architecture, kernel, libc, available memory,
and any GPU exposed to that environment. If Omarchy is remote, report
whether the iPad is only the client; keep any on-device iPadOS work aligned
with the existing [Apple mobile sideload task](task-mayaz-iphone-sideload.md).

Start with the portable C99 build for the identified environment, load the
existing weights, and verify a golden decision through the normal runner.
Try an existing optimized CPU or GPU tier if its runtime requirements are
met. Measure weight-load time and warm decision latency.

Done when Mayaz runs from the iPad's Omarchy setup and the result names
the host and engine that executed the model, or when the task records a
reproducible blocker and the missing prerequisite.
