---
id: task-flight-laws
level: low
status: pending
blocked_by: []
---

# Flight's laws, from React's own encoder, and a byte-exact conformance test

Read React's encoder at the pin (`repos/react/packages/react-server/src/ReactFlightServer.js`, the client that decodes it, and their tests), and
state the basic subset as laws in `proto/flight.ilk/laws/` (Lean, the [subset](../ilk/lean/SUBSET.md)):

- **The input:** a small, explicit value language the machine code takes (a tree in a flat arena: tags, lengths, offsets) that a host builds. Define
  it; the encoder never sees JavaScript objects.
- **The output, byte-exact:** for every value, the exact rows React emits, in the order it emits them: row ids, `$` escapes, string and number
  formatting (number formatting is the hard one: say exactly which rule, and where it comes from), outlining, deferred rows, text rows.
- **Round trip:** React's own client decodes the output back to the same value. State it; test it.
- **Safety:** reads and writes stay in the arena and the output buffer; total over every arena that meets the preconditions; output size bounded by
  a stated function of the input; streaming in fixed-size pieces gives the same bytes as all at once.

Then a reference encoder in Python from the laws, and `conform`: random and hand-made values run through React's encoder (built or installed at the pin,
Node on tosh), the reference, and later any implementation, compared byte for byte, and decoded by React's client.

Done when the laws type-check under `ilk prove`, the reference matches React byte for byte on at least a million generated values plus the hand-made edge
cases, and the summary lists what the subset leaves out.
