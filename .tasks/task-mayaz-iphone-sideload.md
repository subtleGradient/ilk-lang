---
id: task-mayaz-iphone-sideload
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Investigate Mayaz in a sideloaded iPhone app

Inventory the iPhone model and iOS version. Try a minimal arm64 iOS app
installed through Xcode development signing or the supported sideload
route available on that phone. Embed the portable C99 path and verify
weight loading from the app bundle or sandbox, with enough room for model
data and working memory.

Check CPU golden parity on the physical phone first. Then assess which
parts of the existing Metal tier can be reused on iOS and whether Core ML
offers a viable Neural Engine path. Record hardware execution only when
confirmed on the device.

Done when the app runs a golden decision on the phone or the investigation
records a reproducible blocker. Capture signing/install requirements,
load time, warm latency, peak memory, and engine coverage.
