---
id: task-flight-laws
level: low
status: done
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

## Evidence

2026-12-11 (lane/flight-laws, Claude Opus 5.5; started 21:39:59 -05:00, finished about 22:20). Everything is in
[proto/flight.ilk/README.md](../proto/flight.ilk/README.md); numbers from `proto/flight.ilk/ref/results/`.

- Anchor: npm `react-server-dom-webpack@19.3.0-canary-b5cdbc46-20261210`; `git diff b5cdbc46 bd1b10d8` is empty for
  every Flight server, client and webpack-binding file, so it runs the pin's encoder and client source. Not built from
  the pin (tosh's memory was full with other lanes; the npm build is React CI's, with lockfile hashes).
- Laws: `proto/flight.ilk/laws/{_flight,number,string,encode}.ilk.lean`, `ilk prove` 3/3 lean-ok on tosh: 72 worked
  examples by `decide +kernel` and one real proof (`pieces_join`). Label `draft`; `ilk ratify` not run.
- Reference == React byte for byte on 1 000 163 values (server.node: the 163 hand-made edge cases and 1 000 000
  generated) and 100 163 more (server.edge); React's client decodes all of them back to `clientView` of the value, fed in
  pieces of 1 to 1000 bytes. Stream pieces and the size bound hold on all. Lean's own definitions, evaluated, equal the
  reference on 6 829 arenas and 50 111 numbers (xcheck); conform catches 18 of 18 mutants.
- Done criteria: laws type-check (yes), reference matches React on at least a million generated values plus the
  hand-made cases (yes, 1 000 000 + 163), the summary lists what the subset leaves out (README "What the subset leaves
  out").
- Not reached, for later tasks: `ShortestRule`, `ShortestRounds`, `QuoteBound`, `QuoteWellFormed`, `SizeBound`,
  `ReadsInside` are stated per input and tested, not proved for all inputs; the round trip is tested only (the client
  is not modelled in Lean); the outlining is text rows only (shared objects `$0:path`, Map/Set, Date, BigInt,
  promises and the rest are listed in the README as out).
