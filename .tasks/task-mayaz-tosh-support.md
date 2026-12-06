---
id: task-mayaz-tosh-support
level: medium
status: pending
blocked_by: ["task-mayaz-tosh-cpu", "task-mayaz-tosh-gtx1080"]
---

# Add Mayaz support on `tosh`

SSH inventory on 2026-12-05: `tosh` runs Omarchy 4.6.0 (x86-64 Linux) on a
Gigabyte Z270X-Ultra Gaming board. It has an Intel Core i7-7700K (Kaby Lake,
4 cores / 8 threads) and about 32 GB system RAM (`/proc/meminfo` reports
32,803,876 KiB available to the kernel). PCI enumeration shows an EVGA
GeForce GTX 1080 (GP104, `10de:1b80`) and no separate neural accelerator or
active integrated GPU.

Done when the native x86 CPU and GTX 1080 paths have on-host Mayaz evidence
and the C99 fallback works with the GPU unavailable.
