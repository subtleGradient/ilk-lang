---
id: task-tick-laws
level: low
status: pending
blocked_by: []
---

# Write `tick`'s laws first, an executable reference, and a black-box conformance test

Law-driven: the laws come before any machine code. Write them in `proto/tick.ilk/laws/` (Lean, the [subset](../ilk/lean/SUBSET.md)) with a readable
summary, covering at least:

- **Protocol:** exactly which requests are served and what bytes each gets (`GET /` → the page head, then chunks forever; anything else → a fixed 404
  or a close). Byte-exact, including chunked transfer encoding. Total: defined for every byte sequence, split any way across reads.
- **Stream:** each update is one `<script>` chunk carrying the time and the client count; updates every T; the count equals the number of clients
  being served at that tick.
- **Safety:** no byte read from any client ever appears in any output; every read and write stays in the fixed arena; at most N clients; the
  process never exits and never blocks on one client; a client that can't keep up is dropped, never waited for.
- **Resources:** fixed memory, fixed file descriptors per client, no allocation after start.

Also design the split that makes proof practical: pure cells (parse, render, slot table: no system calls) and a small event loop that only moves
bytes and calls the kernel. Write the system-call contract the loop's proof will assume (`epoll`, `accept4`, `read`, `write`, `close`,
`timerfd`/`clock_gettime`), as Lean definitions with each assumption named.

Then an executable reference server in Python implementing the laws, and `conform`: a black-box test that drives any server over TCP (split and
malformed requests, many clients, slow readers, reconnect storms) and checks the laws it can observe. The reference must pass it.

Done when the laws type-check under `ilk prove`, the reference passes `conform` on tosh, and the summary says which laws are proved, which tested,
and which assumed.
