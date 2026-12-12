---
id: task-flight-demo
level: low
status: done
blocked_by: ["task-flight-laws"]
---

# Demo: two JavaScript runtimes, one object space, over Flight

## Evidence (2026-12-12, lane/flight-demo)

- `5ba94d2`: [draft laws](../proto/flight.ilk/laws/holes.ilk.lean) first. On tosh, Lean 4.34.0 checked two
  production React traces and six invalid variants; the inline reply matched Wasm and decoded in React.
  Terminal and revoked-state theorems concern the definitions only.
- `65e7d8c`: [run instructions and boundaries](../proto/flight.ilk/demo/README.md). Sampled twice over
  authenticated tailcat v0.8.0, Bun 1.3.5 on tosh ↔ Node 26.13.0 on renegade. Counter 3 → 7,
  release left only the root, callback returned 14, promise resolved/rejected, iterator yielded one then 14
  and closed. Server exit rejected a pending promise, next, call and later call. Stale-handle rejection
  and accepted-call completion sampled separately in both runtimes. Invalid server peer key refused.
- Supersedes the plan below: one authenticated duplex exec tunnel, no reverse listener. Each frame
  uses the existing Wasm module with path metadata instead of adding arena tags. Native React trace
  conformance is separate from the JS session extension. No implementation proof or ratification.
  Tailcat satisfies the transport criterion; WebRTC and a browser are outside this run.

The user (2026-12-11, to the Flight agent): "Add a demo using tailcat and/or webrtc and our machine code flight impl to connect two arbitrary JS runtimes
together to allow referencing remote objects and async stuff with holes like promises and async iterables or whatever to expose anything to anywhere as if
the network boundary isn't there".

What it needs beyond today's subset, each as laws first (progressively):

- **Holes:** promises (`$@` rows that arrive later), async iterables and streams, and the order rules they bring (a set of allowed row orders, not one).
- **Both directions:** each side encodes and decodes. React's reply format (`ReactFlightReplyServer`) is the anchor for the return path; say where the
  demo goes beyond React, for example remote references to live objects and calls on them, and give those their own laws.
- **Lifetimes:** when a remote reference is released, and what happens to pending holes when a link drops.
- **Transport:** WebRTC data channels and/or tailcat, a real tool by Tailscale (user, 2026-12-11), over the tailnet. Pin the version used. Peers must be authenticated: exposing "anything to anywhere" means only to peers the user trusts. Say how.

The machine-code encoder does the encoding wherever it can; say which parts stay in JavaScript and why. Show it working between two different runtimes
(for example Node on tosh and a browser, or Bun on cake and Node on renegade).

Done when the demo runs between two runtimes on two machines, its new laws are stated with what is proved, tested and assumed, and the README shows how to
run it.

## Plan and progress (lane/flight-demo, Claude Opus 5.5)

**Order** (2026-12-11): the AArch64 encoder lane finished its bounded runs first (domains frozen there, blind mutants
asked for); this lane started after, from master at d6a4220, which already has the WebAssembly encoder.

**Transport: tailcat, pinned.** `github.com/tailscale/tailcat`, BSD-3-Clause, release **v0.8.0** (2026-11-23), the
release tarballs checked against its `checksums.txt` (linux_amd64 `46a24365…d5ba61`, linux_arm64 `15146751…981e99`),
installed user-locally only: `~/.local/opt/tailcat-0.8.0/` and a link in `~/.local/bin/` on tosh, renegade and gold.
Nothing system-wide; the tailnet and its ACLs are not touched (tailcat uses Tailscale's data plane without its control
plane, so it needs no tailnet login and no ACL change).

**What authenticates whom** (tailcat's README, Key Management; tested below):
- tailcat: the server's address *is* a credential: it holds the server's WireGuard public key and a pre-shared key, so
  only someone given the address can connect, and the traffic is WireGuard-encrypted end to end (relayed over DERP
  until a direct path is found). An ephemeral address dies with the process. With `--allow=nodekey:...`, only the
  listed client keys (`tailcat genkey --client`) get a tunnel at all; the served process sees the peer's key in
  `$TAILCAT_PEER_KEY`.
- the demo adds: every peer runs with `--allow` naming the other's client key (both directions), and the Flight session
  checks `$TAILCAT_PEER_KEY` (or the forwarded connection's peer) against its own list before it exposes anything; a
  session exposes only the root object its owner passes in, never "everything".
- the tailnet itself is not used for authentication here (tailcat does not consult it); it is only how the lane
  reaches the machines to start the processes and hand the addresses over (out of band, as tailcat expects).

**Tested 2026-12-11 23:47**: renegade ran `tailcat serve --allow=<tosh's client key> exec -- cat`; tosh's
`echo hello-from-tosh | tailcat --key=flight-demo <addr>` came back through the tunnel; gold, with a key not on the
list, never got a tunnel (`Ping: context deadline exceeded`). tosh now holds a client key named `flight-demo` in
`~/.config/tailcat/keys/`.

**React's own encodings for the holes** (ReactFlightServer.js at bd1b10d8), the anchor for the laws:
- a promise is written `"$@<id>"`; later, row `<id>:<json>` when it fulfils (`serializeThenable`, a task) or
  `<id>:E{...}` when it rejects;
- an async iterable is written `"$<id>"`, with row `<id>:X` (`x` for an iterator) when met, then one `<id>:<json>` row
  per item as each arrives, then `<id>:C` (or `<id>:C"$<id2>"` for a return value);
- rows of different holes interleave in whatever order they settle: the law is a set of allowed orders.

**Next, in order** (each with laws first, then the reference, then conform against React, then the machine code):
1. `laws/holes.ilk.lean`: the row grammar above and its allowed-order relation, from React's encoder; conform runs
   React on values holding resolved and late promises and async iterables and checks every trace it writes is allowed.
2. The arena gains a reference node (a `$@`, `$` or `$h` reference to another row, written unescaped) so the
   machine code writes holes; JavaScript keeps the scheduling (which hole settled, when) and hands each settled value to
   the encoder as its own arena rooted at the hole's id.
3. The return path: React's reply format (`encodeReply`/`decodeReply`) is the anchor; calls on remote objects and their
   release go beyond React and get their own laws (a call is a reply row naming a reference and its arguments; its
   result is a promise row; a released reference is a row that ends it; a dropped link rejects every pending hole).
4. The demo: Node on tosh and Node or Bun on renegade (then a browser on gold), each a peer with a root object, rows
   over tailcat (`serve`/`forward` to a local port), WebRTC data channels as the second transport behind the same
   interface.
