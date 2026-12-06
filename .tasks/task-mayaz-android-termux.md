---
id: task-mayaz-android-termux
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Investigate Mayaz on Android through Termux

Inventory the Android device, version, and ABI. Try a native Termux build
of the portable Mayaz C99 path using its Clang toolchain. Verify Android's
Bionic libc, executable and library loading, and model-file access from
Termux storage. Establish a path that runs from the Termux shell on a
stock device without root.

Verify golden decisions on CPU first. Measure load time, warm latency, and
peak memory. Probe the actual device for compatible Vulkan compute features
before considering reuse of the Vulkan tier.

Done when a Termux command runs a golden decision on real hardware or the
investigation records a reproducible blocker. Document target and package
requirements separately from the features actually exercised.
