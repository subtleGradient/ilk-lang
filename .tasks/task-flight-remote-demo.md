---
id: task-flight-remote-demo
level: high
status: pending
blocked_by: ["task-flight-a64", "task-flight-wasm", "task-flight-async-laws"]
---

# Demo: two JavaScript runtimes, one object graph, over Tailscale or WebRTC, encoded by the machine-code Flight encoder

The user (2026-12-11, during task-flight-a64): "Add a demo using tailcat and/or webrtc and our machine code flight impl to connect two arbitrary JS
runtimes together to allow referencing remote objects and async stuff with holes like promises and async iterables or whatever to expose anything to
anywhere as if the network boundary isn't there".

Queued by the flight-a64 lane rather than started there: it needs encoder features the machine code does not have yet, and a transport choice.

**Open question for the user** (the only one): "tailcat" is not a tool this repo knows. Taken as Tailscale (the tailnet tosh, cake, renegade and
gold already share) unless the user means something else, e.g. a specific `tailcat` program.

## What it needs that does not exist yet

- **Encoder features** (task-flight-async-laws, new): React Flight's own encodings for the "holes": promises (`$@<id>`, a row later), async iterables
  and streams (`$i`, `$r`/`$x` rows and their chunks), server references for remote functions (`$h<id>` with `{id, bound}`), and errors (`E` rows).
  Their laws first (row order becomes a set of allowed orders, since rows depend on when things resolve: see flight's README "What a law cannot
  capture"), then the reference, then conform against React, then the machine code. The arena needs node kinds for them: a hole is a node whose
  value arrives later as a new arena rooted at the hole's id.
- **A JavaScript-reachable encoder**: a browser or Node runtime runs the WebAssembly build (task-flight-wasm), not AArch64 native code. A Node process
  on an AArch64 host could also run the static ELF as a child (the demo program speaks stdin/stdout records today), which is enough for a first demo.
- **The decoder side**: React's own client (`createFromReadableStream`) decodes; remote calls back go through React's reply encoding
  (`encodeReply` / `decodeReply`), which the machine code does not do (React's own JS does).

## Shape of the demo (proposal)

Two processes on two tailnet hosts (say Node on renegade and a browser on gold), each exposing a root object. A transport carries Flight rows both
ways: a WebSocket over the tailnet first (simplest), WebRTC data channels second (peer to peer, for browser to browser). Each side encodes with the
machine-code encoder (ELF child or WASM) and decodes with React's client; a remote function is a server reference whose call sends a reply row and
whose result comes back as a promise row; an async iterable streams chunk rows. Done when one side can `await remote.list()` and `for await` over a
remote iterable while the conform test still passes byte for byte on every row the machine code wrote.
