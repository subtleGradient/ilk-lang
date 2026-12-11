---
id: task-tick
level: high
status: pending
blocked_by: ["task-tick-laws", "task-tick-baseline", "task-tick-a64", "task-tick-prove-cells", "task-tick-prove-loop", "task-tick-renegade", "task-tick-stress", "task-tick-retro"]
---

# `tick`: a law-driven HTTP server written as AArch64 and x86-64 machine code, proved

The user (2026-12-11): a law-driven HTTP server in both ARM and x86 machine code, proved to obey all its laws. A browser that opens it gets a page
whose HTML never ends: the server keeps flushing `<script>` chunks, so it can push any JavaScript to every client. First use: show every client the
current time and the number of connected clients. Then stress-test it for the most concurrent clients with the least resources, against Node.js.

Package `proto/tick.ilk`, an exemption like `hello.ilk`: Lean laws, machine-code listings and binaries; no C and no assembler source. Linux only, no libc,
static ELF, raw system calls.

**Why prove, under [retro 3](../proto/notes/lawdd-retro-3.md):** the user asked, and the server's main laws are the kind tests can't settle: it never
echoes request bytes into a response (so no injected script), it is total over every byte sequence any client sends, its memory is fixed, and a slow
client can't stall the others.

**Proved means proved under stated assumptions.** The kernel is not modelled; each system call is an assumed contract written in Lean and listed in the
trusted base, the way the ISA semantics are. Laws that can only be measured (throughput, latency) are tested, and labelled so.

Depth first, AArch64 only for now. The user paused x86-64 (2026-12-11) until it is needed: `task-tick-x64-listings`, `task-tick-x64` and
`task-tick-x64-model` stay `paused`, and nothing waits on them.
