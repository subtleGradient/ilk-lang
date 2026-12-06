---
id: task-mayaz-cake-support
level: medium
status: pending
blocked_by: ["task-mayaz-m4-cpu", "task-mayaz-m4-metal", "task-mayaz-m4-ane"]
---

# Complete Mayaz support on `cake`

SSH inventory on 2026-12-05: `lila@cake` is an arm64 Mac mini (`Mac16,10`,
`arm-io,t8132`) running macOS 27.0.1, with the base Apple M4, 24 GB unified
memory, 4 performance and 6 efficiency CPU cores, and a 10-core GPU.
Xcode's Swift and Metal tools are present. I/O Registry shows the
`AppleH16ANEInterface` driver; [Apple's published specs][apple] list a
16-core Neural Engine and 120 GB/s shared memory bandwidth.

Done when the M4 CPU, Metal and Neural Engine paths have on-host Mayaz
evidence and the C99 fallback works with accelerators unavailable.

[apple]: https://support.apple.com/en-us/121555
