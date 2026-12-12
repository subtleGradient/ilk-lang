---
id: task-flight-demo
level: low
status: pending
blocked_by: ["task-flight-laws"]
---

# Demo: two JavaScript runtimes, one object space, over Flight

The user (2026-12-11, to the Flight agent): "Add a demo using tailcat and/or webrtc and our machine code flight impl to connect two arbitrary JS runtimes
together to allow referencing remote objects and async stuff with holes like promises and async iterables or whatever to expose anything to anywhere as if
the network boundary isn't there".

What it needs beyond today's subset, each as laws first (progressively):

- **Holes:** promises (`$@` rows that arrive later), async iterables and streams, and the order rules they bring (a set of allowed row orders, not one).
- **Both directions:** each side encodes and decodes. React's reply format (`ReactFlightReplyServer`) is the anchor for the return path; say where the
  demo goes beyond React, for example remote references to live objects and calls on them, and give those their own laws.
- **Lifetimes:** when a remote reference is released, and what happens to pending holes when a link drops.
- **Transport:** WebRTC data channels and/or a link over the tailnet ("tailcat" in the request; confirm with the user whether that is Tailscale or a tool
  by that name). Peers must be authenticated: exposing "anything to anywhere" means only to peers the user trusts. Say how.

The machine-code encoder does the encoding wherever it can; say which parts stay in JavaScript and why. Show it working between two different runtimes
(for example Node on tosh and a browser, or Bun on cake and Node on renegade).

Done when the demo runs between two runtimes on two machines, its new laws are stated with what is proved, tested and assumed, and the README shows how to
run it.
