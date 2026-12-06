---
id: task-mayaz-cake-support
level: medium
status: done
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

## Re-check on cake and tosh (2026-12-06, branch `lane/recheck-remote`)

Evidence: [the re-check log](../log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-06-0346-recheck-cake-tosh-after-share-extract-opus-5.5.md). In short:
- cake (M4, macOS, through `nix run .#ilk`): common 16 and mayaz 39 PASS, cap 9/9.
- tosh (i7-7700K + GTX 1080): common 15 and mayaz 34 PASS, cap 5/5 x86_64_v3.
- Published: `macos-arm64-apple-amx-neon`, `macos-arm64-generic`, `linux-x86_64-x86-64-v3` and `linux-x86_64-generic`.
- routing_test: 0 failed on cake, tosh and gold.
- The chip-tier and pre-manifest folders are removed, except gold's legacy `linux-aarch64`.

**Done.** On cake the M4 CPU (`aarch64_amx > aarch64 > c99`), Metal and the Neural Engine each have on-host
evidence for the current unit:

| engine | decisions | worst \|dlogit\| |
|---|---|---|
| cpu | 506 | 8.94e-6 |
| gpu (Metal) | 506 | 1.45e-5 |
| npu (ANE) | 506 | 1.34e-2, within its fp16 tolerance |

Each engine runs through `bin/mayaz golden`. The c99 build (`macos-arm64-generic`) is published and passes on its
own. routing_test's missing-library mutation shows the other engines keep working when a device library is gone.
